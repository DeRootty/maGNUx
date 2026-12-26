# mq_open(3) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mq_open.3) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-107). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-107.md).

Autoría: Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man3/mq_open.3`; SHA-256 `1c130ba54ff8695eb393395c88d7db79d26a66c1804259dc60974dac9e912278`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`mq_open` — abrir una cola de mensajes

## Biblioteca

Biblioteca de tiempo real (`librt`, `-lrt`)

## Sinopsis

```
#include <fcntl.h>           /* For O_* constants */
#include <sys/stat.h>        /* For mode constants */
#include <mqueue.h>
```

```
mqd_t mq_open(const char *name, int oflag);
mqd_t mq_open(const char *name, int oflag, mode_t mode,
              struct mq_attr *attr);
```

## Descripción

`mq_open()` crea una nueva cola de mensajes POSIX o abre una cola existente. La cola se identifica mediante `name`. Para conocer los detalles de la construcción de `name`, véase `mq_overview(7)`.

El argumento `oflag` especifica los indicadores que controlan la operación de la llamada. (Las definiciones de los valores de los indicadores pueden obtenerse incluyendo `<fcntl.h>`). Debe especificarse exactamente uno de los siguientes indicadores en `oflag`:

`O_RDONLY`

: Abre la cola únicamente para recibir mensajes.

`O_WRONLY`

: Abre la cola únicamente para enviar mensajes.

`O_RDWR`

: Abre la cola tanto para enviar como para recibir mensajes.

Además, pueden combinarse mediante OR bit a bit cero o más de los siguientes indicadores en `oflag`:

`O_CLOEXEC` (desde Linux 2.6.26)

: Activa el indicador de cierre al ejecutar en el descriptor de cola de mensajes. Véase `open(2)` para una explicación de por qué resulta útil este indicador.

`O_CREAT`

: Crea la cola de mensajes si no existe. Se establece como propietario (identificador de usuario) de la cola de mensajes el identificador de usuario efectivo del proceso llamante. Se establece como grupo propietario (identificador de grupo) el identificador de grupo efectivo del proceso llamante.

`O_EXCL`

: Si se especificó `O_CREAT` en `oflag` y ya existe una cola con el `name` indicado, falla con el error `EEXIST`.

`O_NONBLOCK`

: Abre la cola en modo no bloqueante. En circunstancias en las que `mq_receive(3)` y `mq_send(3)` normalmente se bloquearían, estas funciones fallan en su lugar con el error `EAGAIN`.

Si se especifica `O_CREAT` en `oflag`, deben proporcionarse dos argumentos adicionales. El argumento `mode` especifica los permisos que se establecen en la nueva cola, como en `open(2)`. (Las definiciones simbólicas de los bits de permisos pueden obtenerse incluyendo `<sys/stat.h>`). A los permisos se les aplica la máscara `umask` del proceso.

Los campos de la estructura `struct mq_attr` a la que apunta `attr` especifican el número máximo de mensajes y el tamaño máximo de los mensajes que admitirá la cola. Esta estructura se define del siguiente modo:

```
struct mq_attr {

    long mq_flags;       /* Flags (ignored for mq_open()) */

    long mq_maxmsg;      /* Max. # of messages on queue */

    long mq_msgsize;     /* Max. message size (bytes) */

    long mq_curmsgs;     /* # of messages currently in queue

                            (ignored for mq_open()) */
};
```

Solo se utilizan los campos `mq_maxmsg` y `mq_msgsize` al llamar a `mq_open()`; se ignoran los valores de los restantes campos.

Si `attr` es `NULL`, se crea la cola con los atributos predeterminados definidos por la implementación. Desde Linux 3.5, pueden utilizarse dos archivos de `/proc` para controlar estos valores predeterminados; véase `mq_overview(7)` para más detalles.

## Valor de retorno

En caso de éxito, `mq_open()` devuelve un descriptor de cola de mensajes para su uso por otras funciones de colas de mensajes. En caso de error, `mq_open()` devuelve `(mqd_t) -1`, y establece `errno` para indicar el error.

## Errores

`EACCES`

: La cola existe, pero el llamante no tiene permiso para abrirla en el modo especificado.

`EACCES`

: `name` contenía más de una barra (/).

`EEXIST`

: Se especificaron tanto `O_CREAT` como `O_EXCL` en `oflag`, pero ya existe una cola con ese `name`.

`EINVAL`

: `name` no sigue el formato indicado en `mq_overview(7)`.

`EINVAL`

: Se especificó `O_CREAT` en `oflag` y `attr` no era `NULL`, pero `attr->mq_maxmsg` o `attr->mq_msqsize` no era válido. Ambos campos deben ser mayores que cero. En un proceso sin privilegios (que no posee la capacidad `CAP_SYS_RESOURCE`), `attr->mq_maxmsg` debe ser menor o igual al límite `msg_max`, y `attr->mq_msgsize` debe ser menor o igual al límite `msgsize_max`. Además, incluso en un proceso privilegiado, `attr->mq_maxmsg` no puede exceder el límite `HARD_MAX`. (Véase `mq_overview(7)` para más detalles sobre estos límites).

`EMFILE`

: Se ha alcanzado el límite por proceso del número de descriptores de archivo y de cola de mensajes abiertos (véase la descripción de `RLIMIT_NOFILE` en `getrlimit(2)`).

`ENAMETOOLONG`

: `name` era demasiado largo.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema del número total de archivos y colas de mensajes abiertos.

`ENOENT`

: No se especificó el indicador `O_CREAT` en `oflag` y no existe ninguna cola con ese `name`.

`ENOENT`

: `name` era únicamente "/" sin ningún otro carácter a continuación.

`ENOMEM`

: Memoria insuficiente.

`ENOSPC`

: Espacio insuficiente para crear una nueva cola de mensajes. Probablemente ocurrió porque se alcanzó el límite `queues_max`; véase `mq_overview(7)`.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

| Interfaz | Atributo | Valor |
|---|---|---|
| `mq_open()` | Seguridad en presencia de hilos | MT-Safe |

## Versiones

### Diferencias entre la biblioteca C y el núcleo

La función de biblioteca `mq_open()` está implementada sobre una llamada al sistema del mismo nombre. La función de biblioteca comprueba que `name` empiece por una barra (/), y produce el error `EINVAL` si no es así. La llamada al sistema del núcleo espera que `name` no contenga esa barra inicial, por lo que la función de la biblioteca C pasa `name` sin dicha barra inicial (es decir, `name+1`) a la llamada al sistema.

## Estándares

POSIX.1-2008.

## Historia

POSIX.1-2001.

## Fallos

Antes de Linux 2.6.14, la máscara `umask` del proceso no se aplicaba a los permisos especificados en `mode`.

## Véase también

`mq_close(3)`, `mq_getattr(3)`, `mq_notify(3)`, `mq_receive(3)`, `mq_send(3)`, `mq_unlink(3)`, `mq_overview(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
