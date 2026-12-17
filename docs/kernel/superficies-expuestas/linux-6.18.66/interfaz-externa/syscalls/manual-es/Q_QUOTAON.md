# Q_QUOTAON(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_QUOTAON.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_QUOTAON.2const`; SHA-256 `d0e91bd5c4a5937b560af7046d0532b67c782e00aa363db2ae091756629582a3`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_QUOTAON` - activar cuotas para un sistema de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/quota.h>
```

```
int quotactl(QCMD(Q_QUOTAON, type), const char *_Nullable special,
             int fmt, caddr_t quota_path);
```

```
#include <sys/quota.h>    /* Definition of Q_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_QUOTAON, type));
```

## Descripción

Activar cuotas para un sistema de archivos.

El argumento `fmt` es el número de identificación del formato de cuota que se utilizará. Actualmente, hay tres formatos de cuota compatibles:

`QFMT_VFS_OLD`

: El formato original de cuota.

`QFMT_VFS_V0`

: El formato estándar `VFS` v0 de cuotas, que puede manejar 32-bit UIDs y GIDs y límites de cuota hasta 2^42 bytes y 2^32 inodes.

`QFMT_VFS_V1`

: Un formato de cuota que puede manejar 32-bit UIDs y GIDs y límites de cuota de 2^63 - 1 bytes y 2^63 - 1 inodes.

El argumento `quota_path` apunta al nombre de un archivo que contiene las cuotas para el sistema de archivos. El archivo de cuota debe existir; normalmente se crea con el programa `quotacheck(8)`

La información de Quota también se puede almacenar en inodes de sistema ocultos para ext4, `XFS`, y otros sistemas de archivos si el sistema de archivos está configurado así. En este caso, no hay archivos de cuota visibles y no hay necesidad de utilizar `quotacheck(8)`. La información de Quota siempre se mantiene consistente por el sistema de archivos y la operación `Q_QUOTAON` sirve sólo para permitir la ejecución de límites de cuota. La presencia de inodes de sistema ocultos con información de cuota se indica por el indicador `DQF_SYS_FILE` en el campo `dqi_flags` devuelta por la operación `Q_GETINFO(2const)`.

La variante `quotactl_fd()` de esta llamada no tiene los argumentos `quota_path` y `fmt`, por lo que la operación `Q_QUOTAON` de `quotactl_fd()` es solamente adecuada para trabajar con inodes de sistema ocultos.

Esta operación requiere privilegio (`CAP_SYS_ADMIN`).

## Valor de retorno

Vea `quotactl(2)`.

## Errores

Vea `quotactl(2)`.

`EACCES`

: El archivo de cuotas apuntado por `quota_path` existe, pero no es un archivo regular o no está en el sistema de archivos apuntado por `special`.

`EBUSY`

: Otro `Q_QUOTAON` ya se había realizado.

`EINVAL`

: El archivo de cuota especificado está dañado.

`ESRCH`

: No se encontró el formato de cuota especificado.

## Estándares

Linux.

## Historia

Linux.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`, `Q_QUOTAOFF(2const)`, `quotacheck(8)`
