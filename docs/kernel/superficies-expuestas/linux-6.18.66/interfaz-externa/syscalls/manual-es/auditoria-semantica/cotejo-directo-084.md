# CD-20261221-084 — Multiplexación síncrona de E/S

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-084.json) · [Base](https://github.com/DeRootty/maGNUx/commit/dcfe081dbabea95f4601c6bb01986384cf4332b9)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 466 de 501 (93,01 %). Quedan 35 pendientes. Se reserva la página extensa seccomp(2) para cotejo dedicado, sin contabilizarla.

## CD-20261221-084-01 — [select(2)](../select.md) · [Original roff](../original/select.2)

El borrador deformaba las macros de prueba de características, el vaciado de conjuntos y la semántica de disponibilidad de lectura y escritura; confundía el sondeo y la captura de señales, las estructuras timeval y timespec, el argumento de entrada/salida y la dirección de las notificaciones. Desfiguraba también la condición de carrera, la ABI de pselect6 y las diferencias en el argumento timeout.

Se restituyeron la advertencia y el límite de FD_SETSIZE, los cuatro macros, las cinco entradas de argumentos, las tres condiciones de fin de espera, las tres diferencias select/pselect y la equivalencia atómica de la máscara de señales, los valores de retorno y las cinco entradas de error. Se cotejaron la técnica self-pipe, la emulación de usleep, la correspondencia de eventos, los resultados no especificados en aplicaciones multihilo, la ABI cruda pselect6 y el envoltorio de glibc. Se restauró la descripción de los seis párrafos de BUGS y las referencias. Se mantuvo la grafía pselect() cuando el original designa así la llamada al sistema, sin sustituirla unilateralmente por pselect6(). Se conservaron los doce bloques literales (incluido el programa de ejemplo), el roff original y los comentarios históricos.

Se cotejaron los trece apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `EXAMPLES`, `SEE ALSO`), las once subsecciones y los doce bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `3b5dff0c054dd716b057b2653cf0ca43e687d0f3` | `df79b108d6d8d02b36a2eea013f73f1488f5c7efb20ed2d682c687ea91041673` |
| Traducción anterior | `c9a00047d76f528e4a8bd1e35da694c82cade867` | `4fe09a6f6f8534273d8ee24560325560dce6b7059c13483040ceff8c6916eabf` |
| Traducción revisada | `ce54eb971c59603aa1faedd9d5c7e767fc38dc33` | `48bb0b8f613b56eb113be6fbf3b20c1b0b7f57beaf422f69f5918ae29c5a2384` |

Se contrastaron los 82 manifiestos anteriores y el nuevo manifiesto 083, publicado en la base de este lote: sus 465 entradas corresponden a páginas únicas y ninguna corresponde a select(2). Se conservaron los originales roff, autoría, licencia y comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
