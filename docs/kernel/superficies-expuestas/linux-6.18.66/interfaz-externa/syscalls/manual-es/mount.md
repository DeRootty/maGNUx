# mount(2) — montar un sistema de archivos

> [Repertorio de llamadas](../referencia-es.md) · [Original roff de man-pages 6.20](original/mount.2) · [Licencia](licencias/Linux-man-pages-copyleft.txt)

Copyright 1993, Rickard E. Faith; copyright 1994, Andries E. Brouwer; copyright 2002-2016, Michael Kerrisk; copyright de los autores del proyecto Linux man-pages. SPDX-License-Identifier: Linux-man-pages-copyleft. Traducción no oficial asistida por IA, 17-12-2026. Se conserva el original íntegro, avisos y licencia. Fecha interna 2026-10-10. Traducción de secciones visibles, pendiente de revisión humana. Las operaciones de otras llamadas de montaje modernas se documentarán por separado.

## Nombre

mount — montar un sistema de archivos.

## Biblioteca

Biblioteca C estándar (libc, `-lc`).

## Sinopsis

```c
#include <sys/mount.h>

int mount(const char *_Nullable source, const char *target,
          const char *_Nullable filesystemtype, unsigned long mountflags,
          const void *_Nullable data);
```

## Descripción

mount() adjunta el sistema de archivos especificado por source (a menudo una ruta a un dispositivo, pero también puede ser una ruta a directorio o archivo, o una cadena ficticia) a la ubicación (un archivo o directorio) especificada mediante la ruta target.

Para montar sistemas de archivos se requiere el privilegio adecuado (en Linux, la capacidad CAP_SYS_ADMIN).

Los valores de filesystemtype admitidos por el kernel se enumeran en /proc/filesystems (por ejemplo, "btrfs", "ext4", "jfs", "xfs", "vfat", "fuse", "tmpfs", "cgroup", "proc", "mqueue", "nfs", "cifs", "iso9660"). Pueden estar disponibles más tipos al cargar los módulos correspondientes.

El argumento data es interpretado por los distintos sistemas de archivos. Normalmente contiene una cadena de opciones separadas por comas que entiende ese sistema de archivos. Véase mount(8) para las opciones disponibles de cada tipo. Se puede especificar NULL si no hay opciones.

Una llamada a mount() realiza uno de varios tipos de operación generales según bits de mountflags. Se elige la operación comprobando los bits establecidos en mountflags en el orden que sigue:

1. Remontar un montaje existente: mountflags incluye MS_REMOUNT.
2. Crear un montaje de enlace (bind mount): mountflags incluye MS_BIND.
3. Cambiar el tipo de propagación de un montaje existente: mountflags incluye MS_SHARED, MS_PRIVATE, MS_SLAVE o MS_UNBINDABLE.
4. Mover un montaje existente a una ubicación nueva: mountflags incluye MS_MOVE.
5. Crear un montaje nuevo: mountflags no contiene ninguno de los indicadores anteriores.

Más adelante se describe cada operación. Se pueden especificar otros indicadores en mountflags para modificar el comportamiento de mount(), según se expone a continuación.

### Indicadores adicionales de montaje

La lista siguiente describe los indicadores adicionales que se pueden especificar en mountflags. Obsérvese que ciertos tipos de operación ignoran algunos o todos estos indicadores, según se detalla más adelante.

