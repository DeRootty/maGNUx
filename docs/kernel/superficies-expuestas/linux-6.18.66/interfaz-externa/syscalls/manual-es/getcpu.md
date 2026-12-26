# getcpu(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getcpu.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques de código del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Andi Kleen <ak@muc.de>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-1-para](licencias/Linux-man-pages-1-para.txt)

Fuente exacta: `man/man2/getcpu.2`; SHA-256 `1ba5c961f595f6e28f7735215c0eb52812a5b46780ae1fb910b220a9467a3f8a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`getcpu` - determinar la CPU y el nodo NUMA en los que se ejecuta el hilo invocante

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

La llamada al sistema `getcpu()` identifica el procesador y el nodo en los que se está ejecutando el hilo o proceso invocante y escribe sus identificadores en los enteros apuntados por los argumentos `cpu` y `node`. El procesador se identifica mediante un entero pequeño y único; el nodo NUMA, mediante otro identificador pequeño y único. Si `cpu` o `node` es `NULL`, no se escribe nada mediante el puntero correspondiente.

La información almacenada en `cpu` solo está garantizada como actual en el momento de la llamada: a menos que se haya fijado la afinidad de CPU mediante `sched_setaffinity(2)`, el kernel podría cambiar de CPU en cualquier momento. (Normalmente esto no ocurre porque el planificador intenta minimizar los movimientos entre CPU para mantener útiles sus cachés, pero es posible.) El invocante debe tener en cuenta que la información devuelta en `cpu` y `node` puede haber dejado de estar actualizada cuando retorna la llamada.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Los argumentos apuntan fuera del espacio de direcciones del proceso invocante.

## Estándares

Linux.

## Historia

Linux 2.6.19 (x86-64 e i386), glibc 2.29.

### Diferencias entre la biblioteca C y el kernel

La llamada al sistema del núcleo tiene un tercer argumento:

```
int getcpu(unsigned int *cpu, unsigned int *node,
           struct getcpu_cache *tcache);
```

El argumento `tcache` no se utiliza desde Linux 2.6.24; al invocar directamente la llamada al sistema debe especificarse como `NULL`, salvo que se requiera portabilidad a Linux 2.6.23 o anteriores.

En Linux 2.6.23 y anteriores, si `tcache` no era `NULL`, especificaba un puntero a un búfer asignado por el invocante en almacenamiento local al hilo, utilizado como caché de `getcpu()`. El uso de la caché podía acelerar las llamadas a `getcpu()`, a costa de una posibilidad muy pequeña de que la información devuelta no estuviera actualizada. Se consideró que el mecanismo de caché ocasionaba problemas al migrar hilos entre CPU; por ello, ahora se ignora ese argumento.

## Notas

Linux procura que esta llamada sea lo más rápida posible. (En algunas arquitecturas, esto se hace a través de una implementación en la `vdso(7)`.) La intención de `getcpu()` es permitir que los programas realicen optimizaciones con datos específicos de cada CPU o para optimización NUMA.

## Véase también

`mbind(2)`, `sched_setaffinity(2)`, `set_mempolicy(2)`, `sched_getcpu(3)`, `cpuset(7)`, `vdso(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
