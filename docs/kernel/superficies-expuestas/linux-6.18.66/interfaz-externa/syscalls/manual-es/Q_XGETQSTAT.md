# Q_XGETQSTAT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_XGETQSTAT.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-028.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_XGETQSTAT.2const`; SHA-256 `255b0291f6e3b620bcd26ae87d1621d5543ddb732a08ac432c17576ce0db7eab`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_XGETQSTAT` — obtener información sobre cuotas específica de XFS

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

Devuelve información sobre cuotas específica del sistema de archivos XFS en la estructura `fs_quota_stat` a la que apunta `addr`.

Permite averiguar cuánto espacio ocupa la información de cuotas y si las cuotas están activadas o desactivadas en un sistema de archivos XFS local concreto.

### struct `fs_quota_stat`

- `.qs_version`. Número de versión para admitir cambios futuros.
- `.qs_flags`. `XFS_QUOTA_{U,P,G}DQ_{ACCT,ENFD}`.
- `.qs_pad`. Sin uso.
- `.qs_uquota`. Información sobre el almacenamiento de las cuotas de usuario.
- `.qs_gquota`. Información sobre el almacenamiento de las cuotas de grupo.
- `.qs_incoredqs`. Número de estructuras de cuota (*dquots*) en memoria.
- `.qs_btimelimit`. Límite del temporizador de bloques.
- `.qs_itimelimit`. Límite del temporizador de inodos.
- `.qs_rtbtimelimit`. Límite del temporizador de bloques de tiempo real (RT).
- `.qs_bwarnlimit`. Número máximo de advertencias.
- `.qs_iwarnlimit`. Número máximo de advertencias.

### struct `fs_qfilestat`

- `.qfs_ino`. Número de inodo.
- `.qfs_nblks`. Número de bloques básicos (BB) de 512 bytes.
- `.qfs_nextents`. Número de extensiones (*extents*).

## Valor de retorno

Véase `quotactl(2)`.

## Errores

Véase `quotactl(2)`.

## Estándares

Linux.

## Historia

Linux.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`, `Q_XGETQSTATV(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
