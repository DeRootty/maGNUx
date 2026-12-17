# F_NOTIFY(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_NOTIFY.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_NOTIFY.2const`; SHA-256 `5ef828f186a94b186805284edb76e8d467d47429409c6bf959776e3de6c44737`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 3.

## Nombre

`F_NOTIFY` - notificación de cambio de archivos y directorios

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE
#include <fcntl.h>
```

```
int fcntl(int fd, F_NOTIFY, int arg);
```

## Descripción

Proveer notificación cuando el directorio referido por `fd` o cualquiera de los archivos que contiene se cambia. Los eventos a ser notificados se especifican en `arg`, que es una máscara de bit especificada por ORing juntos cero o más de los siguientes bits:

`DN_ACCESS`

: Se accedió a un archivo (`read(2)`, `pread(2)`, `readv(2)`, y similar)

`DN_MODIFY`

: Se modificó un archivo (en inglés)`write(2)`, `pwrite(2)`, `writev(2)`, `truncate(2)`, `ftruncate(2)`, y similar).

`DN_CREATE`

: Se creó un archivo (`open(2)`, `creat(2)`, `mknod(2)`, `mkdir(2)`, `link(2)`, `symlink(2)`, `rename(2)` en este directorio).

`DN_DELETE`

: Un archivo fue sin conexión (`unlink(2)`, `rename(2)` a otro directorio, `rmdir(2)`).

`DN_RENAME`

: Un archivo fue renombrado dentro de este directorio (`rename(2)`).

`DN_ATTRIB`

: Los atributos de un archivo fueron cambiados (`chown(2)`, `chmod(2)`, `utime(2)`, `utimensat(2)`, y similar).

(Para obtener estas definiciones, se debe definir el macro de prueba `_GNU_SOURCE` antes de incluir cualquier fichero de encabezado).

Las notificaciones del directorio son normalmente "una sola instantánea", y la solicitud debe volver a registrar para recibir nuevas notificaciones. Alternativamente, si `DN_MULTISHOT` se incluye en `arg`, la notificación permanecerá en vigor hasta que se elimine explícitamente.

Una serie de `F_NOTIFY` solicitudes es acumulativa, con los eventos en `arg` que se agregan al conjunto ya monitoreado. Para desactivar la notificación de todos los eventos, haga una llamada `F_NOTIFY` especificando `arg` como 0.

La notificación se produce mediante la entrega de una señal. `SIGIO`, pero esto puede ser cambiado usando el `F_SETSIG` operación a `fcntl()`(Nota eso) `SIGIO` es una de las señales estándar no exigentes; cambiar al uso de una señal en tiempo real significa que se pueden realizar múltiples notificaciones al proceso.) En este último caso, el manipulador de señales recibe un `siginfo_t` estructura como su segundo argumento (si el manejador fue establecido utilizando `SA_SIGINFO`) y el `si_fd` campo de esta estructura contiene el descriptor de archivos que generó la notificación (útil al establecer la notificación en múltiples directorios).

Especialmente cuando se utiliza `DN_MULTISHOT`, se debe utilizar una señal de tiempo real para la notificación, de modo que se pueden consultar múltiples notificaciones.

`NOTE:` Las nuevas aplicaciones deben utilizar `inotify` interfaz (disponible desde Linux 2.6.13), que proporciona una interfaz mucho superior para obtener notificaciones de eventos de sistemas de archivos. `inotify(7)`.

## Valor de retorno

Cero.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Vea `fcntl(2)`.

`ENOTDIR`

: `fd` no se refiere a un directorio.

## Estándares

Linux.

## Historia

Linux 2.4.

## Véase también

`fcntl(2)`
