# Q_XGETNEXTQUOTA(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_XGETNEXTQUOTA.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_XGETNEXTQUOTA.2const`; SHA-256 `c42e16f77bc85edea43ee0840f3128bfaafb01cad732a596d990d55297fcdfd9`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_XGETNEXTQUOTA` - obtener los límites de cuota de disco para el siguiente usuario o grupo para un sistema de archivos `XFS`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <xfs/xqm.h>      /* See quotactl(2) */
#include <sys/quota.h>
```

```
int quotactl(QCMD(Q_XGETNEXTQUOTA, type), const char *_Nullable special,
             int id, caddr_t addr);
```

```
#include <xfs/xqm.h>      /* See quotactl_fd(2) */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_XGETNEXTQUOTA, type),
             int id, struct fs_disk_quota *addr);
```

## Descripción

Esta operación es igual a `Q_XGETQUOTA(2const)`, pero devuelve (en la estructura `fs_disk_quota(2type)` apuntada por `addr`) información de cuotas del siguiente identificador mayor o igual a `id` para el que se ha establecido una cuota.

Como `fs_disk_quota(2type)` ya contiene el campo `q_id`, no se necesita un tipo de estructura separado (en contraste con `Q_GETQUOTA(2const)` y `Q_GETNEXTQUOTA(2const)`).

## Valor de retorno

Vea `quotactl(2)`.

## Errores

Vea `quotactl(2)`.

`ESRCH`

: No hay ningún identificador mayor o igual a `id` que tenga una cuota activa.

## Estándares

Linux.

## Historia

Linux 4.6.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`, `Q_XGETQUOTA(2const)`, `fs_disk_quota(2type)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
