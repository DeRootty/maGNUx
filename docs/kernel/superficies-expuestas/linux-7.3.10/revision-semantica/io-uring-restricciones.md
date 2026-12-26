# io_uring: restricciones por anillo y tarea, y filtros BPF

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto de evidencia 004](lote-004.json)

Corte: 23-12-2026. Linux vanilla v6.18.66 → v7.3.10, commits fijados en el índice general. Revisión estática focalizada de UAPI e implementación; no prueba de ejecución ni certificación de toda la ABI. Los errores citados corresponden a rutas concretas, no a una lista exhaustiva ni necesariamente al orden de precedencia.

## 1. Cambio semántico de una operación preexistente

IORING_REGISTER_RESTRICTIONS conserva su número y el formato de io_uring_restriction (16 bytes). Para restricciones locales al anillo se mantiene la exigencia de crearlo deshabilitado (EBADFD de otro modo) y una única inscripción de las restricciones clásicas (EBUSY si ya existen). Pero el alcance de una lista no vacía cambia.

| Contenido de la lista clásica | Base: anillo habilitado tras registrar | Destino: anillo habilitado tras registrar |
|---|---|---|
| Solo permisos de SQE | Se activan ambas categorías; registro sin permisos enumerados | Se activa restricción de SQE; no se activa la de registro por esa lista |
| Solo permisos de registro | Ambas categorías; SQE sin permisos enumerados | Se activa restricción de registro; no se activa la de SQE por esa lista |
| Ambas categorías | Ambas se restringen | Ambas se restringen |
| Cero entradas (argumento válido) | Ambas listas vacías | Ambas listas vacías |

Evidencia: en base la activación del anillo establece un estado restricted común; en destino io_parse_restrictions mantiene op_registered y reg_registered y se activan por separado. Una lista que solo especifica flags de SQE activa su categoría, pero si no autoriza opcodes la lista de estos permanece vacía. La ausencia de una restricción de una categoría no anula otros controles.

**Revisión de compatibilidad necesaria:** no presuponer que una lista unilateral conserva el mismo alcance de denegación al pasar a 7.3.10. Una política que dependa de la denegación implícita de la otra categoría necesita evaluación semántica y prueba negativa antes de migrar. No se prescribe modificar el kernel ni una política maGNUx concreta.

## 2. Restricciones asociadas a la tarea

Nuevo contrato para io_uring_register con fd=-1 (centinela), opcode IORING_REGISTER_RESTRICTIONS y nr_args=1. io_uring_task_restriction tiene cabecera de 16 bytes (flags y nr_res de 16 bits, tres palabras reservadas de 32 bits) y array de los registros legacy de 16 bytes. Los flags y reservados deben ser cero. No es el argumento habitual de la variante ligada a un anillo.

La operación exige no_new_privs o CAP_SYS_ADMIN en el user namespace actual (EACCES si falta); se rechaza con EPERM si la tarea ya tiene un objeto de restricciones, incluso si se creó al registrar primero un filtro BPF (en la ruta del handler). Por ello el orden de inscripción no es indiferente: se puede añadir filtro BPF a un objeto clásico existente, sujeto a las comprobaciones aplicables, pero no registrar después una lista clásica sobre un objeto creado por BPF. Las restricciones se clonan a nuevos anillos y se propagan a tareas hijas a través de io_uring_fork (la creación puede fallar por memoria). No son una reconfiguración retroactiva garantizada de todos los anillos ya existentes ni sincronización automática de todos los hilos. Las restricciones heredadas de registro se hacen efectivas incluso con R_DISABLED, a diferencia de las puramente locales antes de habilitar.

La variante sin descriptor también consulta la lista de operaciones de registro de la tarea; REGISTER_SEND_MSG_RING comprueba la solicitud SQE embebida y, en destino, los filtros BPF pertinentes. Se mantienen controles de creación de anillo por sysctl y LSM; una política de tarea no equivale por sí sola a seccomp ni a aislamiento global de dispositivos.

## 3. Filtros para las solicitudes

