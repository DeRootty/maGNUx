# CD-20261220-065 — Políticas de memoria NUMA

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-065.json) · [Base](https://github.com/DeRootty/maGNUx/commit/b6e12f7673ef2134e33716ea3e3babd62d198bbc)

20-12-2026. Se incorpora una página. El acumulado alcanza 444 de 501 (88,62 %). Quedan 57 pendientes.

## CD-20261220-065-01 — [mbind(2)](../mbind.md) · [Original roff](../original/mbind.2)

El borrador invertía el sentido de MPOL_DEFAULT, desfiguraba la restricción de MPOL_BIND y omitía el límite de ancho de banda de una sola página con MPOL_INTERLEAVE. Se aclaran la política heredada del hilo, la asignación local, los identificadores relativos al cpuset, la migración de páginas compartidas y la condición de desbordamiento de addr + size. Se comprobó el orden de los tres indicadores de modo, siete modos y cinco errores.

Se cotejaron 10 apartados y se conservaron los bloques literales (2).

### Observaciones en Linux 6.18.64

En una página anónima privada, con flags = 0, la llamada directa desde C con MPOL_DEFAULT, puntero NULL y maxnode = 0 devolvió 0. Desplazar la dirección un byte produjo EINVAL. MPOL_BIND con conjunto vacío también produjo EINVAL.

El original indica que con maxnode = 0 se ignora nodemask. Sin embargo, con un puntero válido a un unsigned long de valor 1 y MPOL_DEFAULT, la llamada directa devolvió EINVAL para maxnode = 0, tuvo éxito para 1 y devolvió EINVAL para 2 y 3. Se repitió la prueba mediante libnuma con un mapeo nuevo por caso.

| Valor de la máscara con MPOL_DEFAULT | maxnode = 0 | 1 | 2 | 3 | 64 |
|---|---|---|---|---|---|
| Puntero NULL | 0 | 0 | 0 | 0 | 0 |
| 0 | EINVAL | 0 | 0 | 0 | 0 |
| 1 | EINVAL | 0 | EINVAL | EINVAL | EINVAL |
| 2 | EINVAL | 0 | 0 | EINVAL | EINVAL |

Cada EINVAL corresponde a un retorno de -1 con errno = 22. Se mantiene la formulación del original en la traducción. La tabla documenta los resultados de este entorno y deja abierta la causa de la discrepancia. No se midió la ubicación física de las páginas ni se probó la migración entre nodos.

Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
