# ioctl_eventpoll(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ioctl_eventpoll.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2024, Joe Damato <jdamato@fastly.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/ioctl_eventpoll.2`; SHA-256 `a1c4418740dd04ec7edc10dd87c52ce9216ddf6e9090485466bd9910af742362`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`ioctl_eventpoll, EPIOCSPARAMS, EPIOCGPARAMS` - `ioctl()` operaciones para epoll descriptores de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/epoll.h>  /* Definition of EPIOC* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, EPIOCSPARAMS, const struct epoll_params *argp);
int ioctl(int fd, EPIOCGPARAMS, struct epoll_params *argp);
```

```
#include <sys/epoll.h>
```

```

```

```
struct epoll_params {
    uint32_t  busy_poll_usecs;   /* Number of usecs to busy poll */
    uint16_t  busy_poll_budget;  /* Max packets per poll */
    uint8_t   prefer_busy_poll;  /* Boolean preference  */

    /* pad the struct to a multiple of 64bits */
    uint8_t   __pad;             /* Must be zero */
};
```

## Descripción

`EPIOCSPARAMS`

: Establecer la estructura `epoll_params` para configurar el funcionamiento de epoll. Consulte la descripción de la estructura a continuación para saber qué configuración se admite.

`EPIOCGPARAMS`

: Consigue la configuración actual `epoll_params`.

Todas las operaciones documentadas anteriormente deben realizarse en un descriptor de archivos epoll, que se puede obtener con una llamada a `epoll_create(2)` o `epoll_create1(2)`.

### La estructura epoll_params

`argp.busy_poll_usecs` denota el número de microsegundos que la red apilará encuestas ocupadas. Durante este período de tiempo, el dispositivo de red será encuestado repetidamente para paquetes. Este valor no puede exceder `INT_MAX`.

`argp.busy_poll_budget` denota el número máximo de paquetes que la red se acumulará en cada intento de votación. Este valor no puede exceder `NAPI_POLL_WEIGHT` (que es 64 como de Linux 6.9), a menos que el proceso se ejecute con `CAP_NET_ADMIN`.

`argp.prefer_busy_poll` es un campo booleano y debe ser 0 (disabled) o 1 (se puede habilitar). Si está habilitado, esto indica a la pila de red que encuesta ocupada es el método preferido de procesamiento de datos de red y la pila de red debe dar a la aplicación la oportunidad de encuesta ocupada. Sin esta opción, los sistemas muy ocupados pueden seguir haciendo procesamiento de red a través del método normal de IRQs activando softIRQ y `NAPI`.

`argp.__pad` debe ser cero.

## Valor de retorno

En caso de éxito, 0 es devuelto. En el fallo, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EOPNOTSUPP`

: El núcleo no se compiló con soporte de encuestas ocupado.

`EINVAL`

: `fd` no es un descriptor de archivos válido.

`EINVAL`

: `argp.__pad` no es cero.

`EINVAL`

: `argp.busy_poll_usecs` supera `INT_MAX`.

`EINVAL`

: `argp.prefer_busy_poll` no es 0 o 1.

`EPERM`

: El proceso se está ejecutando sin `CAP_NET_ADMIN` y el `argp.busy_poll_budget` especificado supera `NAPI_POLL_WEIGHT`.

`EFAULT`

: `argp` es una dirección inválida.

## Estándares

Linux.

## Historia

Linux 6.9, glibc 2.40.

## Ejemplos

```
/* Code to set the epoll params to enable busy polling */
int epollfd = epoll_create1(0);
struct epoll_params params;
if (epollfd == -1) {

    perror("epoll_create1");

    exit(EXIT_FAILURE);
}
memset(&params, 0, sizeof(struct epoll_params));
params.busy_poll_usecs = 25;
params.busy_poll_budget = 8;
params.prefer_busy_poll = 1;
if (ioctl(epollfd, EPIOCSPARAMS, &params) == -1) {

    perror("ioctl");

    exit(EXIT_FAILURE);
}
/* Code to show how to retrieve the current settings */
memset(&params, 0, sizeof(struct epoll_params));
if (ioctl(epollfd, EPIOCGPARAMS, &params) == -1) {

    perror("ioctl");

    exit(EXIT_FAILURE);
}
/* params struct now contains the current parameters */
fprintf(stderr, "epoll usecs: %lu\n", params.busy_poll_usecs);
fprintf(stderr, "epoll packet budget: %u\n", params.busy_poll_budget);
fprintf(stderr, "epoll prefer busy poll: %u\n", params.prefer_busy_poll);
```

## Véase también

`ioctl(2)`, `epoll_create(2)`, `epoll_create1(2)`, `epoll(7)`

`linux.git/Documentation/networking/napi.rst`

`linux.git/Documentation/admin-guide/sysctl/net.rst`
