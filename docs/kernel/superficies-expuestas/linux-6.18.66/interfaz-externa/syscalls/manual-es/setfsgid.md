# setfsgid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setfsgid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Thomas K. Dyas <tdyas@eden.rutgers.edu>; Copyright 2019, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/setfsgid.2`; SHA-256 `6f08bea76b19023fbce19934a0b0a3772da0ea38e1d813a94e94a6d3ad043283`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`setfsgid` - Establecer identidad de grupo utilizado para cheques de sistema de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/fsuid.h>
```

```
[[deprecated]] int setfsgid(gid_t fsgid);
```

## Descripción

En Linux, un proceso tiene un ID de grupo de archivos y un ID de grupo eficaz. El ID de grupo de archivos (Linux-specific) se utiliza para verificar los permisos al acceder a objetos del sistema de archivos, mientras que el ID de grupo eficaz se utiliza para otros tipos de cheques de permisos (véase `credentials(7)`).

Normalmente, el valor del ID del grupo de sistemas de archivos del proceso es el mismo que el valor de su ID de grupo eficaz. Esto es así, porque cuando se cambia el ID de grupo efectivo de un proceso, el kernel también cambia el ID del grupo de ficheros para ser el mismo que el nuevo valor del ID de grupo efectivo. Un proceso puede causar que el valor de su ID de grupo de archivos se diverija de su ID de grupo efectivo utilizando el uso de ID `setfsgid()` para cambiar su ID de grupo de archivos al valor dado en `fsgid`.

`setfsgid()` tendrá éxito sólo si el callador es el superusuario o si `fsgid` coincide con el ID de grupo real del callador, ID de grupo efectivo, set-group-ID guardado, o actualice el ID de usuario del sistema de archivos.

## Valor de retorno

Tanto en el éxito como en el fracaso, esta llamada devuelve el ID anterior del grupo de sistemas de archivos del callador.

## Estándares

Linux.

## Historia

Linux 1.2.

### Diferencias de biblioteca/canal C

En glibc 2.15 y antes, cuando el envoltorio de esta llamada al sistema determina que el argumento no puede ser pasado al núcleo sin truncación entero (porque el núcleo es viejo y no soporta 32-bit IDs del grupo), devolverá -1 y establecerá `errno` a `EINVAL` sin intentar la llamada al sistema.

## Notas

El concepto de ID de grupo de archivos y la llamada al sistema `setfsgid()` fueron inventados por razones históricas que ya no son aplicables en los núcleos Linux modernos. Vea `setfsuid(2)` para una discusión de por qué el uso de `setfsuid(2)` y `setfsgid()` está actualmente sin necesidad.

La llamada original del sistema Linux `setfsgid()` solo soportaba 16-bit IDs de grupo. Posteriormente, Linux 2.4 agregó `setfsgid32()` soportando 32-bit IDs. La función glibc `setfsgid()` wrapper se ocupa de manera transparente de la variación entre versiones del kernel.

## Fallos

No hay indicios de error de ningún tipo son devueltos al destinatario, y el hecho de que tanto llamadas exitosas como infructuosos devuelven el mismo valor hace imposible determinar directamente si la llamada tuvo éxito o no. En lugar de ello, el interlocutor debe recurrir a la búsqueda del valor de retorno de una llamada adicional como `setfsgid(-1)` (que siempre fallará), para determinar si una llamada anterior a `setfsgid()` cambió el ID del grupo de sistema de archivos. Al menos, `EPERM` debe ser devuelto cuando la llamada falla (porque el callador carece de la capacidad `CAP_SETGID`).

## Véase también

`kill(2)`, `setfsuid(2)`, `capabilities(7)`, `credentials(7)`
