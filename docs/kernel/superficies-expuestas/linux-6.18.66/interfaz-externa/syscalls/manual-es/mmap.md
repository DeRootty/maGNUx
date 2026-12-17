# mmap(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mmap.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2006-2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/mmap.2`; SHA-256 `8446f9f8951047c799c484662a38bcac83b57a2b25524ae308046502856969c5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 15; segmentos con conservación literal por fragmentos: 7.

## Nombre

`mmap, munmap` - mapa o unmap archivos o dispositivos en memoria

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

Vea `VERSIONS` para información sobre los requisitos de macro de la prueba de características.

## Descripción

`mmap()` crea una nueva asignación en el espacio de dirección virtual del proceso de convocatoria. La dirección de inicio para la nueva asignación se especifica en `addr`. El argumento `length` especifica la longitud de la asignación (que debe ser mayor que 0).

Si `addr` es `NULL`, entonces el núcleo elige la dirección (alineada por página) a la que crear el mapeo; este es el método más portátil de crear un nuevo mapeo. Si `addr` no es `NULL`, entonces el núcleo lo toma como una pista sobre dónde colocar el mapeo; en Linux, el kernel elegirá un límite de página cercano (pero siempre superior o igual al valor especificado por `/proc/sys/vm/mmap_min_addr`) y tratar de crear allí. Si existe otra asignación ya, el núcleo elige una nueva dirección que puede o no depender de la pista. La dirección del nuevo mapeo se devuelve como resultado de la llamada.

Los contenidos de una asignación de archivos (en oposición a una asignación anónima; véase `MAP_ANONYMOUS` abajo), se inicializan utilizando `length` bytes comenzando a offset `offset` en el archivo (o otro objeto) a que se refiere el descriptor de archivos `fd`. `offset` debe ser un múltiplo del tamaño de la página como devuelto por `sysconf(_SC_PAGE_SIZE)`.

Después de que la llamada `mmap()` haya regresado, el descriptor de archivos, `fd`, puede cerrarse inmediatamente sin invalidar la asignación.

El argumento `prot` describe la protección de memoria deseada de la asignación (y no debe contravenir con el modo abierto del archivo). Es `PROT_NONE` o el bitwise OR de una o más de las siguientes indicadores:

`PROT_EXEC`

: Las páginas pueden ser ejecutadas.

`PROT_READ`

: Las páginas pueden leerse.

`PROT_WRITE`

: Las páginas pueden ser escritas.

`PROT_NONE`

: Las páginas no pueden ser accedidas.

### El argumento de los indicadores

El argumento `flags` determina si las actualizaciones de la asignación son visibles a otros procesos de mapeo de la misma región, y si las actualizaciones se llevan a cabo al archivo subyacente. Este comportamiento se determina incluyendo exactamente uno de los siguientes valores en `flags`:

`MAP_SHARED`

: Compartir este mapeo. Las actualizaciones de la asignación son visibles a otros procesos de mapeo de la misma región, y (en el caso de cartografías respaldadas por archivos) se llevan al archivo subyacente. (Para controlar precisamente cuando las actualizaciones se llevan a cabo al archivo subyacente requiere el uso de `msync(2)`.)

`MAP_SHARED_VALIDATE` (desde Linux 4.15)

: Esta indicador proporciona el mismo comportamiento que `MAP_SHARED` excepto que `MAP_SHARED` mapeos ignoran indicadores desconocidas en `flags`. Por contraste, al crear una asignación utilizando `MAP_SHARED_VALIDATE`, el núcleo verifica que todas los indicadores pasadas son conocidas y falla el mapeo con el error `EOPNOTSUPP` para indicadores desconocidas. Este tipo de mapeo también es necesario para poder usar algunas indicadores de mapeo (p.ej., `MAP_SYNC`).

`MAP_PRIVATE`

