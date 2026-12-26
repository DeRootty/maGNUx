# CD-20261218-016 — Memoria, sincronización, descriptores, procesos y sockets

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Manifiesto SHA-256 y blobs](cotejo-directo-016.json)

**18-12-2026.** 20 páginas canónicas nuevas; 296 de 501 acumuladas (59,08 %). Base: [commit previo](https://github.com/DeRootty/maGNUx/commit/138f42814879bda0afca55a99ae5fe174019ecd2). Originales roff fijados de Linux man-pages 6.20. No se repiten páginas de los quince lotes anteriores.

## Procedimiento y alcance

Comparación directa de todos los apartados visibles del original roff y de su traducción, incluida la sinopsis, condiciones, operadores, argumentos, errores, notas, historia y ejemplos. Se conservan las rectificaciones anteriores, los originales y licencias; se corrigen las unidades de sentido deformadas u omitidas. El manifiesto registra las huellas SHA-256 y los blobs Git del texto original, de la traducción previa y de la corregida. Se comprueba el número de secciones (188 en total) y la conservación exacta de los 58 bloques literales de la traducción anterior tras inspección directa del roff; se restituyen los literales inline deformados. No se ha ejecutado un formateador roff. Las páginas de constantes y tipos son páginas canónicas del inventario y se cuentan una sola vez, no como llamadas independientes.

## Correcciones y evidencia

| ID | Traducción / fuente | Discrepancia | Corrección y justificación | Secciones / bloques literales |
|---|---|---|---|---:|
| CD-20261218-016-01 | [F_GETPIPE_SZ](../F_GETPIPE_SZ.md) / [roff](../original/F_GETPIPE_SZ.2const) | Referencia ficticia, redondeo y límites mal traducidos. | Restituye mínimo solicitado, redondeo de páginas, capacidad efectiva, EPERM/EBUSY y CAP_SYS_RESOURCE. | 9 / 2 |
| CD-20261218-016-02 | [dqinfo](../dqinfo.md) / [roff](../original/dqinfo.2type) | Límites de bloques e inodos deformados y comodines rotos. | Distingue ambos plazos y conserva familias DQF_* e IIF_*. | 7 / 2 |
| CD-20261218-016-03 | [UFFDIO_ZEROPAGE](../UFFDIO_ZEROPAGE.md) / [roff](../original/UFFDIO_ZEROPAGE.2const) | Zeroing convertido en desconexión/reducción y fallo de página mal interpretado. | Recupera puesta a cero, semántica de salida, DONTWAKE y fallos EAGAIN/EINVAL/ESRCH. | 10 / 5 |
| CD-20261218-016-04 | [PR_FUTEX_HASH_SET_SLOTS](../PR_FUTEX_HASH_SET_SLOTS.md) / [roff](../original/PR_FUTEX_HASH_SET_SLOTS.2const) | Hash deformado (hah/hachilla), condición de tamaño poco clara. | Aclara tabla hash privada/global, mínimo y potencia de dos, memoria por entrada. | 9 / 2 |
| CD-20261218-016-05 | [dqblk](../dqblk.md) / [roff](../original/dqblk.2type) | Límites hard/soft y QIF_* ambiguos; exceso de archivos mal expresado. | Relaciona cada campo con límite duro/blando, número de inodos y máscara de validez. | 7 / 2 |
| CD-20261218-016-06 | [wait4](../wait4.md) / [roff](../original/wait4.2) | Feature test macros, rusage y distinción proceso hijo/envoltorio deformados. | Restituye requisitos de glibc y equivalencias waitpid; distingue función wait3 de syscall wait4. | 9 / 8 |
| CD-20261218-016-07 | [UFFDIO_WRITEPROTECT](../UFFDIO_WRITEPROTECT.md) / [roff](../original/UFFDIO_WRITEPROTECT.2const) | Userfaultfd y page fault deformados; errata del nombre de estructura en el roff. | Aclara activación WP, DONTWAKE solo al desproteger, reintento y errata explícita. | 10 / 5 |
| CD-20261218-016-08 | [F_GETFL](../F_GETFL.md) / [roff](../original/F_GETFL.2const) | Descripción de archivo abierto y atributo append-only deficientemente expresados. | Separa descriptores compartidos/estado, modos y restricciones de F_SETFL. | 10 / 2 |
| CD-20261218-016-09 | [io_getevents](../io_getevents.md) / [roff](../original/io_getevents.2) | Límites de eventos corruptos (min_nr`s), redondeo y retorno parcial mal formulados. | Recupera granularidad, bloqueo hasta mínimo, retorno por timeout/señal y diferencia libaio. | 10 / 2 |
| CD-20261218-016-10 | [migrate_pages](../migrate_pages.md) / [roff](../original/migrate_pages.2) | Máscaras old/new concatenadas, privilegio del iniciador e impuesto por kernel ambiguos. | Aclara permisos UID/CAP_SYS_NICE, punteros y límites, resultado de páginas no migradas. | 10 / 2 |
| CD-20261218-016-11 | [pkey_alloc](../pkey_alloc.md) / [roff](../original/pkey_alloc.2) | PKEY_DISABLE_WRITE perdió la restricción a escritura; claves traducidas como teclas. | Distingue bloqueo de todo acceso a datos y solo escritura, ciclo de asignación/liberación y garantía PKRU. | 11 / 2 |
| CD-20261218-016-12 | [remap_file_pages](../remap_file_pages.md) / [roff](../original/remap_file_pages.2) | Emulación dentro del kernel quedó como canal y hugetlbfs deformado; redondeo sin traducir. | Restituye historia, VMA, redondeo descendente de ambas cantidades y sistemas de archivos. | 10 / 2 |
| CD-20261218-016-13 | [PR_SET_UNALIGN](../PR_SET_UNALIGN.md) / [roff](../original/PR_SET_UNALIGN.2const) | Unaligned convertido en acceso no deseado y tile en ficha. | Restituye control de alineación, señal SIGBUS y la arquitectura tile; documenta arg2/flag. | 9 / 2 |
| CD-20261218-016-14 | [PR_RISCV_SET_ICACHE_FLUSH_CTX](../PR_RISCV_SET_ICACHE_FLUSH_CTX.md) / [roff](../original/PR_RISCV_SET_ICACHE_FLUSH_CTX.2const) | fence.i traducido como vallas/cerca; ejemplo pierde el sumando uno. | Preserva mnemónico y coherencia al migrar solamente, ámbitos por proceso/hilo, nop sin SMP y significado del ejemplo. | 8 / 5 |
| CD-20261218-016-15 | [F_DUPFD](../F_DUPFD.md) / [roff](../original/F_DUPFD.2const) | Close-on-exec mal traducido y límite por proceso deformado. | Distingue duplicación con FD_CLOEXEC y la semántica de EMFILE. | 11 / 2 |
| CD-20261218-016-16 | [FUTEX_WAIT_REQUEUE_PI](../FUTEX_WAIT_REQUEUE_PI.md) / [roff](../original/FUTEX_WAIT_REQUEUE_PI.2const) | Waiter/camarero, requeue y alineación de cuatro bytes deformados. | Restituye transición sin PI→PI, opción de despertar sin traslado, plazo absoluto y retorno. | 9 / 2 |
| CD-20261218-016-17 | [FUTEX_CMP_REQUEUE](../FUTEX_CMP_REQUEUE.md) / [roff](../original/FUTEX_CMP_REQUEUE.2const) | Semántica de comparación, atomicidad, thundering herd, retorno y alineación muy deformadas. | Restituye conteos val/val2/val3, cola destino, desbloqueo sucesivo y cálculo de hilos trasladados; mantiene afirmación visible de atomicidad y deja constancia del FIXME fuente. | 9 / 3 |
| CD-20261218-016-18 | [getsockopt](../getsockopt.md) / [roff](../original/getsockopt.2) | Nivel de API, optlen entrada/salida, booleanos y Netfilter mal redactados. | Recompone condiciones de selección de protocolo, tamaños de búfer, retornos y errores. | 10 / 2 |
| CD-20261218-016-19 | [lookup_dcookie](../lookup_dcookie.md) / [roff](../original/lookup_dcookie.2) | Sufijo literal (deleted) traducido, unicidad de cookie omitida. | Preserva cadena exacta, identidad única, referencia del kernel y capacidad CAP_SYS_ADMIN. | 10 / 2 |
| CD-20261218-016-20 | [tkill](../tkill.md) / [roff](../original/tkill.2) | Uso interno de biblioteca de hilos y EAGAIN por memoria mal expresados. | Distingue tgkill vs kill, riesgo histórico de reutilización tid, ambos EAGAIN y alcance de interfaz directa. | 10 / 4 |

## Límites y reservas documentales

- El comentario FIXME del roff de FUTEX_CMP_REQUEUE cuestiona si forma parte de la operación atómica todo el traslado o solo la decisión de qué hilos trasladar/despertar. Se conserva el enunciado visible del original; el FIXME queda explicitado aquí. Su retorno incluye despertados y reencolados, mientras que la página FUTEX_REQUEUE revisada en CD-20261218-013 describe solo despertados. No se armonizan sin cotejar implementación.
- UFFDIO_WRITEPROTECT contiene `ufdio_range` en prosa del original; se documenta la errata y se usa `uffdio_range` como en su propia sinopsis. PR_SET_UNALIGN usa arg2 en prosa y flag en sinopsis; se conserva la referencia explicada.
- remap_file_pages está obsoleta y emulada según su historia; lookup_dcookie se traduce según la fuente y no se presume disponibilidad. No se han corregido declaraciones literales del original ni se ha compilado el ejemplo RISC-V.
- No se atribuye aprobación al autor ni se modifican postulados constitutivos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
