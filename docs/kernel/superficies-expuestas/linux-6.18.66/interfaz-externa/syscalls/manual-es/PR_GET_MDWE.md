# PR_GET_MDWE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_MDWE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_MDWE.2const`; SHA-256 `91e969e262aacce248cec5db1e923aa2d4927b513ad0c2fa8b8e86ee1020079a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_MDWE` - obtener la máscara de protección de denegación de escritura y ejecución de memoria (Memory-Deny-Write-Execute) del proceso llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_MDWE, 0L, 0L, 0L, 0L);
```

## Descripción

Devuelve la máscara de protección Memory-Deny-Write-Execute del proceso llamante. Consulte `PR_SET_MDWE(2const)` para obtener información sobre los bits de la máscara de protección.

## Valor de retorno

En caso de éxito, se devuelve un valor no negativo. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Estándares

Linux.

## Historia

Linux 6.3.

## Véase también

`prctl(2)`, `PR_SET_MDWE(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
