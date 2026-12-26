# CD-20261220-055 — Sincronización mediante futex

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-055.json) · [Base](https://github.com/DeRootty/maGNUx/commit/0a700abc55aeee7ba3a5315f007335dd1ffcecf4)

20-12-2026. Se incorpora una página. El acumulado alcanza 434 de 501 (86,63 %). Quedan 67 pendientes.

## CD-20261220-055-01 — [futex(2)](../futex.md) · [Original roff](../original/futex.2)

El borrador traducía «waiters» como «camareros», confundía la ausencia de contención con un caso no deseado y atribuía a la dirección un tamaño de cuatro bytes en vez de exigir su alineación. Se aclararon la comparación y el bloqueo atómicos, la herencia transitiva de prioridad, la propiedad del cerrojo, el traslado de hilos entre colas y la recuperación tras la muerte del propietario.

Se cotejaron 10 apartados, 4 subapartados y 5 bloques literales. Se comprobó el orden de las 14 operaciones y las 6 entradas de error.

### Discrepancia del original y pruebas locales

El original incluye `FUTEX_WAIT` entre las operaciones compatibles con `FUTEX_CLOCK_REALTIME` desde Linux 4.5 y lo omite en las excepciones de `ENOSYS`. La traducción mantiene ambas listas y señala la discrepancia.

En el entorno Linux 6.18.64 se probó una palabra de 32 bits con valor 1, valor esperado 0, tiempo de espera cero y máscara `FUTEX_BITSET_MATCH_ANY`. Las tres llamadas devolvieron −1.

| Operación | errno |
| --- | --- |
| `FUTEX_WAIT` | `EAGAIN` |
| `FUTEX_WAIT \| FUTEX_CLOCK_REALTIME` | `ENOSYS` |
| `FUTEX_WAIT_BITSET \| FUTEX_CLOCK_REALTIME` | `EAGAIN` |

El ejemplo original, compilado con GCC, produjo la alternancia esperada entre padre e hijo con 5 y 100 iteraciones por proceso. Estas pruebas no cubren la herencia de prioridad.

Los 54 manifiestos anteriores contienen 433 páginas distintas. Se conservaron el original, la autoría y el permiso de redistribución. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
