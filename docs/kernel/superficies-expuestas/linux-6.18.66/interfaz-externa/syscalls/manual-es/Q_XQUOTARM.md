# Q_XQUOTARM(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_XQUOTARM.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_XQUOTARM.2const`; SHA-256 `87715f8c628223f381994ff316b04e191441bbb207b143d2a2f554e9416d5b96`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_XQUOTARM` - liberar espacio de disco ocupado por las cuotas de disco

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <xfs/xqm.h>      /* See quotactl(2) */
#include <sys/quota.h>
```

```
int quotactl(QCMD(Q_XQUOTARM, type), const char *_Nullable special, 0,
             caddr_t addr);
```

```
#include <xfs/xqm.h>      /* See quotactl_fd(2) */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_XQUOTARM, type), 0,
            unsigned int *addr);
```

## Descripción

Libera el espacio de disco ocupado por las cuotas de disco.

El argumento `addr` debe ser un puntero a un valor `unsigned int` que contenga indicadores (los mismos que en el campo `.d_flags` de la estructura `fs_disk_quota(2type)`) que identifiquen qué tipos de cuota deben eliminarse.

Las cuotas deben haberse desactivado previamente.

## Valor de retorno

Vea `quotactl(2)`.

## Errores

Vea `quotactl(2)`.

`EINVAL` (desde Linux 5.5)

: `addr` no apunta a tipos de cuotas válidos.

## Estándares

Linux.

## Historia

Presentaba fallos hasta Linux 3.16.

## Advertencias

Se ignora el argumento de tipo de cuota `type`, pero debe seguir siendo válido para superar las comprobaciones preliminares del manejador de la llamada al sistema quotactl.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`, `fs_disk_quota(2type)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
