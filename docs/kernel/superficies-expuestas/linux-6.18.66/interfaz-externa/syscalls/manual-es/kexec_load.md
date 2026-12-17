# kexec_load(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/kexec_load.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2010, Intel Corp.; Copyright 2014, Vivek Goyal <vgoyal@redhat.com>; Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/kexec_load.2`; SHA-256 `a6fc0dd1737ded2ddc980c8d5ad9804360220fbeba50d01997366d1795f43f12`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 2.

## Nombre

`kexec_load, kexec_file_load` - cargar un nuevo núcleo para la ejecución posterior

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

`Note`: glibc no proporciona envolturas para estas llamadas al sistema, lo que requiere el uso de `syscall(2)`.

## Descripción

La llamada al sistema `kexec_load()` carga un nuevo núcleo que puede ejecutarse más adelante por `reboot(2)`.

El argumento `flags` es una máscara de bits que controla el funcionamiento de la llamada. Los siguientes valores pueden ser especificados en `flags`:

`KEXEC_ON_CRASH` (desde Linux 2.6.13)

: Ejecute el nuevo núcleo automáticamente en un fallo del sistema. Este " kernel de malla" se carga en un área de memoria reservada que se determina en el momento de arranque utilizando el parámetro de línea de comando `crashkernel` kernel. La ubicación de esta memoria reservada se exporta al espacio de usuario a través del archivo `/proc/iomem`, en una entrada etiquetada "Número de código". Una aplicación de espacio-usuario puede analizar este archivo y preparar una lista de segmentos (ver como destino reservado). Si se especifica esta indicador, el kernel comprueba que los segmentos de destino especificados en `segments` entran dentro de la región reservada.

`KEXEC_PRESERVE_CONTEXT` (desde Linux 2.6.27)

: Preserve el hardware y los estados de software del sistema antes de ejecutar el nuevo núcleo. Esto podría utilizarse para suspender el sistema. Esta indicador está disponible sólo si el núcleo fue configurado con `CONFIG_KEXEC_JUMP`, y es eficaz sólo si `nr_segments` es mayor que 0.

Las mordidas de alto orden (correspondiendo a la máscara `0xffff0000`) de `flags` contiene la arquitectura del núcleo a ser ejecutado. Especifique (OR) la constante `KEXEC_ARCH_DEFAULT` para utilizar la arquitectura actual, o una de las siguientes constantes de arquitectura `KEXEC_ARCH_386`, `KEXEC_ARCH_68K`, `KEXEC_ARCH_X86_64`, `KEXEC_ARCH_PPC`, `KEXEC_ARCH_PPC64`, `KEXEC_ARCH_IA_64`, `KEXEC_ARCH_ARM`, `KEXEC_ARCH_S390`, `KEXEC_ARCH_SH`, `KEXEC_ARCH_MIPS`, y `KEXEC_ARCH_MIPS_LE`. La arquitectura debe ser ejecutable en el `CPU` del sistema.

El argumento `entry` es la dirección de entrada física en la imagen del núcleo. El argumento `nr_segments` es el número de segmentos apuntados por el puntero `segments`; el núcleo impone un límite (arbitrario) de 16 en el número de segmentos. El argumento `segments` es una matriz de estructuras `kexec_segment` que definen el diseño del núcleo:

```
struct kexec_segment {

    void   *buf;        /* Buffer in user space */

    size_t  bufsz;      /* Buffer length in user space */

    void   *mem;        /* Physical address of kernel */

    size_t  memsz;      /* Physical address length */
};
```

La imagen del núcleo definida por `segments` se copia desde el proceso invocante al núcleo ya sea en memoria regular o en memoria reservada (si se establece `KEXEC_ON_CRASH`). El núcleo realiza primero varios controles de cordura sobre la información transmitida en `segments`. Si estos cheques pasan, el núcleo copia los datos del segmento a la memoria del núcleo. Cada segmento especificado en `segments` se copia de la siguiente manera:

•

: `buf` y `bufsz` identifican una región de memoria en el espacio de dirección virtual del callador que es la fuente de la copia. El valor en `bufsz` no puede exceder el valor en el campo `memsz`.

•

: `mem` y `memsz` especificar un rango de dirección física que es el objetivo de la copia. Los valores especificados en ambos campos deben ser múltiples del tamaño de la página del sistema.

•

: `bufsz` bytes se copian del búfer fuente al búfer del núcleo objetivo. Si `bufsz` es menos que `memsz`, entonces los bytes de exceso en el búfer del núcleo se desconectan.

