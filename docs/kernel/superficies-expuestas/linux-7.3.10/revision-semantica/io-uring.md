# io_uring: formatos de cola, operaciones y cambios de contrato

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto de evidencia 004](lote-004.json)

Corte: 23-12-2026. Linux vanilla v6.18.66 → v7.3.10, commits fijados en el índice general. Revisión estática focalizada de UAPI e implementación; no prueba de ejecución ni certificación de toda la ABI. Los errores citados corresponden a rutas concretas, no a una lista exhaustiva ni necesariamente al orden de precedencia.

## 1. Numeración y frontera

No se incorpora una syscall x86 en esta familia. Las tres entradas existentes (setup, enter y register) siguen siendo puertas a múltiples operaciones y memoria compartida. El número de syscalls no mide esta superficie.

| Elemento | 6.18.66 | 7.3.10 |
|---|---|---|
| Setup | Sin los dos flags siguientes | SQE_MIXED (bit 19), SQ_REWIND (bit 20) |
| Opcode SQE | Último centinela 63 | NOP128=63, URING_CMD128=64; centinela 65 |
| Opcode de registro | Centinela 36 | ZCRX_CTRL=36, BPF_FILTER=37; centinela 38 |
| Timeout | Dirección de timespec en la operación correspondiente | TIMEOUT_IMMEDIATE_ARG (bit 7), valor en nanosegundos |
| Comando de socket | 0–4 | GETSOCKNAME=5 |
| Formatos | SQE 64 o 128; CQE 16 o 32, CQE_MIXED existente | Mezcla de SQE 64/128 además de los modos previos |

Se conservan los números preexistentes de los opcodes. No confundir los centinelas con operaciones invocables. Los flags se escriben aquí abreviados respecto a sus nombres UAPI IORING_* o SOCKET_URING_OP_*. El comentario de TASKRUN_FLAG se corrige para reflejar que requiere COOP_TASKRUN o DEFER_TASKRUN; esa condición ya estaba en el validador de la base.

## 2. SQE de tamaño mixto

IORING_SETUP_SQE_MIXED es incompatible con IORING_SETUP_SQE128 (EINVAL); requiere al menos dos entradas SQ (EOVERFLOW si no). La SQE normal sigue ocupando 64 bytes. En modo mixto, las operaciones de 128 bytes ocupan dos posiciones físicamente contiguas de 64 bytes sin atravesar el extremo del arreglo; la última posición física sola no admite una SQE de 128. Si no existen las posiciones requeridas, falla la solicitud. El modo fijo SQE128 cuenta una entrada de 128 bytes por operación.

La implementación avanza un segundo slot al aceptar un opcode de 128 en modo mixto. La unidad de espacio disponible y de consumo de la cola no equivale siempre a una operación lógica. En SQPOLL se contempla específicamente el borde de un lote de envío si hay suficientes entradas reales pendientes. Con SQARRAY el primer índice se resuelve por el arreglo y la extensión es contigua en memoria; no se interpreta como una segunda operación independiente. Los formatos de CQE siguen siendo una dimensión separada.

- IORING_OP_NOP128 utiliza la familia de preparación/ejecución de NOP, incluidos sus flags y la posibilidad de resultado solicitado; no afirmar que toda configuración del NOP carezca de efectos.
- IORING_OP_URING_CMD128 utiliza la familia uring_cmd y su copia de 128 bytes, incluso en modo mixto. El dispositivo debe admitir el comando; permanece el control security_uring_cmd.
- No se puede asumir que un programa que calcula posiciones con el tamaño fijo anterior sea compatible con ambos modos. Los opcodes nuevos requieren modo fijo de 128 o mixto; distinguir error de entrega del error res del CQE.

## 3. Reutilización de la SQ

IORING_SETUP_SQ_REWIND requiere NO_SQARRAY y excluye SQPOLL. Está diseñado para dejar a cero head/tail compartidos y presentar las SQE desde el comienzo de la tabla en cada envío. El kernel limita to_submit a sq_entries y reinicia el índice interno en lugar de publicar el avance ordinario de head. No usarlo como una cola circular convencional: no hay contrato garantizado para uso con head/tail no cero ni para acceso concurrente no sincronizado.

## 4. Timeout inmediato

Con IORING_TIMEOUT_IMMEDIATE_ARG, IORING_OP_TIMEOUT y LINK_TIMEOUT reciben el tiempo directamente en sqe.addr, en nanosegundos, en vez de copiar una timespec desde un puntero. El valor interpretado como ktime_t negativo se rechaza (EINVAL). La actualización mediante TIMEOUT_REMOVE conserva addr como selector user_data de la solicitud y usa addr2 para el valor inmediato (o puntero en el modo anterior); una retirada simple sin actualización no admite el flag. Se mantienen los requisitos de longitud y flags de cada operación, incluida la incompatibilidad entre multishot y absoluto y la selección no ambigua de reloj. En modo absoluto se toma en cuenta el namespace de tiempo; al actualizar se emplea el reloj del timeout encontrado. No se afirma identidad de todos los casos extremos de conversión de timespec/ktime.

El efecto en el contrato es significativo: un campo anteriormente interpretado como referencia a memoria de usuario puede contener un escalar, según la operación y el flag. Un validador que clasifique argumentos solo por el nombre del campo no es suficiente.

## 5. Consulta de nombre de socket mediante uring_cmd

SOCKET_URING_OP_GETSOCKNAME (=5) incorpora una alternativa asíncrona a las consultas ordinarias getsockname/getpeername: addr apunta al sockaddr de salida, addr3 al entero de longitud y optlen selecciona local (0) o remoto (1). Se validan los campos no utilizados (ioprio, __pad1, len, rw_flags) y el selector. La implementación comparte do_getsockname con las syscalls ordinarias, incluidos los controles LSM pertinentes; además se conserva el control de uring_cmd. Esto no es una nueva syscall ni una garantía de que cualquier tipo de archivo acepte el comando.

