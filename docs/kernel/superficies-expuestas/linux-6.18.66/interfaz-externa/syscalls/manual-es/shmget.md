# shmget(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/shmget.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Luigi P. Bai <lpb@softint.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/shmget.2`; SHA-256 `77cd4a11392ae1b0f6fa3f8f11abd2dc37c42059e7cd53b867075a65b1a7cd96`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`shmget` - asigna un segmento de memoria compartido del Sistema V

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/shm.h>
```

```
int shmget(key_t key, size_t size, int shmflg);
```

## Descripción

`shmget()` devuelve el identificador del segmento de memoria compartido del Sistema V asociado con el valor del argumento `key`. Puede ser utilizado para obtener el identificador de un segmento de memoria compartido creado anteriormente (cuando `shmflg` es cero y `key` no tiene el valor `IPC_PRIVATE`), o para crear un nuevo conjunto.

Un nuevo segmento de memoria compartida, con tamaño igual al valor de `size` redondeado a un múltiplo de `PAGE_SIZE`, se crea si `key` tiene el valor `IPC_PRIVATE` o `key` no es `IPC_PRIVATE`, no existe un segmento de memoria compartido correspondiente a `key`, y `IPC_CREAT` se especifica en `shmflg`.

Si `shmflg` especifica tanto `IPC_CREAT` como `IPC_EXCL` y un segmento de memoria compartido ya existe para `key`, entonces `shmget()` falla con `errno` set a `EEXIST`. (Esto es análogo al efecto de la combinación `O_CREAT | O_EXCL` para `open(2)`.)

El valor `shmflg` está compuesto por:

`IPC_CREAT`

: Crear un nuevo segmento. Si esta indicador no se utiliza, entonces `shmget()` encontrará el segmento asociado con `key` y comprobar si el usuario tiene permiso para acceder al segmento.

`IPC_EXCL`

: Esta indicador se utiliza con `IPC_CREAT` para asegurar que esta llamada crea el segmento. Si el segmento ya existe, la llamada falla.

`SHM_HUGETLB` (desde Linux 2.6)

: Asignar el segmento utilizando páginas de "huge". Vea el archivo fuente del kernel de Linux `Documentation/admin-guide/mm/hugetlbpage.rst` para más información.

`SHM_HUGE_2MB`

`SHM_HUGE_1GB` (desde Linux 3.8)

: Utilizado en conjunto con `SHM_HUGETLB` para seleccionar tamaños de página de bigtlb alternativos (respectivamente, 2 MB y 1 GB) en sistemas que soportan múltiples tamaños de página de bigtlb.

: Más generalmente, el tamaño de página enorme deseado se puede configurar mediante la codificación de la base-2 logarithm del tamaño de página deseado en los seis bits en el offset `SHM_HUGE_SHIFT`. Así, las dos constantes anteriores se definen como:

```
#define SHM_HUGE_2MB    (21 << SHM_HUGE_SHIFT)
#define SHM_HUGE_1GB    (30 << SHM_HUGE_SHIFT)
    
```

: Para más detalles, consulte la discusión de las constantes de igual nombre en `mmap(2)`.

`SHM_NORESERVE` (desde Linux 2.6.15)

: Esta indicador sirve el mismo propósito que la `mmap(2)` `MAP_NORESERVE` flag. No reserve espacio de intercambio para este segmento. Cuando el espacio de intercambio está reservado, se garantiza que es posible modificar el segmento. Cuando el espacio de intercambio no está reservado se puede obtener `SIGSEGV` en un escrito si no hay memoria física disponible. Vea también la discusión del archivo `/proc/sys/vm/overcommit_memory` en `proc_sys_vm(5)`.

Además de los indicadores anteriores, los bits 9 menos significativos de `shmflg` especifican los permisos otorgados al propietario, grupo y otros. Estos bits tienen el mismo formato, y el mismo significado, como el argumento `mode` de `open(2)`. Actualmente, los permisos de ejecución no son utilizados por el sistema.

Cuando se crea un nuevo segmento de memoria compartida, se inicializa su contenido a valores cero, y su estructura de datos asociada, `shmid_ds` (ver `shmctl(2)`), se inicializa de la siguiente manera:

•

: `shm_perm.cuid` y `shm_perm.uid` se establecen a la identificación efectiva del usuario del proceso invocante.

•

: `shm_perm.cgid` y `shm_perm.gid` se establecen al grupo efectivo ID del proceso invocante.

•

: Los bits menos significativos 9 de `shm_perm.mode` se fijan en el bit menos significativo 9 de `shmflg`.

•

: `shm_segsz` se establece en el valor de `size`.

•

: `shm_lpid`, `shm_nattch`, `shm_atime`, y `shm_dtime` se fijan a 0.

•

: `shm_ctime` se establece a la hora actual.

Si el segmento de memoria compartido ya existe, los permisos se verifican, y se realiza un cheque para ver si está marcado para la destrucción.

## Valor de retorno

En caso de éxito, se devuelve un identificador de memoria compartido válido. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: El usuario no tiene permiso para acceder al segmento de memoria compartido, y no tiene la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que gobierna su `IPC` namespace.

`EEXIST`

: `IPC_CREAT` y `IPC_EXCL` fueron especificados en `shmflg`, pero ya existe un segmento de memoria compartido para `key`.

`EINVAL`

: Se crearía un nuevo segmento y `size` es menos que `SHMMIN` o superior a `SHMMAX`.

`EINVAL`

: Existe un segmento para el `key` dado, pero `size` es mayor que el tamaño de ese segmento.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENOENT`

