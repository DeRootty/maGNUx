# CD-20261221-083 — Políticas y atributos de planificación

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-083.json) · [Base](https://github.com/DeRootty/maGNUx/commit/06702a66b465451fa5c1f9ac6efd66ef45d7d664)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 465 de 501 (92,81 %). Quedan 36 pendientes.

## CD-20261221-083-01 — [sched_setattr(2)](../sched_setattr.md) · [Original roff](../original/sched_setattr.2)

El borrador deformaba round-robin, FIFO, los indicadores combinados mediante OR y la dirección de SIGXCPU; omitía el contraste entre el núcleo antiguo y la estructura de usuario de mayor tamaño. La fórmula de utilización estaba rota y la descripción de sched_getattr y de los bytes fuera del búfer era imprecisa.

Se restituyeron las seis políticas, los diez campos de sched_attr, las cinco constantes SCHED_FLAG descritas, la distinción entre los campos sched_flags y el argumento flags, las condiciones de tamaño y extensión ABI, prioridades y tiempos en nanosegundos, la fórmula de utilización y sus límites, los dos mecanismos de reinicio y las catorce entradas de error. Se cotejaron los prototipos, los tres bloques literales, las notas históricas, los envoltorios, los dos errores históricos y las referencias. Se conservó la discrepancia del original: en ERRORS aparece EINVAL para un indicador distinto de SCHED_FLAG_RESET_ON_FORK, aunque DESCRIPTION describe otros indicadores; se mantiene también la grafía SCHED_FLAG_UTIL_CLAMP en EOPNOTSUPP. Su resolución requiere cotejo con el código del kernel y pruebas, no una modificación unilateral de la traducción.

Se cotejaron los once apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `SEE ALSO`), las dos subsecciones y los tres bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `dfeaed13c0935fea753bf486e5998c3a4cf0dbc1` | `4f1ad651969681da2a1b60893b38479c83199ddcd26f439c216b719337bfe8f7` |
| Traducción anterior | `053cd7fe36719efd673b6db38217c6a9a656f0ec` | `ba2eb8fbc0966c452dc0d30a3954c5ffc7f8bce5e42234d9834fb22d62674253` |
| Traducción revisada | `22cf4b59d2bd7610d7d457ff5e43a8289d94176e` | `de621cdb6ec4be4184b46023cccba69f35e960b98b6ac586b5852a3c01e623f7` |

Se contrastaron los 82 manifiestos anteriores: sus 464 entradas corresponden a páginas únicas y ninguna corresponde a sched_setattr(2). Se conservaron los originales roff, autoría, licencia y comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
