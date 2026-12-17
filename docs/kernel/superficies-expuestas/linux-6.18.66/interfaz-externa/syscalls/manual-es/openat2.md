# openat2(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/openat2.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2019, Aleksa Sarai <cyphar@cyphar.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/openat2.2`; SHA-256 `3eb9f02bff9576546b7bab50936580c53acbe8d5da98accede9f91c64cadad13`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 3.

## Nombre

`openat2` - abrir y posiblemente crear un archivo (extended)

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>          /* Definition of O_* and S_* constants */
#include <linux/openat2.h>  /* Definition of RESOLVE_* constants */
#include <sys/syscall.h>    /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_openat2, int dirfd, const char *path,
             struct open_how *how, size_t size);
```

`Note`: glibc no proporciona envoltura para `openat2()`, necesitando el uso de `syscall(2)`.

## Descripción

La llamada al sistema `openat2()` es una extensión de `openat(2)` y proporciona un superconjunto de su funcionalidad.

La llamada al sistema `openat2()` abre el archivo especificado por `path`. Si el archivo especificado no existe, puede crearse opcionalmente (si `O_CREAT` se especifica en `how.flags`).

Como con `openat(2)`, si `path` es relativo, entonces se interpreta en relación con el directorio a que se refiere el descriptor del archivo `dirfd` (o el directorio de trabajo actual del proceso invocante, si `dirfd` es el valor especial `AT_FDCWD`). Si `path` es absoluto, entonces `dirfd` es ignorado (sin `how.resolve` contiene `RESOLVE_IN_ROOT`, en cuyo caso `path` se resuelve en relación con `dirfd`).

En lugar de tomar un solo argumento `flags`, se aprueba una estructura extensible (`how`) para permitir futuras extensiones. El argumento `size` debe ser especificado como `sizeof(struct open_how)`.

### La estructura `open_how`

El argumento `how` especifica cómo debe abrirse `path`, y actúa como superconjunto de los argumentos `flags` y `mode` a `openat(2)`. Este argumento es un puntero a una estructura `open_how`, descrita en `open_how(2type)`.

Cualquier futura extensión a `openat2()` será implementada como nuevos campos anexados a la estructura `open_how`, con un valor cero en un nuevo campo que resulta en el comportamiento del núcleo como si ese campo de extensión no estuviera presente. Por lo tanto, el callador debe rellenar cero esta estructura sobre la inicialización. (Vea la sección "Extensibilidad" de la `NOTES` para más detalles sobre por qué es necesario).

Los campos de la estructura `open_how` son los siguientes:

`flags`

: Este campo especifica la creación de archivos y los indicadores de estado de archivo para utilizar al abrir el archivo. Todas los indicadores `O_`* definidas para `openat(2)` son válidas `openat2()` valores de indicador.

: Mientras que `openat(2)` ignora bits desconocidos en su argumento `flags`, `openat2()` devuelve un error si se especifican indicadores desconocidas o conflictivas en `how.flags`.

: `openat2()` también soporta las siguientes indicadores adicionales:

`OPENAT2_REGULAR` (desde Linux 7.2)

: Abra el archivo especificado por `path` sólo si es un archivo regular.

`mode`

: Este campo especifica el modo para el nuevo archivo, con semántica idéntica al argumento `mode` de `openat(2)`.

: Mientras que `openat(2)` ignora bits distintos a los de la gama `07777` en su argumento `mode`, `openat2()` devuelve un error si `how.mode` contiene bits distintos a `07777`. De igual manera, se devuelve un error si `openat2()` es llamado con un nozero `how.mode` y `how.flags` no contiene `O_CREAT` o `O_TMPFILE`.

`resolve`

: Se trata de una pequeña masa de indicadores que modifican la forma en que se resolverán todos los componentes de `path`. (Ver `path_resolution(7)` para información de fondo.)

: El caso de uso primario para estas indicadores es permitir que los programas de confianza restrinjan cómo se resuelven los caminos no confiados (o los caminos dentro de directorios no confiados). La lista completa de los indicadores `resolve` es la siguiente:

`RESOLVE_BENEATH`

: No permita que la resolución de ruta tenga éxito si ningún componente de la resolución no es descendiente del directorio indicado por `dirfd`. Esto hace que se deschacen enlaces simbólicos absolutos (y valores absolutos de `path`).

: Actualmente, esta indicador también deshabilita la resolución de enlace mágico (ver abajo). Sin embargo, esto puede cambiar en el futuro. Por lo tanto, para asegurar que los enlaces mágicos no se resuelven, el callador debe especificar explícitamente `RESOLVE_NO_MAGICLINKS`.

`RESOLVE_IN_ROOT`

: Trate el directorio a que se refiere `dirfd` como el directorio raíz mientras se resuelve `path`. Enlaces simbólicos absolutos se interpretan en relación con `dirfd`. Si un componente de prefijo `path` equates to `dirfd`, luego un inmediatamente después `..` componente ecuatorialmente `dirfd` (como `/..` tradicionalmente equivalente a `/`). Si `path` es absoluto, también se interpreta en relación con `dirfd`.

: El efecto de esta indicador es como si el proceso invocante hubiera utilizado `chroot(2)` (temporalmente) modificar su directorio raíz (al directorio a que se refiere `dirfd`). Sin embargo, a diferencia de `chroot(2)` (que cambia la raíz del sistema de archivos permanentemente para un proceso), `RESOLVE_IN_ROOT` permite un programa para restringir eficientemente la resolución de ruta en una base per-abierta.

: Actualmente, esta indicador también deshabilita la resolución de enlace mágico. Sin embargo, esto puede cambiar en el futuro. Por lo tanto, para asegurar que los enlaces mágicos no se resuelven, el callador debe especificar explícitamente `RESOLVE_NO_MAGICLINKS`.

`RESOLVE_NO_MAGICLINKS`

: Desactivar toda resolución de enlace mágico durante la resolución de ruta.

: Los enlaces mágicos son objetos simbólicos similares a los enlaces que se encuentran en `proc(5)`; ejemplos incluyen `/proc/`pid`/exe` y `/proc/`pid*`/fd`/**. (Ver `symlink(7)` para más detalles.)

: La apertura de enlaces mágicos sin saberlo puede ser arriesgada para algunas aplicaciones. Ejemplos de tales riesgos incluyen los siguientes:

•

: Si el proceso de apertura de un nombre de ruta es un proceso de control que actualmente no tiene terminal de control (ver `credentials(7)`), a continuación, abrir un enlace mágico dentro `/proc/`pid`/fd` que sucede a referirse a un terminal haría que el proceso adquiriría un terminal controlador.

•

: En un entorno containerizzato, un enlace mágico dentro de `/proc` puede referirse a un objeto fuera del contenedor, y por lo tanto puede proporcionar un medio para escapar del contenedor.

: Debido a estos riesgos, una aplicación puede preferir deshabilitar la resolución de enlaces mágicos usando el indicador `RESOLVE_NO_MAGICLINKS`.

: Si el componente de seguimiento (es decir, nombre de base) de `path` es un enlace mágico, `how.resolve` contiene `RESOLVE_NO_MAGICLINKS`, y `how.flags` contiene tanto `O_PATH` como `O_NOFOLLOW`, entonces se devolverá un descriptor de archivos `O_PATH` que hace referencia al enlace mágico.

`RESOLVE_NO_SYMLINKS`

: Desactivar la resolución de enlaces simbólicos durante la resolución de ruta. Esta opción implica `RESOLVE_NO_MAGICLINKS`.

: Si el componente de seguimiento (es decir, nombre de base) de `path` es un enlace simbólico, `how.resolve` contiene `RESOLVE_NO_SYMLINKS`, y `how.flags` contiene tanto `O_PATH` como `O_NOFOLLOW`, entonces se devolverá un descriptor de archivos `O_PATH` que hace referencia al enlace simbólico.

: Tenga en cuenta que el efecto de el indicador `RESOLVE_NO_SYMLINKS`, que afecta el tratamiento de enlaces simbólicos en todos los componentes de `path`, difiere del efecto de el indicador de creación de archivos `O_NOFOLLOW` (en `how.flags`), que afecta el manejo de enlaces simbólicos sólo en el componente final de `path`.

: Se alienta a las aplicaciones que emplean el indicador `RESOLVE_NO_SYMLINKS` a que hagan su uso configurable (a menos que se utilice para un propósito específico de seguridad), ya que los enlaces simbólicos son muy utilizados por los usuarios finales. La configuración de esta indicador indiscriminadamente, es decir, para fines no relacionados específicamente con la seguridad, para todos los usos de `openat2()` puede resultar en errores espurios en sistemas funcionales anteriores. Esto puede ocurrir si, por ejemplo, se modifica un nombre de ruta del sistema que se utiliza mediante una aplicación (por ejemplo, en una nueva versión de distribución) de modo que un componente de nombre de ruta (ahora) contenga un enlace simbólico.

`RESOLVE_NO_XDEV`

: Traversal de montaje de puntos durante la resolución de ruta (incluyendo todos los montajes de bind). Por lo tanto, `path` debe estar en el mismo montaje que el directorio a que se refiere `dirfd`, o en el mismo montaje que el directorio de trabajo actual si `dirfd` se especifica como `AT_FDCWD`.

: Se alienta a las aplicaciones que emplean el indicador `RESOLVE_NO_XDEV` a que hagan su uso configurable (a menos que se utilice para un propósito específico de seguridad), ya que los montajes de bind son ampliamente utilizados por los usuarios finales. La configuración de esta indicador indiscriminadamente, es decir, para fines no relacionados específicamente con la seguridad, para todos los usos de `openat2()` puede resultar en errores espurios en sistemas previamente funcionales. Esto puede ocurrir si, por ejemplo, se modifica un nombre de ruta del sistema que se utiliza mediante una aplicación (por ejemplo, en una nueva versión de distribución) de modo que un componente de nombre de ruta (ahora) contenga un montura de unión.

`RESOLVE_CACHED` (desde Linux 5.12)

: Hacer que la operación abierta falle a menos que todos los componentes de ruta ya estén presentes en la caché de búsqueda del kernel. Si se necesita algún tipo de revalidación o I/O para satisfacer la búsqueda, `openat2()` falla con el error `EAGAIN`. Esto es útil para proporcionar un rápido paso abierto que se puede realizar sin recurrir a la descarga de hilos, u otros mecanismos que una aplicación podría utilizar para descargar operaciones más lentas.

: Si hay otros bits que no sean los enumerados anteriormente que se establecen en `how.resolve`, se devuelve un error.

## Valor de retorno

En caso de éxito, se devuelve un nuevo descriptor de archivos. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

El conjunto de errores devueltos por `openat2()` incluye todos los errores devueltos por `openat(2)`, así como los siguientes errores adicionales:

`E2BIG`

: Una extensión que este kernel no soporta fue especificada en `how`. (Vea la sección "Extensibilidad" de `NOTES` para más detalles sobre cómo se manejan las extensiones.)

`EAGAIN`

: `how.resolve` contiene `RESOLVE_IN_ROOT` o `RESOLVE_BENEATH`, y el núcleo no pudo asegurar que un componente ".." no escapara (debido a una condición de carrera o ataque potencial). El llamante puede optar por volver a la llamada `openat2()`.

`EAGAIN`

: `RESOLVE_CACHED` fue establecido, y la operación abierta no se puede realizar utilizando sólo la información de caché. El callador debe volver a entrar sin `RESOLVE_CACHED` set en `how.resolve`.

`EINVAL`

: Se especificó un indicador desconocida o valor inválido en `how`.

`EINVAL`

: `mode` no es cero, pero `how.flags` no contiene `O_CREAT` o `O_TMPFILE`.

`EINVAL`

: `size` era más pequeño que cualquier versión conocida de `struct open_how`.

`ELOOP`

: `how.resolve` contiene `RESOLVE_NO_SYMLINKS`, y uno de los componentes del camino fue un enlace simbólico (o enlace mágico).

`ELOOP`

: `how.resolve` contiene `RESOLVE_NO_MAGICLINKS`, y uno de los componentes de la ruta fue un enlace mágico.

`EXDEV`

: `how.resolve` contiene `RESOLVE_IN_ROOT` o `RESOLVE_BENEATH`, y se detectó una fuga de la raíz durante la resolución de la ruta.

`EXDEV`

: `how.resolve` contiene `RESOLVE_NO_XDEV`, y un componente de ruta cruza un punto de montaje.

`EFTYPE`

: `how.flags` contiene `OPENAT2_REGULAR` flag y la ruta no es un archivo regular.

## Estándares

Linux.

## Historia

Linux 5.6.

La semántica de `RESOLVE_BENEATH` fueron modeladas después de la `O_BENEATH` de FreeBSD, pero evitaron un fallo de corrección bien conocido en la implementación de FreeBSD que lo hizo efectivamente inseguro. Más tarde, FreeBSD 13 introdujo `O_RESOLVE_BENEATH` para reemplazar el inseguro `O_BENEATH`. La semántica `O_RESOLVE_BENEATH` de FreeBSD se basa en la `RESOLVE_BENEATH` de Linux y los dos ahora son funcionales.

## Notas

### Extensibilidad

Para permitir la extensibilidad futura, `openat2()` requiere la aplicación de espacio-usuario para especificar el tamaño de la estructura `open_how` que está pasando. Al proporcionar esta información, es posible que `openat2()` proporcione tanto hacia adelante como hacia atrás-compatibilidad, con `size` actuando como un número de versión implícita. (Porque los nuevos campos de extensión siempre serán anexados, el tamaño de la estructura siempre aumentará.) Este diseño de extensibilidad es muy similar a otras llamadas al sistema como `sched_setattr(2)`, `perf_event_open(2)`, y `clone3(2)`.

Si dejamos que `usize` sea el tamaño de la estructura especificado por la aplicación usuario-espacio, y `ksize` sea el tamaño de la estructura que el núcleo soporta, entonces hay tres casos a considerar:

•

: Si `ksize` es igual a `usize`, entonces no hay desajuste de la versión y `how` se puede utilizar verbatim.

•

: Si `ksize` es mayor que `usize`, entonces hay algunos campos de extensión que el kernel soporta que la aplicación del espacio-usuario no es consciente. Debido a que un valor cero en cualquier campo de extensión añadido significa un no-op, el kernel trata todos los campos de extensión no proporcionados por la aplicación del espacio-usuario como tener valores cero. Esto proporciona compatibilidad atrasada.

•

: Si `ksize` es más pequeño que `usize`, entonces hay algunos campos de extensión que la aplicación usuario-espacio es consciente de pero que el kernel no soporta. Debido a que cualquier campo de extensión debe tener sus valores cero significan un no-op, el núcleo puede ignorar con seguridad los campos de extensión no soportados si son todos-cero. Si cualquier campo de extensión no soportado es no-cero, entonces -1 es devuelto y `errno` está listo `E2BIG`Esto proporciona compatibilidad con los avances.

Debido a que la definición de `struct open_how` puede cambiar en el futuro (con nuevos campos que se agregan cuando se actualizan los encabezados del sistema), las aplicaciones del espacio-usuario deben cambiar cero-fill `struct open_how` para asegurar que recompilar el programa con nuevos encabezados no resultará en errores espurios en el tiempo de ejecución. La forma más simple es utilizar un inicializador designado:

```
struct open_how how = { .flags = O_RDWR,

                        .resolve = RESOLVE_IN_ROOT };
```

o explícitamente utilizando `memset(3)` o similar:

```
struct open_how how;
memset(&how, 0, sizeof(how));
how.flags = O_RDWR;
how.resolve = RESOLVE_IN_ROOT;
```

Una aplicación de espacio-usuario que desea determinar qué extensiones soporta el núcleo de funcionamiento puede hacerlo mediante la realización de una búsqueda binaria en `size` con una estructura que tiene cada byte nonzero (para encontrar el valor más grande que no produce un error de `E2BIG`).

## Véase también

`openat(2)`, `open_how(2type)`, `path_resolution(7)`, `symlink(7)`
