# CD-20261221-080 — Recepción de mensajes de sockets

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-080.json) · [Base](https://github.com/DeRootty/maGNUx/commit/2471d5d6aea37ff9d32008d5d22a42bd8862954d)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 462 de 501 (92,22 %). Quedan 39 pendientes.

## CD-20261221-080-01 — [recv(2)](../recv.md) · [Original roff](../original/recv.2)

El borrador confundía close-on-exec con «acceso directo», errores encolados con errores provocados y el argumento de entrada/salida addrlen con una referencia de valor. Omitía la condición que determina cuándo se trunca la dirección devuelta y cuándo addrlen supera el tamaño suministrado. Distorsionaba también los datos fuera de banda, MSG_ERRQUEUE y la condición de bloqueo/expiración para EAGAIN/EWOULDBLOCK.

Se restituyeron las condiciones de bloqueo y retorno, las siete opciones de entrada y sus restricciones, los seis indicadores de salida de msg_flags, los campos y las condiciones de recvfrom y recvmsg, la comparación de read y recv ante un datagrama de tamaño cero, los tres casos de retorno cero, las nueve entradas de error, los tipos POSIX/glibc y los apartados históricos y de referencias. Se verificaron los tres prototipos y las tres estructuras (sock_extended_err, msghdr y cmsghdr) y se conservaron los ocho bloques literales sin alteración. Se mantuvo la grafía msg_iovec de la fuente en el párrafo de MSG_ERRQUEUE, aunque la estructura publicada en la misma página declara msg_iov; no se corrige unilateralmente una discrepancia del original.

Se cotejaron los 12 apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `EXAMPLES`, `SEE ALSO`), las cuatro subsecciones y los ocho bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `82854dbaadc8e4a46d47149ed95530e5ad0a9572` | `84ce49863514a05a9ef076b50bb1f2fefb878c7757e4688c21b458a41ab9593f` |
| Traducción anterior | `301ab180acbafe910ba8789603b4e89e37a7a5f0` | `25d9c57e8b914be24221f66516568459a07812d7ccab0a135e25a4eb9c061832` |
| Traducción revisada | `9b71b2b5c757610968f8f72204690261b11d045c` | `0e4ddb69af39ada22fcd401a3355a1d8e5f857303a2b09893db7c7e027578c1a` |

Se contrastaron los 78 manifiestos iniciales y el nuevo manifiesto 079, publicado y verificado en la base de este lote. Sus 461 entradas son únicas y ninguna corresponde a recv(2). Se conservaron los registros del cribado semántico previo, el original roff, autoría, comentarios históricos y licencia. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
