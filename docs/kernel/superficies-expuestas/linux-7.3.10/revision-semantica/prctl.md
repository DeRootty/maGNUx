# prctl — nuevas operaciones para RSEQ y CFI

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencias del lote 002](lote-002.json)

**Revisiones:** Linux vanilla v6.18.66 (`2c7bb1d0212c23234a9f85123eb7a36eecc76776`) → v7.3.10 (`ea5adf2e9e933a41805de530979d773340ee0cc0`). Cotejo estático de contratos seleccionados, no auditoría integral ni prueba ejecutada.

## 1. Ampliaciones declarativas

| Opción | Número | Suboperación / valores |
|---|---:|---|
| PR_RSEQ_SLICE_EXTENSION | 79 | GET=1, SET=2; PR_RSEQ_SLICE_EXT_ENABLE=0x01 |
| PR_GET_CFI | 80 | PR_CFI_BRANCH_LANDING_PADS=0 |
| PR_SET_CFI | 81 | ENABLE bit 0, DISABLE bit 1, LOCK bit 2 |

La base no reconoce estas operaciones. El destino las despacha desde la syscall prctl preexistente. No hay tres syscalls nuevas. Fuentes: cabecera ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/prctl.h) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/prctl.h)); despacho y opciones desconocidas ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/sys.c) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/sys.c#L2887-L2918)).

## 2. PR_RSEQ_SLICE_EXTENSION

- GET: arg2=GET, arg3=0, arg4=arg5=0. Con la implementación compilada retorna 0 o PR_RSEQ_SLICE_EXT_ENABLE, según el estado del hilo. No devuelve por sí mismo prueba de que una extensión esté concedida en ese momento.
- SET: arg2=SET, arg3=0 para desactivar o PR_RSEQ_SLICE_EXT_ENABLE para activar, arg4=arg5=0. Desconoce otros bits y suboperaciones (EINVAL). Requiere extensión habilitada por el sistema, registro RSEQ del hilo y ABI v2; falta de registro ENXIO; extensión no disponible o ABI no apta: ENOTSUPP (nombre empleado por el código interno del kernel). Si CONFIG_RSEQ_SLICE_EXTENSION no está compilado, el fallback retorna ENOTSUPP; no suponer que la opción GET estará disponible. No se equipara este valor a EOPNOTSUPP sin verificar su representación en espacio de usuario.
- Si no cambia el valor y se satisfacen condiciones de disponibilidad, se retorna cero. Si al actualizar el área RSEQ no se puede leer/escribir o el estado de flags del área de usuario no es coherente con el validado, el kernel inicia SIGSEGV y retorna EFAULT en esa vía.
- La disponibilidad de RSEQ v2 depende del modo de registro y de la arquitectura/configuración; el destino usa un registro mayor que el tamaño originario en el caso CONFIG_GENERIC_IRQ_ENTRY. Véase la ficha de rseq_slice_yield en [syscalls](../syscalls.md). Distinguir estado habilitado, extensión concedida y cesión; no se confunden con una garantía de scheduling ininterrumpido.

Fuentes: [registro](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/rseq.c#L420-L452), [operación GET/SET](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/rseq.c#L747-L796), [fallback](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/rseq.h#L193-L202), [prueba de slice](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/rseq/slice_test.c).

## 3. PR_GET_CFI / PR_SET_CFI

- GET: arg2=PR_CFI_BRANCH_LANDING_PADS, arg3 puntero a unsigned long en usuario, arg4=arg5=0. SET: mismo arg2, arg3 máscara de control, arg4=arg5=0. El dispatcher rechaza otros tipos o argumentos reservados no nulos con EINVAL.
- El dispatcher solicita el bloqueo solo después de que SET haya tenido éxito si se indica LOCK y no DISABLE. No se debe interpretar DISABLE|LOCK como bloqueo de desactivación.
- Los helpers débiles por defecto retornan EINVAL. La presencia de números UAPI en x86 no demuestra soporte de una CPU concreta; existe implementación contrastada en RISC-V, dependiente de detección de hardware y de la habilitación por parámetros del kernel.
- En la implementación RISC-V para landing pads: GET devuelve por puntero ENABLE o DISABLE, más LOCK si está bloqueado, con EFAULT si falla la copia. SET comprueba soporte, bits admitidos, estado no previamente bloqueado y exactamente uno de ENABLE/DISABLE; si no, EINVAL. El bloqueo requiere soporte y que la función esté habilitada.
- Se trata de configuración por hilo de CFI de borde hacia delante. No se generaliza a shadow stack (tiene otras opciones prctl) ni a ARM64 BTI (excluido expresamente por la cabecera). No se declara que esta operación esté disponible en el Lenovo x86-64 ni que reemplace una política general de control de ejecución.

Fuentes: [fallback](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/sys.c#L2394-L2408), [dispatcher](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/sys.c#L2895-L2912), [implementación RISC-V](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/arch/riscv/kernel/usercfi.c#L445-L507), [cabecera UAPI](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/prctl.h#L399-L417).

## 4. Verificación pendiente

Probar en ambas revisiones con configuración y hardware documentados: números 79–81, argumentos reservados, arquitectura sin soporte, RSEQ registrado v1/v2, flags y disponibilidad real de la extensión, copia de memoria de usuario; en hardware RISC-V con disponibilidad de landing pads, matriz de GET/SET y bloqueo. No se han ejecutado estas pruebas. La ficha no pretende inventariar todas las demás opciones de prctl ni todo RSEQ/CFI.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
