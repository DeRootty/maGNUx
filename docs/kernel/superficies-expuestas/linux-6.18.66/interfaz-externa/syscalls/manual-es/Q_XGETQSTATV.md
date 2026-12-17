# Q_XGETQSTATV(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_XGETQSTATV.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_XGETQSTATV.2const`; SHA-256 `8026a0cae389ce51c80e7f0f6a7c953cd495ef2be96153265ac3e032d7de8a15`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_XGETQSTATV` - obtener `XFS` información de cuota específica

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <xfs/xqm.h>      /* See quotactl(2) */
#include <sys/quota.h>
```

```
int quotactl(QCMD(Q_XGETQSTATV, type), const char *_Nullable special, 0,
             caddr_t addr);
```

```
#include <xfs/xqm.h>      /* See quotactl_fd(2) */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_XGETQSTATV, type), 0,
            struct fs_quota_statv *addr);
```

```
#include <xfs/xqm.h>      /* See quotactl_fd(2) */
```

```
#define FS_QSTATV_VERSION1  1
struct fs_quota_statv {
	int8_t    qs_version;
	uint8_t   qs_pad1;
	uint16_t  qs_flags;
	uint32_t  qs_incoredqs;
	struct fs_qfilestatv  qs_uquota;
	struct fs_qfilestatv  qs_gquota;
	struct fs_qfilestatv  qs_pquota;
	int32_t   qs_btimelimit;
	int32_t   qs_itimelimit;
	int32_t   qs_rtbtimelimit;
	uint16_t  qs_bwarnlimit;
	uint16_t  qs_iwarnlimit;
	uint64_t  qs_pad2[8];
};
struct fs_qfilestatv {
	uint64_t  qfs_ino;
	uint64_t  qfs_nblks;
	uint32_t  qfs_nextents;
	uint32_t  qfs_pad;
};
```

## Descripción

Devuelve `XFS` información de cuota específica de sistema de ficheros en `fs_quota_statv` apuntada por `addr`.

Esta versión de la operación (comparada a `Q_XGETQSTAT(2const)`) utiliza una estructura con soporte de versionado adecuado, junto con el diseño adecuado (todos los campos están alineados naturalmente) y el relleno para evitar el manejo de compatía especial; también proporciona la capacidad de obtener estadísticas sobre el archivo de cuota de proyecto.

### struct `fs_quota_statv`

`.qs_version`

: Este campo debe llenarse con la versión de la estructura apoyada por la callee (por ahora, sólo `FS_QSTAT_VERSION1` es compatible). El núcleo llenará la estructura de acuerdo con la versión proporcionada.

`.qs_pad1`

: Pad para alineación 16-bit.

`.qs_flags`

: `XFS_QUOTA_`*** flags.

`.qs_incoredqs`

: Número de dquots incore.

`.qs_uquota`

: Información de cuota de usuario.

`.qs_gquota`

: Información sobre los cupos de grupo.

`.qs_pquota`

: Información sobre los cupos de proyecto.

`.qs_btimelimit`

: Límite para el temporizador de bloques.

`.qs_itimelimit`

: Límite para el temporizador de inodes.

`.qs_rtbtimelimit`

: Límite para el temporizador de bloques RT.

`.qs_bwarnlimit`

: Límite para # de advertencias.

`.qs_iwarnlimit`

: Límite para # de advertencias.

`.qs_pad2`

: Para la prueba futura.

### struct `fs_qfilestatv`

`.qfs_ino`

: No hay número de nodo.

`.qfs_nblks`

: Número de BBs 512-byte-blocks.

`.qfs_nextents`

: Número de extensiones.

`.qfs_pad`

: Pad para alineación 8-byte.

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
