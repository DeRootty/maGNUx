<!-- SPDX-License-Identifier: GPL-2.0 WITH Linux-syscall-note -->

# Cabecera UAPI de seccomp — traducción de comentarios

> [Índice de la interfaz externa](../README.md) · [Registro editorial](../../registro.md) · [Original íntegro](../original/include/uapi/linux/seccomp.h)

**IEX-008 — Traducción técnica al castellano, no oficial; modificación editorial del 17-12-2026 asistida por IA, pendiente de revisión humana.**

- Fuente: [`include/uapi/linux/seccomp.h`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/seccomp.h) · Linux v6.18.66, commit `2c7bb1d0212c23234a9f85123eb7a36eecc76776` · blob `dbfc9b37fcaee47e0d9c0431abd32797a4a52d1d`.
- Licencia del original: GPL-2.0 WITH Linux-syscall-note; véanse [COPYING](../original/COPYING) y [texto GPL](../original/LICENSES/preferred/GPL-2.0) ([excepción de syscall](../original/LICENSES/exceptions/Linux-syscall-note), en su alcance original). Autoría y avisos del proyecto Linux preservados en el original; no se someten al permiso alternativo de maGNUx.
- Cobertura: Comentarios; cabecera íntegra original. Conservación de identificadores y ejemplos; enlaces de ReST convertidos a Markdown. No se certifica el comportamiento en ejecución.


Este bloque traduce los comentarios documentales de la cabecera pública, en su orden original. Los identificadores y valores de las declaraciones no se traducen; véase el original íntegro. No es una cabecera destinada a compilarse.

## Modos y operaciones

- Valores válidos para `seccomp.mode` y `prctl(PR_SET_SECCOMP, <mode>)`.
- `SECCOMP_MODE_DISABLED`: seccomp no está en uso.
- `SECCOMP_MODE_STRICT`: utiliza un filtro codificado de forma fija.
- `SECCOMP_MODE_FILTER`: utiliza un filtro proporcionado por el usuario.
- Operaciones válidas para la llamada al sistema seccomp.
- Indicadores válidos para `SECCOMP_SET_MODE_FILTER`.
- `SECCOMP_FILTER_FLAG_WAIT_KILLABLE_RECV`: las notificaciones recibidas esperan en estado interrumpible por señales fatales (solo responden a estas señales).

## Valores de retorno de BPF

Todos los programas BPF deben devolver un valor de 32 bits. Los 16 bits inferiores se destinan a datos de retorno opcionales. Los 16 bits superiores están ordenados desde los valores menos permisivos hasta los más permisivos, como un valor con signo (por lo que 0x8000000 es negativo).

La ordenación garantiza que un `min_t()` sobre valores de retorno compuestos seleccione siempre la opción menos permisiva.

| Identificador | Comentario |
|---|---|
| `SECCOMP_RET_KILL_PROCESS` | Terminar el proceso. |
| `SECCOMP_RET_KILL_THREAD` | Terminar el hilo. |
| `SECCOMP_RET_TRAP` | No permitir y forzar un SIGSYS. |
| `SECCOMP_RET_ERRNO` | Devuelve un errno. |
| `SECCOMP_RET_USER_NOTIF` | Notifica al espacio de usuario. |
| `SECCOMP_RET_TRACE` | Pasar a un trazador o no permitir. |
| `SECCOMP_RET_LOG` | Permitir después de registrar. |
| `SECCOMP_RET_ALLOW` | Permitir. |

Máscaras para las secciones del valor de retorno.

## `struct seccomp_data`

Formato sobre el que se ejecuta el programa BPF.

- `nr`: número de llamada al sistema.
- `arch`: indica la convención de la llamada al sistema como un valor AUDIT_ARCH_*, tal como se define en `<linux/audit.h>`.
- `instruction_pointer`: en el momento de la llamada al sistema.
- `args`: hasta 6 argumentos de la llamada al sistema, siempre almacenados como valores de 64 bits, independientemente de la arquitectura.

## Indicadores válidos para `struct seccomp_notif_resp`

**¡Atención! El indicador `SECCOMP_USER_NOTIF_FLAG_CONTINUE` debe utilizarse con precaución.** Si lo establece el proceso que supervisa las llamadas al sistema de otro proceso, la llamada al sistema continuará. Esto es problemático debido a una condición TOCTOU inherente. Un atacante puede aprovechar el tiempo durante el cual el proceso supervisado espera una respuesta del proceso supervisor para reescribir los argumentos de la llamada al sistema que se pasan como punteros de la llamada interceptada.

Debe quedar absolutamente claro que esto significa que el notificador seccomp **no puede utilizarse para implementar una política de seguridad**. Solo debe utilizarse en situaciones en las que un proceso más privilegiado supervise las llamadas al sistema de un proceso menos privilegiado para sortear las restricciones de seguridad impuestas por el kernel cuando el proceso privilegiado considere que es seguro hacerlo. En otras palabras, para continuar una llamada al sistema, el proceso supervisor debe asegurarse de que otro mecanismo de seguridad o el propio kernel bloquee suficientemente las llamadas al sistema si los argumentos se reescriben y pasan a ser inseguros.

Deben tomarse precauciones similares al superponer `SECCOMP_RET_USER_NOTIF` o `SECCOMP_RET_TRACE`. En el caso de filtros `SECCOMP_RET_USER_NOTIF` que actúan sobre la misma llamada al sistema, tiene precedencia el filtro añadido más recientemente. Esto significa que el nuevo filtro `SECCOMP_RET_USER_NOTIF` puede anular cualquier `SECCOMP_IOCTL_NOTIF_SEND` de filtros anteriores, permitiendo esencialmente que se ejecuten todas esas llamadas filtradas mediante el envío de la respuesta `SECCOMP_USER_NOTIF_FLAG_CONTINUE`. Obsérvese que `SECCOMP_RET_TRACE` puede anularse de igual modo mediante `SECCOMP_USER_NOTIF_FLAG_CONTINUE`.

## Indicadores válidos para `seccomp_notif_addfd`

- `SECCOMP_ADDFD_FLAG_SETFD`: especificar descriptor remoto.
- `SECCOMP_ADDFD_FLAG_SEND`: añadir descriptor y devolverlo atómicamente.

## `struct seccomp_notif_addfd`

- `id`: el ID de la notificación seccomp.
- `flags`: SECCOMP_ADDFD_FLAG_*.
- `srcfd`: número del descriptor local.
- `newfd`: número opcional del descriptor remoto si se establece la opción SETFD; en caso contrario, 0.
- `newfd_flags`: los indicadores O_* que deben aplicarse al descriptor remoto.

## Indicadores para ioctl sobre el descriptor de notificación seccomp

En caso de éxito, el valor devuelto por `SECCOMP_IOCTL_NOTIF_ADDFD` es el número del descriptor añadido al proceso remoto.

---

**Nota de cotejo (editorial, no traducción):** el comentario del original escribe `0x8000000` al explicar el signo. La macro inmediatamente posterior usa `0x80000000U`; se conserva el literal original y se señala esa discrepancia, sin cambiar el código.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->
