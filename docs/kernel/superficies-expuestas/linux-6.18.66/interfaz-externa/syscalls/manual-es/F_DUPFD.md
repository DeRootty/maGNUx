# F_DUPFD(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_DUPFD.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

: Duplica el descriptor de archivo `fd` utilizando el descriptor disponible de menor número que sea mayor o igual que `arg`. Esto difiere de `dup2(2)`, que utiliza exactamente el descriptor especificado.

: En caso de éxito se devuelve el nuevo descriptor de archivo.

: Vea `dup(2)` para más detalles.

`F_DUPFD_CLOEXEC`

: Igual que `F_DUPFD`, pero además establece el indicador de cierre al ejecutar (close-on-exec) para el descriptor duplicado. Especificar esta operación permite evitar una llamada adicional a `F_SETFD(2const)` para establecer `FD_CLOEXEC`. Para conocer su utilidad, véase la descripción de `O_CLOEXEC` en `open(2)`.

## Valor de retorno

El nuevo descriptor de archivos.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Vea `fcntl(2)`.

`EINVAL`

: `arg` es negativo o es mayor que el valor máximo permitido (ver la discusión de `RLIMIT_NOFILE` en `getrlimit(2)`).

`EMFILE`

: Se ha alcanzado el límite por proceso del número de descriptores de archivo abiertos.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
