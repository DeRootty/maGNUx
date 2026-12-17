# Q_SETQUOTA(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_SETQUOTA.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_SETQUOTA.2const`; SHA-256 `e0c687e8c11889f5f4c6f0a725d98a3a2e586d622fbdd11b8d1ac077d9378292`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_SETQUOTA` - establecer información de cuota para usuario o grupo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/quota.h>
```

```
int quotactl(QCMD(Q_SETQUOTA, type), const char *_Nullable special,
             int id, caddr_t addr);
```

```
#include <sys/quota.h>    /* Definition of Q_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_SETQUOTA, type),
             int id, struct dqblk *addr);
```

## Descripción

Establecer información de cuota para usuario o grupo `id`, utilizando la información suministrada en la estructura `dqblk(2type)` señalada por `addr`.

El campo `.dqb_valid` de la estructura `dqblk(2type)` indica qué entradas en la estructura han sido establecidas por el callador.

Esta operación requiere privilegio (`CAP_SYS_ADMIN`).

## Valor de retorno

Vea `quotactl(2)`.

## Errores

Vea `quotactl(2)`.

`ERANGE`

: Los límites especificados están fuera del rango permitido por el formato de cuota.

## Estándares

Linux.

## Historia

Linux.

Esta operación supera las operaciones `Q_SETQLIM` y `Q_SETUSE` en las interfaces de cuota anteriores.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`, `dqblk(2type)`
