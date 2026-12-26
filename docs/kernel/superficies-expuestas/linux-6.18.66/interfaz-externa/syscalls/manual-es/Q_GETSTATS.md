# Q_GETSTATS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_GETSTATS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_GETSTATS.2const`; SHA-256 `4ede9128f25cebf0b7042bc5847a3a3eea12e379a1c726774a40595d7e77eaac`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_GETSTATS` - obtener estadísticas sobre el subsistema de cuotas

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/quota.h>
```

```
[[deprecated]]
int quotactl(QCMD(Q_GETSTATS, type), NULL, 0,
             caddr_t addr);
```

```
#include <sys/quota.h>    /* Definition of Q_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
[[deprecated]]
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_GETSTATS, type), 0,
            struct dqstats *addr);
```

## Descripción

Obtiene estadísticas y otra información general sobre el subsistema de cuotas.

El argumento `addr` debe ser un puntero a una estructura `dqstats` en la que se deben almacenar los datos. Esta estructura se define en `<sys/quota.h>`.

## Valor de retorno

Vea `quotactl(2)`.

## Errores

Vea `quotactl(2)`.

## Estándares

Ninguno.

## Historia

Esta operación está obsoleta y fue eliminada en Linux 2.4.22.

En su lugar, los archivos de `/proc/sys/fs/quota/` contienen la información.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
