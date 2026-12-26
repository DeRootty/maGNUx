# kexec_load(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/kexec_load.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-061.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2010, Intel Corp.; Copyright 2014, Vivek Goyal <vgoyal@redhat.com>; Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/kexec_load.2`; SHA-256 `a6fc0dd1737ded2ddc980c8d5ad9804360220fbeba50d01997366d1795f43f12`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 2.

## Nombre

`kexec_load, kexec_file_load` - cargar un nuevo núcleo para ejecutarlo más adelante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/kexec.h>      /* Definition of KEXEC_* constants */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_kexec_load, unsigned long entry,
             unsigned long nr_segments,
             struct kexec_segment segments[nr_segments],
             unsigned long flags);
long syscall(SYS_kexec_file_load, int kernel_fd, int initrd_fd,
             unsigned long cmdline_len, const char cmdline[cmdline_len],
             unsigned long flags);
```

**Nota.** glibc no proporciona funciones de biblioteca que encapsulen estas llamadas al sistema, por lo que es necesario utilizar `syscall(2)`.

## Descripción

La llamada al sistema `kexec_load()` carga un nuevo núcleo que se puede ejecutar más adelante mediante `reboot(2)`.

El argumento `flags` es una máscara de bits que controla el comportamiento de la llamada. Admite los siguientes indicadores.

`KEXEC_ON_CRASH` (desde Linux 2.6.13)

: Hace que el nuevo núcleo se ejecute automáticamente si se produce un fallo del sistema. Este núcleo de recuperación se carga en una zona de memoria reservada que se determina durante el arranque mediante el parámetro `crashkernel` de la línea de órdenes del núcleo. El archivo `/proc/iomem` expone su ubicación al espacio de usuario en una entrada con la etiqueta literal `Crash kernel`. Una aplicación puede analizar ese archivo y preparar una lista de segmentos que tengan como destino la memoria reservada. Cuando se especifica este indicador, el núcleo comprueba que los segmentos de destino descritos en `segments` queden dentro de la región reservada.

`KEXEC_PRESERVE_CONTEXT` (desde Linux 2.6.27)

: Conserva el estado del hardware y del software del sistema antes de ejecutar el nuevo núcleo. Puede utilizarse para suspender el sistema. Este indicador solo está disponible si el núcleo se configuró con `CONFIG_KEXEC_JUMP` y solo surte efecto si `nr_segments` es mayor que cero.

Los bits de mayor peso de `flags`, correspondientes a la máscara `0xffff0000`, indican la arquitectura del núcleo que se va a ejecutar. Para utilizar la arquitectura actual, combine los indicadores mediante una operación OR bit a bit con `KEXEC_ARCH_DEFAULT`. También puede especificar una de las constantes `KEXEC_ARCH_386`, `KEXEC_ARCH_68K`, `KEXEC_ARCH_X86_64`, `KEXEC_ARCH_PPC`, `KEXEC_ARCH_PPC64`, `KEXEC_ARCH_IA_64`, `KEXEC_ARCH_ARM`, `KEXEC_ARCH_S390`, `KEXEC_ARCH_SH`, `KEXEC_ARCH_MIPS` o `KEXEC_ARCH_MIPS_LE`. La CPU del sistema debe poder ejecutar código de la arquitectura elegida.

El argumento `entry` indica la dirección física del punto de entrada de la imagen del núcleo. El argumento `nr_segments` indica el número de segmentos a los que apunta `segments`. El núcleo impone un límite arbitrario de 16 segmentos. El argumento `segments` es un vector de estructuras `kexec_segment` que describen la distribución de la imagen del núcleo en memoria.

```
struct kexec_segment {

    void   *buf;        /* Buffer in user space */

    size_t  bufsz;      /* Buffer length in user space */

    void   *mem;        /* Physical address of kernel */