: Crear una asignación de copia en escritura privada. Las actualizaciones de la asignación no son visibles a otros procesos de mapeo del mismo archivo, y no se llevan al archivo subyacente. No se especifica si los cambios realizados en el archivo después de la llamada `mmap()` son visibles en la región mapeada.

Tanto `MAP_SHARED` como `MAP_PRIVATE` se describen en `POSIX.1`-2001 y `POSIX.1`-2008. `MAP_SHARED_VALIDATE` es una extensión Linux.

Además, cero o más de los siguientes valores pueden ser ORed en `flags`:

`MAP_32BIT` (desde Linux 2.4.20, 2.6)

: Poner el mapeo en el primero 2 Gigabytes del espacio de dirección de proceso. Esta indicador está soportada sólo en x86-64, para 64-bit programas. Se agregó para permitir que las pilas de hilos se asignaran en algún lugar en el primero 2 GB de memoria, para mejorar el rendimiento de la red de contextos en algunos primeros momentos 64-procesadores de bits.64 los procesadores ya no tienen este problema de rendimiento, por lo que el uso de esta indicador no es necesario en esos sistemas. La indicador `MAP_32BIT` es ignorada cuando se establece `MAP_FIXED`.

`MAP_ANON`

: Sinónimo para `MAP_ANONYMOUS`; se proporciona compatibilidad con otras implementaciones.

`MAP_ANONYMOUS`

: El mapeo no está respaldado por ningún archivo; su contenido se inicializa a cero. Se ignora el argumento `fd`; sin embargo, algunas implementaciones requieren `fd` ser -1 si `MAP_ANONYMOUS` (o `MAP_ANON`) se especifica, y las aplicaciones portátiles deben asegurar esto. El argumento `offset` debe ser cero. Soporte para `MAP_ANONYMOUS` en conjunto con `MAP_SHARED` se agregó en Linux 2.4.

`MAP_DENYWRITE`

: Esta indicador es ignorada. (Hace mucho —Linux 2.0 y antes— señaló que los intentos de escribir al archivo subyacente deben fallar con `ETXTBSY`. Pero esta era una fuente de ataques de denegación de servicio.)

`MAP_EXECUTABLE`

: Esta indicador es ignorada.

`MAP_FILE`

: Bandera de compatibilidad.

`MAP_FIXED`

: No interpretes `addr` como una pista: colocar la asignación en exactamente esa dirección. `addr` debe estar alineado adecuadamente: para la mayoría de las arquitecturas es suficiente un múltiplo del tamaño de la página; sin embargo, algunas arquitecturas pueden imponer restricciones adicionales. `addr` y `length` se desecharán las páginas de cualquier map(s) existente(s), luego la parte superpuesta de la asignación(s) existente(s) se descartará. Si la dirección especificada no puede ser usada, `mmap()` fracasará.

: Software que aspira a ser portátil debe utilizar el indicador `MAP_FIXED` con cuidado, teniendo en cuenta que la distribución exacta de las cartografías de memoria de un proceso se permite cambiar significativamente entre versiones Linux, versiones de la biblioteca C y versiones del sistema operativo. Lea cuidadosamente la discusión de esta indicador en `NOTES`!

`MAP_FIXED_NOREPLACE` (desde Linux 4.17)

: Esta indicador proporciona comportamiento similar a `MAP_FIXED` con respecto a la aplicación `addr`, pero difiere en que `MAP_FIXED_NOREPLACE` nunca obstruye un rango de mapeado preexistente. Si el rango solicitado collide con un mapeo existente, entonces esta llamada falla con el error `EEXIST.` Esta indicador puede ser utilizado como una manera de atomically (con respecto a otros hilos) intentar mapear un rango de dirección: un hilo informará.

: Tenga en cuenta que los núcleos antiguos que no reconocen el indicador `MAP_FIXED_NOREPLACE` típicamente (a continuación, detectando una colisión con un mapeo preexistente) se remontan a un tipo de comportamiento “no-`MAP_FIXED`”: devolverán una dirección diferente de la dirección solicitada. Por lo tanto, el software compatible con retroceso debe comprobar la dirección devuelta contra la dirección solicitada.

