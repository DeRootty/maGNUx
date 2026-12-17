# F_GETFD(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GETFD.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GETFD.2const`; SHA-256 `b758ffa7f9ecc563313f87ea0484152acfe1fe1ecf736c498dd087e11aa84154`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`F_GETFD, F_SETFD` - conseguir/set archivo indicadores descriptor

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

Estas operaciones manipulan los indicadores asociadas con un descriptor de archivos. Actualmente, sólo una de tales indicadores se define: `FD_CLOEXEC`, el indicador de cerca en el sistema. `FD_CLOEXEC` bit se establece, el descriptor de archivo se cerrará automáticamente durante un éxito `execve(2)`. (Si el `execve(2)` falla, el descriptor de archivos se deja abierto.) Si el `FD_CLOEXEC` bit no está fijado, el descriptor de archivo permanecerá abierto en un `execve(2)`.

`F_GETFD`

: Regresar (como resultado de la función) los indicadores descriptor de archivos; `arg` es ignorado.

`F_SETFD`

: Establezca los indicadores descriptoras de archivos al valor especificado por `arg`.

## Valor de retorno

`F_GETFD`

: Valor de los indicadores descriptor de archivos.

`F_SETFD`

: Cero.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Vea `fcntl(2)`.

## Estándares

`POSIX.1`-2024.

## Historia

SVr4, 4.3BSD, `POSIX.1`-1988.

## Advertencias

En programas multiteleados, utilizando `fcntl(2)` `F_SETFD` para establecer el indicador de cerca-en-exec al mismo tiempo que otro hilo realiza un `fork(2)` más `execve(2)` es vulnerable a una condición de carrera que puede filtrar de forma involuntaria el descriptor del archivo al programa ejecutado en el proceso del niño. Vea la discusión de el indicador `O_CLOEXEC` en `open(2)` para detalles y un remedio al problema.

## Véase también

`fcntl(2)`
