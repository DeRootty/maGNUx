# CD-20261220-066 — Barreras de memoria entre hilos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-066.json) · [Base](https://github.com/DeRootty/maGNUx/commit/fd9d142b7c8d666aa0e0d5c079977da66a467cd1)

20-12-2026. Se incorpora una página. El acumulado alcanza 445 de 501 (88,82 %). Quedan 56 pendientes.

## CD-20261220-066-01 — [membarrier(2)](../membarrier.md) · [Original roff](../original/membarrier.2)

El borrador omitía el reinicio de las secciones críticas rseq y traducía las barreras correspondientes como «barreras de juego» y las escrituras como «tiendas». Se restituye el reinicio de las secciones críticas y se precisa el alcance de cada comando. El registro global acelerado identifica a los receptores. El emisor puede usar ese comando sin registrarse. Las variantes privadas aceleradas requieren registro previo para su uso.

Se cotejaron 10 apartados, 11 entradas de comandos y 3 errores. Los 6 bloques literales se conservaron íntegros. Se corrigió la cabecera de la tabla de ordenación y se verificaron las 9 celdas O/X contra el original.

### Pruebas en Linux 6.18.64, x86_64

Los dos ejemplos se compilaron con GCC y las opciones `-Wall -Werror`. Ambos terminaron con código 0. Los dos llaman a las rutas desde un mismo hilo y el segundo no comprueba el retorno de la barrera global. El resultado no demuestra la ordenación entre hilos.

Otra prueba en C usó `syscall(SYS_membarrier, cmd, flags, cpu_id)` en el orden indicado. Se omite el prefijo `MEMBARRIER_CMD_` de los comandos. Se pasó 0 como CPU salvo en la última fila, donde se usó la CPU obtenida con `sched_getcpu()`.

| Comando | flags | Retorno | Error |
| --- | --- | --- | --- |
| QUERY | 0 | 1023 | — |
| QUERY | 1 | -1 | EINVAL |
| PRIVATE_EXPEDITED | 0 | -1 | EPERM |
| REGISTER_PRIVATE_EXPEDITED | 0 | 0 | — |
| PRIVATE_EXPEDITED | 0 | 0 | — |
| REGISTER_PRIVATE_EXPEDITED_RSEQ | 0 | 0 | — |
| PRIVATE_EXPEDITED_RSEQ | 0 | 0 | — |
| PRIVATE_EXPEDITED_RSEQ | MEMBARRIER_CMD_FLAG_CPU | 0 | — |

### Discrepancias del original

La afirmación sobre un retorno constante hasta el reinicio con `flags = 0` requiere cautela. Los mismos argumentos de PRIVATE_EXPEDITED dieron resultados distintos al cambiar el estado de registro. Además, la entrada EINVAL generaliza el rechazo de valores de flags distintos de cero. La descripción de RSEQ admite explícitamente el indicador de CPU y la prueba confirmó que se aceptó. La llamada exitosa no demuestra que se reiniciara una sección crítica activa.

Se conservaron el original, la autoría y la licencia. Las dos advertencias se identifican como notas de cotejo en la traducción. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
