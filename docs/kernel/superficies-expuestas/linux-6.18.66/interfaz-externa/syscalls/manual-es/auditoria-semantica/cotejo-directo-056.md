# CD-20261220-056 — Espera sobre un vector de futex

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-056.json) · [Base](https://github.com/DeRootty/maGNUx/commit/ca213582ab025fcfe5b53c31e7310e2aecb61221)

20-12-2026. Se incorpora una página. El acumulado alcanza 435 de 501 (86,83 %). Quedan 66 pendientes.

## CD-20261220-056-01 — [futex_waitv(2)](../futex_waitv.md) · [Original roff](../original/futex_waitv.2)

El borrador perdía la relación entre el plazo absoluto y clockid y no explicaba con claridad qué indica el índice devuelto. Se precisaron la espera sobre el vector, el redondeo del plazo, los indicadores globales y por entrada, la palabra NUMA y la alineación. Una nota explica por qué se usa val donde el original escribe value en una entrada de EINVAL.

Se cotejaron 10 apartados, 6 bloques literales y 17 entradas de error. Se conserva el historial de las dos correcciones parciales anteriores.

### Pruebas independientes en Linux 6.18.64

Un programa de prueba utilizó dos palabras privadas de 32 bits con valor inicial y esperado 1, reloj `CLOCK_MONOTONIC` y plazo absoluto de un segundo salvo indicación contraria.

| Variación | Resultado observado |
| --- | --- |
| Valor esperado 0 en la segunda entrada | −1, EAGAIN |
| Plazo vencido un segundo antes | −1, ETIMEDOUT |
| Número de entradas igual a 0 | −1, EINVAL |
| Argumento global flags igual a 1 | −1, EINVAL |
| Campo __reserved de la segunda entrada igual a 1 | −1, EINVAL |
| Otro hilo ejecuta FUTEX_WAKE_PRIVATE sobre la segunda palabra | Índice 1 |

GCC 14.2.0 no encontró `<stdcountof.h>` al comprobar el ejemplo del manual. En una copia temporal se sustituyó únicamente esa inclusión por `#define countof(a) (sizeof(a)/sizeof((a)[0]))`. La variante compiló, mostró resultados y terminó con un error de tiempo de espera al transcurrir un segundo sin resultados nuevos. El bloque publicado se conserva íntegro.

Los 55 manifiestos anteriores contienen 434 páginas distintas. Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
