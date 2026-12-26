# fcntl_locking(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fcntl_locking.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-114). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-114.md).

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fcntl_locking.2`; SHA-256 `49311c3e63fe8a5988efecdc1c2cec7aec73935563bf992c160044ae52561b1f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 10.

## Nombre

`F_GETLK, F_SETLK, F_SETLKW, F_OFD_GETLK, F_OFD_SETLK, F_OFD_SETLKW` — bloqueo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>
```

```
int fcntl(int fd, F_GETLK, struct flock *lock);
int fcntl(int fd, F_SETLK, const struct flock *lock);
int fcntl(int fd, F_SETLKW, const struct flock *lock);
```

```
int fcntl(int fd, F_OFD_GETLK, struct flock *lock);
int fcntl(int fd, F_OFD_SETLK, const struct flock *lock);
int fcntl(int fd, F_OFD_SETLKW, const struct flock *lock);
```

## Descripción

### Bloqueos consultivos de registros

Linux implementa los bloqueos tradicionales de registros de UNIX («asociados a procesos») según lo normalizado por POSIX. Para una alternativa específica de Linux con una semántica mejor, véase más adelante la explicación de los bloqueos asociados a descripciones de archivo abiertas.

`F_SETLK`, `F_SETLKW` y `F_GETLK` se utilizan para adquirir y liberar bloqueos de registros, y comprobar su existencia (también conocidos como bloqueos de rangos de bytes, segmentos o regiones del archivo). El tercer argumento, `lock`, es un puntero a una estructura que contiene al menos los siguientes campos (en un orden no especificado).

```
struct flock {

    ...

    short l_type;    /* Type of lock: F_RDLCK,

                        F_WRLCK, F_UNLCK */

    short l_whence;  /* How to interpret l_start:

                        SEEK_SET, SEEK_CUR, SEEK_END */

    off_t l_start;   /* Starting offset for lock */

    off_t l_len;     /* Number of bytes to lock */

    pid_t l_pid;     /* PID of process blocking our lock

                        (set by F_GETLK and F_OFD_GETLK) */

