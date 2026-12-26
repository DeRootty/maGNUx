# CD-20261221-094 — Contexto de la pila de señales alternativa

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-094.json) · [Base](https://github.com/DeRootty/maGNUx/commit/de991c5a20cb3876981ebd8c285faa6b322a4bcf)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 476 de 501 (95,01 %). Quedan 25 pendientes.

## CD-20261221-094-01 — [sigaltstack(2)](../sigaltstack.md) · [Original roff](../original/sigaltstack.2)

El borrador deformaba los requisitos de macros de glibc, el establecimiento y la consulta de la pila alternativa, el cambio de contexto seguro de SS_AUTODISARM, la seguridad multihilo (perdía además el nombre de la interfaz en la tabla), el formato de POSIX.1-2001, el agotamiento y rebasamiento de la pila, y las condiciones de herencia. Era impreciso en los errores y la descripción histórica de SS_ONSTACK.

Se restituyeron en castellano las tres etapas de establecimiento de una pila alternativa, las condiciones independientes de ss y old_ss, los tres campos de stack_t y sus tipos, la restauración de la configuración al retornar, la corrupción sin SS_AUTODISARM, las condiciones de EINVAL y SS_DISABLE, y los tres posibles estados devueltos en old_ss.ss_flags. Se precisaron el retorno y los cuatro errores, el atributo MT-Safe, los estándares e historia, la señal SIGSEGV al agotarse la pila estándar, el crecimiento y rebasamiento de la pila alternativa, la eliminación mediante execve y la herencia por fork y clone, preservando la conjunción CLONE_VM y no CLONE_VFORK. Se conservó la distinción histórica entre sigaltstack, la llamada al sistema sigstack y su provisión por glibc, y la advertencia de portabilidad sobre SS_ONSTACK.

Se conserva literalmente ss.sa_flags en BUGS porque así figura en el roff, aunque la estructura y el resto de la página utilizan ss.ss_flags. Se conserva la expresión sa.sa_handler = handler(); del ejemplo, pese a que su comentario habla de la dirección de un manejador; no se modifica ni se certifica el código ilustrativo. Los comentarios roff sobre el commit de SS_AUTODISARM, la duda FIXME sobre el diseño de la API y el cambio histórico previo a Linux 2.4 permanecen intactos en el original; no se convierten en requisitos normativos.

Se cotejaron los trece apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `ATTRIBUTES`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `EXAMPLES`, `SEE ALSO`), la subsección History y los cinco bloques literales. No se compiló ni ejecutó el ejemplo.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `01514da6e4d3521ce1fa4ec701b74340da022eb0` | `bff55b5a71e701bf4b718090ba4870df8e9b4a6608f66241088ddd5ac8b59e62` |
| Traducción anterior | `04cb1ba6569f870598155ccc31aea2d631dcb5cc` | `daf708189aa5837d60b69f866dfff50d6fef3c26c5c5b69081c1c51d1b85fc41` |
| Traducción revisada | `cea5f366e2900e022973d1cce4dd629f7f8aa040` | `3ecf0fe66d7bda73b73f3d28061278e93fc1d7d2bc34e5c783d6d5cae7cf0a4c` |

Se contrastaron los 93 manifiestos anteriores: sus 475 entradas corresponden a páginas únicas y ninguna corresponde a sigaltstack(2). Las siete páginas iniciales están incluidas en ese acumulado y las 468 entradas restantes coinciden con las páginas marcadas en metadatos.json. Se conservaron el roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
