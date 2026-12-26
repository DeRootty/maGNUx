# quotactl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/quotactl.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 19-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-043.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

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

El sistema de cuotas permite limitar el espacio de disco que se utiliza en un sistema de archivos por usuario, grupo y proyecto. En cada sistema de archivos se pueden fijar dos límites para cada usuario o grupo. El límite duro nunca se puede superar. El límite blando se puede superar temporalmente, lo que genera avisos. El usuario solo puede permanecer por encima del límite blando durante un periodo de gracia cada vez. Este periodo es de una semana por defecto. Una vez agotado, el límite blando pasa a aplicarse como límite duro.

Las llamadas `quotactl()` y `quotactl_fd()` gestionan las cuotas de disco. Se diferencian en la forma de identificar el sistema de archivos sobre el que actúan. El apartado Notas explica cuándo conviene utilizar una u otra.

El argumento `op` indica la operación que se aplicará al identificador de usuario o grupo especificado en `id`. Para inicializar `op` se utiliza la macro `QCMD(subop, type)`. El argumento `type` vale `USRQUOTA` para cuotas de usuario, `GRPQUOTA` para cuotas de grupo o, desde Linux 4.1, `PRJQUOTA` para cuotas de proyecto.

En `quotactl()`, `special` apunta a una cadena terminada en un byte nulo que contiene la ruta del archivo especial del dispositivo de bloques en el que reside el sistema de archivos montado.

En `quotactl_fd()`, `fd` es un descriptor que hace referencia a un archivo o directorio de ese sistema de archivos. Se puede abrir con el indicador `O_PATH`.

El argumento `addr` es la dirección de una estructura de datos opcional y específica de la operación. Los datos se copian hacia el núcleo o desde él. La documentación de cada operación explica cómo interpretar `addr`.

El argumento `subop` selecciona una de las operaciones siguientes.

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

Los sistemas de archivos XFS que utilizan el gestor de cuotas de XFS (XQM) omiten las operaciones anteriores y emplean las siguientes.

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

En caso de éxito, ambas llamadas devuelven `0`. En caso de error, devuelven `-1` y establecen `errno` para indicar la causa.

## Errores

`EFAULT`

: `addr` o `special` no es válido.

`EINVAL`

: `op` o `type` no es válido.

`ENOENT`

: El archivo especificado por `special` o `addr` no existe.

`ENOSYS`

: El núcleo se compiló sin la opción `CONFIG_QUOTA`.

`ENOTBLK`

: `special` no designa un dispositivo de bloques.

`EPERM`

: El proceso invocante carecía de la capacidad `CAP_SYS_ADMIN` necesaria para la operación solicitada.

`ESRCH`

: No se encontró una cuota de disco para el usuario indicado o las cuotas no se han activado en este sistema de archivos.

## Notas

### Cabecera alternativa para XFS

Se puede utilizar `<linux/dqblk_xfs.h>` en lugar de `<xfs/xqm.h>` teniendo en cuenta las siguientes diferencias de nomenclatura.

- Los indicadores de activación de cuotas `XFS_QUOTA_[UGP]DQ_{ACCT,ENFD}` se definen sin la X inicial, como `FS_QUOTA_[UGP]DQ_{ACCT,ENFD}`.
- Lo mismo ocurre con los indicadores de tipo de cuota `XFS_{USER,GROUP,PROJ}_QUOTA`, que se definen como `FS_{USER,GROUP,PROJ}_QUOTA`.
- La cabecera `dqblk_xfs.h` define sus propias constantes `XQM_USRQUOTA`, `XQM_GRPQUOTA` y `XQM_PRJQUOTA` para los tipos de cuota disponibles. Sus valores coinciden con los de las constantes correspondientes sin el prefijo `XQM_`.

### Diferencias entre `quotactl()` y `quotactl_fd()`

La variante original, `quotactl()`, exige indicar el dispositivo de bloques que contiene el sistema de archivos. Por eso no se puede utilizar con sistemas de archivos que carecen de un dispositivo de bloques subyacente, como `tmpfs`. Incluso cuando existe, localizarlo puede resultar difícil. Hay que examinar `/proc/self/mounts` y, en casos como `bcachefs`, interpretar además datos específicos del sistema de archivos.

`quotactl_fd()` opera sobre el punto de montaje por medio del descriptor. Así se evita esa limitación y se simplifica el uso de la llamada, ya que el sistema de archivos suele identificarse por su punto de montaje.

## Estándares

Linux.

## Historia

`quotactl_fd()`

: Linux 5.14.

## Véase también

`quota(1)`, `getrlimit(2)`, `quotacheck(8)`, `quotaon(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
