# mmap(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mmap.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote y pruebas de mapeos](auditoria-semantica/cotejo-directo-069.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2006-2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/mmap.2`; SHA-256 `8446f9f8951047c799c484662a38bcac83b57a2b25524ae308046502856969c5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 15; segmentos con conservación literal por fragmentos: 7.

## Nombre

`mmap, munmap` - mapear o desmapear archivos o dispositivos en memoria

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/mman.h>
```

```
void *mmap(size_t length;
           void addr[length], size_t length, int prot, int flags,
           int fd, off_t offset);
int munmap(size_t length;
           void addr[length], size_t length);
```

Véase «Versiones» para conocer los requisitos relativos a las macros de prueba de características.

## Descripción

`mmap()` crea un mapeo en el espacio de direcciones virtuales del proceso que llama. `addr` indica la dirección inicial y `length` especifica la longitud del mapeo, que debe ser mayor que 0.

Si `addr` es `NULL`, el núcleo elige una dirección alineada con el comienzo de una página. Este es el método más portable de crear un mapeo. Si `addr` es distinto de `NULL`, el núcleo lo interpreta como una sugerencia. En Linux elige un comienzo de página cercano, siempre igual o superior al valor de `/proc/sys/vm/mmap_min_addr`, e intenta crear allí el mapeo. Si esa ubicación ya está ocupada, elige otra dirección, para lo cual puede tener en cuenta o ignorar la sugerencia. La llamada devuelve la dirección del nuevo mapeo.

En un mapeo de archivo, el contenido inicial se toma de los `length` bytes que comienzan en el desplazamiento `offset` del archivo u otro objeto al que hace referencia el descriptor `fd`. Para los mapeos anónimos, véase `MAP_ANONYMOUS`. El valor de `offset` debe ser múltiplo del tamaño de página que devuelve `sysconf(_SC_PAGE_SIZE)`.

En cuanto termina `mmap()`, se puede cerrar `fd` sin invalidar el mapeo.

El argumento `prot` especifica la protección de memoria deseada y debe ser compatible con el modo de apertura del archivo. Puede valer `PROT_NONE` o combinar uno o más permisos mediante una operación OR bit a bit.

`PROT_EXEC`

: Se permite ejecutar código en las páginas.

`PROT_READ`

: Se permite leer las páginas.

`PROT_WRITE`

: Se permite escribir en las páginas.

`PROT_NONE`

: Se prohíbe todo acceso a las páginas.

### El argumento `flags`

El argumento `flags` determina si los cambios en el mapeo son visibles para otros procesos que mapean la misma región y si se propagan al archivo subyacente. Debe incluir exactamente uno de los valores siguientes.

`MAP_SHARED`

: Crea un mapeo compartido. Los cambios son visibles para otros procesos que mapean la misma región y, si un archivo respalda el mapeo, se propagan a ese archivo. Para controlar con precisión cuándo se propagan, se requiere `msync(2)`.

`MAP_SHARED_VALIDATE` (desde Linux 4.15)

: Comparte el mapeo como `MAP_SHARED` y además comprueba los indicadores recibidos en `flags`. Mientras que `MAP_SHARED` ignora los indicadores desconocidos, con `MAP_SHARED_VALIDATE` el núcleo rechaza el mapeo con `EOPNOTSUPP` si encuentra alguno. Este tipo de mapeo es necesario para usar ciertos indicadores, como `MAP_SYNC`.

`MAP_PRIVATE`

: Crea un mapeo privado con copia en escritura. Las modificaciones del mapeo no son visibles para otros procesos que mapean el mismo archivo ni se propagan al archivo subyacente. Queda sin especificar si los cambios que se hagan en el archivo después de llamar a `mmap()` serán visibles en la región mapeada.

POSIX.1-2001 y POSIX.1-2008 describen tanto `MAP_SHARED` como `MAP_PRIVATE`. `MAP_SHARED_VALIDATE` es una extensión de Linux.

A ese valor se le pueden añadir en `flags` cero o más de los siguientes indicadores mediante una operación OR bit a bit.

`MAP_32BIT` (desde Linux 2.4.20, 2.6)

: Sitúa el mapeo en los primeros 2 GB del espacio de direcciones del proceso. Solo se admite en programas de 64 bits sobre x86-64. Se introdujo para situar las pilas de los hilos en esos primeros 2 GB y mejorar el rendimiento de los cambios de contexto en algunos de los primeros procesadores de 64 bits. Los procesadores x86-64 modernos ya no presentan ese problema, por lo que pueden prescindir de este indicador. Si se especifica `MAP_FIXED`, se ignora `MAP_32BIT`.

`MAP_ANON`

: Sinónimo de `MAP_ANONYMOUS` que se ofrece por compatibilidad con otras implementaciones.

`MAP_ANONYMOUS`

: Ningún archivo respalda el mapeo y el contenido se inicializa a cero. Se ignora `fd`, aunque algunas implementaciones exigen que valga -1 cuando se indica `MAP_ANONYMOUS` o `MAP_ANON`. Por portabilidad, las aplicaciones deben pasar -1. El argumento `offset` debe valer cero. Linux admite la combinación de `MAP_ANONYMOUS` y `MAP_SHARED` desde la versión 2.4.

`MAP_DENYWRITE`

: Se ignora. En Linux 2.0 y versiones anteriores indicaba que los intentos de escribir en el archivo subyacente debían fallar con `ETXTBSY`. Este comportamiento facilitaba los ataques de denegación de servicio.

`MAP_EXECUTABLE`

: Se ignora.

`MAP_FILE`

: Se conserva por compatibilidad y se ignora.

`MAP_FIXED`

: Exige que el mapeo comience exactamente en `addr`. La dirección debe estar debidamente alineada. En la mayoría de las arquitecturas basta con que sea múltiplo del tamaño de página, aunque algunas imponen restricciones adicionales. Si la región definida por `addr` y `length` se solapa con páginas de uno o varios mapeos existentes, se descarta la parte superpuesta de esos mapeos. Si la dirección indicada no se puede utilizar, `mmap()` falla.

: Los programas que aspiren a ser portables deben usar `MAP_FIXED` con cautela. La distribución exacta de los mapeos de un proceso puede variar considerablemente entre versiones de Linux, de la biblioteca de C y del sistema operativo. **Lea con atención el apartado «Uso seguro de MAP_FIXED» en «Notas».**

`MAP_FIXED_NOREPLACE` (desde Linux 4.17)

: Exige la dirección `addr` igual que `MAP_FIXED`, pero conserva todos los mapeos preexistentes. Si el intervalo solicitado se solapa con alguno de ellos, la llamada falla con `EEXIST`. Esto permite intentar mapear un intervalo de forma atómica respecto a otros hilos. Si varios compiten por el mismo intervalo libre, uno lo consigue y los demás reciben un error.

: Los núcleos antiguos que no reconocen `MAP_FIXED_NOREPLACE` suelen comportarse, en caso de colisión, como si se hubiera omitido `MAP_FIXED`. Pueden devolver una dirección distinta de la solicitada. Para mantener la compatibilidad con esos núcleos, el programa debe comparar ambas direcciones.

`MAP_GROWSDOWN`

: Se utiliza para las pilas. Indica al subsistema de memoria virtual del núcleo que el mapeo debe crecer hacia direcciones inferiores. Al acceder a una dirección de la página de guarda situada justo debajo del mapeo, este crece una página. El crecimiento puede repetirse hasta que solo quede una página de separación respecto al extremo superior del siguiente mapeo situado más abajo. Llegado ese punto, acceder a la página de guarda genera `SIGSEGV`.

`MAP_HUGETLB` (desde Linux 2.6.32)

: Crea el mapeo con páginas enormes. Véanse `Documentation/admin-guide/mm/hugetlbpage.rst` en las fuentes de Linux y el apartado «Notas».

`MAP_HUGE_2MB`

`MAP_HUGE_1GB` (desde Linux 3.8)

: Se combinan con `MAP_HUGETLB` para seleccionar páginas hugetlb de 2 MB y 1 GB, respectivamente, en sistemas que admiten varios tamaños.

: En general, se puede indicar el tamaño deseado codificando su logaritmo en base 2 en los seis bits que comienzan en la posición `MAP_HUGE_SHIFT`. El valor cero selecciona el tamaño de página enorme predeterminado, que puede consultarse en el campo `Hugepagesize` de `/proc/meminfo`. De ahí las definiciones de las dos constantes anteriores.

```
#define MAP_HUGE_2MB    (21 << MAP_HUGE_SHIFT)
#define MAP_HUGE_1GB    (30 << MAP_HUGE_SHIFT)
    
