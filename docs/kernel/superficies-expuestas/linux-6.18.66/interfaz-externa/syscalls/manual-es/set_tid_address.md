# set_tid_address(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/set_tid_address.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2004, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/set_tid_address.2`; SHA-256 `a011f942ea15cd0562c7282efeb9c14d6ad6a44155eb86ebc7ff4730ddba84ff`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`set_tid_address` - marcador de posición para la identificación de hilo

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

`Note`: glibc no proporciona envoltura para `set_tid_address()`, necesitando el uso de `syscall(2)`.

## Descripción

Para cada hilo, el núcleo mantiene dos atributos (addresses) llamados `set_child_tid` y `clear_child_tid`. Estos dos atributos contienen el valor `NULL` por defecto.

`set_child_tid`

: Si se inicia un hilo utilizando `clone(2)` con el indicador `CLONE_CHILD_SETTID`, `set_child_tid` se fija en el valor pasado en el argumento `ctid` de esa llamada al sistema.

: Cuando se establece `set_child_tid`, lo primero que hace el nuevo hilo es escribir su ID de hilo en esta dirección.

`clear_child_tid`

: Si se inicia un hilo utilizando `clone(2)` con el indicador `CLONE_CHILD_CLEARTID`, `clear_child_tid` se fija en el valor pasado en el argumento `ctid` de esa llamada al sistema.

El sistema llama a `set_tid_address()` establece el valor `clear_child_tid` para el hilo invocante a `tidptr`.

Cuando un hilo cuyo `clear_child_tid` no es `NULL` termina, entonces, si el hilo está compartiendo la memoria con otros hilos, entonces 0 se escribe en la dirección especificada en `clear_child_tid` y el kernel realiza la siguiente operación:

```
futex(clear_child_tid, FUTEX_WAKE, 1, NULL, NULL, 0);
```

El efecto de esta operación es despertar un único hilo que está realizando una futex esperar en la ubicación de la memoria. Se ignoran los errores de la operación de vela futex.

## Valor de retorno

`set_tid_address()` siempre devuelve el ID de hilo del callador.

## Errores

`set_tid_address()` siempre tiene éxito.

## Estándares

Linux.

## Historia

Linux 2.5.48.

Los detalles que se proporcionan aquí son válidos desde Linux 2.5.49.

## Véase también

`clone(2)`, `futex(2)`, `gettid(2)`
