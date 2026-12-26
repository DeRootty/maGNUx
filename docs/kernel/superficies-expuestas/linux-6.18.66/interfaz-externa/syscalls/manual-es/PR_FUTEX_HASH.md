# PR_FUTEX_HASH(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_FUTEX_HASH.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_FUTEX_HASH.2const`; SHA-256 `09841a3e0b2738097978a455499bd15172c44a713244dc081cff71635aa65bc2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_FUTEX_HASH` - configurar la tabla hash privada de futex

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_FUTEX_HASH, unsigned long op, ...);
```

## Descripción

Configura los atributos del hash subyacente utilizado por la familia de operaciones `futex(2)`. El kernel Linux emplea un hash para distribuir solicitudes `futex(2)` no relacionadas entre distintas estructuras de datos a fin de reducir la contención de bloqueos. Son solicitudes no relacionadas las que usan palabras futex diferentes. La estructura de datos contiene la representación de la operación en el kernel y lleva el registro de los usuarios actuales encolados y en espera de ser despertados. También sincroniza a quienes esperan con quienes los despiertan. El tamaño del hash global se determina al arrancar en función del número de CPU del sistema. Por una colisión de hash, dos solicitudes `futex(2)` independientes pueden compartir la misma entrada (bucket) del hash. Esto puede causar retrasos de la operación `futex(2)` por la contención del bloqueo al acceder a la estructura de datos. Estos retrasos pueden plantear problemas en sistemas de tiempo real, ya que procesos arbitrarios pueden compartir bloqueos del kernel y no es determinista qué proceso estará implicado.

Linux 6.17 implementa un hash privado para todo el proceso utilizado por todas las operaciones `futex(2)` que especifican `FUTEX_PRIVATE_FLAG` como parte de la operación. Sin configuración, el kernel asigna 16 entradas de hash una vez creado el primer hilo. Si el proceso continúa creando hilos, el kernel intenta redimensionar el hash privado según el número de hilos y CPU disponibles. El kernel solo aumentará su tamaño y se asegurará de que no supere el tamaño del hash global.

El usuario puede configurar el tamaño de la tabla hash privada, lo que también deshabilita el redimensionamiento automático que realiza el kernel.

El valor de `op` es una de las siguientes opciones.

`PR_FUTEX_HASH_GET_SLOTS`

`PR_FUTEX_HASH_SET_SLOTS`

## Valor de retorno

En caso de éxito, estas llamadas devuelven un valor no negativo. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Estándares

Linux.

## Historia

Linux 6.17.

## Véase también

`prctl(2)`, `futex(2)`, `PR_FUTEX_HASH_GET_SLOTS(2const)`, `PR_FUTEX_HASH_SET_SLOTS(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
