# F_GETFL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GETFL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GETFL.2const`; SHA-256 `8662bccd30c1fa27b9525221b0d03c5ffdaa0deea0256c9d413f4e3f817661e4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`F_GETFL, F_SETFL` - obtener o establecer indicadores de estado del archivo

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

Cada descripción de archivo abierto tiene ciertos indicadores de estado asociados, inicializados por `open(2)` y posiblemente modificados por `fcntl(2)`. Los descriptores de archivo duplicados (mediante `dup(2)`, `F_DUPFD(2const)`, `fork(2)`, etc.) se refieren a la misma descripción de archivo abierto y por tanto comparten sus indicadores de estado de archivo.

Los indicadores de estado de archivo y su semántica se describen en `open(2)`.

`F_GETFL`

: Devuelve como resultado el modo de acceso al archivo y sus indicadores de estado; se ignora `arg`.

`F_SETFL`

: Establece los indicadores de estado del archivo al valor especificado por `arg`. Se ignoran el modo de acceso (`O_RDONLY`, `O_WRONLY`, `O_RDWR`) y los indicadores de creación de archivo (`O_CREAT`, `O_EXCL`, `O_NOCTTY`, `O_TRUNC`) presentes en `arg`. En Linux, esta operación solo puede cambiar los indicadores `O_APPEND`, `O_ASYNC`, `O_DIRECT`, `O_NOATIME` y `O_NONBLOCK`. No es posible cambiar `O_DSYNC` ni `O_SYNC`; véase FALLOS más abajo.

## Valor de retorno

`F_GETFL`

: Valor de los indicadores de estado de archivo.

`F_SETFL`

: Cero.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Vea `fcntl(2)`.

`EPERM`

: Se intentó borrar el indicador `O_APPEND` de un archivo con el atributo de solo adición activado.

## Estándares

`POSIX.1`-2024.

## Historia

SVr4, 4.3BSD, `POSIX.1`-1988.

## Fallos

### `F_SETFL`

No es posible utilizar `F_SETFL` para cambiar el estado de los indicadores `O_DSYNC` y `O_SYNC`. Los intentos de cambiar el estado de estos indicadores se ignoran sin aviso.

## Véase también

`fcntl(2)`, `open(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
