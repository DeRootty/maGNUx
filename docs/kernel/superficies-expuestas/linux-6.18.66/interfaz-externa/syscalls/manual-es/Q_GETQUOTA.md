# Q_GETQUOTA(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_GETQUOTA.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_GETQUOTA.2const`; SHA-256 `c7db66ec69dfcb5066fa8c96826a891846a93c447ad2e65709280bcb690dcc73`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_GETQUOTA` - conseguir límites de cuota de disco y uso actual para el usuario o grupo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/quota.h>
```

```
int quotactl(QCMD(Q_GETQUOTA, type), const char *_Nullable special,
             int id, caddr_t addr);
```

```
#include <sys/quota.h>    /* Definition of Q_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_GETQUOTA, type),
            int id, struct dqblk *addr);
```

## Descripción

Obtenga límites de cuota de disco y uso actual para el usuario o grupo `id`.

El argumento `addr` es un puntero a una estructura `dqblk(2type)`.

Actualmente, el núcleo llena todas las entradas de la estructura `dqblk(2type)` y las marca como válidas en el campo `.dqb_valid`.

Los usuarios no privilegiados pueden recuperar sólo sus propias cuotas; un usuario privilegiado (`CAP_SYS_ADMIN`) puede recuperar las cuotas de cualquier usuario.

## Valor de retorno

Vea `quotactl(2)`.

## Errores

Vea `quotactl(2)`.

## Estándares

Linux.

## Historia

Linux.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`, `Q_GETNEXTQUOTA(2const)`, `dqblk(2type)`
