# CD-20261220-064 — Gestión de páginas de memoria

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-064.json) · [Base](https://github.com/DeRootty/maGNUx/commit/d2003fe3b567a1d5f7c0095087d70b2776122d6f)

20-12-2026. Se incorpora una página. El acumulado alcanza 443 de 501 (88,42 %). Quedan 58 pendientes.

## CD-20261220-064-01 — [madvise(2)](../madvise.md) · [Original roff](../original/madvise.2)

El borrador truncaba MADV_SOFT_OFFLINE y MADV_FREE, omitía la condición de mapeo anónimo privado para el llenado con ceros en MADV_DONTNEED y confundía la herencia de guardas tras fork con un «tenedor». Se recuperan la conservación de datos al cambiar de marco físico, la cancelación de la liberación al escribir y las reglas de herencia. Se precisan también la consolidación de THP, la preparación de las tablas de páginas y los errores con efectos parciales.

Se cotejaron 10 apartados, 3 subapartados y 3 bloques literales. Se verificó el orden de las 26 indicaciones y las 21 entradas de error.

### Discrepancia en el original

La descripción admite Huge TLB con MADV_DONTNEED desde Linux 5.18 y exige alineación al tamaño de página enorme. La entrada EINVAL sigue enumerando Huge TLB como motivo de rechazo para MADV_DONTNEED o MADV_REMOVE. Se conservan ambos pasajes. Queda por contrastar este caso con Linux 6.18.66.

### Pruebas independientes en Linux 6.18.64

Un programa en C compilado con GCC reservó dos páginas anónimas privadas de 4096 bytes cada una y las llenó con el valor 42. MADV_DONTNEED con la dirección inicial desplazada un byte falló con EINVAL. Con dirección alineada y longitud de un byte, toda la primera página pasó a leerse como ceros y la segunda mantuvo el valor 42.

Tras aplicar MADV_WIPEONFORK a la segunda página, el primer hijo leyó ceros. Tras MADV_KEEPONFORK, un segundo hijo leyó 42. El padre conservó el valor 42 en ambos casos. Se comprobaron todos los bytes y los estados de salida de ambos hijos. Estas pruebas no cubren Huge TLB.

Los 63 manifiestos anteriores contienen 442 páginas distintas. Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
