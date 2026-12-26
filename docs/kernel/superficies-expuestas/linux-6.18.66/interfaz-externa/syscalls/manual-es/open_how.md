# open_how(2type) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/open_how.2type) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2type/open_how.2type`; SHA-256 `0744039076ff700a2ac07ddbcf4cd3b17eac8b8523fe5eec6c735cc7ec403cc2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`open_how` - cómo abrir un nombre de ruta

## Biblioteca

cabeceras del kernel Linux

## Sinopsis

```
#include <linux/openat2.h>
```

```
struct open_how {
    u64  flags;    /* O_* flags */
    u64  mode;     /* Mode for O_{CREAT,TMPFILE} */
    u64  resolve;  /* RESOLVE_* flags */

    /* ... */
};
```

## Descripción

Especifica cómo debe abrirse un nombre de ruta.

Los campos son los siguientes:

`flags`

: Este campo especifica los indicadores de creación y de estado de archivo que se utilizarán al abrirlo.

`mode`

: Este campo especifica el modo para el nuevo archivo.

`resolve`

: Es una máscara de bits de indicadores que modifican cómo se resolverán todos los componentes de un nombre de ruta (véase `path_resolution(7)` para más contexto).

## Estándares

Linux.

## Historia

Pueden añadirse campos al final de la estructura; un valor cero en un campo nuevo hace que el kernel se comporte como si ese campo de extensión no estuviera presente. Por tanto, el usuario debe inicializar esta estructura rellenándola con ceros.

## Véase también

`openat2(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
