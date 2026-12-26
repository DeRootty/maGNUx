# CD-20261220-061 — Carga de un núcleo para su ejecución posterior

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-061.json) · [Base](https://github.com/DeRootty/maGNUx/commit/b681937bc8472b5dac4c8eda1aa17a4555d8a1a9)

20-12-2026. Se incorpora una página. El acumulado alcanza 440 de 501 (87,82 %). Quedan 61 pendientes.

## CD-20261220-061-01 — [kexec_load(2)](../kexec_load.md) · [Original roff](../original/kexec_load.2)

El borrador sustituía la etiqueta «Crash kernel» de /proc/iomem por «Número de código» y describía el relleno con ceros como una desconexión de bytes. Se restituyó la etiqueta literal y se aclararon los intervalos de memoria, el relleno con ceros, el momento de la copia y la diferencia entre la imagen preparada y el núcleo en ejecución.

Se cotejaron 9 apartados, 1 subapartado y 3 bloques literales. Se verificaron los 5 indicadores, las 12 constantes de arquitectura y las 13 entradas de error del manual.

### Comprobación estática

En el entorno Linux 6.18.64, GCC aceptó con `-Wall -fsyntax-only` una inicialización de los cuatro campos de `struct kexec_segment` y referencias a los cinco indicadores. Se verificaron los identificadores de ambas llamadas, la máscara `0xffff0000` y el máximo de 16 segmentos. Las doce constantes de arquitectura citadas aparecen en la cabecera local.

En `/usr/include/linux/kexec.h`, los campos `buf` y `mem` son de tipo `const void *` y las longitudes son de tipo `__kernel_size_t`. El manual muestra `void *` y `size_t`. El bloque publicado conserva la forma del original. No se invocaron las llamadas ni se reinició el sistema.

Los 60 manifiestos anteriores contienen 439 páginas distintas. Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