En caso de un kexec normal (es decir, no se establece el indicador `KEXEC_ON_CRASH`), los datos del segmento se cargan en cualquier memoria disponible y se trasladan al destino final a la hora de reinicio kexec (por ejemplo, cuando el comando `kexec(8)` se ejecuta con la opción `-e`).

En caso de kexec sobre el pánico (es decir, se establece el indicador `KEXEC_ON_CRASH`), los datos del segmento se cargan a la memoria reservada en el momento de la llamada, y, después de un accidente, el mecanismo kexec simplemente pasa el control a ese núcleo.

La llamada al sistema `kexec_load()` está disponible sólo si el núcleo fue configurado con `CONFIG_KEXEC`.

### `kexec_file_load`()

El `kexec_file_load()` llamada al sistema es similar a `kexec_load()`, pero toma un conjunto diferente de argumentos. Lee el kernel para ser cargado del archivo referido por el descriptor de archivo `kernel_fd`, y el initrd (inicial `RAM` disco) a ser cargado de archivo a que se refiere el descriptor del archivo `initrd_fd`. El `cmdline` argumentación es un puntero a un búfer que contiene la línea de comandos para el nuevo núcleo. `cmdline_len` argumentación especifica el tamaño del búfer. El último byte en el búfer debe ser un byte null ('\0').

El argumento `flags` es una máscara de bits que modifica el comportamiento de la llamada. Los siguientes valores pueden ser especificados en `flags`:

`KEXEC_FILE_UNLOAD`

: Descarga el kernel cargado actualmente.

`KEXEC_FILE_ON_CRASH`

: Cargue el nuevo núcleo en la región de memoria reservada para el núcleo de choque (como para `KEXEC_ON_CRASH`). Este kernel está arrancado si el kernel actualmente en funcionamiento se bloquea.

`KEXEC_FILE_NO_INITRAMFS`

: Carga initrd/initramfs es opcional. Especifique esta indicador si no se cargan initramfs. Si esta indicador está fijada, se ignora el valor pasado en `initrd_fd`.

La llamada al sistema `kexec_file_load()` se agregó para proporcionar soporte para sistemas donde la carga "kexec" debe limitarse a solamente los núcleos que se firman. Esta llamada al sistema está disponible sólo si el núcleo fue configurado con `CONFIG_KEXEC_FILE`.

## Valor de retorno

En caso de éxito, estas llamadas de sistema devuelven 0. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EADDRNOTAVAIL`

: Las indicadores `KEXEC_ON_CRASH` fueron especificadas, pero la región especificada por los campos `mem` y `memsz` de una de las entradas `segments` está fuera del rango de memoria reservada para el núcleo de choque.

`EADDRNOTAVAIL`

: El valor en un campo `mem` o `memsz` en una de las entradas `segments` no es un múltiplo del tamaño de la página del sistema.

`EBADF`

: `kernel_fd` o `initrd_fd` no es un descriptor de archivos válido.

`EBUSY`

: Otro núcleo de fallo ya está siendo cargado o un núcleo de choque ya está en uso.

`EINVAL`

: `flags` es inválido.

`EINVAL`

: El valor de un campo `bufsz` en una de las entradas `segments` supera el valor en el campo correspondiente `memsz`.

`EINVAL`

: `nr_segments` supera `KEXEC_SEGMENT_MAX` (16).

`EINVAL`

: Dos o más de los búferes de destino del núcleo se superponen.

`EINVAL`

: El valor en `cmdline[cmdline_len-1]` no es '\0'.

`EINVAL`

: El archivo a que se refiere `kernel_fd` o `initrd_fd` está vacío (longitud cero).

`ENOEXEC`

: `kernel_fd` no se refiere a un archivo abierto, o el kernel no puede cargar este archivo. Actualmente, el archivo debe ser un bzImage y contener un kernel x86 que se puede cargar por encima de 4 GiB en memoria (ver el archivo fuente del núcleo `Documentation/arch/x86/boot.rst`).

`ENOMEM`

: No podía asignar memoria.

`EPERM`

: El callador no tiene la capacidad `CAP_SYS_BOOT`.

## Estándares

Linux.

## Historia

`kexec_load()`

: Linux 2.6.13.

`kexec_file_load()`

: Linux 3.17.

## Véase también

`reboot(2)`, `syscall(2)`, `kexec(8)`

Los archivos fuente del núcleo `Documentation/kdump/kdump.rst` y `Documentation/admin-guide/kernel-parameters.txt`
