# CD-20261220-069 — Mapeo de archivos y memoria compartida

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-069.json) · [Base](https://github.com/DeRootty/maGNUx/commit/a7111d095996f4b772ad27f9b8b32d067e61fbe1)

20-12-2026. Se incorpora una página. El acumulado alcanza 448 de 501 (89,42 %). Quedan 53 pendientes.

## CD-20261220-069-01 — [mmap(2)](../mmap.md) · [Original roff](../original/mmap.2)

El borrador había perdido el asterisco de (void *) -1, traducía la seguridad en entornos multihilo como «seguridad de los panes» y desfiguraba el riesgo de sobrescribir otro mapeo con MAP_FIXED. Se corrigieron el valor de MAP_FAILED, el atributo MT-Safe, las reglas de solapamiento y la diferencia entre MAP_LOCKED y mlock(2). Se recuperaron también el final del pasaje de MAP_STACK y las referencias a proc(5).

Se cotejaron 15 apartados y se conservaron los bloques literales (4).

Se verificaron los siete subapartados y el orden de las 46 entradas de protecciones, tipos de mapeo, indicadores adicionales, errores y señales. Se contrastó el programa de ejemplo con el original tras interpretar los escapes de roff.

### Pruebas en Linux 6.18.64, x86_64

El ejemplo se compiló con GCC y las opciones `-Wall -Werror`. Se usó un archivo de 8704 bytes con los valores de 0 a 255 repetidos 34 veces. Se comparó cada salida con el intervalo correspondiente del archivo.

| Desplazamiento | Longitud solicitada | Resultado |
| --- | --- | --- |
| 4094 | 6 | 6 bytes correctos entre dos páginas de 4096 bytes |
| 4099 | Omitida | 4605 bytes correctos hasta el final |
| 8700 | 20 | 4 bytes correctos hasta el final |
| 8704 | 1 | Salida 1, sin datos y con diagnóstico de desplazamiento fuera del archivo |

Una prueba independiente en C creó un archivo anónimo de dos páginas mediante memfd_create(). Se mapeó con MAP_SHARED y MAP_PRIVATE y se cerró el descriptor. Ambos mapeos siguieron disponibles. Antes de fork() se escribió en el mapeo privado. Tras esperar al hijo, el padre vio el cambio que este había hecho en el mapeo compartido y conservó su propio valor en el privado. No se presupone que una modificación posterior del archivo sea visible en el mapeo privado.

- mmap() rechazó con EINVAL la longitud cero y, en otra llamada, el desplazamiento de archivo de un byte.
- MAP_FIXED_NOREPLACE devolvió EEXIST al solicitar una dirección ya ocupada. El contenido original se conservó.
- munmap() rechazó con EINVAL una dirección desplazada un byte. Desde el comienzo de página, una longitud de un byte bastó para desmapear la primera página. mincore() devolvió ENOMEM para esa página y la segunda mantuvo su contenido. Repetir el desmapeo de la primera tuvo éxito.

### Alcance del cotejo

El original incluye ETXTBSY para MAP_DENYWRITE y también documenta que el indicador se ignora en la actualidad. Se mantuvieron ambos pasajes con una nota histórica.

El apartado sobre glibc describe el uso de mmap2(2). Las cabeceras locales de x86_64 definieron SYS_mmap y no SYS_mmap2. El entorno denegó el trazado con strace, por lo que queda sin verificar la llamada interna de la biblioteca. Las pruebas tampoco cubren DAX ni páginas enormes.

Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
