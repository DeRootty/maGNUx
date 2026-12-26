# F_NOTIFY(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_NOTIFY.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-021.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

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

Notifica los cambios en el directorio al que hace referencia `fd` o en cualquiera de los archivos que contiene. Los eventos que se deben notificar se indican en `arg`, una máscara formada mediante la operación OR bit a bit de cero o más de los siguientes bits.

- `DN_ACCESS`. Se accedió a un archivo (`read(2)`, `pread(2)`, `readv(2)` y similares).
- `DN_MODIFY`. Se modificó un archivo (`write(2)`, `pwrite(2)`, `writev(2)`, `truncate(2)`, `ftruncate(2)` y similares).
- `DN_CREATE`. Se creó un archivo (`open(2)`, `creat(2)`, `mknod(2)`, `mkdir(2)`, `link(2)`, `symlink(2)` o `rename(2)` hacia este directorio).
- `DN_DELETE`. Se eliminó un enlace a un archivo (`unlink(2)`, `rename(2)` hacia otro directorio o `rmdir(2)`).
- `DN_RENAME`. Se cambió el nombre de un archivo dentro de este directorio (`rename(2)`).
- `DN_ATTRIB`. Se cambiaron los atributos de un archivo (`chown(2)`, `chmod(2)`, `utime(2)`, `utimensat(2)` y similares).

Para obtener estas definiciones hay que definir la macro de prueba de características `_GNU_SOURCE` antes de incluir cualquier archivo de cabecera.

Normalmente, cada registro da lugar a una sola notificación de directorio. La aplicación debe volver a registrarse para recibir más notificaciones. Si se incluye `DN_MULTISHOT` en `arg`, la notificación permanece activa hasta que se retire explícitamente.

Las solicitudes sucesivas de `F_NOTIFY` son acumulativas. Los eventos de `arg` se añaden al conjunto ya vigilado. Para desactivar la notificación de todos los eventos, se llama a `F_NOTIFY` con `arg` igual a 0.

La notificación se realiza mediante la entrega de una señal. La señal predeterminada es `SIGIO` y puede cambiarse mediante la operación `F_SETSIG` de `fcntl()`. `SIGIO` es una de las señales estándar que no se encolan. Al elegir una señal de tiempo real se pueden encolar varias notificaciones para el proceso. En este último caso, si el manejador se instaló con `SA_SIGINFO`, recibe como segundo argumento una estructura `siginfo_t`. El campo `si_fd` contiene el descriptor de archivo que generó la notificación, lo que resulta útil para vigilar varios directorios.

Especialmente al utilizar `DN_MULTISHOT`, convendría emplear una señal de tiempo real para poder encolar varias notificaciones.

**Nota.** Las aplicaciones nuevas deberían utilizar `inotify`, disponible desde Linux 2.6.13, que ofrece una interfaz muy superior para recibir notificaciones de eventos del sistema de archivos. Véase `inotify(7)`.

## Valor de retorno

Cero.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