```

: Los subdirectorios de `/sys/kernel/mm/hugepages` indican los tamaños de página enorme que admite el sistema.

`MAP_LOCKED` (desde Linux 2.5.37)

: Marca la región para bloquearla en memoria como hace `mlock(2)`. La implementación intenta resolver de antemano los fallos de página de todo el intervalo. Si no consigue cargarlo por completo, `mmap()` no devuelve `ENOMEM` por ese motivo. Aún pueden producirse fallos de página mayores, por lo que la garantía es más débil que la de `mlock(2)`. Si esos fallos son inadmisibles después de inicializar el mapeo, se debe llamar a `mmap()` y después a `mlock(2)`. Los núcleos antiguos ignoran `MAP_LOCKED`.

`MAP_NONBLOCK` (desde Linux 2.5.46)

: Solo tiene sentido junto con `MAP_POPULATE`. Solicita omitir la lectura anticipada y crear entradas en las tablas de páginas únicamente para las páginas que ya residen en RAM. Desde Linux 2.6.23, este indicador deja sin efecto `MAP_POPULATE`. En el futuro podría volver a implementarse la combinación de `MAP_POPULATE` y `MAP_NONBLOCK`.

`MAP_NORESERVE`

: Omite la reserva de espacio de intercambio para el mapeo. La reserva de ese espacio ofrece en principio la garantía de poder modificar el mapeo (véase la salvedad de Linux en «Fallos»). Sin reserva, una escritura puede generar `SIGSEGV` si no hay memoria física disponible. Véase también la descripción de `/proc/sys/vm/overcommit_memory` en `proc_sys_vm(5)`. Antes de Linux 2.6, este indicador solo tenía efecto en mapeos privados con permiso de escritura.

`MAP_POPULATE` (desde Linux 2.5.46)

: Prepara las tablas de páginas del mapeo resolviendo de antemano los fallos de página. En un mapeo de archivo provoca la lectura anticipada del archivo. Esto ayuda a reducir las esperas posteriores por fallos de página. Si no se puede completar la preparación, por ejemplo, por un límite en el número de páginas enormes mapeadas con `MAP_HUGETLB`, `mmap()` no falla por ese motivo. Desde Linux 2.6.23 se admite `MAP_POPULATE` con mapeos privados.

`MAP_STACK` (desde Linux 2.6.27)

: Solicita una dirección adecuada para la pila de un proceso o de un hilo.

: Actualmente carece de efecto en Linux. Las aplicaciones que lo usan podrán beneficiarse de una futura implementación sin tener que modificarse. Por ese motivo, la implementación de hilos de glibc lo utiliza en previsión de que ciertas arquitecturas requieran un tratamiento especial al asignar pilas. También favorece la portabilidad, ya que `MAP_STACK` tiene efecto en otros sistemas, entre ellos algunas variantes de BSD.

`MAP_SYNC` (desde Linux 4.15)

: Solo está disponible con `MAP_SHARED_VALIDATE`. Los mapeos `MAP_SHARED` lo ignoran sin avisar. Solo se admite en archivos compatibles con DAX (mapeo directo de memoria persistente). En los demás archivos, el intento de crear el mapeo con este indicador y validación devuelve `EOPNOTSUPP`.

: En un mapeo compartido de archivo con este indicador, mientras la memoria esté mapeada con permiso de escritura en el espacio de direcciones del proceso, se garantiza que seguirá siendo visible en el mismo archivo y en el mismo desplazamiento incluso después de una caída o un reinicio del sistema. En combinación con las instrucciones de CPU adecuadas, esto permite hacer persistentes los cambios de forma más eficiente.

`MAP_UNINITIALIZED` (desde Linux 2.6.33)

: Solicita que se omita la puesta a cero de las páginas anónimas para mejorar el rendimiento en dispositivos empotrados. Solo se respeta si el núcleo se configuró con `CONFIG_MMAP_ALLOW_UNINITIALIZED`. Por sus implicaciones de seguridad, esta opción suele habilitarse únicamente en dispositivos empotrados donde se controla por completo el contenido de la memoria de usuario.

De estos indicadores adicionales, POSIX.1-2001 y POSIX.1-2008 solo especifican `MAP_FIXED`. La mayoría de los sistemas también admiten `MAP_ANONYMOUS` o su sinónimo `MAP_ANON`.

### `munmap()`

`munmap()` elimina los mapeos del intervalo de direcciones indicado. Las referencias posteriores a esas direcciones pasan a ser accesos a memoria no válidos. La región se desmapea automáticamente cuando termina el proceso. Cerrar el descriptor de archivo conserva el mapeo.

La dirección `addr` debe ser múltiplo del tamaño de página. La longitud `length` puede no serlo. Se desmapean todas las páginas que contengan alguna parte del intervalo y los accesos posteriores a esas páginas generarán `SIGSEGV`. Si el intervalo no contiene páginas mapeadas, la llamada no produce un error por ese motivo.

## Valor de retorno

En caso de éxito, `mmap()` devuelve un puntero a la región mapeada. En caso de error, devuelve `MAP_FAILED`, es decir, `(void *) -1`, y establece `errno` para indicar la causa.

En caso de éxito, `munmap()` devuelve 0. Si falla, devuelve -1 y establece `errno` para indicar la causa, probablemente `EINVAL`.

## Errores

`EACCES`

: El descriptor hace referencia a un archivo que no es ordinario, o se solicitó un mapeo de archivo sin que `fd` estuviera abierto para lectura. También se produce si se combinan `MAP_SHARED` y `PROT_WRITE` sin haber abierto `fd` para lectura y escritura (`O_RDWR`), o si se solicita `PROT_WRITE` para un archivo que solo permite añadir datos al final.

`EAGAIN`

: El archivo está bloqueado o se ha bloqueado demasiada memoria (véase `setrlimit(2)`).

`EBADF`

: `fd` no es un descriptor válido y se omitió `MAP_ANONYMOUS`.

`EEXIST`

: Se indicó `MAP_FIXED_NOREPLACE` en `flags` y el intervalo definido por `addr` y `length` se solapa con un mapeo existente.

`EINVAL`

: Alguno de los argumentos `addr`, `length` u `offset` es inválido, por ejemplo, por un valor excesivo o por incumplir un requisito de alineación de página.

`EINVAL`

: Desde Linux 2.6.12, `length` vale 0.

`EINVAL`

: `flags` no incluye ninguno de los valores `MAP_PRIVATE`, `MAP_SHARED` o `MAP_SHARED_VALIDATE`.

`ENFILE`

: Se alcanzó el límite del sistema para el número total de archivos abiertos.

`ENODEV`

: El sistema de archivos que contiene el archivo indicado no admite mapeos en memoria.

`ENOMEM`

: No hay memoria disponible.

`ENOMEM`

: Se superaría el número máximo de mapeos del proceso. También puede ocurrir con `munmap()` al desmapear una región interior de un mapeo existente, pues quedan dos mapeos más pequeños, uno a cada lado de la región desmapeada.

`ENOMEM`

: Desde Linux 4.7, se superaría el límite `RLIMIT_DATA` del proceso, descrito en `getrlimit(2)`.

`ENOMEM`

: `addr` queda fuera del espacio de direcciones virtuales de la CPU.

`EOVERFLOW`

: En una arquitectura de 32 bits con la extensión para archivos grandes (`off_t` de 64 bits), la suma del número de páginas correspondiente a `length` y el correspondiente a `offset` desbordaría un `unsigned long` de 32 bits.

`EPERM`

: `prot` solicita `PROT_EXEC` y el archivo de la región mapeada está en un sistema de archivos montado con la ejecución deshabilitada.

`EPERM`

: Un sello del archivo impidió la operación. Véase `fcntl(2)`.

`EPERM`

: Se indicó `MAP_HUGETLB`, pero el proceso carece de la capacidad `CAP_IPC_LOCK` y tampoco pertenece al grupo `hugetlb_shm_group`. Véase la descripción de `/proc/sys/vm/hugetlb_shm_group` en `proc_sys_vm(5)`.

`ETXTBSY`

: Se especificó `MAP_DENYWRITE` y el objeto indicado por `fd` está abierto para escritura.

> **Nota de cotejo.** El original conserva esta entrada histórica. En la descripción de `MAP_DENYWRITE` indica que Linux ignora actualmente ese indicador.

El uso de una región mapeada puede generar las señales siguientes.

`SIGSEGV`

: Se intentó escribir en una región mapeada para solo lectura.

`SIGBUS`

: Se intentó acceder a una página del búfer situada más allá del final del archivo mapeado. Si el tamaño del archivo no es múltiplo del tamaño de página, véase en «Notas» cómo se tratan los bytes de la página que contiene el final del archivo.

## Atributos

Para la explicación de los términos utilizados en este apartado, véase `attributes(7)`.

| Interfaz | Atributo | Valor |
| --- | --- | --- |
| `mmap()`, `munmap()` | Seguridad en entornos multihilo | MT-Safe |

## Versiones

En algunas arquitecturas, como i386, `PROT_WRITE` implica `PROT_READ`. También depende de la arquitectura que `PROT_READ` implique `PROT_EXEC`. Los programas portables deben indicar siempre `PROT_EXEC` si van a ejecutar código en el nuevo mapeo.

La forma portable de crear un mapeo consiste en pasar 0 (`NULL`) en `addr` y omitir `MAP_FIXED` en `flags`. El sistema elige una dirección distinta de 0 que no entre en conflicto con ningún mapeo existente. Si se indica `MAP_FIXED` y `addr` vale 0 (`NULL`), la dirección del mapeo, si se consigue crearlo, será 0 (`NULL`).

Ciertas constantes de `flags` solo están disponibles si se definen las macros de prueba de características adecuadas, a veces de forma predeterminada. Se utiliza `_DEFAULT_SOURCE` con glibc 2.19 o posterior, o bien `_BSD_SOURCE` o `_SVID_SOURCE` con glibc 2.19 o anterior. También basta con `_GNU_SOURCE`. Según el original, habría sido más lógico exigir específicamente esta macro, dado que los indicadores en cuestión son específicos de Linux.

Los indicadores afectados son `MAP_32BIT`, `MAP_ANONYMOUS` y su sinónimo `MAP_ANON`, `MAP_DENYWRITE`, `MAP_EXECUTABLE`, `MAP_FILE`, `MAP_GROWSDOWN`, `MAP_HUGETLB`, `MAP_LOCKED`, `MAP_NONBLOCK`, `MAP_NORESERVE`, `MAP_POPULATE` y `MAP_STACK`.

### Diferencias entre la biblioteca de C y el núcleo

Esta página describe la interfaz de la función `mmap()` de glibc, que encapsula la llamada al sistema. Originalmente, la función invocaba una llamada del mismo nombre. El original describe la sustitución de esa llamada por `mmap2(2)` a partir de Linux 2.4 y explica que la función `mmap()` de glibc invoca `mmap2(2)` con el valor de `offset` debidamente ajustado.

## Estándares

POSIX.1-2024.

## Historia

SVr4, 4.4BSD, SUSv1, POSIX.1-1996.

En los sistemas POSIX que ofrecen `mmap()`, `msync(2)` y `munmap()`, la cabecera `<unistd.h>` define `_POSIX_MAPPED_FILES` con un valor mayor que 0. Véase también `sysconf(3)`.

## Notas

La memoria mapeada con `mmap()` se conserva tras `fork(2)` con los mismos atributos.

Los archivos se mapean en múltiplos del tamaño de página. Si el tamaño del archivo no es un múltiplo exacto, al crear el mapeo se rellenan con ceros los bytes sobrantes de la última página parcial. Las modificaciones de esos bytes no se escriben en el archivo. Si cambia el tamaño del archivo subyacente, queda sin especificar el efecto sobre las páginas correspondientes a las regiones añadidas o eliminadas.

Con `mincore(2)`, una aplicación puede averiguar qué páginas de un mapeo residen en ese momento en la caché de búferes o de páginas.

### Uso seguro de `MAP_FIXED`

El único uso seguro de `MAP_FIXED` se da cuando el intervalo definido por `addr` y `length` se ha reservado previamente mediante otro mapeo. En los demás casos, `MAP_FIXED` puede eliminar por la fuerza mapeos preexistentes y hacer que un proceso multihilo corrompa su propio espacio de direcciones.

Supongamos que el hilo A examina `/proc/<pid>/maps` para localizar un intervalo libre que pueda mapear con `MAP_FIXED`. Mientras tanto, el hilo B ocupa todo ese intervalo o parte de él. Cuando A llama a `mmap()` con `MAP_FIXED`, sobrescribe el mapeo creado por B.

B puede haber creado ese mapeo indirectamente. Basta con llamar a una función de biblioteca que utilice `dlopen(3)` para cargar otra biblioteca compartida. `dlopen(3)` mapeará la biblioteca en el espacio de direcciones del proceso. Casi cualquier función de biblioteca podría añadir mapeos de esta forma o simplemente al asignar memoria. Entre los ejemplos se encuentran `brk(2)`, `malloc(3)`, `pthread_create(3)` y las [bibliotecas PAM](http://www.linux-pam.org).

Desde Linux 4.17, un programa multihilo puede evitar este riesgo mediante `MAP_FIXED_NOREPLACE` cuando intente crear un mapeo en una dirección fija que no haya reservado mediante un mapeo anterior.

### Cambios en las marcas de tiempo de los archivos mapeados

El campo `st_atime` del archivo puede actualizarse en cualquier momento entre la llamada a `mmap()` y el desmapeo correspondiente. El primer acceso a una página mapeada lo actualizará si aún no se ha hecho.

En un archivo mapeado con `PROT_WRITE` y `MAP_SHARED`, los campos `st_ctime` y `st_mtime` se actualizarán después de escribir en la región mapeada y antes de una llamada posterior a `msync(2)` con `MS_SYNC` o `MS_ASYNC`, si la hubiera.

### Mapeos con páginas enormes (Huge TLB)

Con páginas enormes, los requisitos de los argumentos de `mmap()` y `munmap()` difieren ligeramente de los aplicables al tamaño de página nativo del sistema.

En `mmap()`, `offset` debe ser múltiplo del tamaño de la página enorme subyacente. El sistema ajusta automáticamente `length` a un múltiplo de ese tamaño.

En `munmap()`, tanto `addr` como `length` deben ser múltiplos del tamaño de la página enorme subyacente.

## Advertencias

Las implementaciones habituales de `malloc(3)` impiden crear objetos mayores que `PTRDIFF_MAX`. `mmap()` sí permite crearlos, pero en C solo se pueden utilizar de forma limitada. En particular, restar dos punteros tiene comportamiento indefinido si el resultado supera `PTRDIFF_MAX`. Además, GCC presupone que ningún objeto supera ese tamaño. `PTRDIFF_MAX` suele ser aproximadamente la mitad del tamaño del espacio de direcciones. En procesos de 32 bits suele valer `0x7fffffff` (casi 2 GiB).

## Fallos

Linux no ofrece las garantías que sugiere la descripción de `MAP_NORESERVE`. Con la configuración predeterminada, si se agota la memoria del sistema, el núcleo puede terminar cualquier proceso en cualquier momento.

Antes de Linux 2.6.7, `MAP_POPULATE` solo tenía efecto si `prot` valía `PROT_NONE`.

SUSv3 especifica que `mmap()` debe fallar si `length` vale 0. Antes de Linux 2.6.12, la llamada tenía éxito en ese caso, devolvía `addr` y no creaba ningún mapeo. Desde Linux 2.6.12 falla con `EINVAL`.

POSIX exige que el sistema rellene siempre con ceros la parte sobrante de la última página parcial del objeto y que nunca escriba modificaciones más allá del final del objeto. En Linux, si se escriben datos en esa página parcial más allá del final del objeto, permanecen en la caché de páginas incluso después de cerrar y desmapear el archivo. Aunque nunca se escriban en el propio archivo, pueden resultar visibles en mapeos posteriores.

En algunos casos puede remediarse llamando a `msync(2)` antes de desmapear. Esta solución no funciona en `tmpfs(5)`, por ejemplo, cuando se utiliza la interfaz de memoria compartida POSIX descrita en `shm_overview(7)`.

## Ejemplos

El programa siguiente escribe en la salida estándar una parte del archivo indicado en el primer argumento de la línea de órdenes. El segundo y el tercer argumento indican el desplazamiento y la longitud del intervalo de bytes que se mostrará. El programa mapea en memoria las páginas necesarias del archivo y llama a `write(2)` para enviar los bytes solicitados a la salida.

### Código fuente del programa

```
#include <err.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <sys/types.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    int          fd;

    char         *addr;

    off_t        offset, pa_offset;

    size_t       length;

    ssize_t      s;

    struct stat  sb;

    if (argc < 3 || argc > 4) {

        fprintf(stderr, "%s file offset [length]\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    fd = open(argv[1], O_RDONLY);

    if (fd == -1)

        err(EXIT_FAILURE, "open");

    if (fstat(fd, &sb) == -1)           /* To obtain file size */

        err(EXIT_FAILURE, "fstat");

    offset = atoi(argv[2]);

    pa_offset = offset & ~(sysconf(_SC_PAGE_SIZE) - 1);

        /* offset for mmap() must be page aligned */

    if (offset >= sb.st_size) {

        fprintf(stderr, "offset is past end of file\n");

        exit(EXIT_FAILURE);

    }

    if (argc == 4) {

        length = atoi(argv[3]);

        if (offset + length > sb.st_size)

            length = sb.st_size - offset;

                /* Can't display bytes past end of file */

    } else {    /* No length arg ==> display to end of file */

        length = sb.st_size - offset;

    }

    addr = mmap(NULL, length + offset - pa_offset, PROT_READ,

                MAP_PRIVATE, fd, pa_offset);

    if (addr == MAP_FAILED)

        err(EXIT_FAILURE, "mmap");

    s = write(STDOUT_FILENO, addr + offset - pa_offset, length);

    if (s != length) {

        if (s == -1)

            err(EXIT_FAILURE, "write");

        fprintf(stderr, "partial write");

        exit(EXIT_FAILURE);

    }

    munmap(addr, length + offset - pa_offset);

    close(fd);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`ftruncate(2)`, `getpagesize(2)`, `memfd_create(2)`, `mincore(2)`, `mlock(2)`, `mmap2(2)`, `mprotect(2)`, `mremap(2)`, `msync(2)`, `remap_file_pages(2)`, `setrlimit(2)`, `shmat(2)`, `userfaultfd(2)`, `shm_open(3)`, `shm_overview(7)`

Véanse también en `proc(5)` las descripciones de `/proc/<pid>/maps`, `/proc/<pid>/map_files` y `/proc/<pid>/smaps`.

B. O. Gallmeister, POSIX.4, O'Reilly, págs. 128–129 y 389–391.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
