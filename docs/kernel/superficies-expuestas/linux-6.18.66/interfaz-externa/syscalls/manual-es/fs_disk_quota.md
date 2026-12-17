# fs_disk_quota(2type) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fs_disk_quota.2type) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2type/fs_disk_quota.2type`; SHA-256 `3e447c309caf24ae165775e9b4a87e475e1f624d98fb22e9446b680ab5110561`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`fs_disk_quota` - cuota de disco del sistema de archivos

## Biblioteca

Biblioteca C estándar (`libc`)

## Sinopsis

```
#include <xfs/xqm.h>
```

```
#define FS_DQUOT_VERSION  1  // fs_disk_quota.d_version
```

```
#define XFS_USER_QUOTA    (1<<0)  // User quota type
#define XFS_PROJ_QUOTA    (1<<1)  // Project quota type
#define XFS_GROUP_QUOTA   (1<<2)  // Group quota type
```

```
struct fs_disk_quota {
	int8_t    d_version;
	int8_t    d_flags;
	uint16_t  d_fieldmask;
	uint32_t  d_id;
	uint64_t  d_blk_hardlimit;
	uint64_t  d_blk_softlimit;
	uint64_t  d_ino_hardlimit;
	uint64_t  d_ino_softlimit;
	uint64_t  d_bcount;
	uint64_t  d_icount;
	int32_t   d_itimer;
	int32_t   d_btimer;
	uint16_t  d_iwarns;
	uint16_t  d_bwarns;
	int32_t   d_padding2;
	uint64_t  d_rtb_hardlimit;
	uint64_t  d_rtb_softlimit;
	uint64_t  d_rtbcount;
	int32_t   d_rtbtimer;
	uint16_t  d_rtbwarns;
	int16_t   d_padding3;
	char      d_padding4[8];
};
```

## Descripción

Todas las unidades de blk están en BBs (Bloques Básicos) de 512 bytes.

`.d_version`

: Versión de esta estructura.

`.d_flags`

: `XFS_`{`USER`,`PROJ`,`GROUP`}`_QUOTA`

`.d_fieldmask`

: Especificador de campo.

`.d_id`

: Usuario, proyecto o ID de grupo.

`.d_blk_hardlimit`

: Límite absoluto en bloques de disco.

`.d_blk_softlimit`

: Limite preferente en bloques de disco.

`.d_ino_hardlimit`

: Máximo # dedos asignados.

`.d_ino_softlimit`

: Límite de inodo preferido.

`.d_bcount`

: # bloques de disco propiedad del usuario.

`.d_icount`

: # Inodes propiedad del usuario.

`.d_itimer`

: Cero si dentro de los límites de inodo; si no, rechazamos el servicio.

`.d_btimer`

: Similar a arriba; para bloques de disco.

`.d_iwarns`

: # Avisos emitidos con respecto a # de inodes.

`.d_bwarns`

: # Avisos emitidos con respecto a bloques de disco.

`.d_padding2`

: Relleno; reservado para uso futuro.

`.d_rtb_hardlimit`

: Límite absoluto en bloques de disco en tiempo real (RT).

`.d_rtb_softlimit`

: Limite preferente en bloques de disco RT.

`.d_rtbcount`

: # En tiempo real bloques propiedad.

`.d_rtbtimer`

: Similar a arriba; para bloques de disco RT.

`.d_rtbwarns`

: # warnings issued with respect to RT disk blocks.

`.d_padding3`

: Relleno; reservado para uso futuro.

`.d_padding4[8]`

: Aún más relleno.

## Estándares

Linux.

## Historia

Linux.

## Véase también

`Q_XGETQUOTA(2const)`, `Q_XGETNEXTQUOTA(2const)`, `Q_XSETQLIM(2const)`
