# fs_disk_quota(2type) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fs_disk_quota.2type) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-034.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2type/fs_disk_quota.2type`; SHA-256 `3e447c309caf24ae165775e9b4a87e475e1f624d98fb22e9446b680ab5110561`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`fs_disk_quota` — cuota de disco del sistema de archivos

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

Todas las cantidades expresadas en bloques se miden en bloques básicos (BB) de 512 bytes.

| Campo | Significado |
| --- | --- |
| `.d_version` | Versión de esta estructura. |
| `.d_flags` | Tipo de cuota, `XFS_USER_QUOTA`, `XFS_PROJ_QUOTA` o `XFS_GROUP_QUOTA`. |
| `.d_fieldmask` | Especificador de campos. |
| `.d_id` | Identificador de usuario, proyecto o grupo. |
| `.d_blk_hardlimit` | Límite absoluto de bloques de disco. |
| `.d_blk_softlimit` | Límite preferente de bloques de disco. |
| `.d_ino_hardlimit` | Número máximo de inodos asignados. |
| `.d_ino_softlimit` | Límite preferente de inodos. |
| `.d_bcount` | Número de bloques de disco que pertenecen al usuario. |
| `.d_icount` | Número de inodos que pertenecen al usuario. |
| `.d_itimer` | Vale cero mientras se respeten los límites de inodos. En caso contrario, se deniega el servicio. |
| `.d_btimer` | Como `.d_itimer`, para los bloques de disco. |
| `.d_iwarns` | Número de advertencias emitidas sobre el número de inodos. |
| `.d_bwarns` | Número de advertencias emitidas sobre los bloques de disco. |
| `.d_padding2` | Relleno reservado para usos futuros. |
| `.d_rtb_hardlimit` | Límite absoluto de bloques de disco de tiempo real (RT). |
| `.d_rtb_softlimit` | Límite preferente de bloques de disco de tiempo real. |
| `.d_rtbcount` | Número de bloques de tiempo real en propiedad. |
| `.d_rtbtimer` | Como `.d_btimer`, para los bloques de disco de tiempo real. |
| `.d_rtbwarns` | Número de advertencias emitidas sobre los bloques de disco de tiempo real. |
| `.d_padding3` | Relleno reservado para usos futuros. |
| `.d_padding4[8]` | Relleno adicional. |

## Estándares

Linux.

## Historia

Linux.

## Véase también

`Q_XGETQUOTA(2const)`, `Q_XGETNEXTQUOTA(2const)`, `Q_XSETQLIM(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
