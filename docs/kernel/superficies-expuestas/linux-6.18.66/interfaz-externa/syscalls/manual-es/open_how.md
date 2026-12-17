# open_how(2type) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/open_how.2type) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2type/open_how.2type`; SHA-256 `0744039076ff700a2ac07ddbcf4cd3b17eac8b8523fe5eec6c735cc7ec403cc2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`open_how` - cómo abrir un nombre de ruta

## Biblioteca

encabezados del kernel de Linux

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

: Este campo especifica la creación de archivos y los indicadores de estado de archivo para utilizar al abrir el archivo.

`mode`

: Este campo especifica el modo para el nuevo archivo.

`resolve`

: Se trata de una máscara de indicadores que modifican la forma en que se resolverán todos los componentes de un nombre de ruta (ver `path_resolution(7)` para información de fondo).

## Estándares

Linux.

## Historia

Los campos adicionales pueden ser anexados a la estructura, con un valor cero en un nuevo campo que resulta en el comportamiento del núcleo como si ese campo de extensión no estuviera presente. Por lo tanto, un usuario debe rellenar cero esta estructura en la inicialización.

## Véase también

`openat2(2)`
