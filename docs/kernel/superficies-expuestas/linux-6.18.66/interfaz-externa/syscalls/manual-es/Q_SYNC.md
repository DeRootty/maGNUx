# Q_SYNC(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_SYNC.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_SYNC.2const`; SHA-256 `ec0031b8722bda73bbfd7ff5a14b127f417a6ef0c401e815e068ccfecae5d192`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_SYNC` - sincronizar la copia en disco de la utilización de cuotas

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/quota.h>
```

```
int quotactl(QCMD(Q_SYNC, type), const char *_Nullable special, 0, NULL);
```

```
#include <sys/quota.h>    /* Definition of Q_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_SYNC, type));
```

## Descripción

Actualiza la copia en disco de la utilización de cuotas de un sistema de archivos.

Para `quotactl(2)`, si `special` es `NULL`, entonces todos los sistemas de archivos con cuotas activas se sincronizan. `quotactl_fd(2)` siempre sincroniza un solo sistema de archivos.

## Valor de retorno

Vea `quotactl(2)`.

## Errores

Vea `quotactl(2)`.

## Estándares

Linux.

## Historia

Linux.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
