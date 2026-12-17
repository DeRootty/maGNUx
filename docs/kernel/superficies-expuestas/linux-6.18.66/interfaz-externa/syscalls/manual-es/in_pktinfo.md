# in_pktinfo(2type) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/in_pktinfo.2type) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2type/in_pktinfo.2type`; SHA-256 `ab2c773b9e13dd7b6df0da809fe8c58b3eaff2cb6cc1cd2f2e8b43f0ac4aa3c1`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 1.

## Nombre

`in_pktinfo` - información sobre el paquete entrante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>
```

```
struct in_pktinfo {

    unsigned int    ipi_ifindex;   /* Interface index */

    struct in_addr  ipi_spec_dst;  /* Local address */

    struct in_addr  ipi_addr;      /* Header Destination address */
};
```

## Descripción

### `recvmsg(2)`

Cuando la devolvieron `recvmsg(2)``,` `.ipi_ifindex` es el índice único de la interfaz en el que se recibió el paquete.

`.ipi_spec_dst` es la dirección de origen preferida para las respuestas al paquete dado.

`.ipi_addr` es la dirección de destino en el encabezado del paquete.

Estas direcciones son generalmente las mismas, pero pueden diferir para paquetes de transmisión o multicast. Dependiendo de las rutas configuradas, `.ipi_spec_dst` podría pertenecer a una interfaz diferente de la que recibió el paquete.

### `sendmsg(2)`

Si `IP_PKTINFO` se pasa a `sendmsg(2)` y `.ipi_spec_dst` no es cero, entonces se utiliza como la dirección de origen local, para la búsqueda de tablas de enrutamiento, y para configurar opciones de ruta de origen IP.

Cuando `.ipi_ifindex` no es cero, la dirección local principal de la interfaz especificada por el índice sobrescribe `.ipi_spec_dst` para la búsqueda de tabla de enrutamiento.

`.ipi_addr` es ignorado.

## Estándares

Linux.

## Historia

Linux 2.2.

## Véase también

`IP_PKTINFO(2const)`, `setsockopt(2)`, `ip(7)`