- **MS_DIRSYNC** (desde Linux 2.5.19): hace síncronos los cambios en directorios de este sistema de archivos. Puede obtenerse esta propiedad en directorios o subárboles individuales mediante chattr(1).
- **MS_LAZYTIME** (desde Linux 4.0): reduce las actualizaciones en disco de las marcas temporales de inodo (atime, mtime, ctime) manteniéndolas únicamente en memoria. Las marcas en disco solo se actualizan cuando:
  - El inodo requiere actualización por algún cambio no relacionado con las marcas temporales del archivo.
  - La aplicación usa fsync(2), syncfs(2) o sync(2).
  - Se expulsa de memoria un inodo no eliminado.
  - Han pasado más de 24 horas desde que se escribió el inodo en disco.

  Esta opción reduce notablemente las escrituras necesarias para actualizar marcas temporales del inodo, especialmente mtime y atime. Sin embargo, ante un fallo del sistema los campos atime y mtime del disco pueden estar desactualizados hasta 24 horas. Puede beneficiar considerablemente cargas con escrituras aleatorias frecuentes en archivos preasignados, y casos en que se habilita asimismo MS_STRICTATIME. La ventaja de combinar este último con MS_LAZYTIME es que stat(2) retorna el atime correctamente actualizado, pero sus actualizaciones solo se vuelcan a disco en los supuestos enumerados.
- **MS_MANDLOCK**: permite bloqueos obligatorios de archivos en este sistema de archivos (aun así deben habilitarse por archivo como se describe en fcntl(2)). Desde Linux 4.5 requiere CAP_SYS_ADMIN y un kernel configurado con CONFIG_MANDATORY_FILE_LOCKING. El bloqueo obligatorio quedó totalmente obsoleto en Linux 5.15, por lo que este indicador debería considerarse obsoleto.
- **MS_NOATIME**: no actualiza tiempos de acceso de archivos de cualquier tipo en este sistema de archivos.
- **MS_NODEV**: no permite acceder a dispositivos (archivos especiales) de este sistema de archivos.
- **MS_NODIRATIME**: no actualiza tiempos de acceso de directorios. Es un subconjunto de MS_NOATIME; MS_NOATIME implica MS_NODIRATIME.
- **MS_NOEXEC**: no permite ejecutar programas desde este sistema de archivos.
- **MS_NOSUID**: no respeta bits set-user-ID y set-group-ID ni capacidades de archivo al ejecutar programas de este sistema de archivos. Además, las transiciones de dominio de SELinux requieren el permiso nosuid_transition, que a su vez necesita la capacidad de política nnp_nosuid_transition.
- **MS_RDONLY**: monta el sistema de archivos en solo lectura.
- **MS_REC** (desde Linux 2.4.11): se combina con MS_BIND para crear montajes de enlace recursivos, y con los indicadores de tipo de propagación para cambiar recursivamente el tipo de todos los montajes de un subárbol. Véanse los detalles más adelante.
- **MS_RELATIME** (desde Linux 2.6.20): al acceder a un archivo, solo actualiza su última hora de acceso (atime) si su atime actual es menor o igual que la última modificación (mtime) o último cambio de estado (ctime). Es útil para programas como mutt(1), que necesitan saber si un archivo se ha leído desde su última modificación. Desde Linux 2.6.30 el comportamiento de este indicador es el predeterminado (salvo que se especifique MS_NOATIME); MS_STRICTATIME es necesario para la semántica tradicional. Desde Linux 2.6.30 también se actualiza siempre el último acceso cuando tenga más de un día de antigüedad.
- **MS_SILENT** (desde Linux 2.6.17): suprime ciertos mensajes de advertencia de printk() en el registro del kernel. Sustituye al indicador obsoleto y mal denominado MS_VERBOSE (disponible desde Linux 2.4.12), de idéntico significado.
- **MS_STRICTATIME** (desde Linux 2.6.30): actualiza siempre el último acceso (atime) al acceder a archivos de este sistema de archivos. Era el comportamiento por defecto antes de 2.6.30. Anula el efecto de MS_NOATIME y MS_RELATIME.
- **MS_SYNCHRONOUS**: hace síncronas las escrituras en el sistema de archivos, como si se especificara O_SYNC de open(2) para cada archivo abierto en él.
- **MS_NOSYMFOLLOW** (desde Linux 5.10): no sigue enlaces simbólicos al resolver rutas. Se pueden seguir creando enlaces simbólicos y funcionan correctamente readlink(1), readlink(2), realpath(1) y realpath(3).

