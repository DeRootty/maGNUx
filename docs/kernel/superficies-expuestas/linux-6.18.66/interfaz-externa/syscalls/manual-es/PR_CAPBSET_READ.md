# PR_CAPBSET_READ(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_CAPBSET_READ.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_CAPBSET_READ.2const`; SHA-256 `c762b176c20d5c5f69cc2c6e9a71fb96b5d6c395194b2a8da4fff1657814a3c4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_CAPBSET_READ` - consultar el conjunto delimitador de capacidades (capability bounding set) del hilo llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_CAPBSET_READ, long cap);
```

## Descripción

Devuelve 1 si la capacidad indicada en `cap` pertenece al conjunto delimitador de capacidades del hilo llamante, o 0 si no pertenece.

Las constantes de capacidad se definen en `<linux/capability.h>`.

El conjunto delimitador de capacidades determina si el proceso puede recibir la capacidad a través del conjunto de capacidades permitidas de un archivo en una llamada posterior a `execve(2)`.

## Valor de retorno

En caso de éxito, esta llamada devuelve el valor booleano descrito anteriormente. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `cap` no especifica una capacidad válida.

## Versiones

La biblioteca `libcap(3)` proporciona una interfaz de nivel superior basada en esta operación, mediante `cap_get_bound(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.25.

## Véase también

`prctl(2)`, `PR_CAPBSET_DROP(2const)`, `libcap(3)`, `cap_get_bound(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
