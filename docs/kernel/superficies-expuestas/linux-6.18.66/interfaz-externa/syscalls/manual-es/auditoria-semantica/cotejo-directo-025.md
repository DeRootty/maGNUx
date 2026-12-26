# CD-20261218-025 — Almacenamiento local de hilo, estado de arquitectura, hora y temporizadores

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-025.json) · [Base](https://github.com/DeRootty/maGNUx/commit/1888d1dcea0a98bc579e6ee17cf01c9941ac4f5c)

18-12-2026. Se incorporan 4 páginas nuevas. El acumulado alcanza 362 de 501 (72,26 %). Quedan 139 pendientes.

Se cotejaron los apartados completos de Linux man-pages 6.20 directamente en roff con las traducciones, incluidos prototipos, valores, errores, referencias y tablas. Se conservaron los bloques literales y las licencias. Se verificaron los SHA-256 y blobs de las fuentes y versiones previas del lote y se cruzaron los nombres con los veinticuatro manifiestos anteriores. No se ejecutó mandoc. Quedan pendientes la revisión humana y las pruebas de ejecución.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-025-01 | [set_thread_area](../set_thread_area.md) · [roff](../original/set_thread_area.2) | El texto confundía una entrada libre con una gratuita y deformaba los bits de relleno y la excepción de MIPS. | Se recuperan la selección con -1, los retornos por arquitectura y las condiciones históricas de borrado de una entrada TLS. | 11 / 10 |
| CD-20261218-025-02 | [arch_prctl](../arch_prctl.md) · [roff](../original/arch_prctl.2) | Se perdía la notación de puntero y se confundían los cambios de contexto con cambios de texto y una dirección sin mapear con una sin editar. | Se distinguen el valor y el puntero, la consulta directa de CPUID, la herencia y las interferencias entre entradas TLS. | 9 / 2 |
| CD-20261218-025-03 | [gettimeofday](../gettimeofday.md) · [roff](../original/gettimeofday.2) | El texto deformaba los tipos de las estructuras y el ajuste inicial del reloj. La notación del intervalo de microsegundos era ambigua. | Se precisan las condiciones tras el arranque, el límite de microsegundos y las diferencias entre el núcleo, glibc, musl y bionic. | 11 / 6 |
| CD-20261218-025-04 | [getitimer](../getitimer.md) · [roff](../original/getitimer.2) | Se perdía que basta un campo no nulo para activar el temporizador y se confundía un solo disparo con una instantánea. | Se diferencian inactividad y vencimiento único, el efecto de NULL según el sistema, las señales y los límites históricos. | 12 / 5 |

## Reservas sobre la fuente

En set_thread_area se señala que el original agrupa m68k, MIPS y C-SKY al explicar la recuperación del puntero, aunque solo enumera get_thread_area para m68k y x86. En arch_prctl se conserva el retorno específico de ARCH_GET_CPUID junto a la regla general. También se mantienen las menciones a x86 y x86-64 de la descripción y el alcance más restringido de las notas, sin resolver la diferencia por inferencia.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
