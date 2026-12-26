# dqblk(2type) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/dqblk.2type) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2type/dqblk.2type`; SHA-256 `1852fc2bfd58fa0523a61f39b7f723cd3e0187211ed70b20fff78154d7180d65`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`dqblk` - bloque de cuota de disco

## Biblioteca

Biblioteca C estándar (`libc`)

## Sinopsis

```
#include <sys/quota.h>
```

```
struct dqblk {
	uint64_t  dqb_bhardlimit;
	uint64_t  dqb_bsoftlimit;
	uint64_t  dqb_curspace;
	uint64_t  dqb_ihardlimit;
	uint64_t  dqb_isoftlimit;
	uint64_t  dqb_curinodes;
	uint64_t  dqb_btime;
	uint64_t  dqb_itime;
	uint32_t  dqb_valid;
};
#define QIF_BLIMITS   1
#define QIF_SPACE     2
#define QIF_ILIMITS   4
#define QIF_INODES    8
#define QIF_BTIME     16
#define QIF_ITIME     32
#define QIF_LIMITS    (QIF_BLIMITS | QIF_ILIMITS)
#define QIF_USAGE     (QIF_SPACE | QIF_INODES)
#define QIF_TIMES     (QIF_BTIME | QIF_ITIME)
#define QIF_ALL       (QIF_LIMITS | QIF_USAGE | QIF_TIMES)
```

## Descripción

`.dqb_bhardlimit`

`.dqb_bsoftlimit`

: Límites absoluto (duro) y preferido (blando), respectivamente, de bloques sujetos a cuota de disco.

`.dqb_curspace`

: Espacio ocupado actual (en bytes).

`.dqb_ihardlimit`

`.dqb_isoftlimit`

: Límites absoluto (duro) y preferido (blando), respectivamente, del número de inodos asignados.

`.dqb_curinodes`

: Número actual de inodos asignados.

`.dqb_btime`

: Plazo límite para el uso excesivo del disco.

`.dqb_itime`

: Plazo límite por exceso en el número de archivos.

`.dqb_valid`

: Máscara de bits de las constantes `QIF_*`. Se establece para indicar qué campos en la estructura `dqblk` son válidos.

## Estándares

Linux.

## Historia

Linux 2.4.22.

## Véase también

`Q_GETQUOTA(2const)`, `Q_SETQUOTA(2const)`, `nextdqblk(2type)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
