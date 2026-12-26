# Q_XGETQSTATV(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/Q_XGETQSTATV.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-032.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/Q_XGETQSTATV.2const`; SHA-256 `8026a0cae389ce51c80e7f0f6a7c953cd495ef2be96153265ac3e032d7de8a15`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`Q_XGETQSTATV` — obtener información sobre cuotas específica de XFS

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

Devuelve información sobre cuotas específica del sistema de archivos XFS en la estructura `fs_quota_statv` a la que apunta `addr`.

En comparación con `Q_XGETQSTAT(2const)`, esta versión permite indicar la versión de la estructura. Todos los campos tienen su alineación natural y la estructura incluye relleno para evitar tratamientos especiales de compatibilidad. También permite obtener estadísticas del archivo de cuotas de proyecto.

### struct `fs_quota_statv`

- `.qs_version`. Debe indicarse la versión de la estructura que admite la función llamada. Por ahora solo se admite `FS_QSTATV_VERSION1`. El núcleo rellena la estructura según la versión indicada.
- `.qs_pad1`. Relleno para la alineación a 16 bits.
- `.qs_flags`. Indicadores `XFS_QUOTA_*`.
- `.qs_incoredqs`. Número de estructuras de cuota (*dquots*) en memoria.
- `.qs_uquota`. Información sobre cuotas de usuario.
- `.qs_gquota`. Información sobre cuotas de grupo.
- `.qs_pquota`. Información sobre cuotas de proyecto.
- `.qs_btimelimit`. Límite del temporizador de bloques.
- `.qs_itimelimit`. Límite del temporizador de inodos.
- `.qs_rtbtimelimit`. Límite del temporizador de bloques de tiempo real (RT).
- `.qs_bwarnlimit`. Número máximo de advertencias.
- `.qs_iwarnlimit`. Número máximo de advertencias.
- `.qs_pad2`. Espacio reservado para futuras ampliaciones.

> **Nota de cotejo.** La descripción inglesa dice `FS_QSTAT_VERSION1`. Se utiliza `FS_QSTATV_VERSION1` porque coincide con la sinopsis y con la definición de `linux/dqblk_xfs.h` del entorno de comprobación.

### struct `fs_qfilestatv`

- `.qfs_ino`. Número de inodo.
- `.qfs_nblks`. Número de bloques básicos (BB) de 512 bytes.
- `.qfs_nextents`. Número de extensiones (*extents*).
- `.qfs_pad`. Relleno para la alineación a 8 bytes.

## Valor de retorno

Véase `quotactl(2)`.

## Errores

Véase `quotactl(2)`.

## Estándares

Linux.

## Historia

Linux.

## Véase también

`quotactl(2)`, `quotactl_fd(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
