# pause(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pause.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

`pause()` hace que el proceso invocante (o el hilo) duerma hasta que se entrega una señal que termina el proceso o causa la invocación de una función de captación de señales.

## Valor de retorno

`pause()` solo regresa cuando se detectó una señal y la función de captación de señales regresó. En este caso, `pause()` vuelve -1, y `errno` se establece a `EINTR`.

## Errores

`EINTR`

: una señal fue atrapada y la función de captación de señales regresó.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.3BSD.

## Véase también

`kill(2)`, `select(2)`, `signal(2)`, `sigsuspend(2)`
