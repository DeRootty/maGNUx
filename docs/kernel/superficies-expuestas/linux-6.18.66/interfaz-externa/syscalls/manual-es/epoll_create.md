# epoll_create(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/epoll_create.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Davide Libenzi <davidel@xmailserver.org>; Copyright 2009-2019, Michael Kerrisk <tk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/epoll_create.2`; SHA-256 `255c560eafa071106b8b1bf7e867beb9a29225b4a6fa1f20b4f69b87c5413b66`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

epoll_create, epoll_create1 - abrir un descriptor de archivos epoll

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/epoll.h>
```

```
int epoll_create(int size);
int epoll_create1(int flags);
```

## Descripción

`epoll_create()` crea una nueva instancia `epoll(7)`. Desde Linux 2.6.8, el argumento `size` es ignorado, pero debe ser mayor que cero; véase `HISTORY`.

`epoll_create()` devuelve un descriptor de archivos refiriéndose al nuevo epoll instancia. Este descriptor de archivo se utiliza para todas las llamadas posteriores a la interfaz `epoll`. Cuando ya no se requiere, el descriptor de archivo devuelto por `epoll_create()` debe ser cerrado utilizando `close(2)`. Cuando todos los descriptores de archivos que se refieren a una instancia epoll se han cerrado, el kernel destruye la instancia y libera los recursos asociados para reutilizar.

### epoll`_create1()`

Si `flags` es 0, entonces, aparte del hecho de que se retira el argumento obsoleto `size`, `epoll_create1()` es el mismo que `epoll_create()`. El siguiente valor se puede incluir en `flags` para obtener diferentes comportamientos:

`EPOLL_CLOEXEC`

: Establece el indicador de acceso cercano a la página web (`FD_CLOEXEC`) en el nuevo descriptor de archivos. Vea la descripción de el indicador `O_CLOEXEC` en `open(2)` por razones de por qué puede ser útil.

## Valor de retorno

En caso de éxito, estos sistemas llaman a devolver un descriptor de archivos (un entero no negativo). En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `size` no es positivo.

`EINVAL`

: (`epoll_create1()`) Valor inválido especificado en `flags`.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENOMEM`

: No había suficiente memoria para crear el objeto del núcleo.

## Estándares

Linux.

## Historia

`epoll_create()`

: Linux 2.6, glibc 2.3.2.

`epoll_create1()`

: Linux 2.6.27, glibc 2.9.

En la aplicación inicial `epoll_create()`, el argumento `size` informó al núcleo del número de descriptores de archivos que el callador esperaba añadir a la instancia `epoll`. El núcleo utilizó esta información como una pista para la cantidad de espacio para asignar inicialmente en estructuras de datos internas que describían eventos. (Si fuera necesario, el núcleo asignaría más espacio si el uso del callador excedía la insinuación dada en `size`.) Hoy en día, esta insinuación ya no es necesaria (el núcleo tamaño dinámico de las estructuras de datos requeridas sin necesidad de la insinuación), pero `size` debe ser mayor que cero, para asegurar la compatibilidad atrasada cuando se ejecutan nuevas aplicaciones `epoll` en núcleos antiguos.

Antes de Linux 2.6.29, un parámetro `/proc/sys/fs/epoll/max_user_instances` kernel limitó las epolls en vivo para cada ID de usuario real, y causó que `epoll_create()` fallara con `EMFILE` en overrun.

## Véase también

`close(2)`, `epoll_ctl(2)`, `epoll_wait(2)`, `ioctl_eventpoll(2)`, `epoll(7)`
