# fcntl_locking(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fcntl_locking.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fcntl_locking.2`; SHA-256 `49311c3e63fe8a5988efecdc1c2cec7aec73935563bf992c160044ae52561b1f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 10.

## Nombre

`F_GETLK, F_SETLK, F_SETLKW, F_OFD_GETLK, F_OFD_SETLK, F_OFD_SETLKW` - bloqueo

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

### Locking de registro

Linux implementa bloqueos tradicionales ("asociados con procesos") `UNIX`, como estandarizado por `POSIX`. Para una alternativa específica para Linux con mejor semántica, vea la discusión de la descripción de archivos abiertos en las siguientes casillas.

`F_SETLK`, `F_SETLKW`, y `F_GETLK` se utilizan para adquirir, soltar y probar la existencia de bloqueos récord (también conocidas como byte-range, archivo-segment, o bloqueos de registro de archivos). El tercer argumento, `lock`, es un puntero a una estructura que tiene al menos los siguientes campos (en orden no especificado).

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

Los campos `l_whence`, `l_start` y `l_len` de esta estructura especifican el rango de bytes que deseamos bloquear. Bytes pasada el final del archivo puede ser bloqueado, pero no bytes antes del inicio del archivo.

`l_start` es el offset inicial para el bloqueo, y se interpreta en relación a cualquiera de los dos: el inicio del archivo (si `l_whence` es `SEEK_SET`); el desplazamiento del archivo actual (si `l_whence` es `SEEK_CUR`); o el final del archivo (si `l_whence` es `SEEK_END`). En los dos casos finales, `l_start` puede ser un número negativo siempre que el offset no miente antes del inicio del archivo.

`l_len` especifica el número de bytes que se bloquearán. `l_len` es positivo, entonces el rango a ser bloqueado porta `l_start` hasta e inclusive `l_start`+`l_len`-1. Especificación 0 para `l_len` tiene el significado especial: bloquear todos los bytes comenzando en la ubicación especificada por `l_whence` y `l_start` hasta el final del archivo, no importa lo grande que sea el archivo.

`POSIX.1`-2001 permite (pero no requiere) una implementación para apoyar un valor `l_len` negativo; si `l_len` es negativo, el intervalo descrito por `lock` cubre bytes `l_start`+`l_len` hasta e incluyendo `l_start`-1. Esto es compatible desde Linux 2.4.21 y Linux 2.5.49.

El campo `l_type` puede utilizarse para colocar una lectura (`F_RDLCK`) o una tecla de escritura (`F_WRLCK`) en un archivo. Cualquier número de procesos puede tener una bloqueo de lectura (bloqueo rota) en una región de archivo, pero sólo un proceso puede contener una bloqueo de escritura (bloqueo exclusiva). Una bloqueo exclusiva excluye todas las demás bloqueos, tanto compartidas como exclusivas. Si se aplica una nueva bloqueo a una región ya bloqueada, entonces la bloqueo existente se convierte en el nuevo tipo de bloqueo. (Tal conversión puede implicar dividir, reducir o coalescing con una bloqueo existente si el rango de byte especificado por la nueva bloqueo no coincide precisamente con el rango de la bloqueo existente.)

`F_SETLK`

: Adquirir una bloqueo (cuando `l_type` es `F_RDLCK` o `F_WRLCK`) o soltar una bloqueo (cuando `l_type` es `F_UNLCK`) en los bytes especificados por los `l_whence`, `l_start`, y `l_len` campos de `lock`. Si un bloqueo conflictivo es sostenido por otro proceso, esta llamada regresa -1 y conjuntos `errno` a `EACCES` o `EAGAIN`. (El error devuelto en este caso difiere en todas las implementaciones, por lo que `POSIX` requiere una aplicación portátil para comprobar ambos errores.)

`F_SETLKW`

: En cuanto a `F_SETLK`, pero si se mantiene una bloqueo conflictiva en el archivo, entonces espere que esa bloqueo sea liberada. Si una señal es capturada mientras espera, entonces la llamada se interrumpe y (después de que el manejador de la señal ha regresado) de inmediato (con valor de retorno -1 y `errno` se establece a `EINTR`; ver `signal(7)`).

`F_GETLK`

: Al hacer la llamada, `lock` describe una bloqueo que nos gustaría colocar en el archivo. Si la bloqueo se puede colocar, `fcntl()` no la coloca, pero devuelve `F_UNLCK` en el campo `l_type` de `lock` y deja los otros campos de la estructura sin cambios.

