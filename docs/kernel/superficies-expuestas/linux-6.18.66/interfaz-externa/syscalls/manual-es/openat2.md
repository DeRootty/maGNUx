# openat2(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/openat2.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-077.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright 2019, Aleksa Sarai <cyphar@cyphar.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/openat2.2`; SHA-256 `3eb9f02bff9576546b7bab50936580c53acbe8d5da98accede9f91c64cadad13`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 3.

## Nombre

`openat2` - abrir un archivo y, si procede, crearlo (interfaz ampliada)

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

Según el manual, glibc no proporciona una función envoltorio para `openat2()`, por lo que es necesario utilizar `syscall(2)`.

## Descripción

`openat2()` amplía la llamada al sistema `openat(2)` y ofrece todas sus funciones.

La llamada al sistema `openat2()` abre el archivo cuya ruta indica `path`. Si el archivo no existe, la llamada puede crearlo si `how.flags` incluye `O_CREAT`.

Al igual que en `openat(2)`, una ruta relativa se interpreta respecto del directorio al que hace referencia el descriptor `dirfd`. Si `dirfd` tiene el valor especial `AT_FDCWD`, se utiliza el directorio de trabajo actual del proceso llamante. Si `path` es una ruta absoluta, se ignora `dirfd`, salvo que `how.resolve` incluya `RESOLVE_IN_ROOT`, en cuyo caso se resuelve respecto de `dirfd`.

Para permitir futuras ampliaciones, se pasa una estructura extensible mediante `how` en lugar de un único argumento `flags`. El valor de `size` debe ser `sizeof(struct open_how)`.

### La estructura `open_how`

El argumento `how` especifica cómo abrir `path` y abarca las funciones de los argumentos `flags` y `mode` de `openat(2)`. Es un puntero a una estructura `open_how`, descrita en `open_how(2type)`.

Las futuras ampliaciones de `openat2()` se implementarán añadiendo campos al final de `open_how`. Si un campo nuevo vale cero, el núcleo se comportará como si ese campo no existiera. Por tanto, el llamante **debe inicializar a cero toda la estructura**. Véase la explicación en **Extensibilidad**, dentro de **Notas**.

Los campos de `open_how` son los siguientes.

**`flags`**

Especifica los indicadores de creación y de estado que se utilizarán al abrir el archivo. Todos los indicadores `O_*` definidos para `openat(2)` son válidos en `openat2()`. Mientras que `openat(2)` ignora los bits desconocidos en `flags`, `openat2()` devuelve un error si `how.flags` contiene indicadores desconocidos o incompatibles entre sí.

`openat2()` admite además **`OPENAT2_REGULAR` (desde Linux 7.2)**, que solo permite abrir el archivo indicado en `path` si es un archivo ordinario.

