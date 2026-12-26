# Interfaz externa del kernel vanilla Linux 6.18.66 — edición española

> [Fuentes versionadas](../README.md) · [Registro editorial](../registro.md) · [Superficies expuestas](../../README.md) · [Inicio de maGNUx](../../../../../README.md)

**Primer corte documental: 17-12-2026.** Traducción técnica no oficial, asistida por IA, pendiente de revisión humana. La fuente inglesa se conserva íntegra por unidad, con su licencia y sus avisos. No se añaden postulados ni se modifica el kernel.

**[Biblioteca de manuales en castellano — 501/501 páginas cotejadas](syscalls/manual-es/README.md)** · [Registro de cotejo directo](syscalls/manual-es/auditoria-semantica/cotejo-directo.md) (22-12-2026).

## Delimitación del encargo

El requisito de investigación formulado por el autor es que xuped sea el único proceso autorizado a invocar la interfaz del kernel. Es un objetivo de maGNUx, no una propiedad demostrada de Linux. La documentación externa se estudia sin intervenir en las interfaces internas ni proponer en esta fase modificaciones del kernel vanilla. Las entradas de hardware, excepciones y acciones internas no son llamadas voluntarias de un proceso; se mantiene esa distinción sin presuponer una solución para todas las fronteras.

## Fuente fijada

