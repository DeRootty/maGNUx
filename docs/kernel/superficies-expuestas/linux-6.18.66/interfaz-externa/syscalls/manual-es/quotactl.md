# quotactl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/quotactl.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2010, Jan Kara <jack@suse.cz>; Copyright 2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/quotactl.2`; SHA-256 `574bfb3ef3d128426ecbcaa72391d1624a0571f0f607285a7daf546bbe38c3da`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`quotactl, quotactl_fd` - manipular cuotas de disco

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <xfs/xqm.h> /* Definition of Q_X* and XFS_QUOTA_* constants
                        (or <linux/dqblk_xfs.h>; see NOTES) */
#include <sys/quota.h>
```

```
int quotactl(int op, const char *_Nullable special, int id,
             caddr_t addr);
```

```
#include <xfs/xqm.h> /* Definition of Q_X* and XFS_QUOTA_* constants
                        (or <linux/dqblk_xfs.h>; see NOTES) */
#include <sys/syscall.h>    /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_quotactl_fd, int fd, int op, int id, caddr_t addr);
```

## Descripción

El sistema de cuotas se puede utilizar para establecer límites por usuario, por grupo y por proyecto en la cantidad de espacio de disco utilizado en un sistema de archivos. Para cada usuario y/o grupo, se puede establecer un límite suave y un límite duro para cada sistema de archivos. El límite duro no puede ser superado. El límite suave puede ser superado, pero las advertencias se llevarán a cabo. Además, el usuario no puede exceder el límite suave durante más de la duración de la gracia después de esto, el límite suave cuenta como un límite difícil.

La `quotactl()` y `quotactl_fd()` llamadas manipulan cuotas de disco. La diferencia entre estas funciones es la forma en que se especifica el sistema de archivos, vea la descripción de los argumentos a continuación. Vea `NOTES` por qué una variante podría ser preferida por la otra.

El `op` argumenta indica una operación que se aplicará al usuario o ID de grupo especificado en `id`. Para inicializar `op` argumentación, usar el `QCMD`macro (subop, tipo) `type` valor o `USRQUOTA`, para cuotas de usuario, `GRPQUOTA`, para cuotas de grupo, o (desde Linux 4.1) `PRJQUOTA`, para cuotas de proyecto. `subop` el valor se describe a continuación.

Para `quotactl()`, el argumento `special` es un puntero a una cadena delimitada nula que contiene el nombre de ruta del dispositivo especial (montado) para el sistema de archivos que está siendo manipulado.

Para `quotactl_fd()`, el argumento `fd` es un descriptor de archivos (que puede abrirse con el indicador `O_PATH`) que se refiere a un archivo o directorio en el sistema de archivos que se manipula.

El argumento `addr` es la dirección de una estructura de datos opcional, específica para operaciones, que se copia dentro o fuera del sistema. La interpretación de `addr` se da con cada operación a continuación.

El valor `subop` es una de las siguientes operaciones:

`Q_QUOTAON(2const)`

`Q_QUOTAOFF(2const)`

`Q_GETQUOTA(2const)`

`Q_GETNEXTQUOTA(2const)`

`Q_SETQUOTA(2const)`

`Q_GETINFO(2const)`

`Q_SETINFO(2const)`

`Q_GETFMT(2const)`

`Q_SYNC(2const)`

`Q_GETSTATS(2const)`

Para `XFS` sistemas de archivos que utilizan el Administrador `XFS` Quota (`XQM`), las operaciones anteriores se pasan por alto y se utilizan las siguientes operaciones:

`Q_XQUOTAON(2const)`

`Q_XQUOTAOFF(2const)`

`Q_XGETQUOTA(2const)`

`Q_XGETNEXTQUOTA(2const)`

`Q_XSETQLIM(2const)`

`Q_XGETQSTAT(2const)`

`Q_XGETQSTATV(2const)`

`Q_XQUOTARM(2const)`

`Q_XQUOTASYNC(2const)`

## Valor de retorno

En caso de éxito, 0 es devuelto; en error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `addr` o `special` es inválido.

`EINVAL`

: `op` o `type` es inválido.

`ENOENT`

: El archivo especificado por `special` o `addr` no existe.

`ENOSYS`

: El núcleo no se ha compilado con la opción `CONFIG_QUOTA`.

`ENOTBLK`

: `special` no es un dispositivo de bloque.

`EPERM`

: El interlocutor carecía del privilegio requerido (`CAP_SYS_ADMIN`) para la operación especificada.

`ESRCH`

: No se encuentra cuota de disco para el usuario indicado. Quotas no se han encendido para este sistema de archivos.

## Notas

### Alternativa `XFS` header

En lugar de `<xfs/xqm.h>` se puede utilizar `<linux/dqblk_xfs.h>`, teniendo en cuenta que hay varias discrepancias de nombres:

•

: Las indicadores habilitantes de Quota (de formato `XFS_QUOTA_[UGP]DQ_{ACCT,ENFD}`) se definen sin un "X" líder, como `FS_QUOTA_[UGP]DQ_{ACCT,ENFD}`.

•

: Lo mismo ocurre con los indicadores `XFS_{USER,GROUP,PROJ}_QUOTA` de tipo de cuota, que se definen como `FS_{USER,GROUP,PROJ}_QUOTA`.

•

: El fichero `dqblk_xfs.h` header define su propio `XQM_USRQUOTA`, `XQM_GRPQUOTA`, y `XQM_PRJQUOTA` constantes para los tipos de cuotas disponibles, pero sus valores son los mismos que para las constantes sin el prefijo `XQM_`.

### `quotactl()` versus `quotactl_fd`()

La variante original `quotactl()` de esta llamada al sistema requiere especificar el dispositivo de bloque que contiene el sistema de archivos para operar en. Esto hace imposible utilizar en casos en los que el sistema de archivos no tiene dispositivo de bloqueo de respaldo (por ejemplo, tmpfs). Incluso cuando el dispositivo de bloque existe, puede ser difícil localizar (requiere escanear `/proc/self/mounts` e incluso un pares específico de sistema de archivos en el caso, por ejemplo, bcafches). `quotactl_fd()` en cambio trabaja en el punto de montaje, que evita esta limitación y es más simple de usar (ya que el sistema de archivos para manipular se especifica normalmente por su punto de montaje de todos modos).

## Estándares

Linux.

## Historia

`quotactl_fd()`

: Linux 5.14.

## Véase también

`quota(1)`, `getrlimit(2)`, `quotacheck(8)`, `quotaon(8)`
