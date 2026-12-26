# CD-20261220-054 — Configuración de sistemas de archivos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-054.json) · [Base](https://github.com/DeRootty/maGNUx/commit/28faedf140f6b05084d6c9e9633d30814288f17c)

20-12-2026. Se incorpora una página. El acumulado alcanza 433 de 501 (86,43 %). Quedan 68 pendientes.

## CD-20261220-054-01 — [fsconfig(2)](../fsconfig.md) · [Original roff](../original/fsconfig.2)

El borrador invertía el sentido de «unintuitive», dejaba incompleta la explicación de las rutas vacías y dificultaba entender cuándo se reutiliza una instancia y qué parámetros se ignoran. Se aclararon las órdenes de creación y reconfiguración, las excepciones para ro y rw, los efectos sobre montajes compartidos y la interpretación de aux. Se restituyó la referencia al código fuente del núcleo y se corrigió la advertencia sobre los tipos admitidos por cada controlador.

Se cotejaron 12 apartados, 3 subapartados y 5 bloques literales. Se comprobó el orden de las 9 órdenes y las 22 entradas de error. Los tres ejemplos coinciden con el texto visible del original tras normalizar espacios y escapes de roff. GCC aceptó los tres fragmentos con `-fsyntax-only` al añadir las cabeceras y envolver cada uno en una función. No se ejecutaron montajes.

Los 53 manifiestos anteriores contienen 432 páginas distintas. Se conserva el historial de la corrección parcial de esta página, junto con el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas de ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
