# CD-20261221-087 — Operaciones sobre semáforos System V

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-087.json) · [Base](https://github.com/DeRootty/maGNUx/commit/cf1949854ffeaba37f632cbe64b3c5e9671f791e)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 469 de 501 (93,61 %). Quedan 32 pendientes.

## CD-20261221-087-01 — [semop(2)](../semop.md) · [Original roff](../original/semop.2)

El borrador deformaba los requisitos de macros de glibc como «análisis de imágenes», las operaciones atómicas, las condiciones de espera, el permiso de lectura como un permiso ya leído, la resta del valor absoluto y los contadores de hilos. Traducía la suma con signo invertido de semadj como «suma negociada», y confundía la herencia de fork/execve y la planificación del núcleo.

Se restituyeron los cuatro valores asociados al semáforo, los tres campos de sembuf, el orden y la atomicidad de la matriz, los tres casos de sem_op, la semántica de IPC_NOWAIT y SEM_UNDO y las condiciones de despertar o fallo. Se cotejaron el intervalo de semtimedop, los retornos, las diez entradas de error, los requisitos de capacidad y permisos, la conservación de sem_undo, los límites del sistema y la historia, incluyendo el comportamiento de deshacer al terminar un proceso. Se preservaron los seis bloques literales y las referencias.

El original utiliza semnct en NOTES, aunque la declaración y el texto anteriores usan semncnt; se conserva el término de la fuente y se indica explícitamente la discrepancia editorial. También se conserva EFBIG con la condición sem_num menor que cero, pese a su tipo unsigned short, y EINVAL con nsops no positivo, pese a su tipo size_t; son particularidades del texto fuente y no se extrapola de ellas una semántica del ABI. La afirmación de que la operación positiva puede proseguir se conserva como ausencia de espera; no implica que no pueda producirse un error como ERANGE.

Se cotejaron los doce apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `EXAMPLES`, `SEE ALSO`), dos subsecciones y seis bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `927c6f4fcb8fc506fc47bd40269a36abf3337e96` | `94e7317f94ae97580ce0744a17a02b3403cf9dd67eb4115f1a661524bcbb9c98` |
| Traducción anterior | `6d36053fb198e3acc6bc365605f9b14e90a80ebf` | `846941021a4cf1b8bcc440ef1ddfdf62c1c168871c0705e980884bcbe97407b3` |
| Traducción revisada | `9069cbeeb442478a5d6297969147bca76dcd00ed` | `4cba902599d077d68ffbf8a0e2b27eb8ee5ae7435a9d000942b93e41fd8391d4` |

Se contrastaron los 86 manifiestos anteriores: sus 468 entradas corresponden a páginas únicas y ninguna corresponde a semop(2). Se conservaron el original roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