IORING_REGISTER_BPF_FILTER (=37) es nuevo. Se usa con nr_args=1 y un io_uring_bpf (72 bytes) que contiene el comando IO_URING_BPF_CMD_FILTER y datos io_uring_bpf_filter (64 bytes): opcode, flags, longitud de programa, tamaño PDU esperado, puntero y reservados. Puede registrarse en un anillo válido o sin descriptor para la tarea. Esta última variante requiere no_new_privs o CAP_SYS_ADMIN en el user namespace actual; la modalidad ligada a un anillo pasa los controles ordinarios de registro y de emisor del anillo, sin la misma comprobación NNP adicional en su handler.

- Filtro BPF clásico validado y limitado: carga de palabras alineadas y acotadas del contexto y conjunto validado de instrucciones. No equivale al programa eBPF arbitrario ni al struct_ops de la otra ficha.
- Contexto común de la solicitud: user_data, opcode, flags SQE y tamaño del PDU. Hay datos específicos para SOCKET (familia, tipo enmascarado, protocolo), OPENAT/OPENAT2 (flags, mode, resolve) y CONNECT (familia, puerto y dirección IPv4/IPv6 cuando se suministran); no aporta contenido arbitrario de rutas o buffers. El puerto está en orden de red. Campos no suministrados pueden permanecer a cero.
- Todos los filtros apilados para un opcode deben devolver no cero. El retorno cero origina denegación EACCES. DENY_REST rellena opcodes sin filtro con uno de denegación; añadir posteriormente un filtro no elimina dicha denegación.
- SZ_STRICT requiere coincidencia del tamaño de PDU; un tamaño solicitado superior al admitido también da EMSGSIZE. Se devuelve al usuario el tamaño conocido por el kernel incluso en la ruta de discrepancia considerada. Flags, reservados y longitud inválidos se rechazan; acceso de usuario y asignaciones pueden fallar.
- Se emplea copia en escritura al clonar los filtros; no se observa operación de retirada en la interfaz analizada. El filtrado se realiza tras la preparación y antes de emitir la solicitud: no certifica por sí solo todos los efectos de la preparación ni de la operación.
- Depende de CONFIG_IO_URING_BPF (BPF y NET); la variante de fallback sin soporte devuelve EINVAL. No deducir disponibilidad de un símbolo por mera presencia de la cabecera.

## 4. Implicaciones documentales y pruebas

La frontera del kernel incluye operaciones mediadas por una cola y políticas persistentes; auditar el número de syscalls no sustituye auditar sus argumentos, opcodes, recursos y herencias. Mantener independientes los controles del anillo local, las restricciones heredadas, los filtros por opcode, los LSM y seccomp. No se adjudica esta familia a ninguna competencia propia de maGNUx.

Pendiente: ensayos comparativos de ambas categorías de lista (incluida la vacía), entrada fd=-1 y anillo local, estado deshabilitado, clonación de tarea y anillo, anillos previamente abiertos, errores de permisos, composición de filtros y tamaños PDU; reproducir con configuración BPF y seccomp explícita. No se han ejecutado.

## Distinción del bucle de ejecución (lote 012)

[Bucle BPF struct_ops](io-uring-bucle-bpf.md): selección alternativa de enter, asociación y dos kfuncs específicos; no confundir con el filtro de admisión por SQE. Se contrastan las capacidades para carga de mapa/programa y la autoridad del descriptor sin declarar una nueva política maGNUx.

## Fuentes primarias

- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).
- `include/uapi/linux/io_uring/bpf_filter.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring/bpf_filter.h).
- `io_uring/register.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/register.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/register.c).
- `io_uring/io_uring.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/io_uring.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/io_uring.c).
- `io_uring/tctx.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/tctx.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/tctx.c).
- `io_uring/bpf_filter.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/bpf_filter.c).
- `io_uring/bpf_filter.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/bpf_filter.h).
- `io_uring/openclose.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/openclose.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/openclose.c).
- `io_uring/net.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/net.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/net.c).
- `io_uring/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/Kconfig).
- `kernel/fork.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/fork.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