: No existe ningún segmento para el `key` dado, y `IPC_CREAT` no fue especificado.

`ENOMEM`

: No se puede asignar memoria para la sobrecarga de segmentos.

`ENOSPC`

: Se han tomado todos los posibles ID de memoria compartida (`SHMMNI`), o si se asigna un segmento de la `size` solicitada, el sistema superaría el límite de la memoria compartida en todo el sistema (`SHMALL`).

`EPERM`

: La indicador `SHM_HUGETLB` fue especificada, pero el callador no fue privilegiado (no tenía la capacidad `CAP_IPC_LOCK`) y no es miembro del grupo `hugetlb_shm_group`; vea la descripción de `/proc/sys/vm/hugetlb_shm_group` en `proc_sys_vm(5)`.

## Estándares

`POSIX.1`-2024.

`SHM_HUGETLB` y `SHM_NORESERVE` son extensiones Linux.

## Historia

`POSIX.1`2001, SVr4.

## Notas

`IPC_PRIVATE` no es un campo de indicador sino un tipo `key_t`. Si este valor especial se utiliza para `key`, la llamada al sistema ignora todo pero los bits menos significativos 9 de `shmflg` y crea un nuevo segmento de memoria compartida.

### Límites de memoria compartidos

Los siguientes límites de los recursos de segmento de memoria compartido afectan a la llamada `shmget()`:

`SHMALL`

: Limite a nivel de todo el sistema sobre la cantidad total de memoria compartida, medida en unidades del tamaño de la página del sistema.

: En Linux, este límite se puede leer y modificar a través de `/proc/sys/kernel/shmall`. Desde Linux 3.16, el valor predeterminado de este límite es:

```
ULONG_MAX - 2^24
    
```

: El efecto de este valor (que es adecuado tanto para los sistemas 32-bit como para los sistemas 64-bit) es imponer ninguna limitación a las asignaciones. Este valor, en lugar de `ULONG_MAX`, fue elegido como el predeterminado para evitar algunos casos en los que las aplicaciones históricas simplemente elevaron el límite existente sin comprobar primero su valor actual. Tales aplicaciones causarían el valor de desbordamiento si el límite se estableció en `ULONG_MAX`.

: Desde Linux 2.4 hasta Linux 3.15, el valor predeterminado de este límite era:

```
SHMMAX / PAGE_SIZE * (SHMMNI / 16)
    
```

: Si `SHMMAX` y `SHMMNI` no fueron modificados, entonces multiplicando el resultado de esta fórmula por el tamaño de la página (para obtener un valor en bytes) dio un valor de 8 GB como el límite en la memoria total utilizado por todos los segmentos de memoria compartidos.

`SHMMAX`

: Tamaño máximo en bytes para un segmento de memoria compartido.

: En Linux, este límite se puede leer y modificar a través de `/proc/sys/kernel/shmmax`. Desde Linux 3.16, el valor predeterminado de este límite es:

```
ULONG_MAX - 2^24
    
```

: El efecto de este valor (que es adecuado para los sistemas 32-bit y 64-bit) es imponer ninguna limitación a las asignaciones. Vea la descripción de `SHMALL` para una discusión de por qué se utiliza este valor predeterminado (en lugar de `ULONG_MAX`).

: Desde Linux 2.2 hasta Linux 3.15, el valor predeterminado de este límite fue `0x2000000` (32 MiB).

: Debido a que no es posible mapear sólo parte de un segmento de memoria compartido, la cantidad de memoria virtual coloca otro límite en el tamaño máximo de un segmento utilizable: por ejemplo, en i386 los segmentos más grandes que se pueden mapear tienen un tamaño de alrededor de 2.8 GB, y en x86-64 el límite es alrededor de 127 TB.

`SHMMIN`

: Tamaño mínimo en bytes para un segmento de memoria compartido: la implementación depende (actualmente 1 byte, aunque `PAGE_SIZE` es el tamaño mínimo efectivo).

`SHMMNI`

: Limite a nivel de sistema en el número de segmentos de memoria compartidos. En Linux 2.2, el valor predeterminado de este límite fue 128; ya que Linux 2.4, el valor predeterminado es 4096.

: En Linux, este límite se puede leer y modificar a través de `/proc/sys/kernel/shmmni`.

La aplicación no tiene límites específicos para el número máximo de segmentos de memoria compartidos por proceso (`SHMSEG`).

### Notas de Linux

Hasta Linux 2.3.30, Linux devolvería `EIDRM` para un `shmget()` en un segmento de memoria compartido programado para su eliminación.

## Fallos

La elección de nombre `IPC_PRIVATE` fue quizás desafortunada, `IPC_NEW` mostraría más claramente su función.

## Ejemplos

Vea `shmop(2)`.

## Véase también

`memfd_create(2)`, `shmat(2)`, `shmctl(2)`, `shmdt(2)`, `ftok(3)`, `capabilities(7)`, `shm_overview(7)`, `sysvipc(7)`