Desde Linux 2.4 algunos indicadores pueden establecerse por montaje, mientras otros se aplican al superbloque del sistema de archivos montado; por tanto, todos los montajes del mismo sistema de archivos los comparten. Antes todos eran por superbloque.

Los indicadores por punto de montaje son:

- Desde Linux 2.4: MS_NODEV, MS_NOEXEC y MS_NOSUID.
- Además, desde Linux 2.6.16: MS_NOATIME y MS_NODIRATIME.
- Además, desde Linux 2.6.20: MS_RELATIME.

Son por superbloque MS_DIRSYNC, MS_LAZYTIME, MS_MANDLOCK, MS_SILENT y MS_SYNCHRONOUS. Sus configuraciones iniciales se determinan en el primer montaje del sistema de archivos y se comparten por todos los montajes posteriores de ese sistema de archivos. Pueden modificarse después mediante remontaje (véase abajo); los cambios se ven desde todos los montajes asociados.

Desde Linux 2.6.16 se puede establecer o borrar MS_RDONLY por punto de montaje y también en el superbloque subyacente del sistema de archivos. El sistema de archivos montado solo admitirá escritura si ni este ni el punto de montaje están marcados como solo lectura.

### Remontar un montaje existente

Se puede remontar un montaje existente especificando MS_REMOUNT en mountflags, lo cual permite cambiar mountflags y data sin desmontar y volver a montar el sistema de archivos. target debería tener el mismo valor que en la llamada inicial a mount().

Se ignoran source y filesystemtype.

mountflags y data deberían coincidir con los usados en la llamada original salvo los parámetros que se quiere cambiar deliberadamente.

Se pueden modificar: MS_LAZYTIME, MS_MANDLOCK, MS_NOATIME, MS_NODEV, MS_NODIRATIME, MS_NOEXEC, MS_NOSUID, MS_RELATIME, MS_RDONLY, MS_STRICTATIME (cuyo efecto es limpiar MS_NOATIME y MS_RELATIME) y MS_SYNCHRONOUS. Los intentos de cambiar MS_DIRSYNC y MS_SILENT durante remontaje se ignoran silenciosamente. Obsérvese que los cambios en indicadores por superbloque son visibles en todos los montajes asociados al sistema de archivos, porque los comparten.

Desde Linux 3.17, si en mountflags no se especifica ninguno de MS_NOATIME, MS_NODIRATIME, MS_RELATIME o MS_STRICTATIME, el remontaje conserva los valores existentes de esos indicadores, en lugar de aplicar MS_RELATIME por defecto.

Desde Linux 2.6.26 puede usarse MS_REMOUNT con MS_BIND para modificar únicamente los indicadores por punto de montaje. Es especialmente útil para establecer o quitar «solo lectura» en un montaje sin cambiar los parámetros del sistema de archivos subyacente. Se ignora data. Los indicadores por punto de montaje existentes se limpian y reemplazan por los de mountflags. Por tanto, para mantener alguno de ellos, es necesario incluirlo en mountflags junto con los que se desea establecer (u omitiendo los que se desea borrar).

Especificar mountflags así:

```c
MS_REMOUNT | MS_BIND | MS_RDONLY
```

hace de solo lectura el acceso por este punto de montaje (limpiando todos los demás indicadores por punto de montaje) sin afectar a los otros montajes del sistema de archivos.

### Crear un montaje de enlace (bind mount)

Si mountflags incluye MS_BIND (disponible desde Linux 2.4), efectúa un montaje de enlace. Este hace visible un archivo o subárbol de directorios en otro punto de la jerarquía única de directorios. Puede atravesar fronteras de sistemas de archivos y abarcar entornos chroot(2).

Se ignoran filesystemtype y data. También se ignoran los restantes bits de mountflags, excepto MS_REC, descrito más abajo. El montaje de enlace tiene las mismas opciones que el montaje subyacente. Véase la explicación anterior del remontaje para convertir un montaje de enlace existente en solo lectura.

