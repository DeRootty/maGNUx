# CD-20261218-014 — Terminales, memoria, descriptores y seguridad

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Manifiesto SHA-256 y blobs](cotejo-directo-014.json)

**18-12-2026.** 10 páginas canónicas nuevas; 266 de 501 acumuladas (53,09 %). Base: [commit previo](https://github.com/DeRootty/maGNUx/commit/a4eb0e78c64b88d82d3f7246e271a3f2ff28b841). Originales roff fijados de Linux man-pages 6.20. No se repiten páginas de los trece lotes anteriores.

## Procedimiento y alcance

Comparación directa de todos los apartados visibles del original roff y de su traducción, incluida la sinopsis, condiciones, operadores, argumentos, errores, notas, historia y ejemplos. Se conservan las rectificaciones anteriores, los originales y licencias; se corrigen las unidades de sentido deformadas u omitidas. El manifiesto registra las huellas SHA-256 y los blobs Git del texto original, de la traducción previa y de la corregida. Se comprueba el número de secciones (81 en total) y la conservación exacta de los 20 bloques literales de la traducción anterior tras inspección directa del roff; las expresiones C inline se restituyen del original. No se ha ejecutado un formateador roff. Las páginas de constantes y tipos son páginas canónicas del inventario y se cuentan una sola vez, no como llamadas independientes.

## Correcciones y evidencia

| ID | Traducción / fuente | Discrepancia | Corrección y justificación | Secciones / bloques literales |
|---|---|---|---|---:|
| CD-20261218-014-01 | [mount_attr](../mount_attr.md) / [roff](../original/mount_attr.2type) | Set/clear y campo ID-mapped deformados. | Aclara activación y borrado de indicadores y la obligación de rellenar con ceros. | 7 / 2 |
| CD-20261218-014-02 | [TIOCSPGRP](../TIOCSPGRP.md) / [roff](../original/TIOCSPGRP.2const) | Operador de indirección * desplazado y expresiones C rotas. | Restituye las tres equivalencias y el grupo en primer plano para terminales. | 7 / 2 |
| CD-20261218-014-03 | [FIONREAD](../FIONREAD.md) / [roff](../original/FIONREAD.2const) | Buffers y flushing traducidos como amortiguadores y rebobinado. | Recupera recuento y vaciado de búferes; conserva la doble condición de vaciado físico. | 6 / 2 |
| CD-20261218-014-04 | [PR_SET_THP_DISABLE](../PR_SET_THP_DISABLE.md) / [roff](../original/PR_SET_THP_DISABLE.2const) | Tokens de configuración traducidos al castellano; estático convertido en estadístico. | Conserva always/madvise/never, condiciones y herencia fork/execve. | 8 / 2 |
| CD-20261218-014-05 | [PR_SET_MM_ARG_START](../PR_SET_MM_ARG_START.md) / [roff](../original/PR_SET_MM_ARG_START.2const) | Límites superiores e inferiores y propiedad writable mal expresados. | Distingue ARG/ENV START/END y lectura/escritura y MAP_GROWSDOWN. | 9 / 2 |
| CD-20261218-014-06 | [PR_GET_SECCOMP](../PR_GET_SECCOMP.md) / [roff](../original/PR_GET_SECCOMP.2const) | Ramas de retorno y señal de terminación redactadas ambiguamente; ruta fragmentada. | Restituye modos 0, 2, estricto, señal y consulta alternativa desde 3.8, sin corregir la descripción del upstream. | 10 / 2 |
| CD-20261218-014-07 | [KEYCTL_SEARCH](../KEYCTL_SEARCH.md) / [roff](../original/KEYCTL_SEARCH.2const) | Breadth-first mal traducido como pantalón primero; identificación confundida con documentos. | Restituye recorrido en anchura, permisos search en cada nodo, límites, destino opcional y reemplazo de enlace. | 10 / 2 |
| CD-20261218-014-08 | [F_GETFD](../F_GETFD.md) / [roff](../original/F_GETFD.2const) | Close-on-exec traducido como cerca; multithread erróneo. | Aclara éxito o fallo de execve y preserva la advertencia de carrera con fork y la referencia a O_CLOEXEC. | 10 / 2 |
| CD-20261218-014-09 | [SO_PEERSEC](../SO_PEERSEC.md) / [roff](../original/SO_PEERSEC.2const) | Ejemplo de bytes foo corrupto; loopback y consulta SA por paquete omitidos. | Restituye las representaciones equivalentes de 3 y 4 bytes, las familias y versiones, y el tratamiento de contextos por NetLabel e IPsec. | 7 / 2 |
| CD-20261218-014-10 | [IP_TOS](../IP_TOS.md) / [roff](../original/IP_TOS.2const) | Filler data traducido como datos de artillería; orden de datagramas ambiguo. | Restituye datos de relleno y semántica de los cuatro valores TOS, prioridad y capacidad CAP_NET_ADMIN. | 7 / 2 |

## Límites

Se conserva la sinopsis de SO_PEERSEC e IP_TOS tal como está recogida en los originales fijados; el cotejo no corrige posibles inconsistencias de las firmas con las declaraciones reales. En SO_PEERSEC se restituye el significado de peer socket pese al error tipográfico socker en el nombre del original. PR_GET_SECCOMP reproduce el comportamiento descrito por la fuente, sin extrapolarlo a todas las configuraciones de filtro. No se atribuye aprobación al autor ni se modifican postulados constitutivos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