: Si una o más bloqueos incompatibles evitarían que se colocara esta bloqueo, `fcntl()` devuelve detalles sobre una de esas bloqueos en la `l_type`, `l_whence`, `l_start`, y `l_len` campos de `lock`. Si la bloqueo conflictiva es una bloqueo tradicional (asociada con el proceso), el campo `l_pid` se establece en la `PID` del proceso que sostiene esa bloqueo. Si el bloqueo conflictivo es un bloqueo de descripción de archivos abierto, entonces `l_pid` se establece a -1. Tenga en cuenta que la información devuelta puede ya estar fuera de la fecha para el momento en que el interlocutor lo inspecciona.

Para colocar una bloqueo de lectura, `fd` debe estar abierto para la lectura. Para colocar una bloqueo de escritura, `fd` debe estar abierto para la escritura. Para colocar ambos tipos de bloqueo, abra un archivo de lectura-escritura.

Al colocar bloqueos con `F_SETLKW`, el núcleo detecta `deadlocks`, por lo que dos o más procesos tienen sus solicitudes de bloqueo bloqueadas mutuamente bloqueadas por los otros procesos. Por ejemplo, suponer proceso A mantiene una bloqueo de escritura en byte 100 de un archivo, y el proceso B mantiene una bloqueo de escritura en byte 200. Si cada proceso intenta bloquear el byte ya bloqueado por el otro proceso usando `F_SETLKW`, entonces, entonces, ambos permanecerían sin necesidad. Cuando el núcleo detecta tales bloqueos, causa que una de las solicitudes de bloqueo de bloqueo de bloqueo falla inmediatamente con el error `EDEADLK`; una aplicación que encuentre tal error debe liberar algunas de sus bloqueos para permitir que otras aplicaciones puedan proceder antes de intentar recuperar las bloqueos que requiere. También se detectan bloqueos circulares que implican más de dos procesos. No obstante, hay limitaciones al algoritmo de detección de bloqueo de núcleo; vea `BUGS`.

Además de ser eliminado por un `F_UNLCK` explícito, las bloqueos de registro se liberan automáticamente cuando el proceso termina.

Las bloqueos de grabación no son heredadas por un niño creado a través de `fork(2)`, pero se conservan a través de un `execve(2)`.

Debido al amortiguamiento realizado por la biblioteca `stdio(3)`, se debe evitar el uso de bloqueo de registros con rutinas en ese paquete; utilizar `read(2)` y `write(2)` en lugar.

Las bloqueos de registro descritas anteriormente están asociadas con el proceso (a diferencia de las bloqueos de descripción de archivos abiertas descritas a continuación). Esto tiene algunas consecuencias desafortunadas:

•

: Si un proceso cierra cualquier descriptor de archivo que se refiere a un archivo, entonces todas las bloqueos del proceso en ese archivo son liberadas, independientemente del descriptor de archivo(s) en el que se obtuvieron las bloqueos. Esto es malo: significa que un proceso puede perder sus bloqueos en un archivo como `/etc/passwd` o `/etc/mtab` cuando por alguna razón una función de biblioteca decide abrir, leer y cerrar el mismo archivo.

•

: Los hilos en un proceso comparten bloqueos. En otras palabras, un programa multitelevisión no puede usar bloqueo de registro para asegurar que los hilos no accedan simultáneamente a la misma región de un archivo.

Descripción de archivo abierto bloquea la solución de ambos problemas.

### Cierre de descripción de archivos abiertos (no-`POSIX`)

Las bloqueos de descripción de archivos abiertos son las bloqueos de rango byte que funcionan en la mayoría de los aspectos idénticas a las bloqueos de registro tradicionales descritas anteriormente. Este tipo de bloqueo es específico para Linux, y disponible desde Linux 3.15. (Hay una propuesta con el Grupo Austin para incluir este tipo de bloqueo en la próxima revisión de `POSIX.1`.) Para una explicación de descripciones de archivos abiertos, consulte `open(2)`.

La diferencia principal entre los dos tipos de bloqueo es que mientras que las bloqueos de registro tradicionales están asociadas con un proceso, las bloqueos de descripción de archivos abiertos están asociadas con la descripción de archivo abierta en la que se adquieren, mucho como las bloqueos adquiridas con un proceso. `flock(2)`. En consecuencia (y a diferencia de las bloqueos de registro de asesoramiento tradicionales), se heredan bloqueos de descripción de archivos abiertos en `fork(2)` (y) `clone(2)` con `CLONE_FILES`), y sólo se liberan automáticamente en el último cierre de la descripción del archivo abierto, en lugar de ser liberado en cualquier cierre del archivo.