Por defecto, al realizar un montaje de enlace de un directorio se monta solo ese directorio; los submontajes del árbol no se montan por enlace. Si se especifica además MS_REC, se efectúa un montaje de enlace recursivo: todos los submontajes del subárbol source, salvo los no enlazables (unbindable), se montan también por enlace en la ubicación correspondiente del subárbol target.

### Cambiar el tipo de propagación de un montaje existente

Si mountflags incluye MS_SHARED, MS_PRIVATE, MS_SLAVE o MS_UNBINDABLE (todos disponibles desde Linux 2.6.15), se cambia el tipo de propagación de un montaje existente. Si se especifica más de uno, se produce error.

Los únicos indicadores adicionales posibles al cambiar el tipo de propagación son MS_REC (descrito debajo) y MS_SILENT (se ignora).

Se ignoran source, filesystemtype y data.

Los indicadores de tipo de propagación significan:

- **MS_SHARED**: hace compartido el montaje. Los eventos de montaje y desmontaje inmediatamente debajo se propagan a los demás montajes miembros de su grupo de pares. Propagación significa que el mismo montaje o desmontaje se produce automáticamente bajo todos los demás montajes del grupo. A la inversa, los eventos bajo los montajes pares se propagan a este.
- **MS_PRIVATE**: hace privado el montaje. Los eventos de montaje y desmontaje no se propagan hacia dentro ni hacia fuera.
- **MS_SLAVE**: si es un montaje compartido en un grupo de pares con otros miembros, lo convierte en montaje esclavo; si es compartido y su grupo no contiene otros miembros, lo convierte en privado. En otro caso no modifica el tipo de propagación.

  Cuando un montaje es esclavo, los eventos se propagan a él desde el grupo compartido maestro al que antes pertenecía. Los eventos de montaje y desmontaje bajo este montaje no se propagan a ningún par. Un montaje puede ser esclavo de otro grupo de pares y compartir simultáneamente eventos de montaje y desmontaje con su propio grupo de pares.
- **MS_UNBINDABLE**: hace el montaje no enlazable. Es como un montaje privado, pero además no puede montarse mediante un enlace bind. En un montaje de enlace recursivo (mount() con MS_BIND y MS_REC) sobre un subárbol de directorios, se descartan automáticamente (no se replican) los montajes no enlazables del subárbol al replicarlo para producir el subárbol destino.

Por defecto el cambio de propagación afecta solo al montaje target. Si se especifica además MS_REC en mountflags, se cambia asimismo el tipo de propagación de todos los montajes bajo target.

Para más detalles sobre tipos de propagación (incluido el tipo predeterminado de los montajes nuevos), véase mount_namespaces(7).

### Mover un montaje

Si mountflags contiene MS_MOVE (disponible desde Linux 2.4.18), se mueve un subárbol: source especifica un montaje existente y target su ubicación nueva. El movimiento es atómico: en ningún momento está desmontado el subárbol.

Se ignoran los restantes bits de mountflags y los argumentos filesystemtype y data.

### Crear un montaje nuevo

Si no se especifica ninguno de MS_REMOUNT, MS_BIND, MS_MOVE, MS_SHARED, MS_PRIVATE, MS_SLAVE o MS_UNBINDABLE en mountflags, mount() realiza su acción por defecto: crear un montaje. source especifica el origen de este montaje y target el directorio donde crear el punto de montaje.

Se utilizan filesystemtype y data y se pueden indicar bits adicionales en mountflags para modificar el comportamiento de la llamada.

## Valor de retorno

En caso de éxito retorna cero. En caso de error retorna -1 y establece errno para indicarlo.

## Errores

Los valores siguientes corresponden a errores independientes del tipo de sistema de archivos; cada tipo puede tener sus propios errores y comportamiento particulares. Véase el código fuente del kernel Linux para los detalles.

