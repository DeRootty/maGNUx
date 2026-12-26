# procfs: montaje restringido, credencial del montador y propiedad

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto del lote 009](lote-009.json)

**6.18.66 → 7.3.10**, revisiones `2c7bb1d0212c23234a9f85123eb7a36eecc76776` y `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados. Las estructuras internas se citan como evidencia de efectos en las interfaces públicas, no constituyen una API pública por sí mismas. No se ha compilado ni ejecutado el kernel.

## 1. subset=pid y montaje desde user namespace

En 7.3.10 proc_apply_options impide mediante EINVAL que una reconfiguración cambie el subset del superblock procfs. Repetir el mismo valor no activa esa nueva denegación. En proc_fill_super se marca SB_I_RESTRICTED_VARIANT para subset=pid; FS_USERNS_MOUNT_RESTRICTED sustituye la caracterización anterior de visibilidad.

En mount_too_revealing, un montaje de variante restringida puede pasar la regla de visibilidad de procfs sin que exista un montaje completo previamente visible en el mount namespace. Para variante completa se requiere un montaje elegible del mismo tipo y no restringido, conforme a las condiciones de visibilidad; se conservan las comprobaciones de flags bloqueados y de hijos montados que oculten entradas no vacías. La excepción de namespace propietario inicial y las comprobaciones de noexec/nodev de la ruta no son concesiones generales de CAP_SYS_ADMIN ni exenciones de LSM. sysfs utiliza también FS_USERNS_MOUNT_RESTRICTED pero no crea esa variante en la ruta revisada, por lo que no se le atribuye la ampliación particular de procfs.

Documentation/filesystems/proc.rst del destino documenta inmutabilidad de subset y excepción de visibilidad. El parámetro pidns= y sus controles de autoridad/descendencia ya existían en ambas revisiones; no se clasifica como novedad.

## 2. /proc/PID/net: nueva comprobación de autoridad que persiste en el montaje

El montaje nuevo retiene una referencia a fc->cred (mounter_cred, liberada al destruir el superblock). Para procfs subset=pid, get_proc_task_net llama a security_capable con esa credencial del montador, el user namespace propietario del net namespace de la tarea y CAP_NET_ADMIN. Si el resultado es negativo, trata el net namespace como no disponible.

| Operación sobre /proc/PID/net | Resultado local ante esta denegación en 7.3.10 |
|---|---|
| lookup de una entrada | ENOENT |
| readdir | EINVAL |
| getattr sobre el directorio | Atributos genéricos, sin actualización de nlink del directorio de red |

No es EPERM universal, ni una prueba sobre las credenciales actuales de cada lector. No se añade esa comprobación a la variante completa en este fragmento. Se mantienen los demás permisos y controles existentes, y la presencia de la tarea es una condición independiente. /proc/self/net sigue el contexto pertinente de la tarea. A efectos documentales, se debe conservar el sujeto de la comprobación (montador), el objeto (net namespace) y su namespace propietario, separados del lector.

## 3. Propiedad de entradas de proceso

task_dump_owner en 6.18.66 usa, salvo sus excepciones, euid/egid para proceso dumpable y raíz mapeada del namespace del mm para no dumpable; cuando no hay mm recurre a root global. En 7.3.10 aplica al no-kthread el estado task_exec_state incluso sin mm: OWNER conserva euid/egid, otro estado usa UID/GID 0 mapeado desde exec_state->user_ns (fallback global si no válido). Kernel threads siguen siendo root global; la excepción para directorios por proceso de modo exactamente 0555 permanece. Es posible una diferencia de propiedad observada con stat en la ventana sin mm de una tarea no-kthread; no se certifica que cualquier objeto procfs siga existiendo durante esa ventana.

[Véanse los consumidores de ptrace y real_fs](acceso-entre-procesos.md), que afectan enlaces, permisos y Umask. Esto no sustituye un cotejo exhaustivo de todos los nodos de /proc.

## 4. Pruebas pendientes

Contrastar montaje completo/restringido desde user namespace sin montaje visible, con montaje previo elegible y con hijos o flags bloqueados; remount con subset idéntico/distinto. Cruzar mounter y lector con CAP_NET_ADMIN en el namespace pertinente y ninguno; verificar lookup/readdir/getattr y efectos de cambio de net namespace de la tarea. Examinar PID visible, hidepid, propiedad en dumpability variable y cuando desaparece mm, y validar documentación frente al código. No extrapolar permisos a sysfs, dispositivos o cualquier aplicación.

## Fuentes primarias fijadas

- `fs/proc/root.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/proc/root.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/proc/root.c)
- `fs/proc/internal.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/proc/internal.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/proc/internal.h)
- `include/linux/proc_fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/proc_fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/proc_fs.h)
- `fs/proc/proc_net.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/proc/proc_net.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/proc/proc_net.c)
- `fs/proc/base.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/proc/base.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/proc/base.c)
- `fs/namespace.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namespace.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c)
- `include/linux/fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/fs.h)
- `fs/super.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/super.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/super.c)
- `fs/sysfs/mount.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/sysfs/mount.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/sysfs/mount.c)
- `fs/kernfs/mount.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/kernfs/mount.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/kernfs/mount.c)
- `Documentation/filesystems/proc.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/filesystems/proc.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/filesystems/proc.rst)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
