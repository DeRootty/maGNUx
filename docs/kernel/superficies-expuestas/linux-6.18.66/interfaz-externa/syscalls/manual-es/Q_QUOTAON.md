# Q_QUOTAON(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_QUOTAON.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

: El formato estándar `VFS` v0 de cuotas, que puede manejar UID y GID de 32 bits y límites de cuota de hasta 2^42 bytes y 2^32 inodos.

`QFMT_VFS_V1`

: Un formato de cuota que puede manejar UID y GID de 32 bits y límites de cuota de 2^63 - 1 bytes y 2^63 - 1 inodos.

El argumento `quota_path` apunta a la ruta de un archivo que contiene las cuotas para el sistema de archivos. El archivo de cuota debe existir; normalmente se crea con el programa `quotacheck(8)`

En ext4, XFS y otros sistemas de archivos, la información de cuotas también puede almacenarse en inodos de sistema ocultos si el sistema de archivos está configurado de ese modo. En ese caso no hay archivos de cuotas visibles ni hace falta utilizar `quotacheck(8)`. El sistema de archivos mantiene siempre coherente la información de cuotas y `Q_QUOTAON` solo sirve para activar la aplicación efectiva de los límites. El indicador `DQF_SYS_FILE` del campo `dqi_flags` devuelto por `Q_GETINFO(2const)` señala la presencia de dichos inodos ocultos.

La variante `quotactl_fd()` de esta llamada no tiene los argumentos `quota_path` y `fmt`, por lo que la operación `Q_QUOTAON` de `quotactl_fd()` es solamente adecuada para trabajar con inodos de sistema ocultos.

Esta operación requiere privilegio (`CAP_SYS_ADMIN`).

## Valor de retorno

Vea `quotactl(2)`.

## Errores

Vea `quotactl(2)`.

`EACCES`

: El archivo de cuotas apuntado por `quota_path` existe, pero no es un archivo regular o no está en el sistema de archivos apuntado por `special`.

`EBUSY`

: Ya se había realizado otra operación `Q_QUOTAON`.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
