# CD-20261218-004 — Descriptores, sincronización, tiempos, credenciales y rutas

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Manifiesto SHA-256 y blobs](cotejo-directo-004.json)

**18-12-2026.** 13 páginas nuevas; 44 de 501 acumuladas (8,78 %). Base: [commit previo](https://github.com/DeRootty/maGNUx/commit/c3cabffa7f29ce6abfb092f03f59526067e7e9c1). Originales roff fijados de Linux man-pages 6.20. No se repiten páginas de los tres lotes anteriores.

## Procedimiento y alcance

Comparación directa de todos los apartados visibles del original roff y de su traducción, incluida la sinopsis, condiciones, operadores, argumentos, errores, notas, historia y ejemplos. Se conservan las rectificaciones anteriores, los originales y licencias; se corrigen las unidades de sentido deformadas u omitidas. El manifiesto registra las huellas SHA-256 y los blobs Git del texto original, de la traducción previa y de la corregida. Se verifica la igualdad del número de secciones y la conservación de los bloques literales anteriores. En sigprocmask se recupera expresamente la primera inclusión de cabecera, que faltaba como bloque de código. No se ha ejecutado un formateador roff ni ensayado las llamadas; no se confunde la inspección directa con una prueba automática de equivalencia ni con validación humana.

## Correcciones y evidencia

| ID | Traducción / fuente | Discrepancia | Corrección y justificación | Secciones / bloques literales |
|---|---|---|---|---:|
| CD-20261218-004-01 | [dup](../dup.md) / [roff](../original/dup.2) | Confusión entre descripción abierta y descriptor, offset e indicadores; ENOMEM y EMFILE; condición monohilo mal traducida. | Se recupera la semántica compartida del desplazamiento y del estado, independencia FD_CLOEXEC, cierre/reutilización atómicos, límites y condición para evitar carreras. Código contrastado y conservado. | 10 / 5 |
| CD-20261218-004-02 | [pipe](../pipe.md) / [roff](../original/pipe.2) | Extremos de escritura y lectura indistintos; omisión del comportamiento byte a byte y salida estándar en el ejemplo; mecanismo de notificación deformado. | Restituye dirección de los extremos, búfer del kernel, modo paquete, notificaciones, errores y descripción completa del ejemplo; conserva todas las variantes de código y ABI. | 11 / 8 |
| CD-20261218-004-03 | [fsync](../fsync.md) / [roff](../original/fsync.2) | Omitida espera hasta confirmación de dispositivo; vaciado confundido con eliminar/desactivar; metadatos y write-back deformados. | Restituye espera bloqueante, alcance de datos/metadatos, fsync del directorio, diferencias fdatasync, notificación EIO y vaciado frente a desactivación de caché. | 10 / 5 |
| CD-20261218-004-04 | [nanosleep](../nanosleep.md) / [roff](../original/nanosleep.2) | Punteros *duration/*rem deformados; espera activa y deriva temporal mal expresadas. | Restituye punteros, condición de EINTR, granularidad, CLOCK_MONOTONIC/REALTIME, espera activa histórica y deriva ante interrupciones repetidas. | 12 / 3 |
| CD-20261218-004-05 | [chroot](../chroot.md) / [roff](../original/chroot.2) | Omitida la advertencia explícita sobre traslado de directorio; sandbox y ruta deformados; ENOMEM invertido. | Restituye el alcance limitado a resolución de rutas, advertencia de ausencia de aislamiento completo, directorio de trabajo y descriptores abiertos, capacidad y herencia; conserva ejemplo de la fuente. | 10 / 4 |
| CD-20261218-004-06 | [time](../time.md) / [roff](../original/time.2) | Años bisiestos/segundos intercalares y trap de vDSO mal traducidos; retorno anterior a Epoch confuso. | Restituye semántica de Epoch, EOVERFLOW 2038, elección ABI, vDSO y SIGSEGV, fórmula POSIX y limitación de errno. | 11 / 2 |
| CD-20261218-004-07 | [times](../times.md) / [roff](../original/times.2) | Confusión de waited-for con hijos esperados y ticks con relojes/garrapatas; omitido estado obsoleto de CLK_TCK. | Restituye contabilidad de descendientes al retorno de wait, unidades y desbordamiento, condición histórica de SIGCHLD y número de ticks. Conserva tms en EFAULT tal como figura en fuente. | 12 / 4 |
| CD-20261218-004-08 | [setresuid](../setresuid.md) / [roff](../original/setresuid.2) | Guardado y UID/GID del sistema de archivos deformados; modalidad de comprobación histórica de EAGAIN y NPTL. | Restituye conjunto de valores permitidos sin privilegios, capacidad, centinela -1, UID/GID de filesystem siempre igual al efectivo, errores y credenciales por hilo. | 10 / 2 |
| CD-20261218-004-09 | [setreuid](../setreuid.md) / [roff](../original/setreuid.2) | Condiciones permitidas de EPERM estaban deformadas; POSIX no especificaba bien la asignación del UID real; UID guardado ambiguo. | Restituye tres excepciones de EPERM, efecto sobre UID guardado, centinela -1, permisos y diferencia de POSIX/Linux, NPTL e historia. | 10 / 3 |
| CD-20261218-004-10 | [sigprocmask](../sigprocmask.md) / [roff](../original/sigprocmask.2) | La primera inclusión de cabecera era '#include Identificacional.h'; tipos y tamaños, conjuntos y grupos de señales deformados. | Se restituye #include &lt;signal.h&gt; conforme a fuente, sinopsis, set/oldset y selección de máscara, tamaño de conjunto, transición a rt_sigprocmask y restricciones de señales. | 11 / 6 |
| CD-20261218-004-11 | [mkdir](../mkdir.md) / [roff](../original/mkdir.2) | ACL predeterminada y semántica set-group-ID impropias; ENOMEM invertido y EDQUOT sin titular. | Restituye fórmula mode/umask, permisos, grupo propietario y herencia, dirfd, cuotas, asignación UID/GID y alternativa glibc. | 11 / 5 |
| CD-20261218-004-12 | [umount](../umount.md) / [roff](../original/umount.2) | Desmontaje confundido con inscripción/incontable; propagación de pares y esclavos deformada; referencia a fuente omitida. | Restituye capacidad necesaria, fuerza y pérdida de datos, expiración EAGAIN y exclusiones, desmontaje diferido, propagación y condiciones de MS_REC/MS_PRIVATE. | 10 / 2 |
| CD-20261218-004-13 | [unlink](../unlink.md) / [roff](../original/unlink.2) | EACCES omitía permiso de escritura; EPERM hablaba de enlazar en vez de desenlazar; ENOMEM invertido. | Restituye diferencia nombre/archivo aún abierto, eliminación de enlaces, flags, condiciones UID y sticky, inmutabilidad, NFS y los errores adicionales de unlinkat. | 10 / 5 |

## Límites

Se conserva la referencia a `tms` en el error EFAULT de `times`, tal como aparece en el original; no se corrige unilateralmente la fuente. El cotejo documental no demuestra que Linux 6.18.66 implemente todas las funciones descritas ni que estas páginas cubran todas las suboperaciones de las interfaces. Ninguna corrección implica aprobación del autor ni cambios de postulados constitutivos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