`MAP_GROWSDOWN`

: Esta indicador se utiliza para las pilas. Indica al sistema de memoria virtual del núcleo que la asignación debe extenderse hacia abajo en la memoria. Tocar una dirección en la página "guardia" debajo del mapeo hará que la asignación crezca por una página. Este crecimiento se puede repetir hasta que la asignación crezca dentro de una página del extremo alto de la siguiente asignación inferior, en cuyo punto tocar la página "guard" resultará en una señal `SIGSEGV`.

`MAP_HUGETLB` (desde Linux 2.6.32)

: Asignar la asignación usando páginas "huge". Vea el archivo fuente del kernel de Linux `Documentation/admin-guide/mm/hugetlbpage.rst` para más información, así como `NOTES`, a continuación.

`MAP_HUGE_2MB`

`MAP_HUGE_1GB` (desde Linux 3.8)

: Utilizado en conjunto con `MAP_HUGETLB` para seleccionar tamaños de página de bigtlb alternativos (respectivamente, 2 MB y 1 GB) en sistemas que soportan múltiples tamaños de página de bigtlb.

: Más generalmente, el tamaño de página enorme deseado se puede configurar mediante la codificación de la base-2 logarithm del tamaño de página deseado en los seis bits en el offset `MAP_HUGE_SHIFT`. (Un valor de cero en este campo de bits proporciona el tamaño de página enorme por defecto; el tamaño de página enorme por defecto se puede descubrir a través del campo `Hugepagesize` expuesto por `/proc/meminfo`.) Por lo tanto, las dos constantes anteriores se definen como:

```
#define MAP_HUGE_2MB    (21 << MAP_HUGE_SHIFT)
#define MAP_HUGE_1GB    (30 << MAP_HUGE_SHIFT)
    
```

: La gama de tamaños de página enormes que son compatibles con el sistema puede ser descubierta por la lista de subdirectorios en `/sys/kernel/mm/hugepages`.

`MAP_LOCKED` (desde Linux 2.5.37)

: Marcar la región mapeada para ser bloqueada de la misma manera que `mlock(2)`. Esta implementación tratará de poblar (prefault) toda la gama, pero el `mmap()` La llamada no falla `ENOMEM` Si esto falla, por lo tanto, las fallas mayores pueden ocurrir más adelante. `mlock(2)`. Uno debe usar `mmap()` más `mlock(2)` cuando las fallas principales no son aceptables después de la inicialización de la asignación. `MAP_LOCKED` La indicador es ignorada en los núcleos más antiguos.

`MAP_NONBLOCK` (desde Linux 2.5.46)

: Esta indicador es significativa sólo en combinación con `MAP_POPULATE`. No realices lectura-ahead: crea entradas de tablas de página sólo para páginas que ya están presentes en `RAM`. Desde Linux 2.6.23, esta indicador causa `MAP_POPULATE` no hacer nada. Un día, la combinación de `MAP_POPULATE` y `MAP_NONBLOCK` puede ser reimplementada.

`MAP_NORESERVE`

: No reserve espacio de intercambio para esta asignación. Cuando se reserva espacio de intercambio, se garantiza que es posible modificar la asignación. Cuando el espacio de intercambio no está reservado se puede obtener `SIGSEGV` a una escritura si no hay memoria física disponible. Vea también la discusión del archivo `/proc/sys/vm/overcommit_memory` en `proc_sys_vm(5)`. Antes Linux 2.6, esta indicador tenía efecto sólo para asignaciones de códigos privados.

`MAP_POPULATE` (desde Linux 2.5.46)

: Para una asignación de archivos, esto causa la lectura-ahead en el archivo. Esto ayudará a reducir el bloqueo en fallas de página más adelante. La llamada `mmap()` no falla si la asignación no puede ser poblada (por ejemplo, debido a limitaciones en el número de páginas mapeadas enormes cuando se utiliza `MAP_HUGETLB`). Apoyo para `MAP_POPULATE` en conjunto con asignaciones privadas se agregó en Linux 2.6.23.

