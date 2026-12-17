# setfsuid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setfsuid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Thomas K. Dyas <tdyas@eden.rutgers.edu>; Copyright 2013-2019, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/setfsuid.2`; SHA-256 `fe7decde3f2f2898885317e5ca8524363f09b5fe9b6f5798ab0a6c1dca69fa1d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`setfsuid` - establecer la identidad de usuario utilizada para cheques de sistema de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/fsuid.h>
```

```
[[deprecated]] int setfsuid(uid_t fsuid);
```

## Descripción

En Linux, un proceso tiene un ID de usuario del sistema de archivos y un ID de usuario eficaz. El ID de usuario del sistema de archivos (Linux-specific) se utiliza para verificar los permisos al acceder a los objetos del sistema de archivos, mientras que el ID de usuario eficaz se utiliza para varios otros tipos de cheques de permisos (véase `credentials(7)`).

Normalmente, el valor del ID de usuario del sistema de archivos del proceso es el mismo que el valor de su ID de usuario eficaz. Esto es así, porque cuando se cambia el ID de usuario eficaz de un proceso, el kernel también cambia el ID de usuario del sistema de archivos para ser el mismo valor del ID de usuario eficaz. Un proceso puede causar que el valor de su ID de usuario del sistema de archivos se diverija de su ID de usuario eficaz utilizando el uso `setfsuid()` para cambiar su ID de usuario del sistema de archivos al valor dado en `fsuid`.

Las llamadas explícitas a `setfsuid()` y `setfsgid(2)` son (fueron) generalmente utilizadas sólo por programas como el servidor Linux `NFS` que necesitan cambiar qué ID de usuario y grupo se utiliza para el acceso a archivos sin un cambio correspondiente en los IDs de usuario y grupo reales y efectivos. Un cambio en los IDs de usuario normales para un programa como el servidor `NFS` es (fue) un agujero de seguridad que puede exponerlo a señales no deseadas.

`setfsuid()` tendrá éxito sólo si el callador es el superusuario o si `fsuid` coincide con el ID de usuario real del callador, ID de usuario eficaz, ID de usuario guardado del sistema de configuración o ID de usuario actual.

## Valor de retorno

Tanto en el éxito como en el fracaso, esta llamada devuelve el ID de usuario anterior del sistema de archivos del caller.

## Estándares

Linux.

## Historia

Linux 1.2.

En el momento en que se introdujo esta llamada al sistema, un proceso podría enviar una señal a otro proceso con el mismo ID de usuario eficaz. Esto significa que si un proceso privilegiado cambió su ID de usuario eficaz para la comprobación de permisos de archivo, entonces podría volverse vulnerable a recibir señales enviadas por otro proceso (no privatizado) con el mismo ID de usuario. El atributo ID de usuario del sistema de archivos se añadió para permitir un proceso para cambiar su ID de usuario para los fines de recepción de la misma velocidad vulnerable. Desde Linux 2.0, el manejo de permisos de señal es diferente (ver `kill(2)`), con el resultado de que un proceso puede cambiar su ID de usuario eficaz sin ser vulnerable a recibir señales de procesos no deseados. Por lo tanto, `setfsuid()` es hoy día sin necesidad y debe ser evitado en nuevas aplicaciones (como por ejemplo `setfsgid(2)`).

La llamada original del sistema Linux `setfsuid()` solo soportaba 16-bit IDs de usuario. Posteriormente, Linux 2.4 agregó `setfsuid32()` soportando 32-bit IDs. La función glibc `setfsuid()` wrapper se ocupa de manera transparente de la variación entre versiones del kernel.

### Diferencias de biblioteca/canal C

En glibc 2.15 y antes, cuando el envoltorio de esta llamada al sistema determina que el argumento no puede ser pasado al núcleo sin truncación entero (porque el núcleo es viejo y no soporta 32-bit ID de usuario), devolverá -1 y establecerá `errno` a `EINVAL` sin intentar la llamada al sistema.

## Fallos

No hay indicios de error de ningún tipo son devueltos al destinatario, y el hecho de que tanto llamadas exitosas como infructuosos devuelven el mismo valor hace imposible determinar directamente si la llamada tuvo éxito o no. En lugar de ello, el interlocutor debe recurrir a la búsqueda del valor de retorno de una llamada adicional como `setfsuid(-1)` (que siempre fallará), para determinar si una llamada anterior a `setfsuid()` cambió el ID de usuario del sistema de archivos. Al menos, `EPERM` debe ser devuelto cuando la llamada falla (porque el callador carece de la capacidad `CAP_SETUID`).

## Véase también

`kill(2)`, `setfsgid(2)`, `capabilities(7)`, `credentials(7)`
