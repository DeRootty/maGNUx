# CD-20261220-057 — Límites de recursos de los procesos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-057.json) · [Base](https://github.com/DeRootty/maGNUx/commit/4e6f0960a9ef582fab09dbd2cea56bee20837281)

20-12-2026. Se incorpora una página. El acumulado alcanza 436 de 501 (87,03 %). Quedan 65 pendientes.

## CD-20261220-057-01 — [getrlimit(2)](../getrlimit.md) · [Original roff](../original/getrlimit.2)

El borrador mezclaba los identificadores de usuario y grupo en la comprobación de permisos de prlimit(), omitía la dirección del redondeo de límites de memoria y confundía las señales encoladas con consultas. Se separaron los requisitos de capacidad y de coincidencia de credenciales. Se aclararon los límites blando y duro, el cómputo de memoria y tiempo de CPU, la seguridad multihilo y las diferencias entre la biblioteca de C y la ABI del núcleo.

Se cotejaron 13 apartados, 3 subapartados, 16 recursos y 6 entradas de error. Se conservaron los 10 bloques literales, incluidas las dos fórmulas de RLIMIT_MSGQUEUE y el ejemplo. Se mantiene el historial de las dos correcciones parciales anteriores.

### Pruebas del ejemplo en Linux 6.18.64

Se compiló el ejemplo original con GCC y se ejecutó tres veces en procesos independientes. Cada ejecución utilizó PID 0 para operar sobre su propio límite de CPU. Se comprobó que los límites del proceso padre permanecieran intactos tras cada prueba.

| Argumentos | Resultado observado |
| --- | --- |
| `0` | Consulta sin cambios. El programa mostró −1 para ambos límites, sin límite finito. |
| `0 5 10` | La segunda consulta mostró 5 segundos de límite blando y 10 de límite duro. |
| `0 10 5` | La llamada rechazó el límite blando superior al duro con «Invalid argument». |

No se probaron los permisos sobre otros procesos ni la entrega de señales por agotamiento de CPU. Los 56 manifiestos anteriores contienen 435 páginas distintas. Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
