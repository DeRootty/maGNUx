# F_DUPFD(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_DUPFD.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_DUPFD.2const`; SHA-256 `6bf12b3fd57548e9930004f34e8fa8641ebce93ba13dac8cf9159ab1cd7abc97`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`F_DUPFD, F_DUPFD_CLOEXEC` - duplicar un descriptor de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>
```

```
int fcntl(int fd, F_DUPFD, int arg);
int fcntl(int fd, F_DUPFD_CLOEXEC, int arg);
```

## Descripción

`F_DUPFD`

: Duplicar el descriptor de archivos `fd` utilizando el descriptor de archivos disponible con menor número que o igual a `arg`. Esto es diferente a `dup2(2)`, que utiliza exactamente el descriptor de archivo especificado.

: En cuanto al éxito, el nuevo descriptor de archivos es devuelto.

: Vea `dup(2)` para más detalles.

`F_DUPFD_CLOEXEC`

: En cuanto a `F_DUPFD`, pero además, establece el indicador de cerca-on-exec para el descriptor de archivos duplicado. Especificar esta indicador permite un programa para evitar una operación `F_SETFD(2const)` adicional para establecer el indicador `FD_CLOEXEC`. Para una explicación de por qué esta indicador es útil, consulte la descripción de `O_CLOEXEC` en `open(2)`.

## Valor de retorno

El nuevo descriptor de archivos.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Vea `fcntl(2)`.

`EINVAL`

: `arg` es negativa o es mayor que el valor máximo permitido (ver la discusión de `RLIMIT_NOFILE` en `getrlimit(2)`).

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos.

## Versiones

`POSIX.1`-2024 especifica `F_DUPFD_CLOFORK`, pero Linux no lo soporta.

## Estándares

`POSIX.1`-2024.

## Historia

`F_DUPFD`

: SVr4, 4.3BSD, `POSIX.1`-1988.

`F_DUPFD_CLOEXEC`

: Linux 2.6.24. `POSIX.1`-2008. (Para obtener esta definición, definir `_POSIX_C_SOURCE` con el valor 200809L o mayor, o `_XOPEN_SOURCE` con el valor 700 o mayor.)

## Advertencias

Los errores devueltos por `dup2(2)` son diferentes de los devueltos por `F_DUPFD`.

## Véase también

`dup2(2)`, `fcntl(2)`
