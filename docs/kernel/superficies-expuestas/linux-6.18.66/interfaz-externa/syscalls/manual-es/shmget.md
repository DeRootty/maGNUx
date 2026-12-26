# shmget(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/shmget.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra cotejada directamente por el asistente (21-12-2026).** Véase [lote CD-20261221-091](auditoria-semantica/cotejo-directo-091.md). Revisión humana y validación de comportamiento en el núcleo Linux 6.18.66 pendientes. No es documentación oficial. Para decisiones de autorización o ABI debe contrastarse el original.

Autoría: Copyright 1993, Luigi P. Bai <lpb@softint.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/shmget.2`; SHA-256 `77cd4a11392ae1b0f6fa3f8f11abd2dc37c42059e7cd53b867075a65b1a7cd96`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`shmget` — asigna un segmento de memoria compartida de System V

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`).

## Sinopsis

```
#include <sys/shm.h>
```

```
int shmget(key_t key, size_t size, int shmflg);
```

## Descripción

`shmget()` devuelve el identificador del segmento de memoria compartida de System V asociado al valor del argumento `key`. Se puede utilizar para obtener el identificador de un segmento de memoria compartida previamente creado (cuando `shmflg` es cero y `key` no tiene el valor `IPC_PRIVATE`), o para crear uno nuevo.

Se crea un nuevo segmento de memoria compartida, cuyo tamaño es el valor de `size` redondeado hacia arriba a un múltiplo de `PAGE_SIZE`, si `key` tiene el valor `IPC_PRIVATE` o si se cumplen conjuntamente las siguientes condiciones: `key` no es `IPC_PRIVATE`, no existe un segmento de memoria compartida correspondiente a `key` y se especifica `IPC_CREAT` en `shmflg`.

Si `shmflg` especifica tanto `IPC_CREAT` como `IPC_EXCL` y ya existe un segmento de memoria compartida para `key`, `shmget()` falla con `errno` establecido a `EEXIST`. (Esto es análogo al efecto de la combinación `O_CREAT | O_EXCL` para `open(2)`).

El valor de `shmflg` se compone de:

`IPC_CREAT`

: Crea un nuevo segmento. Si no se utiliza este indicador, `shmget()` buscará el segmento asociado a `key` y comprobará si el usuario tiene permiso para acceder a él.

`IPC_EXCL`

: Este indicador se utiliza junto con `IPC_CREAT` para asegurarse de que esta llamada cree el segmento. Si el segmento ya existe, la llamada falla.

`SHM_HUGETLB` (desde Linux 2.6)

: Asigna el segmento utilizando páginas de gran tamaño (huge pages). Véase el archivo fuente del núcleo Linux `Documentation/admin-guide/mm/hugetlbpage.rst` para más información.

`SHM_HUGE_2MB`

`SHM_HUGE_1GB` (desde Linux 3.8)

: Se utilizan junto con `SHM_HUGETLB` para seleccionar tamaños alternativos de páginas hugetlb (2 MB y 1 GB, respectivamente) en sistemas que admiten varios tamaños de página hugetlb.

: De manera más general, el tamaño deseado de página de gran tamaño se puede configurar codificando su logaritmo en base 2 en los seis bits situados a partir del desplazamiento de bits `SHM_HUGE_SHIFT`. Así, las dos constantes anteriores se definen como sigue:

```
#define SHM_HUGE_2MB    (21 << SHM_HUGE_SHIFT)
#define SHM_HUGE_1GB    (30 << SHM_HUGE_SHIFT)
    
```

: Para algunos detalles adicionales, véase la descripción de las constantes de nombre similar en `mmap(2)`.

`SHM_NORESERVE` (desde Linux 2.6.15)

: Este indicador tiene la misma finalidad que el indicador `MAP_NORESERVE` de `mmap(2)`. No reserva espacio de intercambio (swap) para este segmento. Cuando se reserva espacio de intercambio, se garantiza que es posible modificar el segmento. Cuando no se reserva, se podría recibir `SIGSEGV` al escribir si no hay memoria física disponible. Véase también la descripción del archivo `/proc/sys/vm/overcommit_memory` en `proc_sys_vm(5)`.

Además de los indicadores anteriores, los 9 bits menos significativos de `shmflg` especifican los permisos concedidos al propietario, al grupo y a los demás. Estos bits tienen el mismo formato y significado que el argumento `mode` de `open(2)`. Actualmente, el sistema no utiliza los permisos de ejecución.

Cuando se crea un nuevo segmento de memoria compartida, se inicializa a cero su contenido y se inicializa su estructura de datos asociada `shmid_ds` (véase `shmctl(2)`) como sigue:

- `shm_perm.cuid` y `shm_perm.uid` se establecen al ID de usuario efectivo del proceso invocante.
- `shm_perm.cgid` y `shm_perm.gid` se establecen al ID de grupo efectivo del proceso invocante.
- Los 9 bits menos significativos de `shm_perm.mode` se establecen a los 9 bits menos significativos de `shmflg`.
- `shm_segsz` se establece al valor de `size`.
- `shm_lpid`, `shm_nattch`, `shm_atime` y `shm_dtime` se establecen a 0.
- `shm_ctime` se establece a la hora actual.

Si el segmento de memoria compartida ya existe, se verifican los permisos y se comprueba si está marcado para su destrucción.

## Valor de retorno

