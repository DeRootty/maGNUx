# CD-20261220-068 — Bloqueo de memoria y residencia en RAM

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-068.json) · [Base](https://github.com/DeRootty/maGNUx/commit/17ce8c916dd8be52e49ebbb86c5c9f6c838827db)

20-12-2026. Se incorpora una página. El acumulado alcanza 447 de 501 (89,22 %). Quedan 54 pendientes.

## CD-20261220-068-01 — [mlock(2)](../mlock.md) · [Original roff](../original/mlock.2)

El borrador confundía el bloqueo de páginas con su cierre y la carga al resolver un fallo de página con el fallo de una llamada. Tampoco precisaba la dirección del redondeo de addr. Se distinguen el bloqueo inmediato y el diferido, el redondeo hacia abajo y los efectos de los intervalos solapados. Se precisan los límites, la herencia y las precauciones para procesos en tiempo real.

Se cotejaron 12 apartados y se conservaron los bloques literales (3).

Se comprobaron los cuatro subapartados y el orden de las 25 entradas del original, entre ellas los cuatro indicadores y las once entradas de error.

### Prueba en Linux 6.18.64, x86_64

Un programa en C compilado con GCC y `-Wall -Werror` reservó tres páginas anónimas privadas de 4096 bytes cada una, con MADV_NOHUGEPAGE. Se consultó la residencia con mincore() y el bloqueo contabilizado en /proc/self/status mediante VmLck. Las páginas se numeran del 1 al 3.

| Operación | Páginas residentes | VmLck |
| --- | --- | --- |
| Escribir en la primera página | 1 | 0 KiB |
| Aplicar mlock2() con MLOCK_ONFAULT a las tres | 1 | 12 KiB |
| Escribir en la tercera | 1 y 3 | 12 KiB |
| Desbloquear todo y aplicar mlock() a dos bytes a caballo entre las páginas 1 y 2 | 1, 2 y 3 | 8 KiB |

El contador incluyó el intervalo completo desde que quedó marcado para bloqueo diferido. Por sí solo no permite determinar qué páginas están ya en RAM. La tercera página seguía residente cuando solo las dos primeras estaban bloqueadas.

Al bloquear después las páginas 2 y 3, VmLck subió a 12 KiB. Un único munlock() de la página 2 lo redujo a 8 KiB, aunque dos solicitudes de bloqueo habían incluido esa página. Tras fork(), el hijo observó 0 KiB y el padre conservó 8 KiB. Al desmapear la región, el padre volvió a 0 KiB. Por último, mlockall(MCL_ONFAULT) sin MCL_CURRENT ni MCL_FUTURE devolvió -1 con EINVAL.

Estas comprobaciones no midieron latencias de tiempo real ni forzaron el intercambio de páginas.

Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
