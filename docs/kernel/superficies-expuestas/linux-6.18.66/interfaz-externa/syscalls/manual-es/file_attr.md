# file_attr(2type) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/file_attr.2type) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2type/file_attr.2type`; SHA-256 `cbfe46d22b55213cd0db354143673a5983fe97c9afec22b55c5bfcba97475a21`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 5; segmentos con conservación literal por fragmentos: 0.

## Nombre

`file_attr` - atributos de archivo del sistema de archivos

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

Describe atributos de archivo del sistema de archivos para su uso con las llamadas `file_getattr(2)` y `file_setattr(2)` del sistema.

Los campos son los siguientes:

`.fa_xflags`

: Este campo contiene indicadores de atributo de archivo. Es una máscara de bits que consiste en cero o más de los indicadores `FS_XFLAG_`*\. Ver Banderas** abajo para una lista de indicadores.

`.fa_extsize`

: El aleator de tamaños extremos insinúa bytes. Este valor sugiere un tamaño de medida preferido para nuevas asignaciones a este archivo.

`.fa_nextents`

: Número de datos en el archivo (sólo lectura). Este campo está lleno por `file_getattr(2)` y es ignorado por `file_setattr(2)`.

`.fa_projid`

: Identificador de proyecto. Utilizado por sistemas de cuotas `quotactl(2)` a archivos relacionados de grupo.

`.fa_cowextsize`

: Copiado en el tamaño de la palabra (CoW) indica los bytes. Este valor sugiere un tamaño de medida preferido para las operaciones de la CoW.

### Banderas

`FS_XFLAG_REALTIME`

: Los datos se almacenan en un volumen en tiempo real.

`FS_XFLAG_IMMUTABLE`

: El archivo no puede ser modificado.

`FS_XFLAG_APPEND`

: Todos los escritos deben anexar al final del archivo.

`FS_XFLAG_SYNC`

: Todos los escritos son sincrónicos.

`FS_XFLAG_NOATIME`

: No actualice el tiempo de acceso a archivos en lecturas.

`FS_XFLAG_NODUMP`

: No incluya archivos en copias de seguridad.

`FS_XFLAG_DAX`

: Utilice acceso directo (`DAX`) para operaciones I/O.

`FS_XFLAG_NODEFRAG`

: Excluya este archivo de operaciones de defragmentación.

`FS_XFLAG_FILESTREAM`

: Use filestream allocator para este archivo.

`FS_XFLAG_EXTSIZE`

: Use el tamaño de la indirecta del campo `fa_extsize`.

`FS_XFLAG_COWEXTSIZE`

: Utilice el indicador de tamaño de la CoW del campo `fa_cowextsize`.

Banderas de directorio único:

`FS_XFLAG_RTINHERIT`

: Los nuevos archivos creados en este directorio heredan el indicador en tiempo real.

`FS_XFLAG_NOSYMLINKS`

: Dejar de crear enlaces simbólicos en este directorio.

`FS_XFLAG_EXTSZINHERIT`

: Los nuevos archivos creados en este directorio heredan la indirecta de tamaño de la medida.

`FS_XFLAG_PROJINHERIT`

: Los nuevos archivos creados en este directorio heredan el identificador del proyecto.

Banderas de sólo lectura:

`FS_XFLAG_PREALLOC`

: El archivo tiene alcances prealocados.

`FS_XFLAG_HASATTR`

: El archivo tiene atributos extendidos.

`FS_XFLAG_VERITY`

: El archivo tiene la frivolidad activada.

`FS_XFLAG_CASEFOLD`

: El sistema de archivos realiza búsquedas insensibles (las comparaciones de nombres de archivo y directorio ignoran el caso).

`FS_XFLAG_CASENONPRESERVING`

: El sistema de archivos no preserva el caso de nombres de archivos y directorios.

No todos los sistemas de archivos soportan todas los indicadores. La configuración de indicadores no soportadas puede resultar en un error.

## Historia

### Linux v6.17

Esta estructura se introduce.

### Linux v7.2

Se introducen `FS_XFLAG_CASEFOLD` y `FS_XFLAG_CASENONPRESERVING` para permitir capas superiores, como `NFSD`, para recuperar información de sensibilidad de caso.

## Véase también

`file_getattr(2)`, `file_setattr(2)`
