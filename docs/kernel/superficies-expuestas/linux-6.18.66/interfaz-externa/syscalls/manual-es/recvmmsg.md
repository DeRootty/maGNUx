# recvmmsg(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/recvmmsg.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2011, Andi Kleen <andi@firstfloor.org>; Copyright 2011, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/recvmmsg.2`; SHA-256 `afcd1479eb7c3d6d8a466627ba94dbe8b0931306a9af0ab3f8f1f19fd057894f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`recvmmsg` - recibir mensajes múltiples en socket

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include <sys/socket.h>
```

```
int recvmmsg(unsigned int n;
             int sockfd, struct mmsghdr msgvec[n], unsigned int n,
             int flags, struct timespec *timeout);
```

## Descripción

La llamada al sistema `recvmmsg()` es una extensión de `recvmsg(2)` que permite al callador recibir múltiples mensajes de un socket utilizando una llamada de sistema único. (Esto tiene beneficios de rendimiento para algunas aplicaciones.) Una extensión adicional sobre `recvmsg(2)` es soporte para un tiempo de duración en la operación de recepción.

El argumento `sockfd` es el descriptor de archivos de la socket para recibir datos de.

El argumento `msgvec` es un puntero a una matriz de estructuras `mmsghdr`. El tamaño de esta matriz se especifica en `n`.

La estructura `mmsghdr` se define en `<sys/socket.h>` como:

```
struct mmsghdr {

    struct msghdr msg_hdr;  /* Message header */

    unsigned int  msg_len;  /* Number of received bytes for header */
};
```

El campo `msg_hdr` es una estructura `msghdr`, como se describe en `recvmsg(2)`. El campo `msg_len` es el número de bytes devueltos para el mensaje en la entrada. Este campo tiene el mismo valor que el valor de retorno de un solo `recvmsg(2)` en el encabezado.

El argumento `flags` contiene indicadores ordenadas juntas. Las indicadores son las mismas que documentadas para `recvmsg(2)`, con la siguiente adición:

`MSG_WAITFORONE` (desde Linux 2.6.34)

: Se activa `MSG_DONTWAIT` después de que se haya recibido el primer mensaje.

El argumento `timeout` apunta a una struct timespec (ver `clock_gettime(2)`) que define un timeout (segundos más nanosegundos) para la operación de recepción (pero ver `BUGS`!). (Este intervalo se completará hasta la granularidad del reloj del sistema, y los retrasos de programación del núcleo significan que el intervalo de bloqueo puede sobreponerse por una pequeña cantidad.) Si `timeout` es `NULL`, entonces la operación bloquea indefinidamente.

Un bloqueo `recvmmsg()` bloques de llamada hasta que se hayan recibido mensajes `n` o hasta que el tiempo de salida expire. Una llamada sin bloqueo lee tantos mensajes como estén disponibles (hasta el límite especificado por `n`) y regresa inmediatamente.

A su regreso de `recvmmsg()`, se actualizan los elementos sucesivos de `msgvec` para contener información sobre cada mensaje recibido: `msg_len` contiene el tamaño del mensaje recibido; los subcampos de `msg_hdr` se actualizan como se describe en `recvmsg(2)`. El valor de retorno de la llamada indica el número de elementos de `msgvec` que se han actualizado.

## Valor de retorno

En caso de éxito, `recvmmsg()` devuelve el número de mensajes recibidos en `msgvec`; en error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Los errores son como `recvmsg(2)`. Además, se puede producir el siguiente error:

`EINVAL`

: `timeout` es inválido.

Vea también `BUGS`.

## Estándares

Linux.

## Historia

Linux 2.6.33, glibc 2.12.

## Fallos

El argumento `timeout` no funciona como se desea. El tiempo de salida se verifica sólo después de la recepción de cada datagrama, de modo que si hasta `n-1` datagrams se reciben antes de que el tiempo de salida expira, pero luego no se reciben más datagramas, la llamada bloqueará para siempre.

Si se produce un error después de recibir al menos un mensaje, la llamada tiene éxito y devuelve el número de mensajes recibidos. Se espera que el código de error se devuelva en una llamada posterior a `recvmmsg()`. En la implementación actual, sin embargo, el código de error puede ser sobrescrito mientras tanto por un evento de red no relacionado en un socket, por ejemplo un paquete `ICMP`.

## Ejemplos

El siguiente programa utiliza `recvmmsg()` para recibir varios mensajes en un socket y almacenarlos en múltiples búferes. La llamada regresa si todos los búferes están llenos o si el tiempo especificado ha expirado.

Los siguientes fragmentos generan periódicamente datos `UDP`s que contienen un número aleatorio:

```
$ while true; do echo $RANDOM > /dev/udp/127.0.0.1/1234;
      sleep 0.25; done
```

Estos datagramas son leídos por la aplicación ejemplo, que puede dar la siguiente salida:

```
$ ./a.out
5 messages received
1 11782
2 11345
3 304
4 13514
5 28421
```

### Código fuente del programa

```
#define _GNU_SOURCE
#include <arpa/inet.h>
#include <netinet/in.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <time.h>
int
main(void)
{
#define VLEN 10
#define BUFSIZE 200
#define TIMEOUT 1

    int                 sockfd, retval;

    char                bufs[VLEN][BUFSIZE+1];

    struct iovec        iovecs[VLEN];

    struct mmsghdr      msgs[VLEN];

    struct timespec     timeout;

    struct sockaddr_in  addr;

    sockfd = socket(AF_INET, SOCK_DGRAM, 0);

    if (sockfd == -1) {

        perror("socket()");

        exit(EXIT_FAILURE);

    }

    addr.sin_family = AF_INET;

    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);

    addr.sin_port = htons(1234);

    if (bind(sockfd, (struct sockaddr *) &addr, sizeof(addr)) == -1) {

        perror("bind()");

        exit(EXIT_FAILURE);

    }

    memset(msgs, 0, sizeof(msgs));

    for (size_t i = 0; i < VLEN; i++) {

        iovecs[i].iov_base         = bufs[i];

        iovecs[i].iov_len          = BUFSIZE;

        msgs[i].msg_hdr.msg_iov    = &iovecs[i];

        msgs[i].msg_hdr.msg_iovlen = 1;

    }

    timeout.tv_sec = TIMEOUT;

    timeout.tv_nsec = 0;

    retval = recvmmsg(sockfd, msgs, VLEN, 0, &timeout);

    if (retval == -1) {

        perror("recvmmsg()");

        exit(EXIT_FAILURE);

    }

    printf("%d messages received\n", retval);

    for (size_t i = 0; i < retval; i++) {

        bufs[i][msgs[i].msg_len] = 0;

        printf("%zu %s", i+1, bufs[i]);

    }

    exit(EXIT_SUCCESS);
}
```

## Véase también

`clock_gettime(2)`, `recvmsg(2)`, `sendmmsg(2)`, `sendmsg(2)`, `socket(2)`, `socket(7)`
