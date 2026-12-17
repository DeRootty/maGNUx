# Q_XQUOTARM(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_XQUOTARM.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_XQUOTARM.2const`; SHA-256 `87715f8c628223f381994ff316b04e191441bbb207b143d2a2f554e9416d5b96`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_XQUOTARM` - espacio libre de disco tomado por cuotas de disco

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

Libere el espacio de disco tomado por cuotas de disco.

El argumento `addr` debe ser un puntero a un valor int sin firmar que contenga indicadores (lo mismo que en el campo `.d_flags` de la estructura `fs_disk_quota(2type)`) que identifique qué tipos de cuota deben ser eliminados.

Quotas ya debe haber sido apagado.

## Valor de retorno

Vea `quotactl(2)`.

## Errores

Vea `quotactl(2)`.

`EINVAL` (desde Linux 5.5)

: `addr` no apunta a tipos de cuotas válidos.

## Estándares

Linux.

## Historia

Buggy hasta Linux 3.16.

## Advertencias

El argumento `type` es ignorado, pero debe permanecer válido para pasar los controles preliminares de control de siscall.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`, `fs_disk_quota(2type)`
