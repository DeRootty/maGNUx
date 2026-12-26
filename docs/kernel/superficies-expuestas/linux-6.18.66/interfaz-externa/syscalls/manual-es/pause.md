# pause(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pause.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. La comparación contextual con el original, incluida la sinopsis y todas las secciones, se registra en el [cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/pause.2`; SHA-256 `f347752b88292d0b66bd53040fffc64fcd06cd54c7bbc715fc63fab404a38dda`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`pause` - espera señal

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int pause(void);
```

## Descripción

`pause()` hace que el proceso invocante (o el hilo) quede dormido hasta recibir una señal que termine el proceso o provoque la invocación de un manejador de señales.

## Valor de retorno

`pause()` solo retorna cuando se ha capturado una señal y el manejador de señales ha retornado. En este caso devuelve -1 y establece `errno` a `EINTR`.

## Errores

`EINTR`

: se capturó una señal y el manejador de señales retornó.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.3BSD.

## Véase también

`kill(2)`, `select(2)`, `signal(2)`, `sigsuspend(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