`MAP_STACK` (desde Linux 2.6.27)

: Asignar el mapeo en una dirección adecuada para un proceso o una pila de hilos.

: Esta indicador es actualmente un no-op en Linux. Sin embargo, al emplear esta indicador, las aplicaciones pueden asegurar que obtengan soporte transparente si el indicador se implementa en el futuro. Por lo tanto, se utiliza en la aplicación de hilo glibc para permitir que algunas arquitecturas (más tarde) requieren un tratamiento especial para las asignaciones de pilas. Otra razón para emplear esta indicador es portabilidad: `MAP_STACK` existe (y tiene un efecto) en algunos otros sistemas (SDe.

`MAP_SYNC` (desde Linux 4.15)

: Esta indicador está disponible sólo con el tipo de asignación `MAP_SHARED_VALIDATE`; mapeos de tipo `MAP_SHARED` ignorará silenciosamente esta indicador. Esta indicador es soportada sólo para archivos que soportan `DAX` (carto de memoria persistente). Para otros archivos, la creación de una asignación con esta indicador resulta en un error `EOPNOTSUPP`.

: Las cartografías de archivos compartidos con esta indicador proporcionan la garantía de que si bien se mapea la memoria en el espacio de dirección del proceso, será visible en el mismo archivo en el mismo offset incluso después de que el sistema se estrelle o se reinicie. Junto con el uso de las instrucciones `CPU` apropiadas, esto proporciona a los usuarios de tales mapas una manera más eficiente de hacer que las modificaciones de datos persistan.

`MAP_UNINITIALIZED` (desde Linux 2.6.33)

: No despejar páginas anónimas. Esta indicador tiene como objetivo mejorar el rendimiento en dispositivos incrustados. Esta indicador se honra sólo si el núcleo fue configurado con la opción `CONFIG_MMAP_ALLOW_UNINITIALIZED`. Debido a las implicaciones de seguridad, esa opción está normalmente habilitada sólo en dispositivos incrustados (es decir, dispositivos donde uno tiene control completo del contenido de la memoria del usuario).

De los indicadores anteriores, sólo `MAP_FIXED` se especifica en `POSIX.1`-2001 y `POSIX.1`-2008. Sin embargo, la mayoría de los sistemas también admiten `MAP_ANONYMOUS` (o su sinónimo `MAP_ANON`).

### `munmap()`

La llamada al sistema `munmap()` elimina las asignaciones para el rango de dirección especificado, y causa nuevas referencias a direcciones dentro del rango para generar referencias de memoria inválidas. La región también se desmapaga automáticamente cuando el proceso se termina. Por otro lado, cerrar el descriptor de archivos no desmapa la región.

La dirección `addr` debe ser un múltiplo del tamaño de la página (pero `length` no necesita ser). Todas las páginas que contienen una parte del rango indicado están desactivadas, y las referencias posteriores a estas páginas generarán `SIGSEGV`. No es un error si el rango indicado no contiene ninguna página mapeada.

## Valor de retorno

En caso de éxito, `mmap()` devuelve un puntero a la zona mapeada. En caso de error, se devuelve el valor `MAP_FAILED` (es decir, `(void `) -1) y se establece el error errno* para indicar el error.

En caso de éxito, `munmap()` regresa 0. En el fallo, devuelve -1, y `errno` se establece para indicar el error (probablemente a `EINVAL`).

## Errores

`EACCES`

: Un descriptor de archivos se refiere a un archivo no regular. O se solicitó una asignación de archivos, pero `fd` no está abierto para la lectura. O `MAP_SHARED` fue solicitado y `PROT_WRITE` está establecido, pero `fd` no está abierto en modo de lectura/escritura (`O_RDWR`). O `PROT_WRITE` está establecido, pero el archivo es sólo apéndice.

