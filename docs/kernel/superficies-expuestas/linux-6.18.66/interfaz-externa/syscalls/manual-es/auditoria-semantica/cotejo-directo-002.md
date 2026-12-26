# Cotejo directo de significado — lote CD-20261217-002

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Huellas verificables del lote](cotejo-directo-002.json)

**17-12-2026. 9 páginas nuevas cotejadas íntegramente; 19/501 acumuladas.** [Commit de partida](https://github.com/DeRootty/maGNUx/commit/ef5bd3dc43770e5a28739c15dafaf4264b9917b7). Método del [lote 001](cotejo-directo-001.md), aplicado a la fuente roff original íntegra renderizada mediante mandoc, comparando todos los apartados, no solamente alertas previas. En las nueve páginas se comprobó también que los bloques preformateados se conservan equivalentes al original tras normalizar espacios en blanco (incluidos prototipos y requisitos de macros). No equivale a validación de ejecución ni revisión humana.

## Registro de rectificaciones

| ID | Página y fuente | Apartados / bloques | Discrepancia | Corrección y evidencia contextual |
|---|---|---:|---|---|
| CD-20261217-002-01 | [chdir(2)](../chdir.md) · [original](../original/chdir.2) | 10 / 3 | Macro de prueba de características confundida con análisis de imágenes; ENOMEM invertía la disponibilidad de memoria. | Se restituyen significado de macros, ausencia de memoria suficiente, resolución de ruta, herencia del directorio y fecha histórica. |
| CD-20261217-002-02 | [setsid(2)](../setsid.md) · [original](../original/setsid.2) | 10 / 2 | La prohibición de invocación por un líder se invertía; hangup se traducía como suspensión. | Se explicita el rechazo al líder, jerarquía sesión/grupo, PID, condición EPERM, terminal de control y destinatarios SIGHUP. |
| CD-20261217-002-03 | [getpid(2)](../getpid.md) · [original](../original/getpid.2) | 10 / 2 | Reparenting se traducía como reencarnación; faltaban detalles de caché glibc y se confundía la arquitectura Alpha. | Se restituyen proceso padre reasignado, subreaper, getxpid, diferencias de envoltorio, fallo de caché histórico, TGID/TID y espacios de nombres. |
| CD-20261217-002-04 | [setuid(2)](../setuid.md) · [original](../original/setuid.2) | 11 / 2 | Credenciales real/efectiva/guardada mal expresadas; la técnica NPTL no explicaba que todos los hilos cambian credenciales; core dump ininteligible. | Se distinguen los UID, CAP_SETUID en el espacio de nombres, abandono y recuperación de privilegios, errores y riesgo aun con UID 0, propagación por señales en NPTL y volcados de memoria. |
| CD-20261217-002-05 | [setgid(2)](../setgid.md) · [original](../original/setgid.2) | 10 / 2 | Identificador guardado ambiguo y explicación NPTL incompleta. | Se restituyen GID real, efectivo y guardado, CAP_SETGID, EPERM, recuperación de credenciales y propagación por señales entre hilos. |
| CD-20261217-002-06 | [sync(2)](../sync.md) · [original](../original/sync.2) | 11 / 5 | Macro y write-back deformados; indistinción entre programar y completar escrituras. | Se preservan sync frente a syncfs, garantías respecto de fsync, errores de espacio y cuotas, y cambio de Linux 5.8 sobre fallo de volcado. |
| CD-20261217-002-07 | [pause(2)](../pause.md) · [original](../original/pause.2) | 9 / 2 | Señal detectada en vez de capturada; retorno del manejador expresado de forma imprecisa. | Se restituye condición de dormir hasta entrega de señal terminal o capturada, retorno exclusivo tras el manejador, -1 y EINTR. |
| CD-20261217-002-08 | [getuid(2)](../getuid.md) · [original](../original/getuid.2) | 8 / 2 | UID efectivo denominado eficaz; arquitectura Alpha y asignación de registros mal expresadas. | Terminología real/efectivo; diferencia historical de 16/32 bits, operación V6 literal, getxuid y envoltorios. |
| CD-20261217-002-09 | [getgid(2)](../getgid.md) · [original](../original/getgid.2) | 9 / 2 | Arquitectura Alpha traducida como Alfa y asignación de registros confusa. | Se preservan GID real/efectivo, getxgid y las diferencias históricas de 16/32 bits; éxito incondicional sin cambiar errno. |

Las nueve páginas se han revisado en todos sus apartados de fuente, incluyendo los que no precisaron cambios. Las referencias a comportamiento histórico, POSIX, libc, NPTL y otras arquitecturas se traducen como afirmaciones de la fuente y no se certifican independientemente. Las menciones a Alpha se conservan porque forman parte del original, sin ampliar el ámbito x86 del proyecto. No se afirma que estas llamadas hayan sido auditadas en el código de SysVinit. Quedan 482 páginas por cotejar directamente: priorizar open, dup, pipe, umask y otras interfaces de procesos, señales y sincronización. No se modifica la revisión anterior ni se atribuye aprobación humana.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
