# CD-20261220-059 — Carga de módulos del núcleo

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-059.json) · [Base](https://github.com/DeRootty/maGNUx/commit/6bf311db8ac9d9d77128fab168bd7919fc7eacf4)

20-12-2026. Se incorpora una página. El acumulado alcanza 438 de 501 (87,43 %). Quedan 63 pendientes.

## CD-20261220-059-01 — [init_module(2)](../init_module.md) · [Original roff](../original/init_module.2)

El borrador confundía los módulos firmados criptográficamente con módulos criptográficos, situaba la descompresión en un canal y deformaba los punteros del prototipo histórico. Se aclararon la carga desde memoria y desde un descriptor, la reubicación de símbolos, las comprobaciones de compatibilidad y la descompresión en el núcleo. Se restauró el prototipo de Linux 2.4 y versiones anteriores.

Se cotejaron 10 apartados, 2 subapartados, 3 bloques literales, 3 indicadores y 16 entradas de error. Se comprobó el orden de los indicadores y los errores frente al original.

### Comprobación estática

En el entorno Linux 6.18.64, GCC aceptó con `-Wall -fsyntax-only` la estructura histórica y el prototipo reconstruido. El preprocesador confirmó la presencia de las constantes de ambas llamadas y de los tres indicadores en las cabeceras locales. No se invocaron las llamadas ni se cargaron módulos.

Los 58 manifiestos anteriores contienen 437 páginas distintas. Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
