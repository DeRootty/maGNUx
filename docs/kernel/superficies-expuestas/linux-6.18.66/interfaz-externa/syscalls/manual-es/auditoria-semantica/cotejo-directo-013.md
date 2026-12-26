# CD-20261218-013 — Procesos, memoria, claves y futex

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Manifiesto SHA-256 y blobs](cotejo-directo-013.json)

**18-12-2026.** 20 páginas canónicas nuevas; 256 de 501 acumuladas (51,10 %). Base: [commit previo](https://github.com/DeRootty/maGNUx/commit/5401c51eacddcb009db7340617a7a399924c15f9). Originales roff fijados de Linux man-pages 6.20. No se repiten páginas de los doce lotes anteriores.

## Procedimiento y alcance

Comparación directa de todos los apartados visibles del original roff y de su traducción, incluida la sinopsis, condiciones, operadores, argumentos, errores, notas, historia y ejemplos. Se conservan las rectificaciones anteriores, los originales y licencias; se corrigen las unidades de sentido deformadas u omitidas. El manifiesto registra las huellas SHA-256 y los blobs Git del texto original, de la traducción previa y de la corregida. Se comprueba el número de secciones (185 en total) y la conservación exacta de los 42 bloques literales de la traducción anterior tras inspección directa del roff. No se ha ejecutado un formateador roff. Las páginas de constantes y tipos son páginas canónicas del inventario y se cuentan una sola vez, no como llamadas independientes.

## Correcciones y evidencia

| ID | Traducción / fuente | Discrepancia | Corrección y justificación | Secciones / bloques literales |
|---|---|---|---|---:|
| CD-20261218-013-01 | [PR_SET_PDEATHSIG](../PR_SET_PDEATHSIG.md) / [roff](../original/PR_SET_PDEATHSIG.2const) | Clear confundido con aclarar; dirección de señal, padre hilo, credenciales y subreaper mal expresados. | Se restituye cuándo se emite, ausencia retroactiva, si_pid, reinicio tras fork/credenciales/ejecuciones privilegiadas y distinción padre hilo/proceso. | 10 / 2 |
| CD-20261218-013-02 | [PR_SET_MM_START_DATA](../PR_SET_MM_START_DATA.md) / [roff](../original/PR_SET_MM_START_DATA.2const) | Mapa omitido en nombre; condiciones de error poco naturales. | Se confirma corrección previa de fronteras superior/inferior y lectura/escritura sin ejecución ni compartición. | 9 / 2 |
| CD-20261218-013-03 | [PR_SET_MM_START_CODE](../PR_SET_MM_START_CODE.md) / [roff](../original/PR_SET_MM_START_CODE.2const) | Above/below y writable/shareable deformados. | Se recuperan fronteras de código y permisos RX sin W ni compartición. | 9 / 2 |
| CD-20261218-013-04 | [PR_SET_MDWE](../PR_SET_MDWE.md) / [roff](../original/PR_SET_MDWE.2const) | Writable/executable traducidos como repetición de ejecutable; pérdida de prohibición de adquirir ejecución. | Se restablecen las dos restricciones, irreversibilidad y dependencia del bit de no herencia. | 9 / 2 |
| CD-20261218-013-05 | [PR_CAP_AMBIENT](../PR_CAP_AMBIENT.md) / [roff](../original/PR_CAP_AMBIENT.2const) | Concepto de conjunto de capacidades mal expresado. | Se confirma alcance por hilo, cuatro suboperaciones y correspondencia con libcap. | 10 / 2 |
| CD-20261218-013-06 | [PR_CAPBSET_DROP](../PR_CAPBSET_DROP.md) / [roff](../original/PR_CAPBSET_DROP.2const) | Bounding set como conexión/fijación y drop como dejar. | Se recupera eliminación de capacidad, herencia y CAP_SETPCAP requerido. | 10 / 2 |
| CD-20261218-013-07 | [in_pktinfo](../in_pktinfo.md) / [roff](../original/in_pktinfo.2type) | Broadcast como transmisión; referencia y consulta de rutas confusas. | Se recuperan los tres campos en recepción y el comportamiento distinto en envío, incluyendo precedencia del índice. | 7 / 2 |
| CD-20261218-013-08 | [UFFDIO_UNREGISTER](../UFFDIO_UNREGISTER.md) / [roff](../original/UFFDIO_UNREGISTER.2const) | Unregister como sin registrar; errata gramatical inglesa arrastrada a condición de error. | Se restaura acción de anular registro y tres condiciones EINVAL, incluida incompatibilidad. | 10 / 2 |
| CD-20261218-013-09 | [PR_SET_VMA](../PR_SET_VMA.md) / [roff](../original/PR_SET_VMA.2const) | Null-terminated como duración nula; el carácter acento grave desapareció. | Se recupera el nulo incluido en 80 bytes y los cinco caracteres excluidos, así como reset mediante NULL. | 9 / 2 |
| CD-20261218-013-10 | [KEYCTL_UNLINK](../KEYCTL_UNLINK.md) / [roff](../original/KEYCTL_UNLINK.2const) | Key y keyring confundidos; unlink como desconexión. | Se restituye clave frente a llavero, permiso write sobre destino, destrucción tras último enlace y ENOENT. | 10 / 2 |
| CD-20261218-013-11 | [KEYCTL_SET_TIMEOUT](../KEYCTL_SET_TIMEOUT.md) / [roff](../original/KEYCTL_SET_TIMEOUT.2const) | Confusión entre clave, llave y tecla; timeout e instantiation mal interpretados. | Restituye el plazo relativo al reloj de tiempo real, su cancelación con 0 y los permisos y estados de clave. | 9 / 2 |
| CD-20261218-013-12 | [KEYCTL_JOIN_SESSION_KEYRING](../KEYCTL_JOIN_SESSION_KEYRING.md) / [roff](../original/KEYCTL_JOIN_SESSION_KEYRING.2const) | La sustitución del llavero de sesión se confundía con un período de sesiones. | Restablece el objeto y los casos NULL, existente y nuevo, así como el valor devuelto. | 9 / 2 |
| CD-20261218-013-13 | [KEYCTL_GET_SECURITY](../KEYCTL_GET_SECURITY.md) / [roff](../original/KEYCTL_GET_SECURITY.2const) | Título, terminología de gestión de claves y construcción de la devolución ambiguos. | Aclara etiqueta LSM, permiso view, terminador y devolución del tamaño sin copia para búfer insuficiente. | 9 / 3 |
| CD-20261218-013-14 | [KEYCTL_ASSUME_AUTHORITY](../KEYCTL_ASSUME_AUTHORITY.md) / [roff](../original/KEYCTL_ASSUME_AUTHORITY.2const) | Instanciar y abandonar autoridad se tradujeron como instantánear y bucear. | Recupera el ciclo de autoridad del hilo, la clave de autorización, search y los dos casos de retorno. | 9 / 2 |
| CD-20261218-013-15 | [FUTEX_REQUEUE](../FUTEX_REQUEUE.md) / [roff](../original/FUTEX_REQUEUE.2const) | Waiters traducido como camareros y alineación de cuatro bytes omitida. | Restituye hilos en espera y alineación de dirección; conserva literalmente el sentido del retorno del roff. | 9 / 2 |
| CD-20261218-013-16 | [PR_SET_MM_EXE_FILE](../PR_SET_MM_EXE_FILE.md) / [roff](../original/PR_SET_MM_EXE_FILE.2const) | Sintaxis de ruta fragmentada, descripción del mapa y límites históricos ambiguos. | Aclara que se sustituye el enlace y se requieren todos los desmapeos; mantiene EBUSY de la sección de errores y EPERM histórico hasta 4.9. | 10 / 2 |
| CD-20261218-013-17 | [KEYCTL_READ](../KEYCTL_READ.md) / [roff](../original/KEYCTL_READ.2const) | Carga útil confundida con carga de pago; permiso del invocante mal expresado. | Restituye copia parcial, tamaño total y alternativa entre read y search con posesión. | 10 / 2 |
| CD-20261218-013-18 | [KEYCTL_DESCRIBE](../KEYCTL_DESCRIBE.md) / [roff](../original/KEYCTL_DESCRIBE.2const) | Permiso view, análisis desde el final, terminador y condición de escritura mal redactados; garantía de separador no contrastada. | Recupera formato y escritura solo con capacidad suficiente. Se separa como nota el FIXME explícito del original respecto a los puntos y coma. | 9 / 3 |
| CD-20261218-013-19 | [FUTEX_UNLOCK_PI](../FUTEX_UNLOCK_PI.md) / [roff](../original/FUTEX_UNLOCK_PI.2const) | Waiter traducido como camarero; atomicidad y propiedad del bloqueo poco claras. | Restituye prioridades, transición atómica TID a 0 y los tres errores. | 9 / 2 |
| CD-20261218-013-20 | [FUTEX_FD](../FUTEX_FD.md) / [roff](../original/FUTEX_FD.2const) | Señal y número de señal confundidos; racy quedó sin traducir. | Distingue disponibilidad para lectura, recepción de señal y condición de carrera inherente; conserva eliminación desde 2.6.26. | 9 / 2 |

## Límites

Se conserva la formulación de retorno de FUTEX_REQUEUE del roff, sin extrapolarla de otras operaciones. PR_SET_MM_EXE_FILE mantiene EBUSY en Errores y EPERM en Historia hasta 4.9: no se presume que describan la misma versión. KEYCTL_DESCRIBE separa el comentario FIXME del texto visible respecto a los puntos y coma. El error tipográfico de UFFDIO_UNREGISTER se corrige en castellano, no en la fuente inglesa. No se atribuye aprobación al autor ni se modifican postulados constitutivos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
