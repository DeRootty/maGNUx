# PR_SET_VMA(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_VMA.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2021, Colin Cross <ccross@google.com>; Copyright 2023, Nick Gregory <nick@nickgregory.me>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_VMA.2const`; SHA-256 `d7b1842fb7c563b2c667060f99ea638a05530800e5cc49829b0f89cf79370339`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`PR_SET_VMA` - establecer un atributo para áreas de memoria virtual

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_VMA, long attr, unsigned long addr, unsigned long size,
          const char *_Nullable val);
```

## Descripción

Establece el atributo indicado en `attr` para las áreas de memoria virtual a partir de la dirección `addr` y a lo largo del tamaño `size`. `val` indica el valor del atributo que se establecerá.

Asignar un atributo a un área de memoria virtual podría impedir su fusión con áreas adyacentes si difiere el valor del atributo.

Actualmente, `attr` debe ser uno de:

`PR_SET_VMA_ANON_NAME`

: Establece un nombre para áreas de memoria virtual anónimas. `val` debe apuntar a una cadena terminada en nulo que contiene el nombre. La longitud del nombre, incluido el byte nulo final, no puede superar 80 bytes. Si `val` es `NULL`, se restablece el nombre de las áreas de memoria virtual anónimas correspondientes. El nombre solo puede contener caracteres ASCII imprimibles (`isprint(3)`), excepto el corchete de apertura, el corchete de cierre, la barra inversa, el signo de dólar y el acento grave (U+0060).

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `attr` no es un atributo válido.

`EINVAL`

: `addr` es una dirección inválida.

## Estándares

Linux.

## Historia

Linux 5.17.

## Véase también

`prctl(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
