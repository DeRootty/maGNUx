# Diferencial de syscalls x86 — Linux 6.18.66 → 7.3.10

> [Índice diferencial](README.md) · [Catálogo base de 470 nombres](../linux-6.18.66/interfaz-externa/syscalls/README.md) · [Evidencia JSON](inventario.json)

Se comparó cada fila numérica de las dos tablas, indexada por número y etiqueta ABI, incluyendo nombre, símbolo de entrada y campos de compatibilidad; se ignoran comentarios y espacios al comparar filas. Originales de destino: [x86-64/x32](original/arch/x86/entry/syscalls/syscall_64.tbl) y [i386](original/arch/x86/entry/syscalls/syscall_32.tbl). [Licencias correspondientes, iguales por blob a los archivos del árbol de destino](../linux-6.18.66/interfaz-externa/README.md#unidades-publicadas). SPDX de las tablas: GPL-2.0 WITH Linux-syscall-note.

| ABI | 6.18.66 | 7.3.10 | Diferencia |
|---|---:|---:|---:|
| common | 336 | 339 | +3 |
| 64 | 47 | 47 | 0 |
| x32 exclusiva | 36 | 36 | 0 |
| i386 | 459 | 462 | +3 |
| **Filas totales** | **878** | **884** | **+6** |
| **Nombres literales únicos** | **470** | **473** | **+3** |

| Nueva denominación | x86-64 (common) | x32 (base) | i386 | Función |
|---|---:|---:|---:|---|
| `listns` | 470 | 470 | 470 | Enumeración de identificadores de namespaces |
| `rseq_slice_yield` | 471 | 471 | 471 | Cesión de CPU ligada a extensión temporal RSEQ |
| `fchroot` | 472 | 472 | 472 | Cambio de raíz de resolución mediante descriptor |

Para x32 se aplica `__X32_SYSCALL_BIT = 0x40000000` al número base; la compatibilidad efectiva depende del kernel configurado. No se eliminan ni renumeran filas de la base ni cambian sus campos de destino. Esto no demuestra que sus implementaciones, permisos o semántica sigan iguales. **Ejemplo confirmado: bpf cambia de tres a cinco argumentos con activación explícita de los atributos comunes, conservando el número de syscall.** Véase [lote 007](revision-semantica/bpf-syscall.md).

## Nuevas llamadas: fichas diferenciales basadas en el código de 7.3.10

### listns (470)

Fuentes: [declaración](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/syscalls.h#L441-L447), [UAPI nsfs.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/nsfs.h#L95-L127), [implementación](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/nstree.c#L403-L780), [regla de visibilidad](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/nscommon.c#L313-L317).

- Argumentos de la syscall: puntero a `struct ns_id_req` (primera versión 32 bytes), vector de identificadores de 64 bits, cantidad máxima de elementos (`size_t`), flags (`unsigned int`). El campo `ns_id` es un cursor; se buscan IDs mayores al último. `ns_type=0` no restringe por tipo; `user_ns_id=0` no filtra por user namespace, y `LISTNS_CURRENT_USER` selecciona el del llamante. La estructura declara campos reservados.
- Se filtran namespaces por el tipo, situación activa y visibilidad. El código permite identificar namespaces propios; la visibilidad global requiere estar en el PID namespace inicial y superar la comprobación de CAP_SYS_ADMIN en su user namespace. No confundir enumerar un ID con adquirir autorización para entrar en ese namespace.
- Retorno: número de IDs escritos, posiblemente cero. Errores observados: EINVAL (flags no nulos, tamaño inferior a 32 bytes, `spare` distinto de cero o filtro de user namespace no válido), E2BIG (tamaño mayor que PAGE_SIZE o error de extensión de estructura cuando corresponda), EOPNOTSUPP (tipos desconocidos), EOVERFLOW (más de 1.000.000 elementos), EFAULT (acceso/copia), ENOENT (no existe ID posterior al cursor en la búsqueda). El código puede escribir parcialmente el vector antes de EFAULT; no se promete instantánea coherente.
- Observación editorial: el comentario de `ns_id_req` menciona `statns` y `@param` y habla de «mount id»; no se convierte ese comentario en evidencia de una syscall x86 statns: no hay fila con ese nombre en las dos tablas fijadas. La interpretación del cursor se fundamenta en `nstree.c`.
- KSE-09/15. Pendiente corroborar comportamiento en configuraciones reales y disponibilidad de envoltorio de biblioteca. No hay página nominal man2/listns.2 en los tarballs comparados.

Adenda: [vida activa, filtros, campos reservados y handles de namespaces (lote 009)](revision-semantica/namespaces-visibilidad.md).

### rseq_slice_yield (471)

Fuentes: [declaración](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/syscalls.h#L967-L969), [implementación](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/rseq.c#L799-L818), [documentación RSEQ](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/rseq.rst), [configuración](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/init/Kconfig#L2030-L2054), [fallback de syscall](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/sys_ni.c#L395-L397).

- Sin argumentos. El mecanismo requiere RSEQ habilitado, soporte de extensión de quantum del planificador, opción de arranque habilitada, y región RSEQ registrada por hilo en modo optimizado V2. Se activa/consulta mediante `prctl(PR_RSEQ_SLICE_EXTENSION, ...)`; la UAPI expone estado de solicitud y concesión de extensión.
- Devuelve 1 si la cesión tuvo lugar dentro de la extensión concedida; 0 si nunca se concedió o fue revocada por agotar tiempo, por otra syscall o por desplanificación tras una interrupción. La entrada al kernel gestiona la cesión, y el cuerpo consulta y limpia el estado de cesión; no equivale a `sched_yield`.
- La documentación distingue legacy (región de 32 bytes; actualización incondicional de campos ID tras cambio de contexto y antes de señales) y V2 (actualización condicional, comprobación estricta de campos de solo lectura y extensiones opcionales). Debe examinarse también `rseq` y `membarrier`. No afirmar que interponer una syscall sea semánticamente neutro durante una cesión.
- KSE-09/10. El fallback condicional puede dar ENOSYS cuando la llamada no está implementada en la configuración efectiva. No hay página nominal man2/rseq_slice_yield.2 en 6.21. Envoltorio de biblioteca y ensayos pendientes.

### fchroot (472)

Fuentes: [declaración](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/syscalls.h#L457-L460), [implementación](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/open.c#L621-L665), [descriptor especial](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fcntl.h#L125-L128).

- Argumentos: descriptor de tipo `int` y `unsigned int flags`, actualmente flags debe ser cero. Cambia la raíz de búsqueda de rutas; no modifica por sí sola el directorio de trabajo ni constituye un aislamiento completo.
- Ruta normal: descriptor válido para directorio, comprobación de permiso MAY_EXEC | MAY_CHDIR, CAP_SYS_CHROOT en el user namespace actual y control del LSM (`security_path_chroot`). Errores explícitos: EINVAL, EBADF, ENOTDIR, EPERM, además de los devueltos por los controles de permisos/LSM.
- Caso especial `FD_FAILFS_ROOT` (-10004): se usa la raíz failfs. Sin CAP_SYS_CHROOT se requiere no_new_privs; el estado de sistema de archivos no puede estar compartido (`current->fs->users == 1`) y no puede existir chroot previo. Esas comprobaciones dan EPERM o EINVAL según la condición. El control de seguridad LSM sigue aplicándose. Retorno 0 si se cambia la raíz, error en otro caso.
- KSE-04/15. No se atribuye a esta llamada seguridad suficiente de sandbox. No hay página nominal man2/fchroot.2 en 6.21. Envoltorio y verificación experimental pendientes.

## Candidatos de cambio en operaciones existentes

La comparación de cabeceras por blob y de sus definiciones proporciona evidencia de cambios declarativos, no suficiente para certificar todas sus semánticas. Las referencias enlazan al árbol de destino.

| Interfaz | Diferencial observado | Trabajo pendiente |
|---|---|---|
| [Landlock](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/landlock.h) | `LANDLOCK_ADD_RULE_QUIET`, `LANDLOCK_RESTRICT_SELF_TSYNC`, `LANDLOCK_RESTRICT_SELF_NO_NEW_PRIVS`, `LANDLOCK_ACCESS_FS_RESOLVE_UNIX`, derechos UDP BIND y CONNECT_SEND (la cabecera indica ABI 10 para UDP). | [Lote 001: revisión estática ABI, permisos y TSYNC](revision-semantica/landlock.md); pruebas de ejecución pendientes. |
| [clone/unshare](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/sched.h) | `CLONE_AUTOREAP`, `CLONE_NNP`, `CLONE_PIDFD_AUTOKILL`, `CLONE_EMPTY_MNTNS`, `UNSHARE_EMPTY_MNTNS`; reformulación numéricamente equivalente de CLONE_CLEAR_SIGHAND y CLONE_INTO_CGROUP. | [Lote 002: creación, espera, NNP y namespaces](revision-semantica/procesos.md); pruebas pendientes. |
| [pidfd](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/pidfd.h) | `PIDFD_AUTOKILL` (flag interno asociado a CLONE_PIDFD_AUTOKILL, no opción de pidfd_open), extensiones de máscaras y tamaños VER2=80 y VER3=88. | [Lote 002: autoridad en creación, liberación e ioctl extensible](revision-semantica/pidfd.md); pruebas pendientes. |
| [prctl](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/prctl.h) | Operaciones 79 de extensión RSEQ, 80/81 de CFI con sus opciones. | [Lote 002: RSEQ y CFI, contratos y configuración](revision-semantica/prctl.md); pruebas pendientes. |
| [mount](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/mount.h) | `OPEN_TREE_NAMESPACE`, `FSMOUNT_NAMESPACE`, `STATMOUNT_BY_FD`. | [Lote 003: creación de namespace, consulta por descriptor y autoridad](revision-semantica/montajes.md); pruebas pendientes. |
| [fcntl](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fcntl.h) | `F_GETDELEG`, `F_SETDELEG`, `FD_FAILFS_ROOT`. | [Lote 003: delegaciones](revision-semantica/delegaciones.md), [failfs](revision-semantica/raiz-vfs.md) y [apertura](revision-semantica/apertura.md); pruebas pendientes. |
| [io_uring](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h) | `IORING_SETUP_SQE_MIXED`, `IORING_SETUP_SQ_REWIND`, `IORING_TIMEOUT_IMMEDIATE_ARG`; dos macros ZCRX dejan de estar en esta cabecera, existe ahora `linux/io_uring/zcrx.h`. | [Lote 004: formatos y operaciones](revision-semantica/io-uring.md), [restricciones](revision-semantica/io-uring-restricciones.md) y [ZCRX/consultas](revision-semantica/io-uring-zcrx.md); traslado confirmado sin retirada de las dos macros, diferencia semántica de listas clásicas; pruebas pendientes. |
| [fs.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fs.h) | Nuevos FS_XFLAG (verity, casefold, casenonpreserving), BLKTRACESETUP2, PAGE_IS_ACCESSED, FS_IOC_SHUTDOWN y flags. | [Lote 005: atributos y FS](revision-semantica/atributos-y-fs.md), [dispositivos de bloques](revision-semantica/almacenamiento-bloques.md) y [PAGEMAP_SCAN](revision-semantica/memoria.md); cobertura focalizada y pruebas pendientes. |
| [userfaultfd y NUMA](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/userfaultfd.h) | RWP y SET_MODE; PAGE_IS_WRITTEN condicionado a WP; cambio de selección de máscara de NUMA. | [Lote 005: memoria](revision-semantica/memoria.md); pruebas pendientes. |
| [FUSE](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fuse.h) | Protocolo 7.46, nuevos uring_cmd y gestión de buffers. | [Lote 006: FUSE](revision-semantica/fuse.md); pruebas pendientes. |
| [Btrfs](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/btrfs_tree.h) | REMAP_TREE incompatibilidad persistente, nuevos tipos de item; ioctl específicos en lote 005. | [Lote 006: Btrfs](revision-semantica/btrfs-remap.md); pruebas pendientes. |
| [F2FS](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/f2fs.h) | Reserva, liberación, estado alias y denegaciones de nombres. | [Lote 006: F2FS](revision-semantica/f2fs-alias.md); pruebas pendientes. |
| [XFS](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/libxfs/xfs_fs.h) | Health monitor, verificación de medios, geometría. | [Lote 006: XFS](revision-semantica/xfs-salud.md); pruebas pendientes. |
| [BPF](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/bpf.h) | Firma ampliada, nuevos comandos/tipos de mapa, per-CPU y ring buffer sobrescribible. | [Lote 007: syscall](revision-semantica/bpf-syscall.md) y [mapas](revision-semantica/bpf-mapas.md); cobertura focalizada, pruebas pendientes. |
| [seccomp](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/seccomp.h) | Blob idéntico; convención interna de permiso cambia a bool; nueva firma BPF altera entradas a considerar por filtros. | [Lote 007: seccomp](revision-semantica/seccomp.md); equivalencia localizada de decisión, no global. |
| [BPF tracing y helpers](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/bpf.h) | Nuevos attach types, link TRACING_MULTI, uprobe por fd, flags VLAN y dynptr de 64 bits. | [Lote 008: tracing](revision-semantica/bpf-tracing.md) y [helpers](revision-semantica/bpf-helpers.md). |
| [perf_event_open](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/perf_event.h) | Dos flags antes reservados, registro 22, mem_region y salida fdinfo. | [Lote 008: perf](revision-semantica/perf-event.md); pruebas pendientes. |
| [Audit](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/audit.c) | AUDIT_SET rechaza bits desconocidos; AUDIT_NETFILTER_PKT cambia campos y marcador. | [Lote 008: audit](revision-semantica/audit.md); protocolo netlink, no nueva syscall. |
| [ptrace](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/ptrace.c) | Estado dumpable y namespace de ejecución; autoreap; visibilidad C de offsets x86. | [Lote 008: ptrace](revision-semantica/ptrace.md); pruebas y consumidores indirectos pendientes. |
| [Credenciales y PR_GET/SET_DUMPABLE](revision-semantica/credenciales-dumpability.md) | Estado de ejecución y namespace asociados; cambio indirecto de autorización y nueva traza de coredump. | Lote 009; pruebas pendientes. |
| [Acceso entre procesos](revision-semantica/acceso-entre-procesos.md) | Controles locales ptrace conservados en consumidores examinados; fundamento distinto; KCMP_FS, cwd/root y Umask consultan real_fs. | Lote 009; pruebas pendientes. |
| [setns, listns, nsfs y handles](revision-semantica/namespaces-visibilidad.md) | CAP_SYS_CHROOT adicional para unión de userns en chroot; actividad; handles por ID; NEXT/PREV requiere buffer. | Lote 009; discrepancia comentario/código, pruebas pendientes. |
| [procfs](revision-semantica/procfs.md) | subset=pid inmutable, variante restringida y credencial del montador para net; propiedad aun sin mm. | Lote 009; pruebas pendientes. |
| [binfmt_misc](revision-semantica/binfmt-misc.md) | T/L/D, cuota, unlink y prioridad por publicación; [BPF tipo B](revision-semantica/binfmt-misc-bpf.md). | Lote 010; pruebas pendientes. |
| [execve / execveat](revision-semantica/exec-identidad.md) | Transparencia y PT_INTERP; nueva precedencia de error; identidad de exe y descriptor; persistencia de prototipos. | Lote 010; pruebas pendientes. |
| [ELF, auxv y coredump](revision-semantica/elf-coredump.md) | AT_FLAGS nuevo; RSEQ 33/64; AT_VECTOR_SIZE_ARCH para código de usuario; regset RISC-V y contexto de limpieza. | Lote 010; pruebas pendientes. |
| [io_uring: recursos, memoria y colas](revision-semantica/io-uring-recursos.md) | Límite buffer y contabilidad, selección, [mapeos y resize](revision-semantica/io-uring-memoria-colas.md); fdinfo. | Lote 011; pruebas pendientes. |
| [io_uring: operaciones y finalización](revision-semantica/io-uring-operaciones-red.md) | Buffers fijos SEND/RECV, vector SEND_ZC y addr3; [cancelación, MSG_RING e IOPOLL](revision-semantica/io-uring-cancelacion.md). | Lote 011; cambios sin renumeración de syscall; pruebas pendientes. |
| [io_uring: espera y tiempo](revision-semantica/io-uring-espera-tiempo.md) | Namespace de tiempo en plazos absolutos, reserva CQE32 y cambios de IOPOLL; [task_work](revision-semantica/io-uring-task-work.md). | Lote 012; pruebas pendientes. |
| [io_uring: poll, NAPI y futex](revision-semantica/io-uring-poll-futex.md) | Activación poll, ciclo de IDs NAPI, FUTEX_WAITV y WAITID localizado. | Lote 012; pruebas pendientes. |
| [io_uring: bucle BPF struct_ops](revision-semantica/io-uring-bucle-bpf.md) | Modo alternativo de enter con callback BPF, dos kfuncs y autoridad de carga. | Lote 012; no nueva syscall ni nueva firma; pruebas pendientes. |
| [io_uring: archivos fijos](revision-semantica/io-uring-archivos-fijos.md) | OPENAT/2 directo con O_PATH rechazado; orden receive_fd. | Lote 013; pruebas pendientes. |
| [io_uring: rutas y audit](revision-semantica/io-uring-rutas-vfs.md) | O_EMPTYPATH, OPENAT2_REGULAR, captura y audit, campos UNLINKAT; RECV_ZC. | Lote 013; condiciones y pruebas pendientes. |
| [io_uring: E/S archivo](revision-semantica/io-uring-es-archivo.md) | iovec con buffer seleccionado y offset FADVISE; FTRUNCATE equivalente local. | Lote 013; pruebas pendientes. |
| [io_uring: epoll, pipe y xattr](revision-semantica/io-uring-epoll-pipe-xattr.md) | Despertar del pipe y permiso user.* sobre sockets; límites sockfs. | Lote 013; pruebas pendientes. |
| [URING_CMD y NVMe](revision-semantica/io-uring-cmd-nvme.md) | UAPI NVMe intacta; ADMIN ordinario en IOPOLL; finalización local y diagnóstico sysfs. | Lote 014; pruebas pendientes. |
| [ublk control](revision-semantica/ublk-control.md) | Negociación, campo io_desc_size, parada condicionada y parámetros. | Lote 014; salvedad de autoridad y pruebas pendientes. |
| [ublk batch](revision-semantica/ublk-batch.md) | PREP/COMMIT/FETCH; retorno en bytes, selección de buffer y tags. | Lote 014; pruebas pendientes. |
| [ublk datos](revision-semantica/ublk-datos.md) | SHMEM_ZC e integridad; nuevo significado de addr y offset. | Lote 014; pruebas pendientes. |

Estas fichas no convierten los símbolos internos `sys_*` en una API pública de C; documentan la frontera de invocación. Ninguna prueba de ejecución ha sido realizada.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