- EACCES: un componente de una ruta no permitía búsqueda (véase path_resolution(7)).
- EACCES: se intentó montar un sistema de archivos de solo lectura sin MS_RDONLY.

  Puede ser de solo lectura por varias razones: reside en disco óptico de solo lectura; está en un dispositivo cuyo interruptor físico lo ha marcado de solo lectura; la implementación del sistema de archivos se compiló con soporte de solo lectura; o se detectaron errores al montarlo inicialmente, de modo que se marcó solo lectura y no se puede remontar en lectura-escritura hasta corregirlos. Algunos sistemas de archivos retornan EROFS en vez de EACCES al intentar montar un sistema de archivos de solo lectura.
- EACCES: el dispositivo de bloques source se encuentra en un sistema de archivos montado con MS_NODEV.
- EBUSY: se intentó apilar un montaje nuevo directamente sobre un punto de montaje existente creado en este espacio de nombres de montaje con el mismo source y target.
- EBUSY: no se puede remontar source en solo lectura porque aún tiene archivos abiertos para escritura.
- EFAULT: un argumento puntero apunta fuera del espacio de direcciones de usuario.
- EINVAL: source tiene superbloque no válido.
- EINVAL: se intentó remontar (MS_REMOUNT), pero source no estaba previamente montado en target.
- EINVAL: se intentó mover (MS_MOVE), pero el árbol bajo source incluye montajes no enlazables y target tiene propagación MS_SHARED.
- EINVAL: se intentó mover (MS_MOVE), pero el montaje padre de source tiene propagación MS_SHARED.
- EINVAL: se intentó mover (MS_MOVE), pero source no era un montaje o era '/'.
- EINVAL: se solicitó un montaje de enlace (MS_BIND) donde source refería a un enlace mágico de espacio de nombres de montaje (enlace mágico `/proc/<pid>/ns/mnt` o montaje de enlace a dicho enlace), y la propagación del montaje padre de target era MS_SHARED; la propagación del montaje solicitado podría generar dependencia circular que impidiera liberar alguna vez el espacio de nombres.
- EINVAL: mountflags incluye más de uno de MS_SHARED, MS_PRIVATE, MS_SLAVE o MS_UNBINDABLE.
- EINVAL: mountflags contiene MS_SHARED, MS_PRIVATE, MS_SLAVE o MS_UNBINDABLE y también algún indicador distinto de MS_REC o MS_SILENT.
- EINVAL: se intentó montar por enlace un montaje no enlazable.
- EINVAL: en un espacio de nombres de montaje no privilegiado (perteneciente a un espacio de nombres de usuario creado por un usuario sin privilegios), se intentó un montaje de enlace (MS_BIND) sin MS_REC que habría revelado el árbol del sistema de archivos bajo uno de los submontajes del directorio enlazado.
- ELOOP: demasiados enlaces durante la resolución de una ruta.
- ELOOP: se intentó mover y target es descendiente de source.
- EMFILE: (si no se requiere dispositivo de bloques) tabla de dispositivos ficticios llena.
- ENAMETOOLONG: una ruta supera MAXPATHLEN.
- ENODEV: filesystemtype no configurado en el kernel.
- ENOENT: ruta vacía o con componente inexistente.
- ENOMEM: el kernel no pudo asignar una página libre a la que copiar nombres de archivo o datos.
- ENOSPC: el número de montajes superará el límite tras esta syscall en alguno de los espacios de nombres de montaje. Lo controla /proc/sys/fs/mount-max (proc_sys_fs(5)). Se aplica al espacio de nombres donde ocurre el montaje y a todos aquellos a los que se propagará. Véase mount_namespaces(7) para espacios de nombres y propagación.
- ENOTBLK: source no es un dispositivo de bloques y se requería uno.
- ENOTDIR: target o un prefijo de source no es un directorio.
- ENXIO: el número mayor del dispositivo de bloques source está fuera de rango.
- EPERM: el invocante carece de los privilegios requeridos.
- EPERM: se intentó modificar (MS_REMOUNT) MS_RDONLY, MS_NOSUID, MS_NOEXEC o uno de los indicadores atime (MS_NOATIME, MS_NODIRATIME, MS_RELATIME) de un montaje existente, pero el montaje está bloqueado. Véase mount_namespaces(7).
- EROFS: se intentó montar un sistema de archivos de solo lectura sin MS_RDONLY. Véase EACCES arriba.

