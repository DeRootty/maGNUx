# Diferencial del manual español: man-pages 6.20 → 6.21

> [Índice diferencial](README.md) · [Manifiesto SHA-256 completo](man-pages.json) · [Biblioteca histórica de 501 páginas](../linux-6.18.66/interfaz-externa/syscalls/manual-es/README.md)

Man-pages 6.21 se publicó el 20-12-2026; es un proyecto independiente del kernel, documenta también la interfaz de la biblioteca C. Se descargaron los [tarballs originales](https://www.kernel.org/pub/linux/docs/man-pages/) y se verificó igualdad de su SHA-256 con [sha256sums.asc](https://www.kernel.org/pub/linux/docs/man-pages/sha256sums.asc); **no** se validó la firma OpenPGP. Base: `180f0d16a2142dd9671760ac0afeadcc25e861f695eb420293e1206a87ca083f`; destino: `074b40760c7cf9ad5c8c26e92616435d433870a5d78cbaf6269aeea11b833aa6`.

Los 501 nombres canónicos se obtuvieron del README histórico y se cruzaron con las 494 entradas de metadatos y las siete iniciales (hashes de fuentes-man-pages). Cada SHA-256 calculado de los originales 6.20 coincide con la huella registrada; no hay duplicados canónicos. Se comparó cada misma ruta en 6.21.

| Estado de las 501 páginas | Número |
|---|---:|
| Original idéntico byte a byte; traducción anterior reutilizable respecto a esta comparación | 364 |
| Original distinto; igualdad tras cribado de marcas/editorial | 83 |
| Original distinto; diferencia residual tras cribado | 54 |
| Ruta desaparecida | 0 |
| **Total original distinto** | **137** |

El cribado elimina temporalmente comentarios roff, líneas .TH, cambios de párrafo (.P, \\& y líneas vacías) y normaliza espacios, comillas y \\~; no se modifica ningún original. Los 83 casos requieren comprobar especialmente licencias, atribuciones, fecha/título y presentación de ejemplos antes de declarar equivalencia. Los 54 casos se identifican abajo por tipo de diferencia observada. La igualdad textual, incluso byte a byte, no implica igualdad del comportamiento del kernel. No se vuelve a contabilizar el cotejo anterior como revisión de 6.21.

## Diferencial de licencias, atribuciones y comentarios

Comprobación adicional de las 137 páginas modificadas: **4 cambian uno o más avisos SPDX, 4 modifican líneas de atribución de copyright, 14 modifican comentarios roff y 1 cambia el título/cabecera más allá de la fecha** (IP_HDRINCL). Las categorías se solapan; no son cambios de comportamiento. Los avisos se registran literalmente en `notice_review` del manifiesto. En particular, el resultado del cribado de texto no autoriza a reutilizar sin atención los avisos de 6.20.

| Página | Avisos SPDX de 6.20 | Avisos SPDX de 6.21 |
|---|---|---|
| bind(2) | Linux-man-pages-copyleft; BSD-4-Clause-UC | GPL-2.0-or-later; BSD-4-Clause-UC |
| connect(2) | Linux-man-pages-copyleft; BSD-4-Clause-UC | GPL-2.0-or-later; BSD-4-Clause-UC |
| iopl(2) | Linux-man-pages-copyleft | GPL-2.0-or-later |
| setreuid(2) | BSD-4-Clause-UC | GPL-2.0-or-later |

La coexistencia de varios avisos en un archivo no se interpreta como una expresión SPDX combinada: pueden corresponder a secciones distintas. Se preservarán los avisos completos y la nueva atribución al incorporar las fuentes de la edición 6.21; las traducciones y avisos históricos de 6.20 no se relicencian ni se sobrescriben.

Atribuciones añadidas: epoll_ctl(2), select(2), setreuid(2) y sync(2). Los demás cambios de comentarios afectan a referencias o nombres históricos de sistemas. La edición de 6.21 anuncia correcciones de copyright, por lo que estos cambios se registran separadamente de la ABI. [Anuncio del mantenedor](https://lkml.iu.edu/2612.2/10821.html).

## Nuevas entradas del manual de sección 2

También se compararon todas las entradas literales (incluidas remisiones) de man2, man2const y man2type: 885 → 889; 742 idénticas, 143 modificadas, cuatro incorporaciones, ninguna eliminación de ruta. No se cuentan aliases como operaciones adicionales. El manifiesto registra cada delta de esta inspección.

| Página nueva en 6.21 | Ya disponible en 6.18.66 | Consulta |
|---|---|---|
| file_getattr(2) | Syscall 468, desde Linux 6.17 según el manual | [Ficha ES](manual-es/file_getattr.md) |
| file_setattr(2) | Syscall 469, desde Linux 6.17 según el manual | [Ficha ES](manual-es/file_setattr.md) |
| F_CREATED_QUERY(2const) | Operación fcntl, desde Linux 6.12 según el manual | [Ficha ES](manual-es/F_CREATED_QUERY.md) |
| F_DUPFD_QUERY(2const) | Operación fcntl, desde Linux 6.10 según el manual | [Ficha ES](manual-es/F_DUPFD_QUERY.md) |

Las dos syscalls figuran en las tablas antiguas; las operaciones F_* figuran en el [código base fcntl.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fcntl.c). El manual 6.21 no incluye una página nominal man2 para listns, rseq_slice_yield ni fchroot: las fichas del [diferencial de syscalls](syscalls.md) se fundamentan en código y documentación del kernel. No se infiere que falte toda mención a ellas en cualquier documento externo.

## Primer registro semántico de los 54 residuos

Clasificación preliminar de los pasajes que no se igualan tras el cribado. No se declara cerrado el cotejo de las 137 páginas: faltan la incorporación íntegra de cambios a traducciones, revisión de avisos y verificación del contrato en ambos kernels. Las notas siguientes son adendas españolas de consulta y deben leerse junto al manual histórico correspondiente.

| Página de base | Diferencia observada 6.21 |
|---|---|
| [add_key.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/add_key.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [adjtimex.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/adjtimex.md) | El nuevo sinopsis separa clock_adjtime con _GNU_SOURCE y <time.h>; añade ERANGE cuando el desplazamiento de frecuencia queda fuera del intervalo del reloj indicado; cita max_adjustment de PTP. Contrastar kernel y libc. |
| [bind.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | EACCES: se explicita también falta de permiso de escritura en el directorio donde se crearía el socket, además de búsqueda en el prefijo. |
| [bpf.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/bpf.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [capget.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/capget.md) | Enlace a libcap cambia de HTTP a HTTPS. |
| [fanotify_init.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/fanotify_init.md) | FAN_REPORT_MNT: corrección histórica 6.14 → 6.15; las cabeceras fanotify.h son idénticas entre los dos kernels fijados. |
| [fanotify_mark.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/fanotify_mark.md) | FAN_MARK_MNTNS y FAN_MNT_ATTACH/FAN_MNT_DETACH: corrección de versión 6.14 → 6.15 (no incorporación posterior a 6.18.66). |
| [fcntl.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/fcntl.md) | Añade referencias a F_DUPFD_QUERY y F_CREATED_QUERY, ya implementadas en 6.18.66. Nuevas páginas específicas abajo. |
| [flock.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/flock.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [futex.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/futex.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [futex_waitv.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/futex_waitv.md) | Actualiza ejemplo de C: macro my_futex_waitv_a para derivar countof(w) del vector real; revisión de referencias. No cambia por sí mismo el contrato de la syscall. |
| [get_robust_list.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/get_robust_list.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [getgroups.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/getgroups.md) | Retira #include <stddef.h> del ejemplo. No equivale por sí mismo a una modificación de ABI. |
| [getpriority.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/getpriority.md) | Normaliza referencia a sched-nice-design.rst y elimina la anotación histórica desde 2.6.23; conservar como diferencia de documentación histórica. |
| [ioprio_set.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioprio_set.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [kexec_load.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/kexec_load.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [keyctl.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/keyctl.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [landlock_add_rule.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/landlock_add_rule.md) | Pasa de puertos TCP a TCP/UDP; distingue rango efímero global y por socket, incluye enlace explícito a IP_LOCAL_PORT_RANGE, bind implícito por envío UDP, precisa CONFIG_INET para EAFNOSUPPORT y documenta EINVAL por tipo de regla inválido. La cabecera 7.3.10 diferencia derechos TCP (ABI 4) y UDP (ABI 10). Verificar versión de ABI en ejecución. |
| [madvise.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/madvise.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [memfd_create.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/memfd_create.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [migrate_pages.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/migrate_pages.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [mmap.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/mmap.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [mount.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/mount.md) | Ajuste de frase que introduce un límite; no se observa cambio numérico en el pasaje. |
| [mount_setattr.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/mount_setattr.md) | Corrige referencia errónea perf_setattr → sched_setattr. |
| [perf_event_open.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/perf_event_open.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [personality.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/personality.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [ptrace.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/ptrace.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [rename.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/rename.md) | Elimina la afirmación de requisito CAP_MKNOD para RENAME_WHITEOUT. No concluir que se retiró una comprobación entre 6.18.66 y 7.3.10: debe investigarse la ruta VFS/filesystem y la historia previa. |
| [request_key.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/request_key.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [sched_setaffinity.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/sched_setaffinity.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [seccomp.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/seccomp.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [shmget.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/shmget.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [timerfd_create.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/timerfd_create.md) | Cambia la descripción de EINVAL para new_value: tv_nsec > 999999999 o tv_sec < 0; no deducir que ahora admite nanosegundos negativos. Ambos fs/timerfd.c llaman itimerspec64_valid; los dos validadores tienen blobs idénticos y rechazan tv_sec negativo y tv_nsec fuera de rango (incluido negativo por conversión a unsigned long). Corrección/precisión documental, no cambio observado del validador. |
| [unshare.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/unshare.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [userfaultfd.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/userfaultfd.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [fcntl_locking.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/fcntl_locking.md) | Actualiza referencia a linux.git/Documentation/filesystems y elimina explicación de rutas/nombres antiguos. Diferencia documental histórica. |
| [ioctl_eventpoll.2](../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl_eventpoll.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [IP_HDRINCL.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_HDRINCL.md) | Ajusta título/nombre de IPPROTO_IP a IP_HDRINCL. |
| [IP_RECVTTL.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_RECVTTL.md) | Sinopsis cambia int opt genérico por la constante IP_RECVTTL. |
| [KEYCTL_ASSUME_AUTHORITY.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_ASSUME_AUTHORITY.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [PR_MPX_ENABLE_MANAGEMENT.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_MPX_ENABLE_MANAGEMENT.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [PR_PAC_RESET_KEYS.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_PAC_RESET_KEYS.md) | Ajuste de puntuación y referencia al kernel. |
| [PR_RISCV_SET_ICACHE_FLUSH_CTX.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_RISCV_SET_ICACHE_FLUSH_CTX.md) | Cambio de presentación de nombres de programas de ejemplo. |
| [PR_SET_DUMPABLE.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_DUMPABLE.md) | Ajusta gramática y referencia al argumento dumpable en vez de arg2. |
| [PR_SET_FP_MODE.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_FP_MODE.md) | Corrección gramatical de la condición de compatibilidad O32 FPXX/O32 FP64A. |
| [PR_SET_NO_NEW_PRIVS.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_NO_NEW_PRIVS.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [PR_SET_PTRACER.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_PTRACER.md) | Añade EINVAL si falta CONFIG_SECURITY_YAMA y actualiza enlace de código. No prueba por sí solo un cambio de autorización entre kernels. |
| [PR_SET_SPECULATION_CTRL.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_SPECULATION_CTRL.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [PR_SET_SYSCALL_USER_DISPATCH.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_SYSCALL_USER_DISPATCH.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [PR_SET_TAGGED_ADDR_CTRL.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_TAGGED_ADDR_CTRL.md) | Sustituye support por mode y corrige referencia documental; revisar significado del identificador. |
| [PR_SET_UNALIGN.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_UNALIGN.md) | Sustituye referencia a arg2 por flag y precisa Tru64 UNIX. |
| [PR_SVE_GET_VL.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SVE_GET_VL.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [PR_SVE_SET_VL.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SVE_SET_VL.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |
| [UFFDIO_WRITEPROTECT.2const](../linux-6.18.66/interfaz-externa/syscalls/manual-es/UFFDIO_WRITEPROTECT.md) | Normalización o actualización de referencia a archivos del árbol fuente Linux (revisión editorial pendiente de enlace/ubicación exacta). |

### Fuentes adicionales para distinguir documentación de semántica

- [fanotify.h de base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fanotify.h) y [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fanotify.h): mismo blob `e710967c7c2633a4df06b50221061f88340cd7e6`; las versiones históricas corregidas del manual no son una novedad de 7.3.
- [timerfd.c base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/timerfd.c) y [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/timerfd.c): ambos comprueban `itimerspec64_valid(new)`. Se contrastaron también [include/linux/time.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/time.h#L62-L69) (blob idéntico `16cf4522d6f338176f1fa753360e8bdec2c7bc8d`) y [include/linux/time64.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/time64.h#L97-L106) (blob idéntico `9934331c7b86b7fb981c7aec0494ac2f5e72977e`): ambos campos it_interval/it_value son validados y la conversión a unsigned long rechaza también tv_nsec negativo. El nuevo texto 6.21 no debe interpretarse como admisión de nanosegundos negativos.
- [landlock.h destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/landlock.h): los nuevos derechos UDP constan en la cabecera; es un caso de cambio declarativo UAPI, además de diferencia documental.
- [namei.c base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namei.c) y [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namei.c): las combinaciones de flags de rename se comprueban en ambos; la eliminación de una frase relativa a CAP_MKNOD en el manual no basta para una conclusión sobre permisos.

**Siguiente corte:** completar revisión de 137 cambios (empezar por adiciones/error/permisos, después referencias/licencias/formato) y vincular cada operación afectada a los deltas de UAPI/ABI. Las cuatro nuevas fichas se incorporan separadas de la colección 6.20; no se aumenta artificialmente el antiguo contador 501.

## Adenda: hallazgos que no detecta la igualdad del original (lote 018)

[Contraste directo de red y sockets](revision-semantica/man-pages-lote-018.md). Los originales **IPV6_ADDRFORM.2const** de 6.20 y 6.21 tienen idéntico SHA-256 y siguen describiendo la conversión de socket, pero 7.3.10 retira sus dos ramas get/set estándar; permanece el número de opción. Esta discrepancia se registra como cambio de contrato del kernel destino, no como error de la traducción histórica. El delta de EACCES de bind.2 se contrasta en ambas fuentes de kernel: el permiso de escritura/búsqueda del directorio ya se comprobaba en base; se trata de precisión del manual. Su aviso SPDX cambia y sigue pendiente revisión editorial/legal y equivalencia bilingüe integral. No se alteran los originales ni se añaden páginas a la selección de 501; la documentación udplite.7, fuera de la selección, conserva el contrato de creación/opciones (diff de fecha y referencia) aunque se retiran los proveedores estándar UDP-Lite; es otra discrepancia localizada. Las opciones y familias no se acreditan por número, hash o texto único.

## Adenda: cobertura de consultas y notificaciones de red (lote 019)

[Contraste directo](revision-semantica/man-pages-lote-019.md): unshare.2 cambia presentación, fecha y referencia del árbol en el delta leído, no la condición CLONE_NEWNET. Rtnetlink.7, fuera de las 501 fichas, permanece idéntica por hash pero no recoge los nuevos RTA_DEL_REASON y RTEXT_FILTER_NAME_ONLY; es falta de cobertura complementaria, no contradicción textual demostrada. Conservamos ambos avisos/originales, la selección histórica y el cotejo bilingüe integral pendiente.

## Adenda: diagnóstico y administración de red (lote 020)

[Contraste directo](revision-semantica/man-pages-lote-020.md): sock_diag.7, fuera de las 501 fichas, corrige en 6.21 el orden de campos UNIX_DIAG_VFS sin modificación del layout UAPI entre los kernels; ambas ediciones omiten el nuevo valor DELACK=5. Una corrección textual de origen y un vacío de cobertura, no errores de traducción acreditados. Se conservan originales, traducciones y cotejo integral pendiente.

## Adenda: Netfilter y conntrack (lote 021)

[Contraste directo](revision-semantica/man-pages-lote-021.md): netlink.7 mantiene la descripción general de NETLINK_NETFILTER y declara falta de detalle, sin describir los atributos nuevos de validación estudiados. Delta textual localizado en fecha y referencia del conector. No es contradicción ni error de traducción acreditado. Se conserva el hallazgo complementario UDP-Lite del lote 018, sin duplicarlo, y el cotejo integral pendiente.

## Adenda: BPF/XDP (lote 022)

[Contraste directo](revision-semantica/man-pages-lote-022.md): bpf.2 conserva sinopsis de tres argumentos y cambia fecha, separador roff y referencia al árbol Linux. Omite atributos comunes y comandos/tipos recientes contrastados; la forma de tres argumentos sin bit común continúa siendo válida según el lote 007. Se preserva clasificación de residuo, originales y traducciones; no se acredita contradicción ni error de traducción por la cobertura incompleta, y se mantiene pendiente cotejo integral.

## Adenda: control de tráfico y qdisc (lote 023)

[Contraste directo](revision-semantica/man-pages-lote-023.md): rtnetlink.7 permanece idéntica entre 6.20 y 6.21, sin detallar el nuevo filtro de volcado ni los identificadores específicos de cake_mq/netem/tracepoint/sysctl contrastados. Es cobertura parcial, no discrepancia semántica acreditada. Se preservan originales, traducciones y residuos de cribado.

## Adenda: ipset, IPVS y extensiones Netfilter (lote 024)

[Contraste directo](revision-semantica/man-pages-lote-024.md): las complementarias ip.7, netlink.7, proc_net.5 y proc_sys_net.5 no detallan los cuatro identificadores IPVS contrastados; no es contradicción. La documentación kernel ipvs-sysctl.rst (fuera de la selección de 501) da defaults de factores de carga sin delimitar namespace; L024-H documenta el contraste con código. Se preservan originales, traducciones y residuos del manual general.

## Adenda: AF_VSOCK y TIPC (lote 025)

[Cruce recuperado](revision-semantica/man-pages-lote-025.md): se recalculan los SHA-256 de los 19 originales históricos 6.20 y se reutiliza el cribado de destino ya publicado. Los tarballs no estaban accesibles tras la interrupción; nuevo contraste de miembros 6.21 y complementarias pendiente L025-T. net.rst del kernel incorpora modos de VSOCK y fallback G2H con condiciones de proveedor; tipc.rst no cambia por hash. No se alteran originales ni traducciones; no se contabilizan como fichas nuevas.

## Adenda: AF_ALG y RDS (lote 026)

[Cruce localizado](revision-semantica/man-pages-lote-026.md): 17 originales históricos 6.20 revalidados; destino según cribado previo, tarballs no accesibles, L026-T pendiente. userspace-if.rst y nuevo crypto.rst documentan restricción AF_ALG; rds.rst conserva hash mientras cambia la implementación. No se atribuye error de traducción ni equivalencia integral; originales y traducciones intactos.

## Adenda: SCTP y MPTCP (lote 027)

[Cruce localizado](revision-semantica/man-pages-lote-027.md): 19 originales históricos 6.20 revalidados; destino según cribado previo, tarballs no accesibles, L027-T pendiente. sctp.rst y mptcp.rst conservan hash; mptcp-sysctl.rst incorpora control de timestamps en ADD_ADDR. No se atribuye error de traducción ni equivalencia integral; originales y traducciones intactos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
