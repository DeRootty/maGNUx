# io_uring: bucle BPF struct_ops como modo de ejecución

> [Índice semántico](README.md) · [Lote 004](io-uring.md) · [Lote 011: cancelación y finalización](io-uring-cancelacion.md) · [Evidencia lote 012](lote-012.json)

**Corte:** Linux vanilla 6.18.66 → 7.3.10, 23-12-2026. Revisión estática focalizada de implementación y UAPI, no ejecución. Para operaciones SQE, los errores se expresan como resultados negativos de CQE donde corresponda; para las syscalls, como errno.

## 1. Naturaleza de la incorporación

El lote 004 identificó la asociación io_uring_bpf_ops. Se profundiza el contrato. No confundirla con IORING_REGISTER_BPF_FILTER, que verifica admisión de operaciones, ni con las listas de restricciones clásicas. 6.18.66 carece de loop.c, loop.h, bpf-ops.c y bpf-ops.h. En 7.3.10 la compilación de bpf-ops requiere CONFIG_IO_URING_BPF_OPS, que depende de IO_URING, BPF_SYSCALL, BPF_JIT y DEBUG_INFO_BTF. El tipo se registra en BTF como struct_ops; no es una estructura de la cabecera UAPI io_uring.h de tamaño fijo independiente de BTF.

La interfaz del programa BPF incluye un callback loop_step con contexto iou_ctx opaco y un parámetro iou_loop_params cuyo campo cq_wait_idx es u32; ring_fd es el descriptor ordinario del anillo. priv y link son campos de seguimiento internos. El verificador admite lectura de argumentos mediante BTF y acceso de escritura controlado al parámetro hasta el fin de cq_wait_idx; rechaza el acceso genérico a otros tipos/miembros desde esa función. La numeración BTF y layout se deben obtener del kernel concreto. No se trata de una API de C que una aplicación pueda llamar directamente con un puntero al contexto.

## 2. Carga, asociación y autoridad

En kernel/bpf/syscall.c el mapa BPF_MAP_TYPE_STRUCT_OPS pasa por bpf_token_capable(token, CAP_BPF), y la carga de BPF_PROG_TYPE_STRUCT_OPS requiere esa capacidad y CAP_PERFMON mediante la política general de tipo de programa. En token.c el namespace de autoridad es el inicial sin token o el del token aceptado; bpf_ns_capable permite CAP_SYS_ADMIN como alternativa según la función, y un token está sometido a security_bpf_token_capable. También se mantienen controles de programa, mapa y LSM más generales. No significa que poseer únicamente un fd de io_uring permita crear o cargar cualquier programa BPF. La asociación consume un objeto BPF válido; la posesión autorizada de objetos preexistentes y los controles en cada operación de BPF son cuestiones distintas de su creación.

El código general struct_ops permite publicar un mapa de este tipo mediante reg (para el camino no basado en link) o registrar por BPF_LINK_CREATE en el camino con link. La asociación concreta bpf_io_reg consulta ring_fd mediante io_uring_ctx_get_file con registered=false: no usa un índice de IORING_REGISTER_RING_FDS. A continuación:

| Condición de asociación | Resultado en 7.3.10 |
|---|---|
| fd inexistente | EBADF en lookup |
| fd ordinario que no es io_uring | EOPNOTSUPP |
| SQPOLL o IOPOLL activos | EOPNOTSUPP |
| No está DEFER_TASKRUN | EOPNOTSUPP |
| El anillo ya tiene ops o las ops ya tienen un anillo | EBUSY |
| Callback obligatorio ausente | EINVAL en validación / instalación |
| Condiciones satisfechas y objeto BPF autorizado | Instala ops y loop_step, con referencias y sincronización de registro |

La función específica no impone un nuevo control CAP_SYS_ADMIN en la instalación: no confundirlo con omitir la política general BPF. La asociación no habilita por sí misma un anillo R_DISABLED. La ejecución sigue sometida a titularidad de DEFER_TASKRUN (io_allowed_run_tw) y a los controles de cada SQE; el registro de un callback no los reemplaza.

## 3. Semántica diferencial de io_uring_enter

La ruta de la syscall en 7.3.10 valida máscara de flags, obtiene el fd y rechaza el anillo R_DISABLED (EBADFD), igual que la entrada ordinaria. **Si detecta loop_step instalado, ejecuta io_run_loop y retorna su resultado sin pasar por la lógica ordinaria de to_submit/min_complete, GETEVENTS, parseo de ext_arg, sigmask o timeout de espera.** No es preciso activar un bit adicional ENTER para escogerlo. Es una capa de ejecución alternativa explícitamente instalada; el significado de una llamada a enter depende de ese estado, aunque la firma/número no se hayan tocado.

