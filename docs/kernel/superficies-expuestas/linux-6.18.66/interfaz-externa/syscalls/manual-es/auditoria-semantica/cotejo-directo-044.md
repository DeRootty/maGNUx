# CD-20261219-044 — Copia de intervalos y contextos de montaje

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-044.json) · [Base](https://github.com/DeRootty/maGNUx/commit/7f590a9786985dedfc12f00bc3de8b3bb1964688)

19-12-2026. Se incorporan 2 páginas. El acumulado alcanza 420 de 501 (83,83 %). Quedan 81 pendientes.

## CD-20261219-044-01 — [copy_file_range(2)](../copy_file_range.md) · [Original roff](../original/copy_file_range.2)

La traducción confundía la copia dentro del núcleo con un canal y traducía reflinks como «parpadeos». Se aclararon las posiciones de lectura y escritura, los límites de EFBIG, las condiciones de EXDEV, los archivos dispersos y la alternativa de glibc.

Se cotejaron los 13 apartados y los 3 bloques literales.

## CD-20261219-044-02 — [fsopen(2)](../fsopen.md) · [Original roff](../original/fsopen.2)

Se confundía el cierre al ejecutar un programa con el acceso a una página web y un recurso NFS con una cuota. Se diferenciaron los descriptores de contexto y montaje, el efecto de FD_CLOEXEC y la pérdida del mensaje con EMSGSIZE. Una nota señala el punto y coma ausente en la línea de iversion del original sin alterar el bloque.

Se cotejaron los 11 apartados y los 5 bloques literales.

Se contrastaron los cuatro ejemplos con el roff tras normalizar escapes y espacios. En Linux 6.18.64 se compiló con GCC el ejemplo de `copy_file_range(2)` y se verificó la igualdad byte a byte del origen y el destino para archivos de 0 y 1 048 832 bytes. No se ejecutaron montajes.

Se conservaron los originales, comentarios, atribuciones y licencias. Los 43 manifiestos anteriores contienen 418 páginas distintas y ninguna coincide con este lote. Quedan pendientes la revisión humana y las pruebas de ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
