# ioctl_eventpoll(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ioctl_eventpoll.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-022.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2024, Joe Damato <jdamato@fastly.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/ioctl_eventpoll.2`; SHA-256 `a1c4418740dd04ec7edc10dd87c52ce9216ddf6e9090485466bd9910af742362`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`ioctl_eventpoll`, `EPIOCSPARAMS`, `EPIOCGPARAMS` — operaciones de `ioctl()` para descriptores de archivo de epoll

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

- `EPIOCSPARAMS`. Establece los valores de la estructura `epoll_params` para configurar el funcionamiento de epoll. A continuación se describen los ajustes admitidos.
- `EPIOCGPARAMS`. Obtiene la configuración actual de `epoll_params`.

Ambas operaciones deben realizarse sobre un descriptor de archivo de epoll, que puede obtenerse con `epoll_create(2)` o `epoll_create1(2)`.

### La estructura epoll_params

`argp.busy_poll_usecs` indica durante cuántos microsegundos realizará sondeo activo la pila de red. Durante ese tiempo se consulta repetidamente al dispositivo de red en busca de paquetes. El valor no puede superar `INT_MAX`.

`argp.busy_poll_budget` indica el número máximo de paquetes que la pila de red recuperará en cada intento de sondeo. El valor no puede superar `NAPI_POLL_WEIGHT` (64 en Linux 6.9), salvo que el proceso se ejecute con la capacidad `CAP_NET_ADMIN`.

`argp.prefer_busy_poll` es un campo booleano que debe valer 0 (desactivado) o 1 (activado). Al activarlo se indica a la pila de red que el sondeo activo es el método preferido para procesar los datos de red y que debería dar a la aplicación la oportunidad de realizarlo. Sin esta opción, los sistemas con mucha carga pueden seguir procesando los datos por el mecanismo habitual en el que las IRQ activan softIRQ y NAPI.

`argp.__pad` debe valer cero.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EOPNOTSUPP`. El núcleo se compiló sin soporte para sondeo activo.
- `EINVAL`. `fd` no es un descriptor de archivo válido.
- `EINVAL`. `argp.__pad` es distinto de cero.
- `EINVAL`. `argp.busy_poll_usecs` supera `INT_MAX`.
- `EINVAL`. `argp.prefer_busy_poll` no vale ni 0 ni 1.
- `EPERM`. El proceso se ejecuta sin `CAP_NET_ADMIN` y el valor especificado en `argp.busy_poll_budget` supera `NAPI_POLL_WEIGHT`.
- `EFAULT`. `argp` es una dirección inválida.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