    ...
};
```

Los campos `l_whence`, `l_start` y `l_len` de esta estructura especifican el rango de bytes que se desea bloquear. Pueden bloquearse bytes más allá del final del archivo, pero no bytes anteriores al comienzo del archivo.

`l_start` es el desplazamiento inicial del bloqueo y se interpreta con relación a uno de los siguientes puntos: el comienzo del archivo (si `l_whence` es `SEEK_SET`); el desplazamiento actual del archivo (si `l_whence` es `SEEK_CUR`); o el final del archivo (si `l_whence` es `SEEK_END`). En los dos últimos casos, `l_start` puede ser un número negativo, siempre que el desplazamiento no quede antes del comienzo del archivo.

`l_len` especifica el número de bytes que deben bloquearse. Si `l_len` es positivo, el rango que se bloqueará comprende desde el byte `l_start` hasta el byte `l_start + l_len - 1`, ambos inclusive. Especificar 0 para `l_len` tiene un significado especial: bloquear todos los bytes desde la ubicación especificada por `l_whence` y `l_start` hasta el final del archivo, por mucho que crezca el archivo.

POSIX.1-2001 permite (pero no exige) que una implementación admita un valor negativo de `l_len`; si `l_len` es negativo, el intervalo descrito por `lock` comprende desde el byte `l_start + l_len` hasta el byte `l_start - 1`, ambos inclusive. Esto se admite desde Linux 2.4.21 y Linux 2.5.49.

El campo `l_type` puede utilizarse para establecer un bloqueo de lectura (`F_RDLCK`) o de escritura (`F_WRLCK`) en un archivo. Cualquier número de procesos puede mantener un bloqueo de lectura (bloqueo compartido) sobre una región del archivo, pero solo un proceso puede mantener un bloqueo de escritura (bloqueo exclusivo). Un bloqueo exclusivo excluye todos los demás bloqueos, tanto compartidos como exclusivos. Un mismo proceso solo puede mantener un tipo de bloqueo sobre una región del archivo; si se aplica un bloqueo nuevo a una región ya bloqueada, el bloqueo existente se convierte al nuevo tipo de bloqueo. (Estas conversiones pueden implicar dividir, reducir o fusionar un bloqueo con otro existente si el rango de bytes especificado por el nuevo bloqueo no coincide exactamente con el del bloqueo existente).

`F_SETLK`

: Adquiere un bloqueo (cuando `l_type` es `F_RDLCK` o `F_WRLCK`) o libera un bloqueo (cuando `l_type` es `F_UNLCK`) sobre los bytes especificados por los campos `l_whence`, `l_start` y `l_len` de `lock`. Si otro proceso mantiene un bloqueo incompatible, esta llamada devuelve -1 y establece `errno` a `EACCES` o `EAGAIN`. (El error devuelto en este caso difiere entre implementaciones, por lo que POSIX exige que una aplicación portable compruebe ambos errores).

`F_SETLKW`

: Como `F_SETLK`, pero si existe un bloqueo incompatible sobre el archivo, espera a que se libere dicho bloqueo. Si se captura una señal mientras se espera, la llamada se interrumpe y (después de que retorne el manejador de señales) retorna inmediatamente (con valor de retorno -1 y `errno` establecido a `EINTR`; véase `signal(7)`).

`F_GETLK`

: A la entrada de esta llamada, `lock` describe un bloqueo que se desea establecer sobre el archivo. Si el bloqueo podría establecerse, `fcntl()` no lo establece realmente, sino que devuelve `F_UNLCK` en el campo `l_type` de `lock` y deja sin cambios los demás campos de la estructura.

: Si uno o más bloqueos incompatibles impidieran establecer este bloqueo, `fcntl()` devuelve los detalles de uno de esos bloqueos en los campos `l_type`, `l_whence`, `l_start` y `l_len` de `lock`. Si el bloqueo incompatible es un bloqueo tradicional de registros (asociado a un proceso), el campo `l_pid` se establece al PID del proceso que mantiene ese bloqueo. Si el bloqueo incompatible está asociado a una descripción de archivo abierta, `l_pid` se establece a -1. Nótese que la información devuelta puede haber dejado de estar actualizada cuando el llamante la examine.

Para establecer un bloqueo de lectura, `fd` debe estar abierto para lectura. Para establecer un bloqueo de escritura, `fd` debe estar abierto para escritura. Para establecer ambos tipos de bloqueo, ábrase el archivo para lectura y escritura.

Al establecer bloqueos mediante `F_SETLKW`, el núcleo detecta interbloqueos (deadlocks) en los que las solicitudes de bloqueo de dos o más procesos quedan bloqueadas mutuamente por los bloqueos mantenidos por los otros procesos. Por ejemplo, supóngase que el proceso A mantiene un bloqueo de escritura sobre el byte 100 de un archivo y el proceso B mantiene uno sobre el byte 200. Si cada proceso intenta entonces bloquear mediante `F_SETLKW` el byte ya bloqueado por el otro proceso, sin detección de interbloqueos ambos procesos permanecerían bloqueados indefinidamente. Cuando el núcleo detecta tales interbloqueos, hace que una de las solicitudes de bloqueo en espera falle inmediatamente con el error `EDEADLK`; una aplicación que encuentre este error debe liberar algunos de sus bloqueos para permitir que otras aplicaciones continúen antes de intentar adquirir nuevamente los bloqueos que necesita. También se detectan interbloqueos circulares que implican a más de dos procesos. Nótese, sin embargo, que el algoritmo de detección de interbloqueos del núcleo tiene limitaciones; véase Fallos.

Además de eliminarse mediante un `F_UNLCK` explícito, los bloqueos de registros se liberan automáticamente cuando termina el proceso.

Los bloqueos de registros no son heredados por un proceso hijo creado mediante `fork(2)`, pero se conservan a través de `execve(2)`.

Debido al uso de búferes por parte de la biblioteca `stdio(3)`, debe evitarse el uso de bloqueos de registros con las rutinas de dicha biblioteca; utilícense en su lugar `read(2)` y `write(2)`.

Los bloqueos de registros descritos anteriormente están asociados al proceso (a diferencia de los bloqueos asociados a descripciones de archivo abiertas descritos más adelante). Esto tiene algunas consecuencias desafortunadas:

- Si un proceso cierra **cualquier** descriptor de archivo que haga referencia a un archivo, se liberan todos los bloqueos del proceso sobre dicho archivo, con independencia del descriptor o los descriptores de archivo mediante los que se obtuvieron los bloqueos. Esto es indeseable: significa que un proceso puede perder sus bloqueos sobre un archivo como `/etc/passwd` o `/etc/mtab` cuando, por algún motivo, una función de biblioteca decide abrir, leer y cerrar el mismo archivo.
- Los hilos de un proceso comparten los bloqueos. En otras palabras, un programa multihilo no puede utilizar los bloqueos de registros para garantizar que los hilos no accedan simultáneamente a la misma región de un archivo.

Los bloqueos asociados a descripciones de archivo abiertas resuelven ambos problemas.

### Bloqueos asociados a descripciones de archivo abiertas (no POSIX)

Los bloqueos asociados a descripciones de archivo abiertas son bloqueos consultivos de rangos de bytes cuyo funcionamiento es, en la mayoría de los aspectos, idéntico al de los bloqueos tradicionales de registros descritos anteriormente. Este tipo de bloqueo es específico de Linux y está disponible desde Linux 3.15. (Existe una propuesta ante el Austin Group para incluir este tipo de bloqueo en la próxima revisión de POSIX.1). Para una explicación de las descripciones de archivo abiertas, véase `open(2)`.

La diferencia principal entre ambos tipos de bloqueo es que, mientras los bloqueos tradicionales de registros están asociados a un proceso, los bloqueos asociados a descripciones de archivo abiertas están asociados a la descripción de archivo abierta sobre la que se adquieren, de forma muy similar a los bloqueos adquiridos mediante `flock(2)`. En consecuencia (y a diferencia de los bloqueos consultivos tradicionales de registros), los bloqueos asociados a descripciones de archivo abiertas se heredan a través de `fork(2)` (y `clone(2)` con `CLONE_FILES`) y solo se liberan automáticamente con el último cierre de la descripción de archivo abierta, en lugar de liberarse con cualquier cierre del archivo.

Las combinaciones incompatibles de bloqueos (es decir, un bloqueo de lectura y uno de escritura, o dos bloqueos de escritura), cuando uno es un bloqueo asociado a una descripción de archivo abierta y el otro es un bloqueo tradicional de registros, entran en conflicto incluso si ambos los adquiere el mismo proceso mediante el mismo descriptor de archivo.

Los bloqueos asociados a descripciones de archivo abiertas establecidos mediante la misma descripción de archivo abierta (es decir, mediante el mismo descriptor de archivo o un duplicado del descriptor de archivo creado por `fork(2)`, `dup(2)`, `F_DUPFD(2const)`, etc.) siempre son compatibles: si se establece un nuevo bloqueo sobre una región ya bloqueada, el bloqueo existente se convierte al nuevo tipo de bloqueo. (Estas conversiones pueden dar lugar a divisiones, reducciones o fusiones con un bloqueo existente, como se ha explicado antes).

Por otra parte, los bloqueos asociados a descripciones de archivo abiertas pueden entrar en conflicto entre sí cuando se adquieren mediante distintas descripciones de archivo abiertas. Así, los hilos de un programa multihilo pueden utilizar estos bloqueos para sincronizar el acceso a una región de un archivo haciendo que cada hilo realice su propia llamada a `open(2)` sobre el archivo y aplique los bloqueos mediante el descriptor de archivo resultante.

Como sucede con los bloqueos consultivos tradicionales, el tercer argumento de `fcntl()`, `lock`, es un puntero a una estructura `flock`. A diferencia de los bloqueos tradicionales de registros, al utilizar las operaciones descritas a continuación debe establecerse a cero el campo `l_pid` de esa estructura.

Las operaciones para trabajar con bloqueos asociados a descripciones de archivo abiertas son análogas a las utilizadas con los bloqueos tradicionales:

`F_OFD_SETLK`

: Adquiere un bloqueo asociado a una descripción de archivo abierta (cuando `l_type` es `F_RDLCK` o `F_WRLCK`) o libera un bloqueo de ese tipo (cuando `l_type` es `F_UNLCK`) sobre los bytes especificados por los campos `l_whence`, `l_start` y `l_len` de `lock`. Si otro proceso mantiene un bloqueo incompatible, esta llamada devuelve -1 y establece `errno` a `EAGAIN`.

`F_OFD_SETLKW`

: Como `F_OFD_SETLK`, pero si existe un bloqueo incompatible sobre el archivo, espera a que se libere dicho bloqueo. Si se captura una señal durante la espera, la llamada se interrumpe y (después de que retorne el manejador de señales) retorna inmediatamente (con valor de retorno -1 y `errno` establecido a `EINTR`; véase `signal(7)`).

`F_OFD_GETLK`

: A la entrada de esta llamada, `lock` describe un bloqueo asociado a una descripción de archivo abierta que se desea establecer sobre el archivo. Si el bloqueo podría establecerse, `fcntl()` no lo establece realmente, sino que devuelve `F_UNLCK` en el campo `l_type` de `lock` y deja sin cambios los demás campos de la estructura. Si uno o más bloqueos incompatibles impidieran establecer este bloqueo, se devuelven los detalles de uno de esos bloqueos mediante `lock`, tal como se ha descrito antes para `F_GETLK`.

En la implementación actual no se realiza ninguna detección de interbloqueos para los bloqueos asociados a descripciones de archivo abiertas. (Esto contrasta con los bloqueos de registros asociados a procesos, para los cuales el núcleo sí realiza detección de interbloqueos).

### Bloqueos obligatorios

**Advertencia:** la implementación de los bloqueos obligatorios de Linux no es fiable. Véase Fallos más adelante. Debido a estos fallos y a que se considera que esta característica se utiliza poco, desde Linux 4.5 los bloqueos obligatorios pasaron a ser una característica opcional, regida por una opción de configuración (`CONFIG_MANDATORY_FILE_LOCKING`). Esta característica ya no se admite en absoluto en Linux 5.15 y posteriores.

Por omisión, los bloqueos de registros tanto tradicionales (asociados a procesos) como asociados a descripciones de archivo abiertas son consultivos. Los bloqueos consultivos no se imponen y solo son útiles entre procesos que cooperan.

Ambos tipos de bloqueo también pueden ser obligatorios. Los bloqueos obligatorios se imponen a todos los procesos. Si un proceso intenta realizar un acceso incompatible (por ejemplo, `read(2)` o `write(2)`) a una región del archivo que tiene un bloqueo obligatorio incompatible, el resultado depende de si el indicador `O_NONBLOCK` está habilitado para su descripción de archivo abierta. Si el indicador `O_NONBLOCK` no está habilitado, la llamada al sistema se bloquea hasta que se elimina el bloqueo o se convierte a un modo compatible con el acceso. Si el indicador `O_NONBLOCK` está habilitado, la llamada al sistema falla con el error `EAGAIN`.

Para utilizar bloqueos obligatorios deben habilitarse tanto en el sistema de archivos que contiene el archivo que se va a bloquear como en el propio archivo. Los bloqueos obligatorios se habilitan en un sistema de archivos mediante la opción `-o mand` de `mount(8)` o el indicador `MS_MANDLOCK` de `mount(2)`. Los bloqueos obligatorios se habilitan en un archivo desactivando el permiso de ejecución para el grupo del archivo y activando el bit de permiso set-group-ID (véase `chmod(1)` y `chmod(2)`).

POSIX no especifica los bloqueos obligatorios. Algunos otros sistemas admiten también los bloqueos obligatorios, aunque los detalles de cómo habilitarlos varían de un sistema a otro.

### Bloqueos perdidos

Cuando se obtiene un bloqueo consultivo sobre un sistema de archivos en red como NFS, es posible que se pierda el bloqueo. Esto puede suceder por una acción administrativa en el servidor o por una partición de red (es decir, una pérdida de conectividad de red con el servidor) que dure lo suficiente para que el servidor suponga que el cliente ya no funciona.

Cuando el sistema de archivos determina que se ha perdido un bloqueo, las solicitudes posteriores de `read(2)` o `write(2)` pueden fallar con el error `EIO`. Este error persistirá hasta que se elimine el bloqueo o se cierre el descriptor de archivo. Desde Linux 3.12, esto sucede al menos con NFSv4 (incluidas todas sus versiones menores).

Algunas versiones de UNIX envían una señal (`SIGLOST`) en esta circunstancia. Linux no define esta señal ni proporciona ninguna notificación asíncrona de bloqueos perdidos.

## Valor de retorno

Cero.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Véase `fcntl(2)`.

`EBADF`

: `op` es `F_SETLK` o `F_SETLKW` y el modo de apertura del descriptor de archivo no coincide con el tipo de bloqueo solicitado.

`EDEADLK`

: Se detectó que la operación `F_SETLKW` especificada provocaría un interbloqueo.

`EFAULT`

: `lock` está fuera del espacio de direcciones accesible del llamante.

`EINTR`

: `op` es `F_SETLKW` o `F_OFD_SETLKW` y una señal interrumpió la operación; véase `signal(7)`.

`EINTR`

: `op` es `F_GETLK`, `F_SETLK`, `F_OFD_GETLK` o `F_OFD_SETLK`, y una señal interrumpió la operación antes de que se comprobase o adquiriese el bloqueo. Es más probable que suceda al bloquear un archivo remoto (por ejemplo, mediante NFS), pero a veces puede ocurrir localmente.

`EINVAL`

: `op` es `F_OFD_SETLK`, `F_OFD_SETLKW` o `F_OFD_GETLK`, y `l_pid` no se especificó como cero.

`ENOLCK`

: Demasiados bloqueos de segmentos abiertos, la tabla de bloqueos está llena o ha fallado un protocolo de bloqueo remoto (por ejemplo, un bloqueo mediante NFS).

## Estándares

POSIX.1-2024.

## Historia

`F_GETLK`

`F_SETLK`

`F_SETLKW`

: 4.3BSD, SVr4, POSIX.1-1988.

`F_OFD_SETLK`

`F_OFD_SETLKW`

`F_OFD_GETLK`

: POSIX.1-2024.

## Notas

### Bloqueos de archivos

La llamada al sistema `fcntl()` original de Linux no se diseñó para manejar grandes desplazamientos de archivo (en la estructura `flock`). En consecuencia, se añadió una llamada al sistema `fcntl64()` en Linux 2.4. La llamada al sistema más reciente utiliza una estructura distinta para los bloqueos de archivos, `flock64`, y las operaciones correspondientes `F_GETLK64`, `F_SETLK64` y `F_SETLKW64`. Sin embargo, las aplicaciones que utilizan glibc pueden ignorar estos detalles: su función envoltorio `fcntl()` utiliza de manera transparente la llamada al sistema más reciente donde está disponible.

### Bloqueos de registros

Desde Linux 2.0, no hay interacción entre los tipos de bloqueo establecidos mediante `flock(2)` y `fcntl()`.

Varios sistemas tienen más campos en `struct flock`, como por ejemplo `l_sysid` (para identificar la máquina en la que se mantiene el bloqueo). Evidentemente, `l_pid` por sí solo no será muy útil si el proceso que mantiene el bloqueo puede encontrarse en otra máquina; en Linux, aunque este campo está presente en algunas arquitecturas (como MIPS32), no se utiliza.

La llamada al sistema `fcntl()` original de Linux no se diseñó para manejar grandes desplazamientos de archivo (en la estructura `flock`). En consecuencia, se añadió una llamada al sistema `fcntl64()` en Linux 2.4. La llamada al sistema más reciente utiliza una estructura distinta para los bloqueos de archivos, `flock64`, y las operaciones correspondientes `F_GETLK64`, `F_SETLK64` y `F_SETLKW64`. Sin embargo, las aplicaciones que utilizan glibc pueden ignorar estos detalles: su función envoltorio `fcntl()` utiliza de manera transparente la llamada al sistema más reciente donde está disponible.

### Bloqueos de registros y NFS

Antes de Linux 3.12, si un cliente NFSv4 pierde el contacto con el servidor durante un período de tiempo (definido como más de 90 segundos sin comunicación), podría perder y recuperar un bloqueo sin llegar a saberlo. (El período de tiempo tras el que se da por perdido el contacto se denomina plazo de concesión de NFSv4, leasetime. En un servidor NFS de Linux, puede determinarse consultando `/proc/fs/nfsd/nfsv4leasetime`, que expresa el período en segundos. El valor predeterminado de este archivo es 90). Este escenario implica un posible riesgo de corrupción de datos, puesto que otro proceso podría adquirir un bloqueo en el período intermedio y realizar E/S sobre el archivo.

Desde Linux 3.12, si un cliente NFSv4 pierde el contacto con el servidor, cualquier E/S sobre el archivo de un proceso que «cree» mantener un bloqueo fallará hasta que ese proceso cierre y vuelva a abrir el archivo. Puede establecerse a 1 un parámetro del núcleo, `nfs.recover_lost_locks`, para obtener el comportamiento anterior a 3.12, por el que el cliente intentará recuperar los bloqueos perdidos cuando se restablezca el contacto con el servidor. Debido al riesgo de corrupción de datos que esto conlleva, el valor predeterminado de este parámetro es 0 (deshabilitado).

## Fallos

### Detección de interbloqueos

El algoritmo de detección de interbloqueos utilizado por el núcleo al atender solicitudes `F_SETLKW` puede dar lugar tanto a falsos negativos (fallos al detectar interbloqueos, dejando un conjunto de procesos en interbloqueo indefinidamente) como a falsos positivos (errores `EDEADLK` cuando no existe un interbloqueo). Por ejemplo, el núcleo limita a diez pasos la profundidad de bloqueos de su búsqueda de dependencias, lo que significa que no se detectarán las cadenas circulares de interbloqueo que excedan ese tamaño. Además, el núcleo puede indicar falsamente un interbloqueo cuando dos o más procesos creados mediante `clone(2)` con el indicador `CLONE_FILES` establecen bloqueos que parecen incompatibles (para el núcleo).

### Bloqueos obligatorios

La implementación de los bloqueos obligatorios de Linux está sujeta a condiciones de carrera que la hacen poco fiable: una llamada a `write(2)` que se solape con un bloqueo puede modificar datos después de que se adquiera el bloqueo obligatorio; una llamada a `read(2)` que se solape con un bloqueo puede detectar cambios en los datos efectuados solo después de haberse adquirido un bloqueo de escritura. Existen condiciones de carrera semejantes entre los bloqueos obligatorios y `mmap(2)`. Por ello, no es aconsejable confiar en los bloqueos obligatorios.

## Véase también

`fcntl(2)`, `flock(2)`, `lockf(3)`, `lslocks(8)`

`locks.txt`, `mandatory-locking.txt` y `dnotify.txt` en el directorio `Documentation/filesystems/` del árbol de fuentes del núcleo Linux (en núcleos más antiguos, estos archivos están directamente bajo el directorio `Documentation/`, y `mandatory-locking.txt` se llama `mandatory.txt`)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
