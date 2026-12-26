# CD-20261220-052 — Reserva, liberación y desplazamiento de intervalos de archivo

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-052.json) · [Base](https://github.com/DeRootty/maGNUx/commit/c5e5a2529d1ea12dcba2e79f9be6e847002fb66c)

20-12-2026. Se incorpora una página. El acumulado alcanza 430 de 501 (85,83 %). Quedan 71 pendientes.

## CD-20261220-052-01 — [fallocate(2)](../fallocate.md) · [Original roff](../original/fallocate.2)

La traducción confundía liberar con localizar espacio, perdía el OR obligatorio con FALLOC_FL_KEEP_SIZE y truncaba la reducción del tamaño al eliminar un intervalo. Extendía a todo el archivo la garantía sobre los metadatos de las escrituras posteriores a FALLOC_FL_WRITE_ZEROES. Se distinguieron reserva, liberación, eliminación, puesta a cero lógica, escritura física de ceros e inserción. Se cotejaron los límites relativos al final del archivo, la granularidad y los indicadores incompatibles. Se conserva len en la segunda entrada EFBIG porque así figura en el roff, aunque la sinopsis llama size al argumento.

Se cotejaron los 9 apartados y los 2 bloques literales. En Linux 6.18.64 se usaron archivos temporales independientes de tres bloques de 4096 bytes. Se comprobaron contenido y longitud tras reservar, conservar el tamaño, abrir un hueco, poner a cero, eliminar e insertar. Se obtuvo EINVAL al eliminar un intervalo que alcanzaba el final, insertar justo al final o indicar tamaño cero. Estas pruebas no verifican la escritura física de ceros ni la privatización de extensiones compartidas.

Los 51 manifiestos anteriores contienen 429 páginas distintas. Ninguna se repite en este lote. Se conservaron los originales roff con sus comentarios, las atribuciones, las licencias y el historial de correcciones. El manifiesto recoge las secciones, los identificadores de blob de Git y las huellas SHA-256 del original, del borrador y de la traducción revisada. Quedan pendientes la revisión humana y la comprobación en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
