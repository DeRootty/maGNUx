# F_GETFD(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GETFD.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GETFD.2const`; SHA-256 `b758ffa7f9ecc563313f87ea0484152acfe1fe1ecf736c498dd087e11aa84154`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`F_GETFD, F_SETFD` - obtener o establecer indicadores de un descriptor de archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>
```

```
int fcntl(int fd, F_GETFD);
int fcntl(int fd, F_SETFD, int arg);
```

## Descripción

Estas operaciones manipulan los indicadores asociados a un descriptor de archivo. Actualmente solo está definido `FD_CLOEXEC`, el indicador de cierre al ejecutar. Si el bit `FD_CLOEXEC` está activado, el descriptor de archivo se cierra automáticamente durante una llamada a `execve(2)` que tiene éxito. (Si `execve(2)` falla, el descriptor queda abierto.) Si el bit `FD_CLOEXEC` no está activado, el descriptor permanece abierto a través de `execve(2)`.

`F_GETFD`

: Devuelve como resultado los indicadores del descriptor de archivo; ignora `arg`.

`F_SETFD`

: Establece los indicadores del descriptor de archivo al valor especificado en `arg`.

## Valor de retorno

`F_GETFD`

: Valor de los indicadores del descriptor de archivo.

`F_SETFD`

: Cero.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Vea `fcntl(2)`.

## Estándares

`POSIX.1`-2024.

## Historia

SVr4, 4.3BSD, `POSIX.1`-1988.

## Advertencias

En programas multihilo, usar `fcntl(2)` con `F_SETFD` para establecer el indicador de cierre al ejecutar mientras otro hilo realiza un `fork(2)` seguido de `execve(2)` es vulnerable a una condición de carrera que puede transferir involuntariamente el descriptor de archivo al programa ejecutado en el proceso hijo. Véase la explicación de `O_CLOEXEC` en `open(2)` para conocer los detalles y una solución.

## Véase también

`fcntl(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
