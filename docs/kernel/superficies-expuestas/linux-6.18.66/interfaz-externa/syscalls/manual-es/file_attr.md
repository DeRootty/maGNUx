# file_attr(2type) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/file_attr.2type) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-110). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-110.md).

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2type/file_attr.2type`; SHA-256 `cbfe46d22b55213cd0db354143673a5983fe97c9afec22b55c5bfcba97475a21`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 5; segmentos con conservación literal por fragmentos: 0.

## Nombre

`file_attr` — atributos de archivos del sistema de archivos

## Sinopsis

```
#include <linux/fs.h>
```

```
struct file_attr {
	u64  fa_xflags;      // Extended flags
	u32  fa_extsize;     // Extent size hint
	u32  fa_nextents;    // Number of extents (read-only)
	u32  fa_projid;      // Project identifier
	u32  fa_cowextsize;  // CoW extent size hint
};
```

## Descripción

Describe los atributos de archivos del sistema de archivos para su uso con las llamadas al sistema `file_getattr(2)` y `file_setattr(2)`.

Los campos son los siguientes:

`.fa_xflags`

: Este campo contiene los indicadores de atributos del archivo. Es una máscara de bits compuesta por cero o más de los indicadores `FS_XFLAG_*`. Véase Indicadores más adelante para consultar la lista.

`.fa_extsize`

: Sugerencia para el asignador sobre el tamaño de extensión (extent), en bytes. Este valor sugiere un tamaño de extensión preferido para las nuevas asignaciones a este archivo.

`.fa_nextents`

: Número de extensiones de datos del archivo (solo lectura). Este campo lo rellena `file_getattr(2)` y lo ignora `file_setattr(2)`.

`.fa_projid`

: Identificador de proyecto. Lo utilizan los sistemas de cuotas (`quotactl(2)`) para agrupar archivos relacionados.

`.fa_cowextsize`

: Sugerencia sobre el tamaño de extensión de copia en escritura (Copy-on-Write, CoW), en bytes. Este valor sugiere un tamaño de extensión preferido para las operaciones CoW.

### Indicadores

`FS_XFLAG_REALTIME`

: Los datos se almacenan en un volumen de tiempo real.

`FS_XFLAG_IMMUTABLE`

: El archivo no puede modificarse.

`FS_XFLAG_APPEND`

: Todas las escrituras deben añadir datos al final del archivo.

`FS_XFLAG_SYNC`

: Todas las escrituras son síncronas.

`FS_XFLAG_NOATIME`

: No actualiza el instante de acceso al archivo en las lecturas.

`FS_XFLAG_NODUMP`

: No incluye el archivo en las copias de seguridad.

`FS_XFLAG_DAX`

: Utiliza acceso directo (Direct Access, DAX) para las operaciones de E/S.

`FS_XFLAG_NODEFRAG`

: Excluye este archivo de las operaciones de desfragmentación.

`FS_XFLAG_FILESTREAM`

: Utiliza el asignador filestream para este archivo.

`FS_XFLAG_EXTSIZE`

: Utiliza la sugerencia de tamaño de extensión del campo `fa_extsize`.

`FS_XFLAG_COWEXTSIZE`

: Utiliza la sugerencia de tamaño de extensión CoW del campo `fa_cowextsize`.

Indicadores exclusivos de directorios:

`FS_XFLAG_RTINHERIT`

: Los nuevos archivos creados en este directorio heredan el indicador de tiempo real.

`FS_XFLAG_NOSYMLINKS`

: Impide la creación de enlaces simbólicos en este directorio.

`FS_XFLAG_EXTSZINHERIT`

: Los nuevos archivos creados en este directorio heredan la sugerencia de tamaño de extensión.

`FS_XFLAG_PROJINHERIT`

: Los nuevos archivos creados en este directorio heredan el identificador de proyecto.

Indicadores de solo lectura:

`FS_XFLAG_PREALLOC`

: El archivo tiene extensiones preasignadas.

`FS_XFLAG_HASATTR`

: El archivo tiene atributos extendidos.

`FS_XFLAG_VERITY`

: El archivo tiene fs-verity habilitado.

`FS_XFLAG_CASEFOLD`

: El sistema de archivos realiza búsquedas sin distinguir entre mayúsculas y minúsculas (las comparaciones de nombres de archivos y directorios no tienen en cuenta esta distinción).

`FS_XFLAG_CASENONPRESERVING`

: El sistema de archivos no conserva las mayúsculas y minúsculas de los nombres de archivos y directorios.

No todos los sistemas de archivos admiten todos los indicadores. Establecer indicadores no admitidos puede provocar un error.

## Historia

### Linux v6.17

Se introduce esta estructura.

### Linux v7.2

Se introducen `FS_XFLAG_CASEFOLD` y `FS_XFLAG_CASENONPRESERVING` para permitir que las capas superiores, como NFSD, obtengan información sobre la distinción entre mayúsculas y minúsculas.

## Véase también

`file_getattr(2)`, `file_setattr(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