    size_t  memsz;      /* Physical address length */
};
```

La imagen descrita por `segments` se copia desde el proceso invocante a la memoria del núcleo, ya sea a memoria ordinaria o, si se ha activado `KEXEC_ON_CRASH`, a memoria reservada. El núcleo comprueba primero la coherencia de los datos de `segments`. Si superan las comprobaciones, copia cada segmento del modo siguiente.

- `buf` y `bufsz` identifican la región de origen en el espacio de direcciones virtuales del proceso invocante. El valor de `bufsz` no puede superar el de `memsz`.
- `mem` y `memsz` indican la dirección física inicial y la longitud de la región de destino. Ambos valores deben ser múltiplos del tamaño de página del sistema.
- Se copian `bufsz` bytes del búfer de origen al búfer de destino del núcleo. Si `bufsz` es menor que `memsz`, se rellenan con ceros los bytes restantes del búfer de destino.

En un reinicio normal mediante `kexec`, sin `KEXEC_ON_CRASH`, los datos de los segmentos se cargan en cualquier zona de memoria disponible. Se trasladan a su destino definitivo al reiniciar mediante `kexec`, por ejemplo, cuando se ejecuta `kexec(8)` con la opción `-e`.

Si se activa `KEXEC_ON_CRASH` para actuar en caso de pánico del núcleo, los datos de los segmentos se cargan en la memoria reservada en el momento de la llamada. Tras el fallo, el mecanismo `kexec` solo tiene que transferir el control al núcleo de recuperación.

La llamada `kexec_load()` solo está disponible si el núcleo se configuró con `CONFIG_KEXEC`.

### `kexec_file_load()`

La llamada `kexec_file_load()` funciona de forma similar a `kexec_load()`, pero recibe otros argumentos. Lee la imagen del núcleo del archivo al que hace referencia el descriptor `kernel_fd` y el disco RAM inicial (`initrd`) del archivo identificado por `initrd_fd`. El argumento `cmdline` apunta a un búfer que contiene la línea de órdenes del nuevo núcleo. El argumento `cmdline_len` especifica el tamaño de ese búfer. El último byte debe ser un byte nulo (`'\0'`).

El argumento `flags` es una máscara de bits que modifica el comportamiento de la llamada. Admite los siguientes indicadores.

`KEXEC_FILE_UNLOAD`

: Retira de la memoria la imagen del núcleo que se había cargado para su ejecución posterior mediante `kexec`.

`KEXEC_FILE_ON_CRASH`

: Carga el nuevo núcleo en la región de memoria reservada para el núcleo de recuperación, como hace `KEXEC_ON_CRASH`. El nuevo núcleo arranca si falla el que está en ejecución.

`KEXEC_FILE_NO_INITRAMFS`

: La carga de `initrd` o `initramfs` es opcional. Especifique este indicador si no se va a cargar un `initramfs`. En ese caso se ignora el valor de `initrd_fd`.

La llamada `kexec_file_load()` se incorporó para dar soporte a sistemas en los que la carga mediante `kexec` debe restringirse a núcleos firmados. Solo está disponible si el núcleo se configuró con `CONFIG_KEXEC_FILE`.

## Valor de retorno

En caso de éxito, ambas llamadas devuelven `0`. En caso de error, devuelven `-1` y establecen `errno` para indicar la causa.

## Errores

`EADDRNOTAVAIL`

: Se especificó `KEXEC_ON_CRASH`, pero la región que describen `mem` y `memsz` en una de las entradas de `segments` queda fuera del intervalo de memoria reservado para el núcleo de recuperación.

`EADDRNOTAVAIL`

: El valor de `mem` o `memsz` en una de las entradas de `segments` no es múltiplo del tamaño de página del sistema.

`EBADF`

: `kernel_fd` o `initrd_fd` no es un descriptor de archivo válido.

`EBUSY`

: Ya se está cargando otro núcleo de recuperación o hay uno en uso.

`EINVAL`

: El valor de `flags` no es válido.

`EINVAL`

: En una entrada de `segments`, `bufsz` supera el valor de `memsz` de esa misma entrada.

`EINVAL`

: `nr_segments` supera el límite `KEXEC_SEGMENT_MAX` (16).

`EINVAL`

: Dos o más búferes de destino del núcleo se solapan.

`EINVAL`

: El valor de `cmdline[cmdline_len-1]` es distinto de `'\0'`.

`EINVAL`

: El archivo al que hace referencia `kernel_fd` o `initrd_fd` está vacío (longitud cero).

`ENOEXEC`

: `kernel_fd` no hace referencia a un archivo abierto o el núcleo no puede cargar el archivo. Según esta edición del manual, el archivo debe tener el formato `bzImage` y contener un núcleo x86 que pueda cargarse por encima de los 4 GiB de memoria. Véase `Documentation/arch/x86/boot.rst` en el árbol de fuentes del núcleo.

`ENOMEM`

: No se pudo reservar memoria.

`EPERM`

: El proceso invocante carece de la capacidad `CAP_SYS_BOOT`.

## Estándares

Linux.

## Historia

`kexec_load()`

: Linux 2.6.13.

`kexec_file_load()`

: Linux 3.17.

## Véase también

`reboot(2)`, `syscall(2)`, `kexec(8)`

Archivos del árbol de fuentes del núcleo `Documentation/kdump/kdump.rst` y `Documentation/admin-guide/kernel-parameters.txt`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
