# CD-20261221-072 — Reducción y traslado de mapeos de memoria

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-072.json) · [Base](https://github.com/DeRootty/maGNUx/commit/0450f1e99d830b3cf5ac65f7ff4098d8eaa464fd)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 451 de 501 (90,02 %). Quedan 50 pendientes.

## CD-20261221-072-01 — [mremap(2)](../mremap.md) · [Original roff](../original/mremap.2)

El borrador traducía «shrink» como «loquero» o «psiquiatra», truncaba la condición sobre el tamaño tras el traslado y confundía el solapamiento de intervalos con exceder un límite. Se restituyeron los límites de los mapeos al reducir y trasladar, la conservación de huecos, el alcance de la atomicidad, el tipo del quinto argumento y el valor MAP_FAILED. Se cotejaron las diez causas de EINVAL y las dos entradas de ENOMEM.

Se cotejaron los 11 apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `SEE ALSO`) y se conservaron los bloques literales (2).

### MREMAP_DONTUNMAP y EINVAL

La descripción del manual restringe la exigencia de mapeos anónimos privados a las versiones anteriores a Linux 5.13. La séptima causa de `EINVAL` la enuncia sin fecha. Se mantienen los dos pasajes con una nota editorial en la traducción.

En [mm/mremap.c de Linux 6.18.66](https://github.com/gregkh/linux/blob/v6.18.66/mm/mremap.c#L1718-L1726), el control de `MREMAP_DONTUNMAP` devuelve `-EINVAL` si la VMA tiene `VM_DONTEXPAND` o `VM_PFNMAP`. La prueba anterior sobre la posibilidad de compartir el mapeo se aplica a una longitud original nula. Son condiciones diferentes. También se comprobó [el requisito de MAYMOVE, la igualdad de longitudes y el solapamiento](https://github.com/gregkh/linux/blob/v6.18.66/mm/mremap.c#L1818-L1828). Es un contraste estático del código, con blob `8ac23a56e210e85bb6b28e9eca39e16e8ef49548`.

### Prueba local en Linux 6.18.64

Se creó con `memfd_create()` un archivo de memoria de 4096 bytes y se mapeó con `MAP_SHARED` y permisos de lectura y escritura. Tras escribir 42 en el primer byte, se comprobó que `MREMAP_DONTUNMAP` sin `MREMAP_MAYMOVE` daba `EINVAL`. Con ambos indicadores y el doble de longitud también se obtuvo `EINVAL`. Con ambos indicadores y longitudes iguales, el traslado a una dirección distinta tuvo éxito y el primer byte del destino conservó el valor 42. Se liberaron ambos intervalos y se cerró el descriptor. La prueba se limita a este caso y a esta versión del núcleo.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `eaa30b3c147b849f002adaac32207d7972ca0257` | `92ba9596864920e47a3d6f50c64a3323e16230970cd2a72f8577729f462cbdda` |
| Traducción anterior | `74669671d8229a8b7776d2c7bf40c8fef0770f48` | `e832a43803f338afd3734d0ddeb58a5177221b4927ce70443673da7c96cd3b87` |
| Traducción revisada | `13f9ab3b45af41561194abf4de9eb213706b079b` | `3dd646cea8b8ee005706aaae350e2debd3e39337211a177ca91a3c48f86d6d0f` |

Se han conservado los originales, los comentarios históricos, la autoría y las licencias. Quedan pendientes la revisión humana y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