- io_run_loop asocia el contexto de tarea, comprueba titular y obtiene uring_lock; EEXIST al no cumplir io_allowed_run_tw, además de los errores de instalación de contexto.
- Inicializa iou_loop_params a cero y llama al callback bajo uring_lock. IOU_LOOP_STOP=1 termina con 0; IOU_LOOP_CONTINUE=0 continúa; otro valor produce EINVAL. Si loop_step ha desaparecido al alcanzar esa comprobación, EFAULT.
- Tras CONTINUE calcula diferencia entre cq_wait_idx y tail de CQ como int. El índice es una sugerencia de punto de espera, no un número garantizado de CQE ni obligación de entregar datos antes de volver al callback. Si la diferencia es positiva, arma espera y puede despertar antes si hay trabajo, si el objetivo ya se alcanzó o si check_cq exige tratamiento. Libera el mutex para dormir y lo recupera al volver.
- Ejecuta task_work pendiente, comprueba señal (EINTR), procesa trabajo local y vacía overflow antes de otra iteración. La ruta no tiene el mismo tratamiento de pérdida/EBADR ni restauración de máscara/timeout que el camino ordinario; no asumir que enter provee su contrato normal de min_complete en modo loop. STOP no acredita haber drenado las CQE ni haber procesado todas las SQE; las CQE siguen siendo recuperadas por el consumidor.

## 4. Dos kfuncs registrados para STRUCT_OPS

| Kfunc | Contrato |
|---|---|
| bpf_io_uring_submit_sqes(iou_ctx, nr) | Solicita emisión del SQ por io_submit_sqes y retorna su resultado. Registrada KF_SLEEPABLE. Temporalmente retira bpf_run_ctx del programa durante la emisión y lo restaura al volver. Así distingue SQE originadas en memoria escribible por usuario de una operación propia del helper; se mantienen validaciones y comprobaciones de las peticiones como tarea. No es concesión automática de las capacidades del programa BPF a SQE. |
| bpf_io_uring_get_region(iou_ctx, region_id, rdwr_buf_size) | Registrada KF_RET_NULL; exige contexto bajo uring_lock. Región MEM=0 (param_region), CQ=1 (ring_region, no sólo entradas CQE), SQ=2 (sq_region). Devuelve NULL por ID desconocido o tamaño superior al de región; de lo contrario devuelve puntero de región, que puede ser nulo si no hay región. La memoria se expone al programa dentro de las reglas del verificador, no como acceso arbitrario a memoria kernel desde user space. |

El conjunto registrado consta de esas dos funciones para BPF_PROG_TYPE_STRUCT_OPS. Eso no quiere decir que todos los demás tipos struct_ops puedan fabricar un iou_ctx válido. El verificador general puede imponer más condiciones, incluida la naturaleza sleepable del programa; no se certifica un conjunto universal de llamadas para cualquier tipo BPF.

## 5. Vida de la asociación y coexistencia

La asociación está protegida por mutex de control BPF y uring_lock. La retirada por struct_ops valida el link coincidente, borra ops->priv/link y ctx->bpf_ops/loop_step; io_ring_ctx_free también llama a io_unregister_bpf_ops. No existe en io_eject_bpf un despertar explícito de un loop dormido: el tiempo de retorno al retirar la asociación y la interacción con trabajo pendiente requieren prueba; no afirmar cancelación instantánea. El filtro clásico sigue siendo aplicable en emisión; no se fija una política maGNUx de autoridad ni se infiere que el modo alternativo sea por sí mismo aislamiento.

## 6. Pruebas pendientes

Kernels con y sin configuración BPF_OPS, BTF correspondiente, carga y registro bajo política de capacidades (incluido token válido/no válido y LSM), asociación repetida y fd incorrecto, modos incompatibles, titular y anillo deshabilitado. Comparar enter normal y loop STOP/CONTINUE, flags, resultados de envío, límite de región, null y espera con señales. Confirmar aplicación de filtros a las SQE emitidas por kfunc y retirada de asociación cuando existen operaciones pendientes; revisar caminos de error de BPF link/map y concurrencia. No ejecutadas. No se publica código operativo de BPF ni se concede autoridad.

## Fuentes fijadas

- `io_uring/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/Makefile).
- `io_uring/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/Kconfig).
- `io_uring/loop.c`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/loop.c).
- `io_uring/loop.h`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/loop.h).
- `io_uring/bpf-ops.c`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/bpf-ops.c).
- `io_uring/bpf-ops.h`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/bpf-ops.h).
- `io_uring/io_uring.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/io_uring.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/io_uring.c).
- `io_uring/tw.c`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/tw.c).
- `io_uring/tw.h`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/tw.h).
- `io_uring/wait.h`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/wait.h).
- `io_uring/register.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/register.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/register.c).
- `io_uring/tctx.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/tctx.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/tctx.c).
- `kernel/bpf/syscall.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/syscall.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/syscall.c).
- `kernel/bpf/token.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/token.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/token.c).
- `kernel/bpf/bpf_struct_ops.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/bpf_struct_ops.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/bpf_struct_ops.c).
- `include/uapi/linux/bpf.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/bpf.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/bpf.h).
- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