- [Publicación del 30-11-2026](https://www.kernel.org/pub/linux/kernel/v6.x/).
- [Etiqueta original v6.18.66](https://kernel.googlesource.com/pub/scm/linux/kernel/git/stable/linux-stable/+/refs/tags/v6.18.66).
- Objeto tag `d2199cda202ca66d86c51ae2b38f5c1d282669b1` y commit `2c7bb1d0212c23234a9f85123eb7a36eecc76776`, corroborados en el árbol Git de Linux estable (Greg Kroah-Hartman).
- Se extrajeron los archivos por el commit exacto del [árbol fuente](https://github.com/gregkh/linux/tree/2c7bb1d0212c23234a9f85123eb7a36eecc76776). Los 8 archivos de referencia y los 3 archivos de licencia copiados al repositorio han sido cotejados mediante igualdad de sus hashes de objeto Git (blob) con los originales. No se descargó el tarball ni se comprobó su firma PGP; no se ha compilado ni ejecutado el kernel.

## Unidades publicadas

| ID | Traducción al español | Original inglés / datos | Cobertura | Familia previa |
|---|---|---|---|---|
| IEX-001 | [Guía UAPI: índice](es/uapi-index.md) | [Original](original/Documentation/userspace-api/index.rst) | Completa (índice) | KSE-01 |
| IEX-002 | [Descripción ABI: índice](es/abi-index.md) | [Original](original/Documentation/admin-guide/abi.rst) | Completa (índice) | KSE-01 |
| IEX-003 | [Estabilidad de la ABI](es/abi-readme.md) | [Original](original/Documentation/ABI/README) | Completa | KSE-01 |
| IEX-004 | [Tabla x86-64/x32](es/syscall-64.md) | [Original](original/arch/x86/entry/syscalls/syscall_64.tbl) | Comentarios; tabla íntegra original | KSE-01, KSE-09 |
| IEX-005 | [Tabla i386](es/syscall-32.md) | [Original](original/arch/x86/entry/syscalls/syscall_32.tbl) | Comentarios; tabla íntegra original | KSE-01, KSE-09 |
| IEX-006 | [no_new_privs](es/no_new_privs.md) | [Original](original/Documentation/userspace-api/no_new_privs.rst) | Completa | KSE-15 |
| IEX-007 | [Filtrado seccomp BPF](es/seccomp_filter.md) | [Original](original/Documentation/userspace-api/seccomp_filter.rst) | Completa; salvedades de cotejo | KSE-15 |
| IEX-008 | [Cabecera UAPI de seccomp](es/seccomp-uapi.md) | [Original](original/include/uapi/linux/seccomp.h) | Comentarios; cabecera íntegra original | KSE-15 |

Los índices Sphinx se han convertido a enlaces Markdown. Los archivos originales son la referencia; las tablas de llamadas y la cabecera se mantienen literalmente y solo sus comentarios se traducen. La edición incluye los textos de licencia originales: [COPYING](original/COPYING), [GPL-2.0](original/LICENSES/preferred/GPL-2.0) y [Linux-syscall-note](original/LICENSES/exceptions/Linux-syscall-note). Se respetan las licencias por archivo y no se atribuye la autoría de Linux a maGNUx.

## Catálogo íntegro de syscalls (17-12-2026)

[Índice alfabético de los 470 nombres](syscalls/README.md) · [Tabla numérica x86-64/x32: 419 filas](syscalls/tabla-x86-64.md) · [Tabla numérica i386: 459 filas](syscalls/tabla-i386.md) · [Siete fichas iniciales en castellano](syscalls/fichas-iniciales.md).

El índice no excluye entradas históricas ni está limitado a SysVinit. **[Repertorio funcional español de las 470 denominaciones](syscalls/referencia-es.md)**: finalidad, destino de tabla, fuente de consulta, declaraciones encontradas y errores/capacidades mencionados. [Biblioteca de manuales en castellano](syscalls/manual-es/README.md): 260 páginas canónicas de man-pages 6.20 relacionadas con syscalls y 241 páginas canónicas adicionales para las constantes y tipos. Las 501 traducciones íntegras cuentan con cotejo directo por asistente; revisión humana y validación en ejecución pendientes. De las 470 denominaciones de syscall, 447 enlazan a una página; las 23 restantes no tienen una página localizada en la edición y conservan sus referencias al código fuente. La ficha funcional y la página íntegra son materiales distintos, ambos enlazados. [Fuentes fijadas de man-pages 6.20](syscalls/fuentes-man-pages.md) · [Inventario de las 372 entradas de man2const y man2type](syscalls/constantes-tipos.md), enlazadas a sus páginas traducidas. [Cotejo semántico inicial](syscalls/manual-es/auditoria-semantica/README.md): cribado automático de 501 páginas y 206 correcciones contextualizadas en 104 páginas. [Cotejo directo posterior](syscalls/manual-es/auditoria-semantica/cotejo-directo.md): 501/501 páginas, 119 lotes. La revisión humana, la validación técnica y las demás superficies ABI/UAPI permanecen abiertas.

## Localización de la frontera de llamadas x86

El recuento documental de filas con número de syscall de las tablas originales da:

| Tabla | Etiqueta ABI | Filas |
|---|---|---:|
| syscall_64.tbl | common | 336 |
| syscall_64.tbl | 64 | 47 |
| syscall_64.tbl | x32 | 36 |
| syscall_32.tbl | i386 | 459 |

No son cifras de llamadas distintas efectivamente habilitadas. La tabla x86-64 contiene 419 filas, de las cuales 383 se etiquetan common o 64. La tabla i386 contiene 459 filas. Algunas tienen funciones de compatibilidad o entradas no implementadas; el recuento documental no certifica que un kernel compilado con cierta configuración admita todas ellas. Los nombres de las funciones de entrada no son una API interna que el usuario deba invocar. Se usarán las tablas como referencia de números y ABI, no como prueba de exclusividad.

**Contraste documental AX-05:** el repertorio, la página traducida, una cabecera UAPI, el código de implementación y la configuración efectiva responden a preguntas distintas. Para establecer una garantía de la operación concreta no basta una fila del inventario ni la estabilidad de su nombre; conservar su procedencia y confrontar, cuando proceda, la edición independiente de man-pages y la revisión de Linux objeto del ensayo. Por ejemplo, `futex_requeue` tiene entrada en las tablas base aunque no se localizó página asociada en man-pages 6.20: prueba de presencia en el catálogo, no caracterización de todo su contrato. [Criterio documental y estados](../../../../notas/metodologia-investigacion.md#condicion-documental-ax-05). No extrapolar a POSIX, otras ABI ni compatibilidad binaria; sus contratos y condiciones se deberán contrastar por separado.

## Cotejos y límites esenciales

- El [índice UAPI](es/uapi-index.md) indica que gran parte de la documentación de la API reside fuera del árbol Linux, especialmente en [man-pages](https://www.kernel.org/doc/man-pages/). Para las páginas manuales de llamadas concretas habrá que fijar por separado su versión y licencia.
- [ABI y estabilidad](es/abi-readme.md): una interfaz estable no equivale por sí misma a una autorización; las interfaces internas y Kconfig no tienen por ello estabilidad de ABI.
- [seccomp BPF](es/seccomp_filter.md) distingue filtrado de aislamiento completo. La [cabecera UAPI](es/seccomp-uapi.md) advierte de los límites de las notificaciones al supervisor y de `SECCOMP_USER_NOTIF_FLAG_CONTINUE`. Se mantiene la advertencia y la discrepancia documental sobre los miembros de `struct seccomp_notif`, sin transformar la traducción en una especificación de xuped.
- No se ha certificado comportamiento ni duración de una ventana semiótica, ni probado que seccomp, PID 1 o una combinación de mecanismos alcance la exclusividad formulada por el autor.

## Continuación del corpus (localización inicial)

| Familia | Archivo fuente fijado | Alcance de extracción siguiente | Estado |
|---|---|---|---|
| KSE-03 | [Protocolo de arranque x86](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/arch/x86/boot.rst) | Fuera de la invocación por procesos; documentación de la frontera cargador/kernel. | Localizado; pendiente de traducción |
| KSE-03 | [Parámetros de arranque](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/admin-guide/kernel-parameters.txt) | Condiciones iniciales; no equivalen a ABI de syscall. | Localizado; pendiente de traducción |
| KSE-04 | [Initramfs, rootfs y ramfs](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/filesystems/ramfs-rootfs-initramfs.rst) | Separar entrega de control a userland y operaciones de montaje. | Localizado; pendiente de traducción |
| KSE-05 | [sysfs](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/filesystems/sysfs.rst) | Extraer interfaz exportada; no API interna de kobjects. | Localizado; pendiente de traducción |
| KSE-06 | [procfs](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/filesystems/proc.rst) | Extraer interfaces visibles; revisar estabilidad por entrada ABI. | Localizado; pendiente de traducción |
| KSE-12 | [ioctl](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/ioctl/ioctl-number.rst) | Números de operaciones por interfaz/dispositivo; identificar contratos específicos. | Localizado; pendiente de traducción |
| KSE-13 | [Netlink](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/netlink/intro.rst) | Mensajes y familias expuestas; revisar licencia BSD-3-Clause del archivo. | Localizado; pendiente de traducción |
| KSE-15 | [Landlock](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/landlock.rst) | Estudiar alcance de autorización y límites. | Localizado; pendiente de traducción |
| KSE-15 | [LSM](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/lsm.rst) | Interfaces de usuario, no API interna de módulos de seguridad. | Localizado; pendiente de traducción |
| KSE-01 | [Entradas x86](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/arch/x86/entry_64.rst) | Consultar únicamente para distinguir llamadas explícitas de interrupciones y excepciones; sin intervenir en sus rutinas. | Localizado; pendiente de traducción |
| KSE-09 | [unshare](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/unshare.rst) | Descripción de llamada y espacios de nombres; distinguir diseño interno. | Localizado; pendiente de traducción |

**[Inventarios de superficies](inventarios/README.md):** 659 archivos ABI (49 stable, 569 testing, 24 obsolete, 17 removed), 479 bajo Documentation/userspace-api, 963 bajo include/uapi y 50 bajo arch/x86/include/uapi. Inventarios de rutas y blobs, no traducciones ni recuento de operaciones. Pendiente el catálogo detallado de registros What/Description de cada archivo ABI, operaciones de cabeceras públicas, suboperaciones de ioctl, Netlink, sysfs/procfs y demás superficies. No se declara cerrado el corpus de interfaces ni se contabilizan como traducidos enlaces o títulos.

> [Registro editorial y trazabilidad](../registro.md) · [Fuentes versionadas](../README.md)
