# Q_XGETQSTAT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_XGETQSTAT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_XGETQSTAT.2const`; SHA-256 `255b0291f6e3b620bcd26ae87d1621d5543ddb732a08ac432c17576ce0db7eab`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_XGETQSTAT` - obtener `XFS` información de cuota específica

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <xfs/xqm.h>      /* See quotactl(2) */
#include <sys/quota.h>
```

```
int quotactl(QCMD(Q_XGETQSTAT, type), const char *_Nullable special, 0,
             caddr_t addr);
```

```
#include <xfs/xqm.h>      /* See quotactl_fd(2) */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_XGETQSTAT, type), 0,
            struct fs_quota_stat *addr);
```

```
#include <xfs/xqm.h>      /* See quotactl(2) */
```

```
#define FS_QSTAT_VERSION  1  /* fs_quota_stat.qs_version */
struct fs_quota_stat {
	int8_t    qs_version;
	uint16_t  qs_flags;
	int8_t    qs_pad;
	struct fs_qfilestat  qs_uquota;
	struct fs_qfilestat  qs_gquota;
	uint32_t  qs_incoredqs;
	int32_t   qs_btimelimit;
	int32_t   qs_itimelimit;
	int32_t   qs_rtbtimelimit;
	uint16_t  qs_bwarnlimit;
	uint16_t  qs_iwarnlimit;
};
struct fs_qfilestat {
	uint64_t  qfs_ino;
	uint64_t  qfs_nblks;
	uint32_t  qfs_nextents;
};
```

## Descripción

Devuelve `XFS` información de cuota específica de sistema de ficheros en la estructura `fs_quota_stat` señalada por `addr`.

Esto es útil para saber cuánto espacio se utiliza para almacenar información de cuota, y también para obtener la cuota de estado de encendido/apagado de un determinado sistema de archivos `XFS` local.

### struct `fs_quota_stat`

`.qs_version`

: Número de versión para futuros cambios.

`.qs_flags`

: `XFS_QUOTA_`{`U`,`P`,`G`}`DQ_`{`ACCT`,`ENFD`}

`.qs_pad`

: Desuso.

`.qs_uquota`

: Información de almacenamiento de cuota de usuario.

`.qs_gquota`

: Información de almacenamiento de cupos de grupo.

`.qs_incoredqs`

: Número de dquots en el núcleo.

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

### struct `fs_quota_stat`

`.qfs_ino`

: No hay número de nodo.

`.qfs_nblks`

: Número de BBs 512-byte-blocks.

`.qfs_nextents`

: Número de extensiones.

## Valor de retorno

Vea `quotactl(2)`.

## Errores

Vea `quotactl(2)`.

## Estándares

Linux.

## Historia

Linux.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`, `Q_XGETQSTATV(2const)`
