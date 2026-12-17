# F_GETFL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GETFL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GETFL.2const`; SHA-256 `8662bccd30c1fa27b9525221b0d03c5ffdaa0deea0256c9d413f4e3f817661e4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`F_GETFL, F_SETFL` - conseguir/set file status flags

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>
```

```
int fcntl(int fd, F_GETFL);
int fcntl(int fd, F_SETFL, int arg);
```

## Descripción

Cada descripción de archivos abiertos tiene ciertas indicadores de estado asociadas, inicializadas por `open(2)` y posiblemente modificadas por `fcntl(2)`. Descriptores de archivos duplicados (hecha con `dup(2)`, `F_DUPFD(2const)`, `fork(2)`, etc.) se refieren a la misma descripción de archivos abiertos, y así comparten las mismas indicadores de estado de archivo.

Las indicadores de estado de archivo y sus semántica se describen en `open(2)`.

`F_GETFL`

: Regresar (como resultado de la función) el modo de acceso a archivos y los indicadores de estado de archivo; `arg` es ignorado.

`F_SETFL`

: Establecer los indicadores de estado del archivo al valor especificado por `arg`. Modo de acceso a archivos (`O_RDONLY`, `O_WRONLY`, `O_RDWR`) y indicadores de creación de archivos (es decir, `O_CREAT`, `O_EXCL`, `O_NOCTTY`, `O_TRUNC`) en `arg` En Linux, esta operación sólo puede cambiar la `O_APPEND`, `O_ASYNC`, `O_DIRECT`, `O_NOATIME`, y `O_NONBLOCK` indicadores. No es posible cambiar los indicadores `O_DSYNC` y `O_SYNC`; véase `BUGS`, abajo.

## Valor de retorno

`F_GETFL`

: Valor de los indicadores de estado de archivo.

`F_SETFL`

: Cero.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Vea `fcntl(2)`.

`EPERM`

: Intento despejar el indicador `O_APPEND` en un archivo que tiene el conjunto de atributos de sólo apéndice.

## Estándares

`POSIX.1`-2024.

## Historia

SVr4, 4.3BSD, `POSIX.1`-1988.

## Fallos

### `F_SETFL`

No es posible utilizar `F_SETFL` para cambiar el estado de los indicadores `O_DSYNC` y `O_SYNC`. Los intentos de cambiar el estado de estas indicadores son ignorados silenciosamente.

## Véase también

`fcntl(2)`, `open(2)`