## 6. Bucle mediante BPF struct_ops (distinto del filtro clásico)

El destino incluye io_uring_bpf_ops: un programa BPF struct_ops puede asociar un loop_step a un anillo. La disponibilidad depende de CONFIG_IO_URING_BPF_OPS (BPF_SYSCALL, BPF_JIT y DEBUG_INFO_BTF, además de IO_URING). El anillo debe utilizar DEFER_TASKRUN, sin SQPOLL ni IOPOLL, y solo admite una asociación activa. La ruta especial de enter se selecciona después de comprobar que el anillo no está deshabilitado: STOP termina con 0; CONTINUE prosigue según el bucle y espera; paso inválido EINVAL, falta de asociación EFAULT en la ruta y señal pendiente EINTR. No equiparar automáticamente el retorno de ese bucle con el contador normal de SQE enviadas.

Entre las funciones BPF expuestas figuran bpf_io_uring_submit_sqes (envía solicitudes) y bpf_io_uring_get_region (acceso a regiones con comprobaciones de tamaño). El análisis detallado de la autorización para cargar/asociar BPF, el conjunto completo de kfuncs y el verificador queda ligado a la revisión general BPF; no se presume acceso sin privilegio ni equivalencia con los filtros de la [ficha de restricciones](io-uring-restricciones.md).

## 7. Cruce con man-pages 6.20 → 6.21

En las 501 entradas seleccionadas previamente no se identifican fichas nominales para io_uring_setup, io_uring_enter ni io_uring_register. El inventario diferencial de esa selección no acredita la cobertura total de la familia. Esta adenda se basa en código kernel, no pretende ser una traducción de una página ausente. El catálogo de liburing se deberá fijar y comparar separadamente si se incorpora.

| Entrada relacionada | Resultado en el corpus |
|---|---|
| getsockname.2, getpeername.2 | Originales idénticos por SHA-256; esa identidad no incluye la nueva vía uring_cmd |
| bpf.2, seccomp.2 | Originales modificados; revisión textual pendiente; no se atribuyen aquí los cambios al BPF de io_uring |

Trazabilidad SHA-256 en el manifiesto del lote; no se han modificado las traducciones históricas.

## 8. Verificación pendiente

Probar ambos kernels con binarios y configuraciones fijados, incluyendo SQE de 64/128 en cada modo, borde de anillo, SQARRAY/SQPOLL, recuento de envío frente a CQE, flags inválidos, timeout relativo/absoluto y namespace de tiempo, actualización y errores, consulta de socket y LSM, y bucle BPF habilitado/deshabilitado y desconexión de la asociación. Revisar además cambios de contratos de recursos registrados, mmap y cancelación que no se agotan en esta ficha. No se han ejecutado estos casos.

## Continuación del cotejo (lote 011)

- [Recursos registrados y buffers proporcionados](io-uring-recursos.md).
- [Regiones mapeadas, resize y fdinfo](io-uring-memoria-colas.md).
- [Operaciones de socket y finalización zero-copy](io-uring-operaciones-red.md).
- [Cancelación, MSG_RING, IOPOLL](io-uring-cancelacion.md).

El lote 011 documenta la ampliación semántica de operaciones existentes y no cierra las rutas pendientes de io_uring.

## Continuación del cotejo (lote 012)

[Espera y namespace de tiempo](io-uring-espera-tiempo.md) · [Trabajo diferido](io-uring-task-work.md) · [Poll, NAPI y futex](io-uring-poll-futex.md) · [Bucle BPF, carga y autoridad](io-uring-bucle-bpf.md). El nuevo bucle escoge una ruta alternativa de enter, no el contrato ordinario aplicado a nuevos flags. Se verifica además el comentario de TASKRUN_FLAG y la discrepancia preexistente de selección de actualización de timeout enlazado.

## Fuentes primarias

- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).
- `io_uring/io_uring.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/io_uring.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/io_uring.c).
- `io_uring/opdef.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/opdef.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/opdef.c).
- `io_uring/nop.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/nop.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/nop.c).
- `io_uring/uring_cmd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/uring_cmd.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/uring_cmd.c).
- `io_uring/sqpoll.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/sqpoll.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/sqpoll.c).
- `io_uring/timeout.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/timeout.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/timeout.c).
- `io_uring/cmd_net.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/cmd_net.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/cmd_net.c).
- `net/socket.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c).
- `io_uring/loop.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/loop.c).
- `io_uring/bpf-ops.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/bpf-ops.c).
- `io_uring/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/Kconfig).

## Continuación del cotejo: lote 013

- [Archivos fijos](io-uring-archivos-fijos.md), [rutas, apertura y auditoría](io-uring-rutas-vfs.md), [E/S de archivo](io-uring-es-archivo.md), [epoll, pipes y atributos](io-uring-epoll-pipe-xattr.md), [cruce documental](man-pages-lote-013.md).
- La revisión de consumidores específicos de URING_CMD queda para el lote 014; no se declara cerrado io_uring.

## Continuación: lote 014

[URING_CMD y NVMe](io-uring-cmd-nvme.md), [ublk control y descriptor](ublk-control.md), [batch](ublk-batch.md), [memoria compartida e integridad](ublk-datos.md) y [otros consumidores](io-uring-cmd-consumidores.md) amplían el cotejo de consumidores. Los contratos diferenciados por cmd_op y fd no equivalen a nuevas syscalls. Aún no se declara cerrado io_uring.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
