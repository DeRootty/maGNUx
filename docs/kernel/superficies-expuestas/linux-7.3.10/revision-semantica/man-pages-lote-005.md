# Cruce con man-pages 6.20 → 6.21: almacenamiento y memoria

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto de evidencia 005](lote-005.json)

Corte: 23-12-2026. Linux vanilla v6.18.66 → v7.3.10, commits fijados en el índice. Revisión estática focalizada, sin pruebas compiladas ni ejecución. Los tamaños deducidos a partir de tipos UAPI se deben comprobar con sizeof/offsetof nativo y compat; errores no exhaustivos.

Se cruzan las entradas seleccionadas del manifiesto previo; los hashes se reproducen en lote-005.json. La clasificación normalized-identical es cribado previo tras normalización, no equivalencia de traducción frase por frase. No se han reescrito los 501 originales ni sus traducciones.

| Entrada | Estado SHA-256 | Cribado anterior |
|---|---|---|
| fsync.2 | Idéntica | Sin diferencia de blob |
| get_mempolicy.2 | Modificada | normalized-identical |
| ioctl.2 | Idéntica | Sin diferencia de blob |
| madvise.2 | Modificada | requires-content-review |
| mbind.2 | Modificada | normalized-identical |
| migrate_pages.2 | Modificada | requires-content-review |
| move_pages.2 | Idéntica | Sin diferencia de blob |
| mprotect.2 | Modificada | normalized-identical |
| set_mempolicy.2 | Idéntica | Sin diferencia de blob |
| userfaultfd.2 | Modificada | requires-content-review |

### Cambios del kernel que no se deducen del manual

- ioctl.2 idéntico no implica que el conjunto de ioctl, estructuras, flags y operaciones de cada descriptor sea el mismo.
- userfaultfd.2 requiere revisión textual; no se declara que describa todos los nuevos ioctl RWP. El detalle se documenta a partir del kernel fijado.
- get_mempolicy.2 y mbind.2 filtrados como normalized-identical y set_mempolicy.2 idéntico no demuestran inmutabilidad de la política de nodos. La diferencia de implementación está registrada en [memoria](memoria.md).
- Las fichas nominales de mseal.2 y proc_pid_pagemap.5 no están en las entradas seleccionadas de este cruce; no inferir ausencia de toda la distribución man-pages ni cobertura mediante un alias sin comprobar el índice.

Se mantienen separados incorporación técnica, cribado de man-pages y posterior actualización de traducción con licencia de cada original. Pendiente cotejo textual de las páginas modificadas y ampliar cobertura específica si procede.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
