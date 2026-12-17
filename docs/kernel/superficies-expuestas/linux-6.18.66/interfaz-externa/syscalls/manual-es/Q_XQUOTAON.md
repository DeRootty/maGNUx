# Q_XQUOTAON(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_XQUOTAON.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_XQUOTAON.2const`; SHA-256 `7cdcd0afd5a0085ffc815ce7d27d7a3b3cc46cbbb32272cf789751869774d604`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_XQUOTAON` - activar cuotas para un sistema de archivos `XFS`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <xfs/xqm.h>      /* See quotactl(2) */
#include <sys/quota.h>
```

```
int quotactl(QCMD(Q_XQUOTAON, type), const char *_Nullable special, 0,
             caddr_t addr);
```

```
#include <xfs/xqm.h>      /* See quotactl_fd(2) */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_XQUOTAON, type), 0,
            unsigned int *addr);
```

## Descripción

Activar cuotas para un sistema de archivos `XFS`.

`XFS` proporciona la capacidad de activar/desactivar la ejecución de límites de cuotas con la contabilidad de cuotas. Por lo tanto, `XFS` espera que `addr` sea un puntero a una int no firmada que contenga una combinación poco a poco de las siguientes indicadores (definido en `<xfs/xqm.h>`):

```
XFS_QUOTA_UDQ_ACCT  /* User quota accounting */
XFS_QUOTA_UDQ_ENFD  /* User quota limits enforcement */
XFS_QUOTA_GDQ_ACCT  /* Group quota accounting */
XFS_QUOTA_GDQ_ENFD  /* Group quota limits enforcement */
XFS_QUOTA_PDQ_ACCT  /* Project quota accounting */
XFS_QUOTA_PDQ_ENFD  /* Project quota limits enforcement */
```

Esta operación requiere privilegio (`CAP_SYS_ADMIN`).

## Valor de retorno

Vea `quotactl(2)`.

## Errores

Vea `quotactl(2)`.

## Estándares

Linux.

## Historia

Linux.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`, `Q_XQUOTAOFF(2const)`