## Estándares

Linux.

## Historia

Las definiciones de MS_DIRSYNC, MS_MOVE, MS_PRIVATE, MS_REC, MS_RELATIME, MS_SHARED, MS_SLAVE, MS_STRICTATIME y MS_UNBINDABLE se añadieron a cabeceras glibc en glibc 2.12.

Desde Linux 2.4 puede montarse un mismo sistema de archivos en múltiples puntos y apilar varios montajes en un mismo punto.

El argumento mountflags puede contener el número mágico 0xC0ED (MS_MGC_VAL) en los 16 bits superiores. (Según la nota histórica de la fuente, todos los demás indicadores tratados en DESCRIPCIÓN ocupan los 16 bits de orden inferior de mountflags.) Antes de Linux 2.4 se exigía MS_MGC_VAL; desde Linux 2.4 ya no es necesario y se ignora si se especifica.

El indicador original MS_SYNC se renombró MS_SYNCHRONOUS en 1.1.69 al añadirse un MS_SYNC distinto a <mman.h>.

Antes de Linux 2.4, intentar ejecutar un programa set-user-ID o set-group-ID en un sistema de archivos montado con MS_NOSUID fallaba con EPERM. Desde Linux 2.4 se ignoran silenciosamente los bits set-user-ID y set-group-ID en este caso.

## Notas

### Espacios de nombres de montaje

A partir de Linux 2.4.19 se proporcionan espacios de nombres de montaje. Un espacio de nombres de montaje es el conjunto de montajes de sistemas de archivos visibles para un proceso. Puede compartirse (y suele compartirse) entre varios procesos; los cambios (montajes y desmontajes) efectuados por un proceso son visibles a todos los que comparten ese espacio. (La situación anterior a Linux 2.4.19 puede considerarse como un único espacio de nombres compartido por todos los procesos del sistema.)

Un hijo creado mediante fork(2) comparte el espacio de nombres de montaje de su padre; el espacio se conserva tras execve(2).

Un proceso puede obtener un espacio de nombres privado si se creó mediante el indicador CLONE_NEWNS de clone(2), en cuyo caso su nuevo espacio de nombres se inicializa como copia del espacio del proceso que llamó a clone(2), o bien si llama a unshare(2) con CLONE_NEWNS. Este último caso hace que el espacio del invocante obtenga una copia privada del que compartía anteriormente con otros procesos, de modo que los futuros montajes y desmontajes del invocante sean invisibles a otros procesos (exceptuados los hijos que cree posteriormente), y viceversa.

Véase mount_namespaces(7) para más detalles.

### Relación de parentesco entre montajes

Cada montaje tiene un montaje padre. La relación global de parentesco de todos los montajes define la única jerarquía de directorios que ven los procesos de un espacio de nombres de montaje.

El padre de un montaje nuevo se define cuando se crea el montaje. Normalmente es el montaje del sistema de archivos que contiene el directorio o archivo al cual se adjunta el montaje nuevo. Si se apila el montaje nuevo sobre otro existente, su padre es el montaje anterior que estaba apilado en esa ubicación.

Puede conocerse el parentesco entre montajes mediante `/proc/<pid>/mountinfo` (véase abajo).

### `/proc/<pid>/mounts` y `/proc/<pid>/mountinfo`

El archivo específico de Linux `/proc/<pid>/mounts` expone la lista de montajes del espacio de nombres de montaje del proceso con el identificador especificado. `/proc/<pid>/mountinfo` expone más información, incluidos tipo de propagación e identificadores de montaje que permiten determinar la relación de parentesco entre montajes. Véanse proc(5) y mount_namespaces(7) para detalles de ese archivo.

## Véase también

mountpoint(1), chroot(2), FS_IOC_SETFLAGS(2const), mount_setattr(2), pivot_root(2), umount(2), mount_namespaces(7), path_resolution(7), findmnt(8), lsblk(8), mount(8), umount(8).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