> **Nota de cotejo.** El manual describe aquí una versión posterior al núcleo de referencia de maGNUx. `OPENAT2_REGULAR` no figura entre los indicadores de apertura válidos de Linux 6.18.66. Véase el [contraste de versiones](auditoria-semantica/cotejo-directo-077.md#alcance-de-la-versión).

**`mode`**

Indica el modo del archivo nuevo con la misma semántica que el argumento `mode` de `openat(2)`.

`openat(2)` ignora los bits de `mode` ajenos a la máscara `07777`. Si `how.mode` contiene alguno de esos bits, `openat2()` devuelve un error. También devuelve un error si `how.mode` es distinto de cero y `how.flags` no contiene ni `O_CREAT` ni `O_TMPFILE`.

**`resolve`**

Es una máscara de bits cuyos indicadores modifican la forma de resolver **todos** los componentes de `path` (véase `path_resolution(7)`). Su finalidad principal es permitir que los programas de confianza restrinjan cómo se resuelven las rutas que no son de confianza o las situadas dentro de directorios que no son de confianza.

A continuación se enumeran todos los indicadores de `resolve`.

**`RESOLVE_BENEATH`**

Impide que la resolución tenga éxito si en algún paso se sale del árbol de directorios que tiene por raíz el directorio indicado por `dirfd`. Se rechazan tanto los enlaces simbólicos con destino absoluto como las rutas absolutas en `path`.

Actualmente este indicador también impide resolver enlaces mágicos (véase más adelante), pero ese comportamiento podría cambiar. Para garantizar que no se resuelvan, el llamante debería especificar expresamente `RESOLVE_NO_MAGICLINKS`.

**`RESOLVE_IN_ROOT`**

Trata el directorio indicado por `dirfd` como directorio raíz durante la resolución de `path`. Los destinos absolutos de los enlaces simbólicos se interpretan respecto de `dirfd`. Si un componente del prefijo de `path` equivale al directorio indicado por `dirfd`, un componente `..` que lo siga inmediatamente también equivale a ese directorio, del mismo modo que `/..` equivale tradicionalmente a `/`. Si `path` es absoluta, también se interpreta respecto de `dirfd`.

El efecto es como si el proceso llamante hubiera utilizado `chroot(2)` para sustituir temporalmente su directorio raíz por el indicado por `dirfd`. Mientras que `chroot(2)` cambia de forma permanente la raíz del sistema de archivos del proceso, `RESOLVE_IN_ROOT` permite restringir eficazmente la resolución de la ruta para cada apertura por separado.

Actualmente este indicador también impide resolver enlaces mágicos. Como esto podría cambiar, para garantizar que no se resuelvan se debería especificar expresamente `RESOLVE_NO_MAGICLINKS`.

**`RESOLVE_NO_MAGICLINKS`**

Impide resolver cualquier enlace mágico durante la resolución de la ruta.

Los enlaces mágicos son objetos parecidos a los enlaces simbólicos que se encuentran sobre todo en `proc(5)`. Algunos ejemplos son `/proc/pid/exe` y `/proc/pid/fd/*`. Véase `symlink(7)` para más detalles.

Abrir un enlace mágico sin saberlo puede entrañar riesgos para algunas aplicaciones.

- Si el proceso que abre la ruta es un proceso de control sin terminal de control en ese momento (véase `credentials(7)`), al abrir un enlace mágico de `/proc/pid/fd` que apunte a un terminal adquiriría un terminal de control.
- En un entorno con contenedores, un enlace mágico de `/proc` puede hacer referencia a un objeto externo al contenedor y permitir así salir de él.

Por estos riesgos, una aplicación puede optar por desactivar la resolución de enlaces mágicos mediante `RESOLVE_NO_MAGICLINKS`.

Si el último componente de `path` (nombre base) es un enlace mágico, `how.resolve` contiene `RESOLVE_NO_MAGICLINKS` y `how.flags` incluye tanto `O_PATH` como `O_NOFOLLOW`, se devuelve un descriptor `O_PATH` que hace referencia al propio enlace mágico.

**`RESOLVE_NO_SYMLINKS`**

Impide resolver enlaces simbólicos durante la resolución de la ruta. Esta opción implica `RESOLVE_NO_MAGICLINKS`.

Si el último componente de `path` (nombre base) es un enlace simbólico, `how.resolve` contiene `RESOLVE_NO_SYMLINKS` y `how.flags` incluye tanto `O_PATH` como `O_NOFOLLOW`, se devuelve un descriptor `O_PATH` que hace referencia al propio enlace simbólico.

`RESOLVE_NO_SYMLINKS` afecta al tratamiento de los enlaces simbólicos en todos los componentes de `path`. El indicador de creación `O_NOFOLLOW` de `how.flags` solo afecta al último componente.

Dado el uso generalizado de los enlaces simbólicos, se recomienda que las aplicaciones permitan configurar el uso de `RESOLVE_NO_SYMLINKS`, salvo cuando responda a un objetivo de seguridad concreto. Activarlo indiscriminadamente en todas las llamadas a `openat2()` sin una razón específica de seguridad puede provocar errores inesperados en sistemas que antes funcionaban. Por ejemplo, una nueva versión de la distribución podría cambiar una ruta del sistema utilizada por la aplicación e introducir en ella un enlace simbólico.

**`RESOLVE_NO_XDEV`**

Prohíbe atravesar puntos de montaje al resolver la ruta, incluidos todos los montajes por vínculo (*bind mounts*). Por tanto, `path` debe estar en el mismo montaje que el directorio indicado por `dirfd` o, si `dirfd` vale `AT_FDCWD`, en el mismo montaje que el directorio de trabajo actual.

Los montajes por vínculo son de uso frecuente. Se recomienda que las aplicaciones permitan configurar el uso de `RESOLVE_NO_XDEV`, salvo cuando obedezca a un objetivo de seguridad concreto. Aplicarlo indiscriminadamente a todas las llamadas a `openat2()` sin una razón específica de seguridad puede causar errores inesperados en sistemas que antes funcionaban. Por ejemplo, una nueva versión de la distribución podría modificar una ruta del sistema que utiliza la aplicación e introducir en ella un montaje por vínculo.

**`RESOLVE_CACHED` (desde Linux 5.12)**

Hace que la apertura falle salvo que todos los componentes de la ruta se encuentren ya en la caché de búsqueda del núcleo. Si la búsqueda requiere cualquier revalidación u operación de E/S, `openat2()` falla con `EAGAIN`. De este modo se puede realizar una apertura rápida sin tener que delegarla en otro hilo ni recurrir a otros mecanismos que la aplicación utilice para las operaciones lentas.

Si se activa en `how.resolve` algún bit distinto de los enumerados, se devuelve un error.

## Valor de retorno

En caso de éxito se devuelve un nuevo descriptor de archivo. En caso de error se devuelve `-1` y se establece `errno` para indicar la causa.

## Errores

`openat2()` puede devolver todos los errores de `openat(2)` y, además, los siguientes.

| Error | Causa |
|---|---|
| `E2BIG` | Se especificó en `how` una extensión que el núcleo no admite. Véase **Extensibilidad** en **Notas**. |
| `EAGAIN` | `how.resolve` incluye `RESOLVE_IN_ROOT` o `RESOLVE_BENEATH` y, a causa de una condición de carrera o de un posible ataque, el núcleo no pudo garantizar que un componente `..` se mantuviera dentro del árbol permitido. El llamante puede volver a intentar la llamada a `openat2()`. |
| `EAGAIN` | Se especificó `RESOLVE_CACHED` y la apertura no puede completarse únicamente con la información de la caché. El llamante debería repetir la operación sin `RESOLVE_CACHED` en `how.resolve`. |
| `EINVAL` | Se especificó en `how` un indicador desconocido o un valor no válido. |
| `EINVAL` | `mode` es distinto de cero y `how.flags` no contiene ni `O_CREAT` ni `O_TMPFILE`. |
| `EINVAL` | `size` era inferior al tamaño de la menor versión conocida de `struct open_how`. |
| `ELOOP` | `how.resolve` incluye `RESOLVE_NO_SYMLINKS` y uno de los componentes de la ruta era un enlace simbólico o mágico. |
| `ELOOP` | `how.resolve` incluye `RESOLVE_NO_MAGICLINKS` y uno de los componentes de la ruta era un enlace mágico. |
| `EXDEV` | `how.resolve` incluye `RESOLVE_IN_ROOT` o `RESOLVE_BENEATH` y se detectó una salida de la raíz permitida al resolver la ruta. |
| `EXDEV` | `how.resolve` incluye `RESOLVE_NO_XDEV` y un componente de la ruta cruza un punto de montaje. |
| `EFTYPE` | `how.flags` incluye `OPENAT2_REGULAR` y la ruta no designa un archivo ordinario. |

## Estándares

Linux.

## Historia

Linux 5.6.

La semántica de `RESOLVE_BENEATH` se inspiró en la de `O_BENEATH` de FreeBSD, pero evitó un conocido defecto de la implementación de FreeBSD que la hacía insegura en la práctica. Posteriormente, FreeBSD 13 introdujo `O_RESOLVE_BENEATH` para sustituir al inseguro `O_BENEATH`. La semántica de `O_RESOLVE_BENEATH` de FreeBSD se basa en la de `RESOLVE_BENEATH` de Linux y actualmente ambas opciones son funcionalmente equivalentes.

## Notas

### Extensibilidad

Para permitir futuras ampliaciones, `openat2()` exige a la aplicación del espacio de usuario que indique el tamaño de la estructura `open_how` que le pasa. De este modo, `size` actúa como número de versión implícito y permite mantener la compatibilidad con versiones anteriores y posteriores. Como los campos nuevos siempre se añaden al final, el tamaño de la estructura aumenta con cada ampliación. El diseño es muy similar al de otras llamadas al sistema, como `sched_setattr(2)`, `perf_event_open(2)` y `clone3(2)`.

Sea `usize` el tamaño que indica la aplicación del espacio de usuario y `ksize` el tamaño de la estructura que admite el núcleo. Hay tres casos.

- **`ksize == usize`.** Las versiones coinciden y se puede utilizar `how` tal cual.
- **`ksize > usize`.** El núcleo admite campos de extensión que la aplicación desconoce. Como el valor cero en un campo añadido indica que no se solicita ninguna acción, el núcleo trata todos los campos que la aplicación no ha proporcionado como si valieran cero. Así se mantiene la compatibilidad con aplicaciones anteriores.
- **`ksize < usize`.** La aplicación conoce campos que el núcleo no admite. Como el valor cero debe carecer de efecto en cualquier campo de extensión, el núcleo puede ignorar con seguridad los campos que no admite si todos sus bytes son cero. Si algún campo no admitido tiene un valor distinto de cero, la llamada devuelve `-1` y establece `errno` en `E2BIG`. De esta forma se mantiene la compatibilidad con aplicaciones posteriores.

La definición de `struct open_how` puede cambiar en el futuro al añadirse campos cuando se actualicen las cabeceras del sistema. Las aplicaciones del espacio de usuario deberían inicializar a cero toda la estructura para evitar que la recompilación con cabeceras nuevas provoque errores inesperados en tiempo de ejecución.

La forma más sencilla es utilizar un inicializador designado.

```
struct open_how how = { .flags = O_RDWR,

                        .resolve = RESOLVE_IN_ROOT };
```

Otra posibilidad es inicializar explícitamente la estructura mediante `memset(3)` u otra función similar.

```
struct open_how how;
memset(&how, 0, sizeof(how));
how.flags = O_RDWR;
how.resolve = RESOLVE_IN_ROOT;
```

Para determinar qué extensiones admite el núcleo en ejecución, una aplicación del espacio de usuario puede realizar una búsqueda binaria sobre `size` con una estructura en la que todos los bytes sean distintos de cero. Se busca el mayor valor de `size` que no produzca el error `E2BIG`.

## Véase también

`openat(2)`, `open_how(2type)`, `path_resolution(7)`, `symlink(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
