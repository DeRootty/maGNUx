# set_tid_address(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/set_tid_address.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2004, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/set_tid_address.2`; SHA-256 `a011f942ea15cd0562c7282efeb9c14d6ad6a44155eb86ebc7ff4730ddba84ff`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`set_tid_address` — establecer el puntero al identificador de hilo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
pid_t syscall(SYS_set_tid_address, int *tidptr);
```

Nota: glibc no proporciona una función envoltorio para `set_tid_address()`, por lo que es necesario utilizar `syscall(2)`.

## Descripción

Para cada hilo, el núcleo mantiene dos atributos (direcciones) llamados `set_child_tid` y `clear_child_tid`. Estos dos atributos contienen el valor `NULL` por defecto.

`set_child_tid`

: Si se inicia un hilo utilizando `clone(2)` con el indicador `CLONE_CHILD_SETTID`, `set_child_tid` se fija en el valor pasado en el argumento `ctid` de esa llamada al sistema.

: Cuando se establece `set_child_tid`, lo primero que hace el nuevo hilo es escribir su ID de hilo en esta dirección.

`clear_child_tid`

: Si se inicia un hilo utilizando `clone(2)` con el indicador `CLONE_CHILD_CLEARTID`, `clear_child_tid` se fija en el valor pasado en el argumento `ctid` de esa llamada al sistema.

La llamada al sistema `set_tid_address()` establece el valor de `clear_child_tid` del hilo invocante en `tidptr`.

Cuando termina un hilo cuyo `clear_child_tid` no es `NULL`, si comparte memoria con otros hilos, se escribe 0 en la dirección indicada por `clear_child_tid` y el kernel realiza la siguiente operación:

```
futex(clear_child_tid, FUTEX_WAKE, 1, NULL, NULL, 0);
```

Esta operación despierta un único hilo que está esperando mediante un futex sobre esa posición de memoria. Se ignoran los errores de la operación de despertar el futex.

## Valor de retorno

`set_tid_address()` siempre devuelve el identificador de hilo del invocante.

## Errores

`set_tid_address()` siempre tiene éxito.

## Estándares

Linux.

## Historia

Linux 2.5.48.

Los detalles que se proporcionan aquí son válidos desde Linux 2.5.49.

## Véase también

`clone(2)`, `futex(2)`, `gettid(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
