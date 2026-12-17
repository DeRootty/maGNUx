# PR_SET_FP_MODE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_FP_MODE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_FP_MODE.2const`; SHA-256 `10d1fbb6d6984a1be74d4031c7cefcad8b6eade881a774eea78117b74ff8ff00`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 2.

## Nombre

`PR_SET_FP_MODE` - establecer el modo punto flotante del proceso invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_FP_MODE, unsigned long mode);
```

## Descripción

En la arquitectura `MIPS`, el código de usuario-espacio se puede construir utilizando un `ABI` que permite vincular con código que tiene requisitos de punto flotante más restrictivos (FP). Por ejemplo, se puede construir código de usuario-espacio para apuntar el `O32` `FPXX` `ABI` y vinculado con el código construido para cualquiera de los más restrictivos `FP32` o `FP64` ABIs. Cuando el código más restrictivo está vinculado en proceso

Debido a que el núcleo no tiene medios para saber con anticipación qué modo debe ejecutar el proceso, y debido a que estas restricciones pueden cambiar durante toda la vida del proceso, se proporciona la operación `PR_SET_FP_MODE` para permitir el control del modo de punto flotante desde el espacio de usuario.

El argumento `mode` es una máscara de bits que describe el modo de punto flotante utilizado:

`PR_FP_MODE_FR`

: Cuando este bit es `unset` (también llamado `FR=0` o `FR0` modo), los registros de puntos flotantes 32 son 32 bits anchos, y 64-bit se representan como un par de registros (even- y numerados, con el registro numerado uniforme que contiene los bits inferiores 32, y el registro numerado con los bits superiores 32).

: Cuando este bit es `set` (en hardware compatible), los registros de puntos flotantes 32 son 64 bits anchos (también llamado `FR=1` o `FR1` modo). Tenga en cuenta que las implementaciones modernas `MIPS` (`MIPS` R6 y nuevo) solo admiten el modo `FR=1`.

: Aplicaciones que utilizan `O32` `FP32` `ABI` puede funcionar sólo cuando este bit es `unset` (`FR=0`; o pueden ser utilizados con `FRE` habilitado, ver abajo). Aplicaciones que utilizan el `O32` `FP64` `ABI` (y el `O32` `FP64A` `ABI`, que existe para proporcionar la capacidad de operar con la existente `FP32` el código; ver abajo) puede funcionar sólo cuando este bit es `set` (`FR=1`). Las aplicaciones que utilizan `O32` `FPXX` `ABI` pueden operar con `FR=0` o `FR=1`.

`PR_FP_MODE_FRE`

: Activar emulación de 32-bit modo flotante-punto. Cuando este modo está habilitado, emula 32-bit operaciones flotantes-punto mediante la crianza de una excepción de instrucciones reservadas en cada instrucción que utiliza formatos 32-bit y el núcleo maneja la instrucción en software. (El problema radica en la discrepancia de manejo de registros numerados impares que son los altos 32 pedazos de 64- registros de bits con números incluso en `FR=0` modo y el inferior 32- partes de bits de numeración impar 64-bit registers in `FR=1` modo.) Facilitar este bit es necesario cuando el código con el `O32` `FP32` `ABI` debe operar con código compatible con `O32` `FPXX` o `O32` `FP64A` ABIs (que requieren `FR=1` `FPU` mode) o cuando se ejecuta en hardware más nuevo (`MIPS` R6 en adelante) que carece de soporte `FR=0` modo cuando se utiliza un binario con el `FP32` `ABI`.

: Tenga en cuenta que este modo tiene sentido sólo cuando el `FPU` está en 64-bit mode (`FR=1`).

: Tenga en cuenta que el uso de emulación inherentemente tiene un impacto significativo en el rendimiento y debe evitarse si es posible.

En el modo `N32`/`N64` `ABI`, 64-bit flotante-punto se utiliza siempre, por lo que `FPU` emulación no es necesaria y el `FPU` siempre funciona en modo `FR=1`.

Esta operación está destinada principalmente a utilizarla el enlace dinámico (`ld.so(8)`).

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EOPNOTSUPP`

: `mode` tiene un valor inválido o no soportado.

## Estándares

Linux. `MIPS`sólo.

## Historia

Linux 4.0 (`MIPS`).

## Véase también

`prctl(2)`, `PR_GET_FP_MODE(2const)`
