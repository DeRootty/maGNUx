# dqinfo(2type) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/dqinfo.2type) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2type/dqinfo.2type`; SHA-256 `f2fbbc830fa2d57e291d5a20787c15551de6fe70fe70bf77710bd318282378d7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`dqinfo` - información de cuota de disco

## Biblioteca

Biblioteca C estándar (`libc`)

## Sinopsis

```
#include <sys/quota.h>
```

```
struct dqinfo {
	uint64_t  dqi_bgrace;
	uint64_t  dqi_igrace;
	uint32_t  dqi_flags;
	uint32_t  dqi_valid;
};
/* Quota format QFMT_VFS_OLD */
#define DQF_ROOT_SQUASH (1 << 0)
/* Quota format QFMT_VFS_V0 / QFMT_VFS_V1 */
#define DQF_SYS_FILE    (1 << 16)
#define IIF_BGRACE  1
#define IIF_IGRACE  2
#define IIF_FLAGS   4
#define IIF_ALL     (IIF_BGRACE | IIF_IGRACE | IIF_FLAGS)
```

## Descripción

### struct dqinfo

`.dqi_bgrace`

: Tiempo hasta que el límite blando de bloques se convierte en límite duro.

`.dqi_igrace`

: Tiempo hasta que el límite blando de inodos se convierte en límite duro.

`.dqi_flags`

: Indicadores del archivo de cuotas (`DQF_*`).

`.dqi_valid`

: Máscara de bits de las constantes `IIF_*`. Se establece para indicar qué campos en la estructura `dqinfo` son válidos.

### `DQF_*`

`DQF_ROOT_SQUASH`

: Está habilitada la función root squash (atenuación de privilegios de root).

`DQF_SYS_FILE`

: Cuota almacenada en un archivo del sistema.

## Estándares

Linux.

## Historia

Linux 2.4.22.

Antes de Linux 4.0, `DQF_ROOT_SQUASH` se había definido en privado como `V1_DQF_RSQUASH`.

## Véase también

`Q_GETINFO(2const)`, `Q_SETINFO(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
