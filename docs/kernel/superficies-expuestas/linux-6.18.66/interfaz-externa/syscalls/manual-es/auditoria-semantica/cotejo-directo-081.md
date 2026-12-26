# CD-20261221-081 — Cambio de nombre y ubicación de archivos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-081.json) · [Base](https://github.com/DeRootty/maGNUx/commit/95c6523b81973ad19f954f5a0bd8b1e4c1c3129a)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 463 de 501 (92,42 %). Quedan 38 pendientes.

## CD-20261221-081-01 — [rename(2)](../rename.md) · [Original roff](../original/rename.2)

El borrador desfiguraba el significado de la sustitución atómica («atópicamente»), la operación whiteout y su efecto sobre la capa inferior, la semántica de los requisitos de macros de glibc y del bit sticky, las condiciones de EBUSY, ENOMEM y los privilegios de EPERM/EACCES. El párrafo de NFS era difícil de interpretar.

Se restituyeron la garantía de sustitución sin intervalo de ausencia, la posible coexistencia de ambas rutas, las reglas de rutas absolutas y relativas, el intercambio atómico y las restricciones de los tres indicadores RENAME_*. Se recuperaron los requisitos, ejemplos, lista y versiones de sistemas de archivos, el significado de whiteout, las capacidades CAP_MKNOD y CAP_FOWNER, los 17 errores generales, dos adicionales para renameat/renameat2 y siete específicos de renameat2, las diferencias del envoltorio y el fallo de las RPC retransmitidas en NFS. Se comprobaron los tres prototipos, las macros y los seis bloques literales conservados.

Se cotejaron los diez apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `BUGS`, `SEE ALSO`), las tres subsecciones y los seis bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `39bb59bf82fc6834d7f0968e6aee8ff1c106122c` | `2beca89b19e83b775a5909395c1010265d5526a6faf81e6861f15588a52a9eaf` |
| Traducción anterior | `83c083422a25c009827b5e441d516ae81efb4c3f` | `c21513dad6a713be341aabb39d88c0edad908a648a2c38c5a7cdac7b45210424` |
| Traducción revisada | `f6d38a98db2827a2a7f42f1c92b241512f926ff8` | `f5f30581a739e7bd3635576a004639785d7bf3a214ab9f3d434aae54268fd532` |

Se contrastaron los 80 manifiestos anteriores: sus 462 entradas corresponden a páginas únicas y ninguna corresponde a rename(2). Se conservaron los originales roff, autoría, licencia y comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
