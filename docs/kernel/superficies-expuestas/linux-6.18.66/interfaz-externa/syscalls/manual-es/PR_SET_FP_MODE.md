# PR_SET_FP_MODE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_FP_MODE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_FP_MODE.2const`; SHA-256 `10d1fbb6d6984a1be74d4031c7cefcad8b6eade881a774eea78117b74ff8ff00`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 2.

## Nombre

`PR_SET_FP_MODE` - establecer el modo de coma flotante del proceso invocante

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

En la arquitectura MIPS, el código del espacio de usuario puede compilarse usando una ABI que permite enlazarlo con código que tiene requisitos de coma flotante (FP) más restrictivos. Por ejemplo, puede compilarse para la ABI O32 FPXX y enlazarse con código compilado para cualquiera de las ABI más restrictivas FP32 o FP64. Al enlazar código más restrictivo, el requisito general del proceso es utilizar el modo de coma flotante más restrictivo.

Como el kernel no puede saber de antemano en qué modo debe ejecutarse un proceso y estas restricciones pueden cambiar durante su vida, la operación `PR_SET_FP_MODE` permite controlar el modo de coma flotante desde el espacio de usuario.

El argumento `mode` es una máscara de bits que describe el modo de coma flotante utilizado:

`PR_FP_MODE_FR`

: Cuando este bit no está activado (modo `FR=0` o `FR0`), los 32 registros de coma flotante tienen 32 bits de anchura y los registros de 64 bits se representan mediante pares de registros, uno de número par y otro impar. El registro de número par contiene los 32 bits inferiores y el de número impar los 32 bits superiores.

: Cuando está activado (en hardware compatible), los 32 registros de coma flotante tienen 64 bits de anchura (modo `FR=1` o `FR1`). Las implementaciones modernas de MIPS (MIPS R6 y posteriores) solo admiten `FR=1`.

: Las aplicaciones con ABI O32 FP32 solo pueden funcionar con este bit desactivado (`FR=0`; también pueden utilizarse con FRE activado, véase más abajo). Las aplicaciones con ABI O32 FP64 y O32 FP64A (esta última permite interoperar con código FP32 existente; véase más abajo) solo pueden funcionar con el bit activado (`FR=1`). Las de ABI O32 FPXX pueden funcionar en ambos modos.

`PR_FP_MODE_FRE`

: Activa la emulación del modo de coma flotante de 32 bits. Emula las operaciones FP de 32 bits provocando una excepción de instrucción reservada con cada instrucción que use formatos de 32 bits; el kernel gestiona entonces la instrucción por software. (El problema radica en el tratamiento diferente de los registros de número impar: en `FR=0` son los 32 bits altos de registros de 64 bits de número par; en `FR=1` son las partes de 32 bits inferiores de registros de 64 bits de número impar). Es necesario activar el bit cuando código con ABI O32 FP32 debe interoperar con código de ABI compatibles O32 FPXX u O32 FP64A que requieren modo `FR=1` de la FPU, o cuando se ejecuta un binario con ABI FP32 sobre hardware posterior (desde MIPS R6) sin modo `FR=0`.

: Este modo solo tiene sentido con la FPU en modo de 64 bits (`FR=1`).

: La emulación implica una penalización importante de rendimiento y debería evitarse cuando sea posible.

En la ABI N32/N64 siempre se usa el modo de coma flotante de 64 bits; no se necesita emulación de la FPU y esta funciona siempre en modo `FR=1`.

Esta operación está destinada principalmente al enlazador dinámico (`ld.so(8)`).

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EOPNOTSUPP`

: `mode` tiene un valor inválido o no soportado.

## Estándares

Linux. Solo MIPS.

## Historia

Linux 4.0 (`MIPS`).

## Véase también

`prctl(2)`, `PR_GET_FP_MODE(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
