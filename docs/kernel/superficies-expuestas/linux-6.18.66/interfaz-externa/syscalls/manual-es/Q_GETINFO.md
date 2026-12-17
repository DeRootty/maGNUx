# Q_GETINFO(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_GETINFO.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_GETINFO.2const`; SHA-256 `2c22cec82d4118ebec5f6a84f9a76edd85b25493bac2da2cc2c15b2bc5b4e373`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_GETINFO` - obtener información sobre el archivo de cuotas.

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/quota.h>
```

```
int quotactl(QCMD(Q_GETINFO, type), const char *_Nullable special, 0,
             caddr_t addr);
```

```
#include <sys/quota.h>    /* Definition of Q_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_GETINFO, type), 0,
            struct dqinfo *addr);
```

## Descripción

Obtener información (como tiempos de gracia) sobre el archivo de cuotas.

El argumento `addr` debe ser un puntero a una estructura `dqinfo(2type)`.

Actualmente, el núcleo llena todas las entradas de la estructura `dqinfo(2type)` y las marca como válidas en el campo `.dqi_valid`.

## Valor de retorno

Vea `quotactl(2)`.

## Errores

Vea `quotactl(2)`.

## Estándares

Linux.

## Historia

Linux 2.4.22.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`, `Q_SETINFO(2const)`, `dqinfo(2type)`
