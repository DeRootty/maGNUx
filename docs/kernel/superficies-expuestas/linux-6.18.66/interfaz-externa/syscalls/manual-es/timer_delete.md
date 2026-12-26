# timer_delete(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/timer_delete.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques de código del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/timer_delete.2`; SHA-256 `066ccd18e290fac347c02ed22ebe6026ab49f2dabe0231ca404821d541d1463f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`timer_delete` - eliminar un temporizador `POSIX` por proceso

## Biblioteca

Biblioteca en tiempo real (`librt`, `-lrt`)

## Sinopsis

```
#include <time.h>
```

```
int timer_delete(timer_t timerid);
```

Requisitos de macros de prueba de características para glibc (ver `feature_test_macros(7)`):

`timer_delete()`:

```


    _POSIX_C_SOURCE >= 199309L
```

## Descripción

`timer_delete()` elimina el temporizador cuyo ID se da en `timerid`. Si el temporizador está armado (activo) en el momento de la llamada, se desarma antes de eliminarlo. No está especificado qué ocurre con las señales pendientes generadas por el temporizador eliminado.

## Valor de retorno

Si tiene éxito, `timer_delete()` devuelve 0. Si falla, devuelve -1 y establece `errno` para indicar el error.

## Errores

`EINVAL`

: `timerid` no es un ID de temporizador válido.

## Estándares

`POSIX.1`-2024.

## Historia

Linux 2.6. `POSIX.1`-2001.

## Véase también

`clock_gettime(2)`, `timer_create(2)`, `timer_getoverrun(2)`, `timer_settime(2)`, `time(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
