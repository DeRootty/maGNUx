# CD-20261218-015 — Etiquetas, claves, hilos, mensajes y opciones IPv6

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Manifiesto SHA-256 y blobs](cotejo-directo-015.json)

**18-12-2026.** 10 páginas canónicas nuevas; 276 de 501 acumuladas (55,09 %). Base: [commit previo](https://github.com/DeRootty/maGNUx/commit/8b085bb1a3a35caf1819c323a227ed5a1ea0f40b). Originales roff fijados de Linux man-pages 6.20. No se repiten páginas de los catorce lotes anteriores.

## Procedimiento y alcance

Comparación directa de todos los apartados visibles del original roff y de su traducción, incluida la sinopsis, condiciones, operadores, argumentos, errores, notas, historia y ejemplos. Se conservan las rectificaciones anteriores, los originales y licencias; se corrigen las unidades de sentido deformadas u omitidas. El manifiesto registra las huellas SHA-256 y los blobs Git del texto original, de la traducción previa y de la corregida. Se comprueba el número de secciones (95 en total) y la conservación exacta de los 28 bloques literales de la traducción anterior tras inspección directa del roff; se restituye la tabla de atributos de mq_unlink. No se ha ejecutado un formateador roff. Las páginas de constantes y tipos son páginas canónicas del inventario y se cuentan una sola vez, no como llamadas independientes.

## Correcciones y evidencia

| ID | Traducción / fuente | Discrepancia | Corrección y justificación | Secciones / bloques literales |
|---|---|---|---|---:|
| CD-20261218-015-01 | [FS_IOC_SETFSLABEL](../FS_IOC_SETFSLABEL.md) / [roff](../original/FS_IOC_SETFSLABEL.2const) | Online y terminación nula poco explícitos. | Aclara que es operación en uso, privilegio de escritura de etiqueta y límites de cadena. | 10 / 2 |
| CD-20261218-015-02 | [UFFDIO_SET_MODE](../UFFDIO_SET_MODE.md) / [roff](../original/UFFDIO_SET_MODE.2const) | Bit distinto traducido como poco más; userfaultfd como usuario y serialización deformada. | Restituye condiciones de transición y EINVAL, separa la historia 7.2 del objetivo 6.18.66. | 10 / 5 |
| CD-20261218-015-03 | [PR_SET_NAME](../PR_SET_NAME.md) / [roff](../original/PR_SET_NAME.2const) | Ruta fragmentada y truncamiento sin aviso poco claro. | Recupera límite de 16 bytes incluyendo NUL, nombre del hilo invocante y ruta de proc. | 10 / 2 |
| CD-20261218-015-04 | [PR_MPX_ENABLE_MANAGEMENT](../PR_MPX_ENABLE_MANAGEMENT.md) / [roff](../original/PR_MPX_ENABLE_MANAGEMENT.2const) | Bounds tables, spilling, long mode y herencia mal traducidos. | Restituye tablas de límites, excepciones y gestión histórica; indica eliminación desde Linux 5.4. | 9 / 3 |
| CD-20261218-015-05 | [KEYCTL_LINK](../KEYCTL_LINK.md) / [roff](../original/KEYCTL_LINK.2const) | Clave y llavero confundidos; recursive traducido como frecuente. | Restablece dirección del enlace, permisos diferenciados, restricción de ciclos y profundidad 6. | 10 / 2 |
| CD-20261218-015-06 | [KEYCTL_GET_PERSISTENT](../KEYCTL_GET_PERSISTENT.md) / [roff](../original/KEYCTL_GET_PERSISTENT.2const) | Real UID del invocante confundido con destinatario; llavero persistente convertido en núcleo. | Aclara ámbito de CAP_SETUID, renovación del plazo y reclamación de objetos. | 10 / 3 |
| CD-20261218-015-07 | [mq_unlink](../mq_unlink.md) / [roff](../original/mq_unlink.3) | Thread safety convertido en seguridad de los panes y cierre de descriptores mal expresado. | Restituye destrucción diferida hasta cerrar descriptores, y atributo MT-Safe. | 10 / 2 |
| CD-20261218-015-08 | [VFAT_IOCTL_READDIR_BOTH](../VFAT_IOCTL_READDIR_BOTH.md) / [roff](../original/VFAT_IOCTL_READDIR_BOTH.2const) | La detección de fin de directorio y ausencia del nombre largo se tradujeron de forma confusa. | Distingue d_reclen del nombre corto y del largo y retorno 1/0/-1; se mantienen ejemplo y estructura literal tal como figuran en roff. | 10 / 5 |
| CD-20261218-015-09 | [KEYCTL_SESSION_TO_PARENT](../KEYCTL_SESSION_TO_PARENT.md) / [roff](../original/KEYCTL_SESSION_TO_PARENT.2const) | Se perdieron condiciones de UID, sesión, enlace y proceso monohilo. | Restituye modificación en la próxima transición de espacio, permisos, identidad efectiva y cuatro situaciones EPERM; resuelve erratas del original sin alterarlo. | 10 / 2 |
| CD-20261218-015-10 | [IPV6_RTHDR](../IPV6_RTHDR.md) / [roff](../original/IPV6_RTHDR.2const) | Hop count traducido como recuento de manguera. | Restituye semántica de seis opciones, tipos de socket y mensajes salientes. | 6 / 2 |

## Límites

UFFDIO_SET_MODE figura en la historia del original como Linux 7.2, posterior al kernel de referencia 6.18.66; se conserva como página del inventario man-pages 6.20 con una nota explícita que impide confundir cobertura documental con presencia de la operación. PR_MPX_ENABLE_MANAGEMENT es histórica (eliminada en 5.4). VFAT_IOCTL_READDIR_BOTH conserva el tipo literal `uint32_t short` indicado por el original, sin asumir que su declaración sea compilable; las firmas de IPV6_RTHDR también se conservan según roff. No se atribuye aprobación al autor ni se modifican postulados constitutivos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
