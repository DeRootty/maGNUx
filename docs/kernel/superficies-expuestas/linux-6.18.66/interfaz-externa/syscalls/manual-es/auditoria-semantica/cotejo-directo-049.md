# CD-20261220-049 — Resolución, lectura y ajuste de los relojes

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-049.json) · [Base](https://github.com/DeRootty/maGNUx/commit/39e0aea8a0bc3e71533fd621270a7c47d637fd1f)

20-12-2026. Se incorpora una página. El acumulado alcanza 426 de 501 (85,03 %). Quedan 75 pendientes.

## CD-20261220-049-01 — [clock_getres(2)](../clock_getres.md) · [Original roff](../original/clock_getres.2)

La traducción calificaba de «no estables» los relojes de CPU que Linux no permite ajustar, convertía los privilegios en «premios» y truncaba la garantía sobre lecturas monotónicas iguales. El desfase futuro de TAI aparecía como una certeza. Se distinguieron resolución, ajuste y estabilidad, la inclusión del tiempo de suspensión, las esperas relativas y absolutas, y el carácter condicional del desfase de TAI. Se revisaron las cuatro causas de EINVAL, los límites de time_t, los relojes dinámicos, la seguridad entre hilos y las notas históricas sobre SMP.

Se cotejaron los 12 apartados y los 7 bloques literales. Se conservaron el código, su aviso de licencia y la salida de ejemplo. En Linux 6.18.64 se compiló el ejemplo con GCC (-std=gnu2x -Wall -Wextra) y se ejecutó con y sin argumento. Las dos ejecuciones mostraron cuatro relojes y solo la primera imprimió las resoluciones. No se modificó ningún reloj.

Los 48 manifiestos anteriores contienen 425 páginas distintas. Ninguna se repite en este lote. Se conservaron los originales roff con sus comentarios, las atribuciones, las licencias y el historial de correcciones. El manifiesto recoge las secciones, los identificadores de blob de Git y las huellas SHA-256 del original, del borrador y de la traducción revisada. Quedan pendientes la revisión humana y la comprobación en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