`EAGAIN`

: El archivo ha sido bloqueado, o se ha bloqueado demasiada memoria (véase `setrlimit(2)`).

`EBADF`

: `fd` no es un descriptor de archivos válido (y `MAP_ANONYMOUS` no fue establecido).

`EEXIST`

: `MAP_FIXED_NOREPLACE` se especificó en `flags`, y el rango cubierto por `addr` y `length` choca con una asignación existente.

`EINVAL`

: No nos gusta `addr`, `length`, o `offset` (por ejemplo, son demasiado grandes o no alineados en un límite de página).

`EINVAL`

: (desde Linux 2.6.12) `length` fue 0.

`EINVAL`

: `flags` no contenía ninguna de `MAP_PRIVATE`, `MAP_SHARED`, o `MAP_SHARED_VALIDATE`.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENODEV`

: El sistema de archivos subyacente del archivo especificado no admite la asignación de memoria.

`ENOMEM`

: No hay memoria disponible.

`ENOMEM`

: El número máximo de asignaciones del proceso se habría superado. Este error también puede ocurrir para `munmap()`, cuando se desmapan una región en medio de un mapeo existente, ya que esto resulta en dos cartografías más pequeñas en cada lado de la región que se desmapa.

`ENOMEM`

: (desde Linux 4.7) El límite `RLIMIT_DATA` del proceso, descrito en `getrlimit(2)`, habría sido excedido.

`ENOMEM`

: No nos gusta `addr`, porque supera el espacio de dirección virtual de la `CPU`.

`EOVERFLOW`

: En 32-bit arquitectura junto con la amplia extensión de archivo (es decir, utilizando 64-bit `off_t`): el número de páginas utilizadas para `length` más número de páginas utilizadas para `offset` rebosaría largo sin asignar (32 bits).

`EPERM`

: El argumento `prot` pide `PROT_EXEC` pero el área mapeada pertenece a un archivo en un sistema de archivos que fue montado sin-exec.

`EPERM`

: La operación fue prevenida por un sello de archivo; véase `fcntl(2)`.

`EPERM`

: La indicador `MAP_HUGETLB` fue especificada, pero el callador no fue privilegiado (no tenía la capacidad `CAP_IPC_LOCK`) y no es miembro del grupo `hugetlb_shm_group`; vea la descripción de `/proc/sys/vm/hugetlb_shm_group` en `proc_sys_vm(5)`.

`ETXTBSY`

: `MAP_DENYWRITE` fue establecido pero el objeto especificado por `fd` está abierto para la escritura.

El uso de una región mapeada puede resultar en estas señales:

`SIGSEGV`

: Intento de escribir en una región mapeada como sólo lectura.

`SIGBUS`

: Intento de acceso a una página del búfer que se encuentra más allá del final del archivo mapeado. Para una explicación del tratamiento de los bytes en la página que corresponde al final de un archivo mapeado que no es un múltiplo del tamaño de la página, véase `NOTES`.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

|  |  |  |
| --- | --- | --- |
| `Interface` | `Attribute` | `Value` |
| mmap (), munmap () | Seguridad de los panes | MT-Safe |

## Versiones

En algunas arquitecturas de hardware (por ejemplo, i386), `PROT_WRITE` implica `PROT_READ`. Es dependiente de la arquitectura si `PROT_READ` implica `PROT_EXEC` o no. Los programas portátiles siempre deben establecer `PROT_EXEC` si tienen la intención de ejecutar código en la nueva asignación.

La forma portátil de crear una asignación es especificar `addr` como 0 (`NULL`), y omitir `MAP_FIXED` desde `flags`. En este caso, el sistema elige la dirección para la asignación; la dirección es elegida para no contravenir cualquier asignación existente, y no será 0Si el `MAP_FIXED` indicador se especifica, y `addr` es 0 (`NULL`), entonces la dirección mapeado será 0 (`NULL`).

Algunas constantes `flags` se definen solamente si se definen macros de prueba de características adecuadas (posiblemente por defecto): `_DEFAULT_SOURCE` con glibc 2.19 o posterior; o `_BSD_SOURCE` o `_SVID_SOURCE` en glibc 2.19 y anterior. (Empleando) `_GNU_SOURCE` También basta, y requerir que la macro específicamente hubiera sido más lógica, ya que estas indicadores son todas específicas para Linux.) Las indicadores relevantes son: `MAP_32BIT`, `MAP_ANONYMOUS` (y el sinónimo `MAP_ANON`), `MAP_DENYWRITE`, `MAP_EXECUTABLE`, `MAP_FILE`, `MAP_GROWSDOWN`, `MAP_HUGETLB`, `MAP_LOCKED`, `MAP_NONBLOCK`, `MAP_NORESERVE`, `MAP_POPULATE`, y `MAP_STACK`.

### Diferencias de biblioteca/canal C

Esta página describe la interfaz proporcionada por la función glibc `mmap()` wrapper. Originalmente, esta función invocó una llamada al sistema del mismo nombre. Desde Linux 2.4, esa llamada al sistema ha sido superada por `mmap2(2)`, y hoy en día la función glibc `mmap()` wrapper invoca `mmap2(2)` con un valor ajustado adecuado para `offset`.

## Estándares

`POSIX.1`-2024.

## Historia

SVr4, 4.4BSD, SUSv1, `POSIX.1`-1996.

En `POSIX`s sistemas en los que `mmap()`, `msync(2)` y `munmap()` están disponibles, `_POSIX_MAPPED_FILES` se define en `<unistd.h>` a un valor mayor que 0. (Ver también `sysconf(3)`.)

## Notas

La memoria mapeada por `mmap()` se conserva a través de `fork(2)`, con los mismos atributos.

Un archivo se mapea en varios tamaños de la página. Para un archivo que no es un múltiplo del tamaño de la página, los bytes restantes en la página parcial al final de la asignación se cero cuando se mapean, y las modificaciones a esa región no se escriben al archivo. El efecto de cambiar el tamaño del archivo subyacente de una asignación en las páginas que corresponden a regiones agregadas o eliminadas del archivo no es especificado.

Una aplicación puede determinar qué páginas de una asignación son actualmente residentes en el búfer/página caché utilizando `mincore(2)`.

### Usando `MAP_FIXED` de forma segura

El único uso seguro para `MAP_FIXED` es donde el rango de dirección especificado por `addr` y `length` fue reservado previamente utilizando otra asignación; de lo contrario, el uso de `MAP_FIXED` es peligroso porque elimina forzosamente mapas preexistentes, lo que facilita que un proceso multihilo corrompa su propio espacio de dirección.

Por ejemplo, suponga que ese hilo A se ve a través de `/proc/`pid`/maps` para localizar un rango de direcciones no utilizado que puede mapear utilizando `MAP_FIXED`, mientras que el hilo B adquiere simultáneamente parte o todo ese mismo rango de direcciones. `mmap(MAP_FIXED)`, que efectivamente coagular la asignación que el hilo B creó. En este escenario, el hilo B no necesita crear una asignación directamente; simplemente haciendo una llamada de biblioteca que, internamente, utiliza `dlopen(3)` para cargar otra biblioteca compartida, bastará. La llamada `dlopen(3)` mapeará la biblioteca en el espacio de dirección del proceso. Además, casi cualquier llamada de biblioteca puede ser implementada de una manera que agrega mapas de memoria al espacio de dirección, ya sea con esta técnica, o simplemente asignando memoria. Ejemplos incluyen `brk(2)`, `malloc(3)`, `pthread_create(3)`, y las bibliotecas `PAM` <`http://www.linux-pam.org` iOS.

