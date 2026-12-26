# sendmmsg(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sendmmsg.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sendmmsg.2`; SHA-256 `424de542fcda4218f81efc13298843aef23c352aa318854c10e75352924bf399`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`sendmmsg` - enviar varios mensajes a través de un socket

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include <sys/socket.h>
```

```
int sendmmsg(unsigned int n;
             int sockfd, struct mmsghdr msgvec[n], unsigned int n,
             int flags);
```

## Descripción

La llamada al sistema `sendmmsg()` es una extensión de `sendmsg(2)` que permite al invocante transmitir varios mensajes a través de un socket mediante una sola llamada al sistema. (Esto tiene beneficios de rendimiento para algunas aplicaciones.)

El argumento `sockfd` es el descriptor de archivo del socket por el que se transmitirán los datos.

El argumento `msgvec` es un puntero a una matriz de estructuras `mmsghdr`. El tamaño de esta matriz se especifica en `n`.

La estructura `mmsghdr` se define en `<sys/socket.h>` como:

```
struct mmsghdr {

    struct msghdr msg_hdr;  /* Message header */

    unsigned int  msg_len;  /* Number of bytes transmitted */
};
```

El campo `msg_hdr` es una estructura `msghdr`, como se describe en `sendmsg(2)`. El campo `msg_len` devuelve el número de bytes enviados del mensaje descrito por `msg_hdr` (es decir, el mismo valor de retorno de una sola llamada `sendmsg(2)`).

El argumento `flags` contiene indicadores combinados mediante OR bit a bit. Son los mismos que para `sendmsg(2)`.

Una llamada bloqueante a `sendmmsg()` se bloquea hasta que se envían `n` mensajes. Una llamada no bloqueante envía tantos mensajes como sea posible (hasta el límite indicado por `n`) y retorna inmediatamente.

Al retornar `sendmmsg()`, se actualizan los campos `msg_len` de elementos sucesivos de `msgvec` para contener el número de bytes transmitidos desde el correspondiente `msg_hdr`. El valor de retorno de la llamada indica el número de elementos de `msgvec` que se han actualizado.

## Valor de retorno

En caso de éxito, `sendmmsg()` devuelve el número de mensajes enviados desde `msgvec`; si es menor que `n`, el invocante puede reintentar mediante otra llamada a `sendmmsg()` para enviar los mensajes restantes.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Los errores son los de `sendmsg(2)`. Solo se devuelve un error si no se pudo enviar ningún datagrama. Véase también Fallos.

## Estándares

Linux.

## Historia

Linux 3.0, glibc 2.14.

## Notas

El valor especificado en `n` está limitado a `UIO_MAXIOV` (1024).

## Fallos

Si se produce un error después de que se haya enviado al menos un mensaje, la llamada tiene éxito y devuelve el número de mensajes enviados. Se pierde el código de error. El invocante puede reintentar la transmisión, comenzando por el primer mensaje fallido, pero no hay garantía de que, si se devuelve un error, será el mismo que el que se perdió en la llamada anterior.

## Ejemplos

El ejemplo a continuación utiliza `sendmmsg()` para enviar `onetwo` y `three` en dos datagramas UDP distintos mediante una sola llamada al sistema. El contenido del primer datagrama procede de dos búferes.

```
#define _GNU_SOURCE
#include <arpa/inet.h>
#include <netinet/in.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/types.h>
int
main(void)
{

    int                 retval;

    int                 sockfd;

    struct iovec        msg1[2], msg2;

    struct mmsghdr      msg[2];

    struct sockaddr_in  addr;

    sockfd = socket(AF_INET, SOCK_DGRAM, 0);

    if (sockfd == -1) {

        perror("socket()");

        exit(EXIT_FAILURE);

    }

    addr.sin_family = AF_INET;

    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);

    addr.sin_port = htons(1234);

    if (connect(sockfd, (struct sockaddr *) &addr, sizeof(addr)) == -1) {

        perror("connect()");

        exit(EXIT_FAILURE);

    }

    memset(msg1, 0, sizeof(msg1));

    msg1[0].iov_base = "one";

    msg1[0].iov_len = 3;

    msg1[1].iov_base = "two";

    msg1[1].iov_len = 3;

    memset(&msg2, 0, sizeof(msg2));

    msg2.iov_base = "three";

    msg2.iov_len = 5;

    memset(msg, 0, sizeof(msg));

    msg[0].msg_hdr.msg_iov = msg1;

    msg[0].msg_hdr.msg_iovlen = 2;

    msg[1].msg_hdr.msg_iov = &msg2;

    msg[1].msg_hdr.msg_iovlen = 1;

    retval = sendmmsg(sockfd, msg, 2, 0);

    if (retval == -1)

        perror("sendmmsg()");

    else

        printf("%d messages sent\n", retval);

    exit(0);
}
```

## Véase también

`recvmmsg(2)`, `sendmsg(2)`, `socket(2)`, `socket(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
