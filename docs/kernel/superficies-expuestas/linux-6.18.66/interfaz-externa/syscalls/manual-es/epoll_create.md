# epoll_create(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/epoll_create.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

`epoll_create()` crea una nueva instancia `epoll(7)`. Desde Linux 2.6.8, se ignora el argumento `size`, pero debe ser mayor que cero; véase Historia.

`epoll_create()` devuelve un descriptor de archivo que identifica la nueva instancia de epoll. Este descriptor de archivo se utiliza para todas las llamadas posteriores a la interfaz `epoll`. Cuando ya no se requiere, el descriptor de archivo devuelto por `epoll_create()` debe ser cerrado utilizando `close(2)`. Cuando todos los descriptores de archivos que se refieren a una instancia epoll se han cerrado, el kernel destruye la instancia y libera los recursos asociados para reutilizar.

### `epoll_create1()`

Si `flags` es 0, entonces, aparte del hecho de que se retira el argumento obsoleto `size`, `epoll_create1()` es el mismo que `epoll_create()`. El siguiente valor se puede incluir en `flags` para obtener diferentes comportamientos:

`EPOLL_CLOEXEC`

: Establece el indicador de cierre al ejecutar un nuevo programa (`FD_CLOEXEC`) en el nuevo descriptor de archivo. Véase la descripción de `O_CLOEXEC` en `open(2)` para conocer su utilidad.

## Valor de retorno

En caso de éxito, estas llamadas al sistema devuelven un descriptor de archivo (un entero no negativo). En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `size` no es positivo.

`EINVAL`

: (`epoll_create1()`) Valor inválido especificado en `flags`.

`EMFILE`

: Se ha alcanzado el límite de descriptores de archivo abiertos por proceso.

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

En la implementación inicial de `epoll_create()`, el argumento `size` informaba al núcleo del número de descriptores de archivo que el invocante esperaba añadir a la instancia epoll. El núcleo lo utilizaba como orientación para la cantidad de espacio que asignaba inicialmente a las estructuras de datos internas que describían los eventos. (Si era necesario, asignaba más espacio cuando el uso excedía la estimación indicada por `size`.) Actualmente no hace falta esta estimación, ya que el núcleo dimensiona dinámicamente las estructuras necesarias, pero `size` debe seguir siendo mayor que cero para garantizar la compatibilidad con núcleos antiguos al ejecutar nuevas aplicaciones epoll.

Antes de Linux 2.6.29, el parámetro del núcleo `/proc/sys/fs/epoll/max_user_instances` limitaba las instancias epoll activas por identificador real de usuario y hacía que `epoll_create()` fallara con `EMFILE` si se superaba ese límite.

## Véase también

`close(2)`, `epoll_ctl(2)`, `epoll_wait(2)`, `ioctl_eventpoll(2)`, `epoll(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
