# FUTEX_FD(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_FD.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_FD.2const`; SHA-256 `1138f6edc73b9194f91317bb5065dcdc78523827ff2809a7793b409aa97e9e93`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_FD` - crear un descriptor de archivo asociado a un futex

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
[[deprecated]]
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_FD, uint32_t val);
```

## Descripción

Esta operación crea un descriptor de archivo asociado al futex situado en `uaddr`. El invocante debe cerrar el descriptor devuelto después de usarlo.

Cuando otro proceso o hilo ejecuta `FUTEX_WAKE(2const)` sobre la palabra futex, el descriptor de archivo indica que está listo para lectura por medio de `select(2)`, `poll(2)` y `epoll(7)`.

El descriptor puede utilizarse para recibir notificaciones asíncronas: si `val` es distinto de cero, cuando otro proceso o hilo ejecute `FUTEX_WAKE(2const)`, el invocante recibirá la señal cuyo número se pasó en `val`.

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

En caso de éxito, `FUTEX_FD` devuelve el nuevo descriptor de archivo asociado al futex.

## Errores

Véase `futex(2)`.

`EINVAL`

: El número de señal suministrado en `val` no es válido.

`ENFILE`

: Se ha alcanzado el límite del sistema para el número total de archivos abiertos.

## Estándares

Linux.

## Historia

Desde Linux 2.6.0 hasta Linux 2.6.25, inclusive.

Debido a que estaba sujeto intrínsecamente a condiciones de carrera, `FUTEX_FD` se eliminó a partir de Linux 2.6.26.

## Véase también

`futex(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
