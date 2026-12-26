# CD-20261218-005 — Grupos, descriptores, bloqueos y nodos de archivos

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Manifiesto SHA-256 y blobs](cotejo-directo-005.json)

**18-12-2026.** 10 páginas nuevas; 54 de 501 acumuladas (10,78 %). Base: [commit previo](https://github.com/DeRootty/maGNUx/commit/a544a0ce203fd84ac16f458d89755fdfc7fada45). Originales roff fijados de Linux man-pages 6.20. No se repiten páginas de los cuatro lotes anteriores.

## Procedimiento y alcance

Comparación directa de todos los apartados visibles del original roff y de su traducción, incluida la sinopsis, condiciones, operadores, argumentos, errores, notas, historia y ejemplos. Se conservan las rectificaciones anteriores, los originales y licencias; se corrigen las unidades de sentido deformadas u omitidas. El manifiesto registra las huellas SHA-256 y los blobs Git del texto original, de la traducción previa y de la corregida. Se verifica el número de secciones y la conservación exacta de los bloques literales de la traducción anterior tras inspección directa del roff; se conservan incluso las particularidades de las declaraciones y ejemplos de la fuente. No se ha ejecutado un formateador roff ni ensayado las llamadas; no se confunde la inspección directa con una prueba automática de equivalencia ni con validación humana.

## Correcciones y evidencia

| ID | Traducción / fuente | Discrepancia | Corrección y justificación | Secciones / bloques literales |
|---|---|---|---|---:|
| CD-20261218-005-01 | [socketpair](../socketpair.md) / [roff](../original/socketpair.2) | EMFILE confundía límite por proceso con procesamiento; identificación del par y requisito POSIX mal expresados. | Se restituye el significado de los argumentos, descriptores devueltos, inalterabilidad de sv en fallo, límite por proceso y portabilidad. | 10 / 2 |
| CD-20261218-005-02 | [close_range](../close_range.md) / [roff](../original/close_range.2) | CLOSE_RANGE_CLOEXEC, UNSHARE y la optimización de tabla estaban deformados; oración truncada, ENOMEM invertido y conflicto seccomp mal expresado. | Restituye límites inclusivos, errores ignorados, cierre en exec frente a cierre inmediato, tabla no compartida, condición de optimización y relación entre preparación de exec y perfil seccomp. | 11 / 7 |
| CD-20261218-005-03 | [getgroups](../getgroups.md) / [roff](../original/getgroups.2) | La descripción omitía la sincronización de credenciales de todos los hilos por NPTL; se deformaban las macros y la consulta de tamaño. | Recupera semántica de size=0, pertenencia efectiva no especificada, CAP_SETGID en el espacio de nombres, denegación de setgroups, herencia y coordinación de credenciales por señales. | 12 / 8 |
| CD-20261218-005-04 | [setpgid](../setpgid.md) / [roff](../original/setpgid.2) | Macros de prueba, tuberías shell y condiciones de grupos huérfanos deformadas. | Recupera PGID y pertenencia a sesión, versiones POSIX/BSD, condiciones EACCES/EPERM/ESRCH, señales del terminal y condición de envío de SIGHUP seguida de SIGCONT. | 10 / 9 |
| CD-20261218-005-05 | [flock](../flock.md) / [roff](../original/flock.2) | Omitida liberación al cerrar todos los descriptores duplicados; conversión compartido/exclusivo y efectos de close deformados. | Restituye alcance de descripción abierta, liberación, falta de atomicidad e interbloqueos, y excepciones de NFS/SMB, incluidos bloqueos obligatorios CIFS y EACCES. | 11 / 2 |
| CD-20261218-005-06 | [lseek](../lseek.md) / [roff](../original/lseek.2) | Condición de fallo SEEK_DATA/SEEK_HOLE confundía final con más allá del final; almacenamiento disperso y dispositivo seekable deformados. | Restituye los desplazamientos de la descripción abierta, semántica y límites de SEEK_DATA/SEEK_HOLE, hueco implícito, ausencia de garantía de mapa físico, errores y O_APPEND. | 11 / 2 |
| CD-20261218-005-07 | [readlink](../readlink.md) / [roff](../original/readlink.2) | Truncamiento silencioso y ausencia de byte nulo deficientemente traducidos; ENOMEM invertido y conducta ante PATH_MAX deformada. | Restituye tamaño y terminación del búfer, resolución relativa/absoluta/dirfd vacío, valor devuelto y comprobación de carrera de tamaño, alternativa glibc y portabilidad. | 11 / 8 |
| CD-20261218-005-08 | [truncate](../truncate.md) / [roff](../original/truncate.2) | EACCES no expresaba permiso de escritura y diferencia open-for-writing/writable deformada; la condición de XSI omitía sistemas nativos. | Restituye reducción/ampliación, desplazamiento inalterado, actualización de tiempos y posible borrado de bits, permisos, EACCES, sellos, posturas XSI y ABI. | 12 / 4 |
| CD-20261218-005-09 | [symlink](../symlink.md) / [roff](../original/symlink.2) | EACCES omitía permiso de escritura; propietario, sticky bit y resolución de .. confusos; ENOMEM invertido. | Restituye comprobaciones de permisos y titularidad, resolución de ruta de destino, enlace colgante, no sobrescritura, ENOENT y distinción de enlace duro. | 10 / 7 |
| CD-20261218-005-10 | [mknod](../mknod.md) / [roff](../original/mknod.2) | Operador AND de la máscara de permisos se había convertido en &gt;; FIFO y tipos de nodo deformados; cuota sin sujeto y ENOMEM invertido. | Recupera `mode & ~umask`, tipos especiales y números major/minor, propietario UID/GID efectivo, semántica BSD/set-group-ID, CAP_MKNOD y portabilidad XSI. | 11 / 5 |

## Límites

Se conserva la formulación de origen en la nota final de `symlink` sobre eliminación de un nombre; debe leerse junto con `unlink(2)` para el caso de descriptores aún abiertos. Se conserva asimismo la repetición de EBADF/EINVAL de `truncate` y las declaraciones de tamaño con sintaxis de la fuente de `readlink`; no se corrige unilateralmente la fuente. El cotejo documental no demuestra que Linux 6.18.66 implemente todas las funciones descritas ni que estas páginas cubran todas las suboperaciones de las interfaces. Ninguna corrección implica aprobación del autor ni cambios de postulados constitutivos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
