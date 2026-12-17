# mq_open(3) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mq_open.3) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man3/mq_open.3`; SHA-256 `1c130ba54ff8695eb393395c88d7db79d26a66c1804259dc60974dac9e912278`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`mq_open` - abrir una cola de mensaje

## Biblioteca

Biblioteca en tiempo real (`librt`, `-lrt`)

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

`mq_open()` crea una nueva cola de mensajes `POSIX` o abre una cola existente. La cola es identificada por `name`. Para más detalles de la construcción de `name`, consulte `mq_overview(7)`.

El argumento `oflag` especifica indicadores que controlan el funcionamiento de la llamada. (Definiciones de los valores de los indicadores se pueden obtener incluyendo `<fcntl.h>`.) Exactamente una de las siguientes debe ser especificada en `oflag`:

`O_RDONLY`

: Abra la cola para recibir mensajes solamente.

`O_WRONLY`

: Abre la cola para enviar mensajes solamente.

`O_RDWR`

: Abra la cola para enviar y recibir mensajes.

Cero o más de las siguientes indicadores pueden ser `OR`ed en `oflag`:

`O_CLOEXEC` (desde Linux 2.6.26)

: Establece el indicador de cerca en el archivo descriptor de la cola de mensajes. Consulte `open(2)` para una discusión de por qué esta indicador es útil.

`O_CREAT`

: Crear la cola de mensaje si no existe. El propietario (identidad de usuario) de la cola de mensaje se establece en el ID de usuario eficaz del proceso invocante. La propiedad del grupo ( ID del grupo) se establece en el ID de grupo efectivo del proceso invocante.

`O_EXCL`

: Si `O_CREAT` fue especificado en `oflag`, y una cola con el `name` dado ya existe, entonces falla con el error `EEXIST`.

`O_NONBLOCK`

: Abre la cola en modo no bloqueante. En circunstancias en las que `mq_receive(3)` y `mq_send(3)` se bloquearían normalmente, estas funciones fallan en su lugar con el error `EAGAIN`.

Si `O_CREAT` se especifica en `oflag`, entonces deben suministrarse dos argumentos adicionales.El argumento `mode` especifica los permisos para ser colocados en la nueva cola, como para `open(2)`. (Definiciones simbólicas para los permisos bits pueden obtenerse incluyendo `<sys/stat.h>`.) Los ajustes de permisos se enmascaran contra el umask del proceso.

Los campos de `struct mq_attr` apuntan a `attr` especifican el número máximo de mensajes y el tamaño máximo de los mensajes que la cola permitirá. Esta estructura se define como sigue:

```
struct mq_attr {

    long mq_flags;       /* Flags (ignored for mq_open()) */

    long mq_maxmsg;      /* Max. # of messages on queue */

    long mq_msgsize;     /* Max. message size (bytes) */

    long mq_curmsgs;     /* # of messages currently in queue

                            (ignored for mq_open()) */
};
```

Sólo los campos `mq_maxmsg` y `mq_msgsize` se emplean al llamar `mq_open()`; los valores en los campos restantes son ignorados.

Si `attr` es `NULL`, entonces la cola se crea con atributos predeterminados definidos por la implementación. Desde Linux 3.5, dos archivos `/proc` pueden ser utilizados para controlar estos defectos; véase `mq_overview(7)` para detalles.

## Valor de retorno

En caso de éxito, `mq_open()` devuelve un descriptor de cola de mensajes para ser utilizado por otras funciones de cola de mensajes. En caso de error, `mq_open()` devuelve `(mqd_t) -1`, con `errno` set para indicar el error.

## Errores

`EACCES`

: La cola existe, pero el callador no tiene permiso para abrirla en el modo especificado.

`EACCES`

: `name` contenía más de un slash.

`EEXIST`

: Tanto `O_CREAT` como `O_EXCL` fueron especificados en `oflag`, pero ya existe una cola con este `name`.

`EINVAL`

: `name` no sigue el formato en `mq_overview(7)`.

`EINVAL`

: `O_CREAT` se especificó en `oflag`, y `attr` no `NULL`, pero `attr->mq_maxmsg` o `attr->mq_msqsize` no fue válido. Ambos campos deben ser mayores que cero. En un proceso que no es privatizado (no tiene el `CAP_SYS_RESOURCE` capacidad), `attr->mq_maxmsg` debe ser inferior o igual a la `msg_max` límite y `attr->mq_msgsize` debe ser inferior o igual a la `msgsize_max` límite. Además, incluso en un proceso privilegiado, `attr->mq_maxmsg` no puede exceder el límite `HARD_MAX`. (Ver `mq_overview(7)` para detalles de estos límites.)

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivo abierto y de cola de mensajes (véase la descripción de `RLIMIT_NOFILE` en `getrlimit(2)`).

`ENAMETOOLONG`

: `name` era demasiado largo.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos y colas de mensajes.

`ENOENT`

: La indicador `O_CREAT` no se especificó en `oflag`, y no existe cola con este `name`.

`ENOENT`

: `name` fue sólo "/" seguido por ningún otro personaje.

`ENOMEM`

: Recuerdo insuficiente.

`ENOSPC`

: Espacio insuficiente para la creación de una nueva cola de mensajes. Esto probablemente ocurrió porque se encontró el límite `queues_max`; véase `mq_overview(7)`.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

|  |  |  |
| --- | --- | --- |
| `Interface` | `Attribute` | `Value` |
| `mq_open` () | Seguridad de los panes | MT-Safe |

## Versiones

### Diferencias de biblioteca/canal C

La función `mq_open()` biblioteca se implementa en la parte superior de una llamada al sistema del mismo nombre. La función bibliotecaria realiza el cheque que el `name` comienza con un slash (/), dando el error `EINVAL` si no lo hace. La llamada al sistema del kernel espera `name` para contener no slash precedente, por lo que la función de la biblioteca C pasa `name` sin el slash anterior (es decir, `name+1`) a la llamada al sistema.

## Estándares

`POSIX.1`-2008.

## Historia

`POSIX.1`-2001.

## Fallos

Antes de Linux 2.6.14, el umask de proceso no se aplicó a los permisos especificados en `mode`.

## Véase también

`mq_close(3)`, `mq_getattr(3)`, `mq_notify(3)`, `mq_receive(3)`, `mq_send(3)`, `mq_unlink(3)`, `mq_overview(7)`
