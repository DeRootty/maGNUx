# mq_unlink(3) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mq_unlink.3) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man3/mq_unlink.3`; SHA-256 `09b95896a614ff71543ab8bc8dfdf83d6d5be712171de96fc62f7194fb55b7f2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`mq_unlink` - eliminar una cola de mensaje

## Biblioteca

Biblioteca en tiempo real (`librt`, `-lrt`)

## Sinopsis

```
#include <mqueue.h>
```

```
int mq_unlink(const char *name);
```

## Descripción

`mq_unlink()` elimina la cola de mensajes especificada `name`. El nombre de la cola de mensajes se retira inmediatamente. La cola misma se destruye una vez que cualquier otro proceso que tenga la cola abierta cerrar sus descriptores refiriéndose a la cola.

## Valor de retorno

En el éxito `mq_unlink()` devuelve 0; en error, -1 es devuelto, con `errno` set para indicar el error.

## Errores

`EACCES`

: El callador no tiene permiso para desvincular esta cola de mensaje.

`ENAMETOOLONG`

: `name` era demasiado largo.

`ENOENT`

: No hay cola de mensaje con el `name` dado.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

|  |  |  |
| --- | --- | --- |
| `Interface` | `Attribute` | `Value` |
| `mq_unlink` () | Seguridad de los panes | MT-Safe |

## Estándares

`POSIX.1`-2008.

## Historia

`POSIX.1`-2001.

## Véase también

`mq_close(3)`, `mq_getattr(3)`, `mq_notify(3)`, `mq_open(3)`, `mq_receive(3)`, `mq_send(3)`, `mq_overview(7)`