Combinaciones de bloqueo conflictivas (es decir, un bloqueo de lectura y un bloqueo de escritura o dos bloqueos de escritura) donde una bloqueo es un bloqueo de descripción de archivos abierto y el otro es un conflicto de bloqueo de registro tradicional incluso cuando son adquiridos por el mismo proceso en el mismo descriptor de archivo.

Las bloqueos de descripción de archivos abiertas colocadas a través de la misma descripción de archivos abiertas (es decir, a través del mismo descriptor de archivos, o a través de un duplicado del descriptor de archivos creado por `fork(2)`, `dup(2)`, `F_DUPFD(2const)`, etc) siempre son compatibles: si una nueva bloqueo se coloca en una región ya bloqueada, entonces el bloqueo existente se convierte en el nuevo tipo de bloqueo. (Las conversiones de ventas pueden resultar en dividir, en

Por otro lado, las bloqueos de descripción de archivos abiertos pueden entrar en conflicto entre sí cuando se adquieren a través de diferentes descripciones de archivos abiertos. Por lo tanto, los hilos en un programa multihilo pueden utilizar bloqueos de descripción de archivos abiertos para sincronizar el acceso a una región de archivos al tener cada hilo realizar su propio `open(2)` en el archivo y aplicar bloqueos a través del descriptor de archivo resultante.

Como con las bloqueos de asesoramiento tradicionales, el tercer argumento a `fcntl()`, `lock`, es un puntero a una estructura `flock`. En contraste con las bloqueos de registro tradicionales, el campo `l_pid` de esa estructura debe ser fijado a cero al utilizar las operaciones descritas a continuación.

Las operaciones para trabajar con bloqueos de descripción de archivos abiertos son análogas a las utilizadas con bloqueos tradicionales:

`F_OFD_SETLK`

: Adquirir un bloqueo de descripción de archivo abierto (cuando `l_type` es `F_RDLCK` o `F_WRLCK`) o soltar una descripción de archivo abierta (cuando `l_type` es `F_UNLCK`) en los bytes especificados por los `l_whence`, `l_start`, y `l_len` campos de `lock`. Si un bloqueo conflictivo es sostenido por otro proceso, esta llamada regresa -1 y conjuntos `errno` a `EAGAIN`.

`F_OFD_SETLKW`

: En cuanto a `F_OFD_SETLK`, pero si se mantiene una bloqueo conflictiva en el archivo, entonces espere que esa bloqueo sea liberada. Si una señal es capturada mientras espera, entonces la llamada se interrumpe y (después de que el manejador de la señal ha regresado) de inmediato (con valor de retorno -1 y `errno` se establece a `EINTR`; ver `signal(7)`).

`F_OFD_GETLK`

: En la entrada a esta llamada, `lock` describe un bloqueo de descripción de archivos abierto que nos gustaría colocar en el archivo. Si el bloqueo se puede colocar, `fcntl()` no lo coloca, pero regresa `F_UNLCK` en el `l_type` de la `lock` y deja los otros campos de la estructura sin cambios. Si una o más bloqueos incompatibles evitarían que se colocara esta bloqueo, entonces los detalles sobre una de estas bloqueos se devuelven a través de `lock`, como se describe anteriormente `F_GETLK`.

En la implementación actual, no se realiza ninguna detección de bloqueos de archivo abierto. (Esto contrasta con bloqueos de registro asociados al proceso, para los cuales el núcleo realiza la detección de bloqueos.)

### Locking obligatorio

`Warning`: la implementación de Linux de bloqueo obligatorio no es confiable. Vea `BUGS` abajo. Debido a estos errores, y el hecho de que se cree que la característica es poco utilizado, ya que Linux 4.5, bloqueo obligatorio se ha hecho una característica opcional, gobernada por una opción de configuración (`CONFIG_MANDATORY_FILE_LOCKING`). Esta característica ya no es compatible en absoluto en Linux 5.15 y arriba.

Por defecto, tanto tradicional (asociado con procesos) como de libre descripción de archivos son los bloqueos de registro de la descripción de archivos son consultivos. Los bloqueos de asesoramiento no se aplican y son útiles sólo entre los procesos de cooperación.

Ambos tipos de bloqueo también pueden ser obligatorios. Se aplican bloqueos obligatorias para todos los procesos. Si un proceso intenta realizar un acceso incompatible (por ejemplo, `read(2)` o `write(2)`) en una región de archivos que tenga un bloqueo obligatorio incompatible, entonces el resultado depende de si el indicador `O_NONBLOCK` está habilitada para su descripción de archivos abiertos. Si el indicador `O_NONBLOCK` no está habilitada, entonces la llamada al sistema está bloqueada hasta que la bloqueo es compatible o convertido a un modo de acceso. Si el indicador `O_NONBLOCK` está habilitada, entonces la llamada al sistema falla con el error `EAGAIN`.

Para hacer uso de bloqueos obligatorias, el bloqueo obligatorio debe ser habilitado tanto en el sistema de archivos que contiene el archivo a ser bloqueado, y en el propio archivo. El bloqueo obligatorio está habilitado en un sistema de archivos utilizando la opción "-o mand" para `mount(8)`, o el `MS_MANDLOCK` indicador `mount(2)`. El bloqueo obligatorio está habilitado en un archivo por desactivar el permiso de grupo en el archivo y habilitar el bit de permiso de set-group-ID (ver `chmod(1)` y `chmod(2)`).

El bloqueo obligatorio no es especificado por `POSIX`. Algunos otros sistemas también soportan el bloqueo obligatorio, aunque los detalles de cómo permitir que varía en todos los sistemas.

### Cerraduras perdidas

Cuando se obtiene una bloqueo de asesoramiento en un sistema de archivos en red como `NFS` es posible que la bloqueo se pierda. Esto puede ocurrir debido a la acción administrativa en el servidor, o debido a una partición de red (es decir, pérdida de conectividad de red con el servidor) que dura bastante tiempo para que el servidor asuma que el cliente ya no está funcionando.

Cuando el sistema de archivos determina que se ha perdido una bloqueo, las solicitudes futuras `read(2)` o `write(2)` pueden fallar con el error `EIO`. Este error persistirá hasta que se retire la bloqueo o se cierre el descriptor de archivos. Ya que Linux 3.12, esto sucede al menos para NFSv4 (incluyendo todas las versiones menores).

Algunas versiones de `UNIX` envían una señal (`SIGLOST`) en esta circunstancia. Linux no define esta señal, y no proporciona ninguna notificación asincrónica de bloqueos perdidos.

## Valor de retorno

Cero.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Vea `fcntl(2)`.

`EBADF`

: `op` es `F_SETLK` o `F_SETLKW` y el modo de descriptor de fichero no coincide con el tipo de bloqueo solicitado.

`EDEADLK`

: Se detectó que la operación `F_SETLKW` especificada causaría un estancamiento.

`EFAULT`

: `lock` está fuera de su espacio de dirección accesible.

`EINTR`

: `op` es `F_SETLKW` o `F_OFD_SETLKW` y la operación fue interrumpida por una señal; véase `signal(7)`.

`EINTR`

: `op` es `F_GETLK`, `F_SETLK`, `F_OFD_GETLK`, o `F_OFD_SETLK`, y la operación fue interrumpida por una señal antes de que se revisara o adquiriera la bloqueo. Lo más probable es que al bloquear un archivo remoto (por ejemplo, atracar `NFS`), pero a veces puede ocurrir localmente.

`EINVAL`

: `op` es `F_OFD_SETLK`, `F_OFD_SETLKW`, o `F_OFD_GETLK`, y `l_pid` no se especificó como cero.

`ENOLCK`

: Demasiados bloques de segmento abiertos, mesa de bloqueo está llena, o un protocolo de bloqueo remoto falló (por ejemplo, bloqueo sobre `NFS`).

## Estándares

`POSIX.1`-2024.

## Historia

`F_GETLK`

`F_SETLK`

`F_SETLKW`

: 4.3BSD, SVr4, `POSIX.1`-1988.

`F_OFD_SETLK`

`F_OFD_SETLKW`

`F_OFD_GETLK`

: `POSIX.1`-2024.

## Notas

### Locking de archivos

El Linux original `fcntl()` sistema call no fue diseñado para manejar grandes offsets de archivos (en el `flock` estructura). Por consiguiente, `fcntl64()` llamada al sistema se agregó en Linux 2.4. La llamada al sistema más reciente emplea una estructura diferente para el bloqueo de archivos, `flock64`, y operaciones correspondientes, `F_GETLK64`, `F_SETLK64`, y `F_SETLKW64`. Sin embargo, estos detalles pueden ser ignorados por aplicaciones que utilizan glibc, cuyo `fcntl()` Función de envoltura emplea transparentemente la llamada más reciente del sistema donde está disponible.

### Cerraduras de grabación

Desde Linux 2.0, no hay interacción entre los tipos de bloqueo colocados por `flock(2)` y `fcntl()`.

Varios sistemas tienen más campos en bandadas struct como, por ejemplo, `l_sysid` (para identificar la máquina donde se mantiene la bloqueo). Claramente, `l_pid` sola no va a ser muy útil si el proceso de tenencia de la bloqueo puede vivir en una máquina diferente; en Linux, mientras que está presente en algunas arquitecturas (como `MIPS32`), este campo no se utiliza.

El Linux original `fcntl()` sistema call no fue diseñado para manejar grandes offsets de archivos (en el `flock` estructura). Por consiguiente, `fcntl64()` llamada al sistema se agregó en Linux 2.4. La llamada al sistema más reciente emplea una estructura diferente para el bloqueo de archivos, `flock64`, y operaciones correspondientes, `F_GETLK64`, `F_SETLK64`, y `F_SETLKW64`. Sin embargo, estos detalles pueden ser ignorados por aplicaciones que utilizan glibc, cuyo `fcntl()` Función de envoltura emplea transparentemente la llamada más reciente del sistema donde está disponible.

### Grabación de discos y `NFS`

Antes de Linux 3.12, si un cliente NFSv4 pierde contacto con el servidor durante un período de tiempo (definido como más de 90 segundos sin comunicación), podría perder y recuperar una bloqueo sin tener en cuenta el hecho. (El período de tiempo después de que se supone que el contacto se pierde es conocido como el tiempo de arrendamiento NFSv4. En un servidor Linux `NFS`, esto se puede determinar mirando a `/proc/fs/nfsd/nfsv4leasetime`, que expresa el período en el período de tiempo. El valor predeterminado de este archivo es 90.) Este escenario potencialmente arriesga la corrupción de datos, ya que otro proceso puede adquirir una bloqueo en el período de intervención y realizar el archivo I/O.

Desde Linux 3.12, si un cliente NFSv4 pierde contacto con el servidor, cualquier I/O al archivo por un proceso que "piensa" que tiene una bloqueo fallará hasta que ese proceso cierre y vuelva a abrir el archivo. Un parámetro del kernel, `nfs.recover_lost_locks`, se puede configurar a 1 para obtener el comportamiento pre-3.12, por el cual el cliente intentará recuperar los bloqueos perdidos cuando el contacto se restablece con el servidor. Debido al riesgo de corrupción de datos, este parámetro se destina a 0 (discapacitado).

## Fallos

### Detección de los puestos de guardia

El algoritmo de detección de bloqueo muerto empleado por el núcleo cuando se trata de `F_SETLKW` solicitudes puede producir ambos falsos negativos (failures to detect deadlocks, dejando un conjunto de procesos bloqueados indefinidamente) y falsos positivos (`EDEADLK` errores cuando no hay punto muerto). Por ejemplo, el núcleo limita la profundidad de bloqueo de su búsqueda de dependencia a 10 pasos, lo que significa que las cadenas circulares de bloqueo no detectadas exceden ese tamaño. Además, el núcleo puede indicar falsamente un estancamiento cuando dos o más procesos creados utilizando las bloqueos `clone(2)` `CLONE_FILES` de el indicador que aparecen (al núcleo) al conflicto.

### Locking obligatorio

La implementación Linux del bloqueo obligatorio está sujeta a condiciones de carrera que la hacen poco fiable: una llamada `write(2)` que se solape con un bloqueo puede modificar datos después de adquirir el bloqueo obligatorio; una llamada `read(2)` que se solape con un bloqueo puede detectar cambios de datos efectuados solo después de adquirir un bloqueo de escritura. Existen condiciones de carrera semejantes entre los bloqueos obligatorios y `mmap(2)`. Por ello no es aconsejable confiar en el bloqueo obligatorio.

## Véase también

`fcntl(2)`, `flock(2)`, `lockf(3)`, `lslocks(8)`

`locks.txt`, `mandatory-locking.txt`, y `dnotify.txt` en el directorio fuente del kernel de Linux `Documentation/filesystems/` (en núcleos antiguos, estos archivos están directamente bajo el directorio `Documentation/`, y `mandatory-locking.txt` se llama `mandatory.txt`)
