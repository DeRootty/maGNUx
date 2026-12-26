# Q_GETNEXTQUOTA(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_GETNEXTQUOTA.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_GETNEXTQUOTA.2const`; SHA-256 `341898c6e96c6868fefd0a2217e2cf9f3c4789cb4a3ed78b2d15ebcf032beb09`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_GETNEXTQUOTA` - obtener los límites de cuota de disco y la utilización actual para el siguiente usuario o grupo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/quota.h>
```

```
int quotactl(QCMD(Q_GETNEXTQUOTA, type), const char *_Nullable special,
             int id, caddr_t addr);
```

```
#include <sys/quota.h>    /* Definition of Q_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_GETNEXTQUOTA, type),
            int id, struct nextdqblk *addr);
```

```
#include <sys/quota.h>
```

```
struct nextdqblk {
	uint64_t  dqb_bhardlimit;
	uint64_t  dqb_bsoftlimit;
	uint64_t  dqb_curspace;
	uint64_t  dqb_ihardlimit;
	uint64_t  dqb_isoftlimit;
	uint64_t  dqb_curinodes;
	uint64_t  dqb_btime;
	uint64_t  dqb_itime;
	uint32_t  dqb_valid;
	uint32_t  dqb_id;
};
```

## Descripción

Esta operación es igual a `Q_GETQUOTA(2const)`, pero devuelve la información de cuotas del siguiente identificador mayor o igual a `id` para el que se ha establecido una cuota.

El argumento `addr` es un puntero a una estructura `nextdqblk` cuyos campos son los mismos que los de `dqblk(2type)`, con la adición de un campo `.dqb_id`, utilizado para devolver el identificador al que corresponde la información de cuotas devuelta.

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

`quotactl(2)`, `quotactl_fd(2)`, `Q_GETQUOTA(2const)`, `dqblk(2type)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
