# mount_attr(2type) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mount_attr.2type) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2type/mount_attr.2type`; SHA-256 `a71207c2cd4ac840ee8599a8b4d4adc386882e0961969bb248cfd63b144b2f74`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`mount_attr` - qué propiedades del montaje establecer y borrar

## Biblioteca

encabezados del kernel de Linux

## Sinopsis

```
#include <sys/mount.h>
```

```
struct mount_attr {
    u64 attr_set;     /* Mount properties to set */
    u64 attr_clr;     /* Mount properties to clear */
    u64 propagation;  /* Mount propagation type */
    u64 userns_fd;    /* User namespace file descriptor */

    /* ... */
};
```

## Descripción

Especifica qué propiedades de montaje deben cambiarse con `mount_setattr(2)`.

Los campos son los siguientes:

`.attr_set`

: Este campo especifica qué indicadores de atributo `MOUNT_ATTR_*` se establecen (activan).

`.attr_clr`

: Este campo especifica qué indicadores de atributo `MOUNT_ATTR_*` se borran (desactivan).

`.propagation`

: Este campo especifica qué tipo de propagación del montaje se aplicará. Los valores válidos de este campo son los mismos tipos de propagación descritos en `mount_namespaces(7)`.

`.userns_fd`

: Este campo especifica un descriptor de archivo que indica qué espacio de nombres de usuario se utiliza como referencia para los montajes con asignación de identificadores (ID-mapped) mediante `MOUNT_ATTR_IDMAP`.

## Estándares

Linux.

## Historia

Linux 5.12. glibc 2.36.

Pueden añadirse campos al final de la estructura. Un valor cero en un campo nuevo hace que el kernel se comporte como si dicho campo de extensión no estuviera presente. Por tanto, es obligatorio inicializar toda la estructura a cero.

## Véase también

`mount_setattr(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
