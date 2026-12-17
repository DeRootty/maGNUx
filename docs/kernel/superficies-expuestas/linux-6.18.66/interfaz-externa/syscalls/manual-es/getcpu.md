# getcpu(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getcpu.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Andi Kleen <ak@muc.de>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-1-para](licencias/Linux-man-pages-1-para.txt)

Fuente exacta: `man/man2/getcpu.2`; SHA-256 `1ba5c961f595f6e28f7735215c0eb52812a5b46780ae1fb910b220a9467a3f8a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`getcpu` - determinar `CPU` y `NUMA` nodo en el que el hilo invocante está funcionando

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include <sched.h>
```

```
int getcpu(unsigned int *_Nullable cpu, unsigned int *_Nullable node);
```

## Descripción

La llamada al sistema `getcpu()` identifica el procesador y el nodo en el que el hilo invocante o proceso está funcionando actualmente y los escribe en los enteros apuntados por los argumentos `cpu` y `node`. El procesador es un pequeño entero único que identifica a `CPU`. El nodo es un identificador pequeño único que identifica a `NUMA` nodo. Cuando `cpu` o `node` no es `NULL`

La información almacenada en `cpu` solo está garantizada como actual en el momento de la llamada: a menos que se haya fijado la afinidad de CPU mediante `sched_setaffinity(2)`, el kernel podría cambiar de CPU en cualquier momento. (Normalmente esto no ocurre porque el planificador intenta minimizar los movimientos entre CPU para mantener útiles sus cachés, pero es posible.) El invocante debe tener en cuenta que la información devuelta en `cpu` y `node` puede haber dejado de estar actualizada cuando retorna la llamada.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Los argumentos apuntan fuera del espacio de dirección del proceso invocante.

## Estándares

Linux.

## Historia

Linux 2.6.19 (x86-64 e i386), glibc 2.29.

### Diferencias de biblioteca/canal C

La llamada al sistema del núcleo tiene un tercer argumento:

```
int getcpu(unsigned int *cpu, unsigned int *node,
           struct getcpu_cache *tcache);
```

El argumento `tcache` no se utiliza ya que Linux 2.6.24, y (cuando se invoca la llamada al sistema directamente) debe especificarse como `NULL`, a menos que sea necesaria la portabilidad a Linux 2.6.23 o antes.

En Linux 2.6.23 y antes, si el argumento `tcache` no era-`NULL`, especificó un puntero a un búfer de llamada alfabetizado en almacenamiento de hilo-local que se utilizó para proporcionar un mecanismo de caché para `getcpu()`. El uso de la caché podría acelerar `getcpu()` llamadas, a costa de que hubiera una posibilidad muy pequeña de que la información devuelta estuviera fuera de fecha.

## Notas

Linux hace un mejor esfuerzo para hacer esta llamada lo más rápido posible. (En algunas arquitecturas, esto se hace a través de una implementación en la `vdso(7)`.) La intención de `getcpu()` es permitir que los programas hagan optimizaciones con datos per-`CPU` o para la optimización `NUMA`.

## Véase también

`mbind(2)`, `sched_setaffinity(2)`, `set_mempolicy(2)`, `sched_getcpu(3)`, `cpuset(7)`, `vdso(7)`