En caso de éxito se devuelve un identificador válido de memoria compartida. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EACCES`

: El usuario no tiene permiso para acceder al segmento de memoria compartida ni posee la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que gobierna su espacio de nombres IPC.

`EEXIST`

: Se especificaron `IPC_CREAT` e `IPC_EXCL` en `shmflg`, pero ya existe un segmento de memoria compartida para `key`.

`EINVAL`

: Se iba a crear un nuevo segmento y `size` es menor que `SHMMIN` o mayor que `SHMMAX`.

`EINVAL`

: Existe un segmento para la `key` indicada, pero `size` es mayor que el tamaño de ese segmento.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema sobre el número total de archivos abiertos.

`ENOENT`

: No existe un segmento para la `key` indicada y no se especificó `IPC_CREAT`.

`ENOMEM`

: No se pudo asignar memoria para los recursos auxiliares necesarios para gestionar el segmento.

`ENOSPC`

: Se han ocupado todos los posibles identificadores de memoria compartida (`SHMMNI`), o asignar un segmento del tamaño `size` solicitado haría que el sistema superase su límite global de memoria compartida (`SHMALL`).

`EPERM`

: Se especificó el indicador `SHM_HUGETLB`, pero el invocante no era privilegiado (no poseía la capacidad `CAP_IPC_LOCK`) y no es miembro del grupo `hugetlb_shm_group`; véase la descripción de `/proc/sys/vm/hugetlb_shm_group` en `proc_sys_vm(5)`.

## Estándares

POSIX.1-2024.

`SHM_HUGETLB` y `SHM_NORESERVE` son extensiones de Linux.

## Historia

POSIX.1-2001, SVr4.

## Notas

`IPC_PRIVATE` no es un campo de indicadores, sino un valor del tipo `key_t`. Si se utiliza este valor especial para `key`, la llamada al sistema ignora todos los bits de `shmflg` salvo los 9 menos significativos y crea un nuevo segmento de memoria compartida.

### Límites de memoria compartida

Los límites siguientes de los recursos de segmentos de memoria compartida afectan a la llamada `shmget()`:

`SHMALL`

: Límite global del sistema sobre la cantidad total de memoria compartida, medida en unidades del tamaño de página del sistema.

: En Linux se puede leer y modificar este límite mediante `/proc/sys/kernel/shmall`. Desde Linux 3.16, el valor predeterminado de este límite es:

```
ULONG_MAX - 2^24
    
```

: El efecto de este valor (adecuado tanto para sistemas de 32 bits como de 64 bits) es no imponer ninguna limitación a las asignaciones. Se eligió este valor en lugar de `ULONG_MAX` como valor predeterminado para evitar algunos casos en que aplicaciones antiguas simplemente elevaban el límite existente sin comprobar primero su valor actual. Esas aplicaciones harían que el valor se desbordase si el límite estuviera establecido a `ULONG_MAX`.

: Desde Linux 2.4 hasta Linux 3.15, el valor predeterminado de este límite era:

```
SHMMAX / PAGE_SIZE * (SHMMNI / 16)
    
```

: Si no se habían modificado `SHMMAX` ni `SHMMNI`, al multiplicar el resultado de esta fórmula por el tamaño de página (para obtener un valor en bytes) se obtenía un límite de 8 GB para la memoria total utilizada por todos los segmentos de memoria compartida.

`SHMMAX`

: Tamaño máximo en bytes de un segmento de memoria compartida.

: En Linux se puede leer y modificar este límite mediante `/proc/sys/kernel/shmmax`. Desde Linux 3.16, el valor predeterminado de este límite es:

```
ULONG_MAX - 2^24
    
```

: El efecto de este valor (adecuado tanto para sistemas de 32 bits como de 64 bits) es no imponer ninguna limitación a las asignaciones. Véase la descripción de `SHMALL` para conocer el motivo por el que se utiliza este valor predeterminado en lugar de `ULONG_MAX`.

: Desde Linux 2.2 hasta Linux 3.15, el valor predeterminado de este límite era `0x2000000` (32 MiB).

: Como no es posible mapear solo una parte de un segmento de memoria compartida, la cantidad de memoria virtual impone otro límite al tamaño máximo de un segmento utilizable: por ejemplo, en i386 los mayores segmentos que se pueden mapear tienen un tamaño de unos 2,8 GB, y en x86-64 el límite es de unos 127 TB.

`SHMMIN`

: Tamaño mínimo en bytes de un segmento de memoria compartida: depende de la implementación (actualmente 1 byte, aunque `PAGE_SIZE` es el tamaño mínimo efectivo).

`SHMMNI`

: Límite global del sistema sobre el número de segmentos de memoria compartida. En Linux 2.2, el valor predeterminado de este límite era 128; desde Linux 2.4, el valor predeterminado es 4096.

: En Linux se puede leer y modificar este límite mediante `/proc/sys/kernel/shmmni`.

La implementación no tiene límites específicos para el número máximo de segmentos de memoria compartida por proceso (`SHMSEG`).

### Notas de Linux

Hasta Linux 2.3.30, Linux devolvía `EIDRM` al efectuar una llamada a `shmget()` sobre un segmento de memoria compartida cuya eliminación estaba prevista.

## Fallos

La elección del nombre `IPC_PRIVATE` fue quizá poco acertada: `IPC_NEW` mostraría con mayor claridad su función.

## Ejemplos

Véase `shmop(2)`.

## Véase también

`memfd_create(2)`, `shmat(2)`, `shmctl(2)`, `shmdt(2)`, `ftok(3)`, `capabilities(7)`, `shm_overview(7)`, `sysvipc(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
