# Cruce con man-pages 6.20 → 6.21 — lote 002

> [Índice](README.md) · [Cotejo global de man-pages](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Manifiesto del lote 002](lote-002.json)

El corpus de manuales tiene versionado independiente del kernel. La clasificación siguiente reutiliza los hashes y el cribado del primer corte, sin considerar cerrado un manual porque su contenido sea igual entre ediciones.

| Página | Resultado del cotejo del corpus | Adenda del kernel |
|---|---|---|
| clone(2) | Igual tras normalización del primer corte | [Procesos](procesos.md) |
| close(2) | Idéntica byte a byte | [pidfd](pidfd.md) |
| fcntl(2) | Revisión textual pendiente | [pidfd](pidfd.md) |
| ioctl(2) | Idéntica byte a byte | [pidfd](pidfd.md) |
| pidfd_getfd(2) | Idéntica byte a byte | [pidfd](pidfd.md) |
| pidfd_open(2) | Igual tras normalización del primer corte | [pidfd](pidfd.md) |
| pidfd_send_signal(2) | Igual tras normalización del primer corte | [pidfd](pidfd.md) |
| prctl(2) | Idéntica byte a byte | [prctl](prctl.md) |
| unshare(2) | Revisión textual pendiente | [Procesos](procesos.md) |
| wait(2) | Igual tras normalización del primer corte | [Procesos](procesos.md) |

**Desfase confirmado por evidencia independiente:** close(2), ioctl(2) y prctl(2) son idénticas entre ambas ediciones, mientras se constatan cambios en el código del kernel que afectan a contratos concretos de esas operaciones. Para clone(2) y wait(2) el cribado anterior tampoco encontró diferencias textuales residuales. Eso distingue el contraste documental del contraste de implementación: no se puede sustituir uno por el otro. Las fichas de este lote registran las novedades operativas como adendas de fuente kernel. No se atribuye al manual una afirmación que no se haya contrastado leyendo el texto correspondiente. Fcntl(2) y unshare(2) mantienen su revisión directa de contenido y equivalencia inglés-castellano pendiente.

Se conserva el corpus español histórico y la trazabilidad de licencias. No hay sustitución de traducciones ni una certificación frase a frase de los archivos 6.21.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