Desde Linux 4.17, un programa multihilo puede utilizar el indicador `MAP_FIXED_NOREPLACE` para evitar el peligro descrito anteriormente al intentar crear una asignación a una dirección fija que no ha sido reservada por un mapeo preexistente.

### Cambios de Timestamps para mapas respaldados por archivos

Para los mapeos respaldados por archivos, el campo `st_atime` para el archivo mapeado puede ser actualizado en cualquier momento entre la `mmap()` y el desmapping correspondiente; la primera referencia a una página mapeado actualizará el campo si no ha sido ya.

El campo `st_ctime` y `st_mtime` para un archivo mapeado con `PROT_WRITE` y `MAP_SHARED` se actualizará después de escribir a la región mapeada, y antes de una `msync(2)` posterior con el indicador `MS_SYNC` o `MS_ASYNC`, si se produce.

### Mapas de página de gran alcance (Huge `TLB`)

Para las asignaciones que emplean páginas enormes, los requisitos para los argumentos de `mmap()` y `munmap()` difieren algo de los requisitos para las asignaciones que utilizan el tamaño de página del sistema nativo.

Para `mmap()`, `offset` debe ser un múltiplo del tamaño de página enorme subyacente. El sistema alinea automáticamente `length` para ser un múltiplo del tamaño de página enorme subyacente.

