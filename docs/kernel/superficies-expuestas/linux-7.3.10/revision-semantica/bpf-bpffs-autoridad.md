# BPF: bpffs, descriptores, delegación y diagnóstico

> [Índice semántico](README.md) · [Evidencia lote 022](lote-022.json) · [Lote 007: syscall](bpf-syscall.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L022-D — Atributos extendidos de seguridad y trusted en bpffs

El nuevo bpffs instala handlers para security.* y trusted.* con almacenamiento simple_xattr por inode; security usa límites y trusted usa el setter general. El listado se expone mediante listxattr; el setter exitoso actualiza ctime. mkdir, mknod interno de pin y symlink pasan por security_inode_init_security con callback de inicialización de xattrs; si el hook devuelve un error distinto de EOPNOTSUPP, se aborta la creación. No se incorpora handler user.* en la lista observada. Los permisos VFS/LSM, el filtrado de nombres, flags XATTR_CREATE/REPLACE y la configuración del proveedor siguen condicionando estas operaciones; no interpretar que cualquier proceso puede escribir trusted/security ni que etiquetar por sí solo cambia permisos. Es evidencia de una superficie de FS adicional y de un nuevo punto de error al publicar objetos por nombre.


## L022-E — Lectura de mapas anclados: campos especiales y CAP_PERFMON

En la apertura del archivo de mapa por el camino bpffs_map_open, destino devuelve EPERM si el registro BTF del mapa contiene campos especiales distintos de BPF_SPIN_LOCK y BPF_RES_SPIN_LOCK y perfmon_capable() es falso. Base no tenía esa guarda. No se aplica esa condición por igual a todos los maps ni se confunde apertura/lectura textual de bpffs con BPF_OBJ_GET para obtener fd o BPF_MAP_LOOKUP_ELEM; éstos tienen contratos distintos. Los comentarios del cambio justifican el control en la posible presencia de direcciones en los campos impresos. Mantener separación entre permiso de ruta, de descriptor y de inspección de representación.


## L022-F — Creación de tokens: continuidad de autoridad y publicación de fd

BPF_TOKEN_CREATE continúa exigiendo descriptor de la raíz de bpffs, path_permission MAY_ACCESS, mismo user namespace que el FS y CAP_BPF en ese dominio (EPERM si no); init_user_ns no admite creación (EOPNOTSUPP) y ausencia de todas las máscaras delegadas da ENOENT. En destino la ruta usa FD_PREPARE O_CLOEXEC antes de asignar y validar token, y fd_publish tras security_bpf_token_create exitoso. Referencia del userns se adquiere al publicar y se conserva la limpieza automática del token si falla. No se acredita idéntica prioridad de errores bajo agotamiento de fds/memoria; el nuevo orden separa reserva de fd de publicación. Token válido y transferencia de fd no son autorización universal; map_create ignora token que no autoriza el comando/tipo y vuelve a comprobar capacidades generales según el camino.


## L022-G — Selección de helpers privilegiados en BPF_PROG_TYPE_SYSCALL

En syscall_prog_func_proto de base, BPF_FUNC_sys_bpf tenía su comprobación explícita de bpf_token_capable(CAP_PERFMON) mientras btf_find_by_name_kind, sys_close y kallsyms_lookup_name se elegían en el switch. En destino la misma guarda pasa antes del switch: sin capacidad, el selector deriva a bpf_base_func_proto, no al switch especializado ni a su fallback tracing. Con capacidad sigue seleccionando las variantes de tipo syscall. Se contrasta el selector, no la autorización integral de invocar cada helper ni la acción fuera del contexto del programa. La evaluación por verificador y las condiciones de cada helper pueden limitar adicionalmente la ejecución.

**Ensayos y límites:** Ensayar bpffs con LSM configurado y sin él; mkdir/pin/symlink y get/set/list/remove xattr por dominio; apertura de mapas normales y especiales; token con fd válido/incorrecto y máscaras, recursos agotados, transferencia y capability. Verificar selección de helpers por tipo y token sin ejecutar operaciones privilegiadas fuera de VM.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/bpf.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/bpf.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/bpf.h) |
| `kernel/bpf/inode.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/inode.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/inode.c) |
| `kernel/bpf/syscall.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/syscall.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/syscall.c) |
| `kernel/bpf/token.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/token.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/token.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
