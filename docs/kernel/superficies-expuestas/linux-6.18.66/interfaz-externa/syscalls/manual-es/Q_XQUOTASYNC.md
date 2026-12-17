# Q_XQUOTASYNC(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_XQUOTASYNC.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_XQUOTASYNC.2const`; SHA-256 `a8920d891d65ae0c794fb50520161151e345b38ca40813ea756c9fe511a5df60`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_XQUOTASYNC` - no-op

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <xfs/xqm.h>      /* See quotactl(2) */
#include <sys/quota.h>
```

```
[[deprecated]]
int quotactl(QCMD(Q_XQUOTASYNC, type), NULL, 0, NULL);
```

```
#include <xfs/xqm.h>      /* See quotactl_fd(2) */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
[[deprecated]]
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_XQUOTASYNC, type));
```

## Descripción

Esta operación fue un cupo `XFS` equivalente a `Q_SYNC(2const)`, pero no es-op desde Linux 3.4, como `sync(1)` escribe información de cuota al disco ahora (además de los otros metadatos del sistema de archivos que escribe).

## Valor de retorno

Véase `quotactl(2)`

## Errores

Véase `quotactl(2)`

## Estándares

Linux.

## Historia

Linux 2.6.15. No-op desde Linux 3.4.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`