Para `munmap()`, `addr`, y `length` debe ser un múltiplo del tamaño de página enorme subyacente.

## Advertencias

A diferencia de las implementaciones típicas `malloc(3)`, `mmap()` no impide crear objetos mayores que `PTRDIFF_MAX`. Objetos que son mayores que `PTRDIFF_MAX` sólo trabajan de formas limitadas en C (en particular, la substracción puntero resulta en comportamientos indefinidos si el resultado sería más grande que `PTRDIFF_MAX`).Además, `GCC` también supone que ningún objeto es más grande que `PTRDIFF_MAX`. `PTRDIFF_MAX` es generalmente la mitad del tamaño de la dirección espacial; así para 32-bit procesos, es generalmente `0x7fffffff` (casi 2 GiB).

## Fallos

En Linux no hay garantías como las sugeridas anteriormente bajo `MAP_NORESERVE`. Por defecto, cualquier proceso puede ser asesinado en cualquier momento cuando el sistema se queda sin memoria.

Antes de Linux 2.6.7, el indicador `MAP_POPULATE` solo tiene efecto si `prot` se especifica como `PROT_NONE`.

SUSv3 especifica que `mmap()` debe fallar si `length` es 0. Sin embargo, antes de Linux 2.6.12, `mmap()` sucedió en este caso: no se creó ninguna asignación y la llamada se devolvió `addr`. Desde Linux 2.6.12, `mmap()` falla con el error `EINVAL` para este caso.

`POSIX` especifica que el sistema siempre no rellenará ninguna página parcial al final del objeto y que el sistema nunca escribirá ninguna modificación del objeto más allá de su final. En Linux, cuando escriba datos a tal página parcial después del final del objeto, los datos se quedan en el caché de página incluso después de que el archivo esté cerrado y sin etiquetar y aunque los datos nunca se escriban al archivo en sí, las asignaciones posteriores pueden ver el contenido modificado. `msync(2)` antes de que el desmapa se produzca; Sin embargo, esto no funciona en `tmpfs(5)` (por ejemplo, al utilizar la interfaz de memoria compartida `POSIX` documentada en `shm_overview(7)`).

## Ejemplos

El siguiente programa imprime parte del archivo especificado en su primer argumento de línea de comandos a la salida estándar. El rango de bytes a imprimir se especifica mediante valores de offset y longitud en los argumentos de segunda y tercera línea de comandos. El programa crea una asignación de memoria de las páginas requeridas del archivo y luego utiliza `write(2)` para producir los bytes deseados.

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

Las descripciones de los siguientes archivos en `proc(5)`: `/proc/`pid`/maps`, `/proc/`pid`/map_files`, y `/proc/`pid`/smaps`.

B.O. Gallmeister, `POSIX.4`, O'Reilly, pp. 128–129 y 389391.
