# Q_SETINFO(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_SETINFO.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_SETINFO.2const`; SHA-256 `dbb09a41e6958495c513214b3edd101a7f71ce2076ad1f746721f3352a9a14da`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_SETINFO` - establecer información sobre el fichero de cuotas

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/quota.h>
```

```
int quotactl(QCMD(Q_SETINFO, type), const char *_Nullable special, 0,
             caddr_t addr);
```

```
#include <sys/quota.h>    /* Definition of Q_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_SETINFO, type), 0,
            struct dqinfo *addr);
```

## Descripción

Establecer información sobre el archivo de cuotas.

El argumento `addr` debe ser un puntero a una estructura `dqinfo(2type)`. El campo `.dqi_valid` de la estructura `dqinfo(2type)` indica qué entradas de la estructura ha establecido el llamante.

Esta operación requiere privilegios (`CAP_SYS_ADMIN`).

## Valor de retorno

Vea `quotactl(2)`.

## Errores

Vea `quotactl(2)`.

## Estándares

Linux.

## Historia

Linux 2.4.22.

Esta operación sustituye las operaciones `Q_SETGRACE` y `Q_SETFLAGS` en las interfaces de cuota anteriores.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`, `Q_GETINFO(2const)`, `dqinfo(2type)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
