# CD-20261218-007 — Memoria, E/S, identidad y estadísticas

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Manifiesto SHA-256 y blobs](cotejo-directo-007.json)

**18-12-2026.** 12 páginas nuevas; 86 de 501 acumuladas (17,17 %). Base: [commit previo](https://github.com/DeRootty/maGNUx/commit/303b6f990432255b3f2303a5e7581264f25c9b62). Originales roff fijados de Linux man-pages 6.20. No se repiten páginas de los seis lotes anteriores.

## Procedimiento y alcance

Comparación directa de todos los apartados visibles del original roff y de su traducción, incluida la sinopsis, condiciones, operadores, argumentos, errores, notas, historia y ejemplos. Se conservan las rectificaciones anteriores, los originales y licencias; se corrigen las unidades de sentido deformadas u omitidas. El manifiesto registra las huellas SHA-256 y los blobs Git del texto original, de la traducción previa y de la corregida. Se verifica el número de secciones y la conservación exacta de los bloques literales de la traducción anterior tras inspección directa del roff; se conservan las declaraciones y ejemplos de la fuente. No se ha ejecutado un formateador roff ni ensayado las llamadas; no se confunde la inspección directa con una prueba automática de equivalencia ni con validación humana.

## Correcciones y evidencia

| ID | Traducción / fuente | Discrepancia | Corrección y justificación | Secciones / bloques literales |
|---|---|---|---|---:|
| CD-20261218-007-01 | [get_kernel_syms](../get_kernel_syms.md) / [roff](../original/get_kernel_syms.2) | Marcadores de módulo, orden de carga y riesgo de corrupción de memoria deformados. | Aclara consulta con table NULL, tabla y dirección de carga, orden inverso, retirada y limitación de tamaño del búfer. | 9 / 3 |
| CD-20261218-007-02 | [mmap2](../mmap2.md) / [roff](../original/mmap2.2) | Fórmula de EINVAL deformada y unidad de 4096 bytes mal expresada. | Recupera multiplicación offset * 4096, desplazamientos por unidades de 4096, máximo de 2^44 bytes, excepción ia64 y ausencia x86-64. | 10 / 2 |
| CD-20261218-007-03 | [readahead](../readahead.md) / [roff](../original/readahead.2) | Omitida dirección del redondeo de offset; caché y extents deformados. | Restituye lectura anticipada, límites de página redondeados hacia abajo y hacia arriba, posición inalterada, y posible bloqueo al leer metadatos. | 12 / 2 |
| CD-20261218-007-04 | [removexattr](../removexattr.md) / [roff](../original/removexattr.2) | Terminación nula perdida y namespaces disjoint confundidos con descomunales. | Restituye pares nombre:valor, terminación de cadena, espacios disjuntos y diferencia de ruta, enlace y descriptor. | 9 / 2 |
| CD-20261218-007-05 | [_llseek](../_llseek.md) / [roff](../original/_llseek.2) | Terminología de descripción abierta, desplazamiento y tipo con signo deformada. | Restituye construcción exacta de desplazamiento de 64 bits (offset_high &lt;&lt; 32) \| offset_low, relación con whence, salida result y retorno separado. | 9 / 2 |
| CD-20261218-007-06 | [io_cancel](../io_cancel.md) / [roff](../original/io_cancel.2) | Outstanding traducido como asombrosa y cola de finalización imprecisa; referencia de fuente a io_getevents(3) potencialmente confusa. | Recupera operación pendiente, intención de cancelación, entrega del evento mediante result y distinción de cola; conserva y señala referencia original. | 10 / 2 |
| CD-20261218-007-07 | [iopl](../iopl.md) / [roff](../original/iopl.2) | ENOSYS confundido con no ampliada; historia de herencia y privilegios de E/S deformada. | Restituye alcance por hilo, CAP_SYS_RAWIO, valores, obsolescencia y advertencias históricas; conserva formulación general de herencia y precisión posterior de la fuente. | 10 / 2 |
| CD-20261218-007-08 | [setfsuid](../setfsuid.md) / [roff](../original/setfsuid.2) | Set-user-ID guardado y FSUID actual deformados; ausencia de advertencia histórica explícita y explicación de permisos de señales ilegible. | Restituye relación FSUID/EUID, condiciones de éxito, vulnerabilidad histórica y cambio Linux 2.0, retorno ambiguo y diferencia de glibc. | 9 / 2 |
| CD-20261218-007-09 | [shutdown](../shutdown.md) / [roff](../original/shutdown.2) | SHUT_RD y SHUT_WR traducidos como desahuciar/desahuyentar, no como impedir recepción/transmisión. | Restituye las tres alternativas de how, cierre parcial o total, errores y comprobaciones históricas por dominio. | 11 / 2 |
| CD-20261218-007-10 | [uname](../uname.md) / [roff](../original/uname.2) | Se omitía release y se confundía utsname con nombre de usuario; ABI histórica deformada. | Restituye campos compilados y configurados, terminación nula, tres entradas históricas y relación con /proc/sys/kernel/. | 11 / 3 |
| CD-20261218-007-11 | [ustat](../ustat.md) / [roff](../original/ustat.2) | Omitida última frase HP-UX sobre número actual de inodos libres; ENOSYS histórico ambiguo. | Recupera ambos casos de inodos, campos no implementados terminados en ceros, error de versiones anteriores y alternativa statfs. | 9 / 3 |
| CD-20261218-007-12 | [brk](../brk.md) / [roff](../original/brk.2) | Program break deformado en descanso e intervalo; omitida liberación al reducirlo y puntero de error malformado. | Restituye asignación/liberación, valor previo de sbrk, `(void *) -1`, ENOMEM; preserva rectificación anterior sobre diferencia brk de glibc frente a syscall. | 9 / 3 |

## Límites

En `io_cancel`, la nota del original remite a `io_getevents(3)` aun cuando la página y el enlace de Véase también corresponden a `io_cancel(3)`; se conserva y señala esta posible incoherencia. En `iopl`, se conserva la formulación general sobre herencia de permisos y la precisión histórica posterior de la fuente sobre Linux 3.7. No se ha resuelto ninguna discrepancia de la fuente mediante pruebas de ejecución. El cotejo documental no demuestra que Linux 6.18.66 implemente todas las funciones descritas ni que estas páginas cubran todas las suboperaciones de las interfaces. Ninguna corrección implica aprobación del autor ni cambios de postulados constitutivos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
