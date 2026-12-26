# mq_getsetattr(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mq_getsetattr.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques de código del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/mq_getsetattr.2`; SHA-256 `7267abdfd7aee6244177368e4af61736629088b094ba6de7ca4b7578a0432131`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`mq_getsetattr` - obtener/establecer los atributos de una cola de mensajes

## Sinopsis

```
#include <mqueue.h>           /* Definition of struct mq_attr */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_mq_getsetattr, mqd_t mqdes,
            const struct mq_attr *newattr, struct mq_attr *oldattr);
```

## Descripción

No use esta llamada al sistema.

Esta es la llamada al sistema de bajo nivel utilizada para implementar `mq_getattr(3)` y `mq_setattr(3)`. Para una explicación de cómo funciona esta llamada al sistema, vea la descripción de `mq_setattr(3)`.

## Estándares

Ninguno.

## Notas

¡No invoque nunca esta llamada a menos que esté implementando una biblioteca C!

## Véase también

`mq_getattr(3)`, `mq_overview(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
