# CD-20261219-043 — Cuotas de disco y descriptores de archivo

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-043.json) · [Base](https://github.com/DeRootty/maGNUx/commit/05d98312798e8b6e70673ad2ca02aecebc6c3b55)

19-12-2026. Se incorporan 2 páginas. El acumulado alcanza 418 de 501 (83,43 %). Quedan 83 pendientes.

## CD-20261219-043-01 — [quotactl(2)](../quotactl.md) · [Original roff](../original/quotactl.2)

Se omitía la duración predeterminada del periodo de gracia y se deformaban la macro QCMD y el nombre de bcachefs. Se restituyó el plazo de una semana y se precisaron los límites, las variantes de la llamada y los nombres alternativos de XFS.

Se cotejaron los 10 apartados y los 4 bloques literales.

## CD-20261219-043-02 — [fcntl(2)](../fcntl.md) · [Original roff](../original/fcntl.2)

Se traducía un mapeo en memoria como una grabación y los bloqueos OFD como cierres. Se corrigió la causa de EAGAIN y se distinguieron los bloqueos consultivos de registros y los asociados a la descripción de archivo abierto.

Se cotejaron los 10 apartados y los 2 bloques literales.

Se comprobó el orden de las 19 operaciones de `quotactl(2)` y las 31 de `fcntl(2)` frente a las referencias `2const` del original.

Se conservaron los originales, comentarios, atribuciones y licencias. Los 42 manifiestos anteriores contienen 416 páginas distintas y ninguna coincide con este lote. Quedan pendientes la revisión humana y las pruebas de ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
