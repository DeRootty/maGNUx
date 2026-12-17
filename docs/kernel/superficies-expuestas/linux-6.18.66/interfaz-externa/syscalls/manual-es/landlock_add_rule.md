# landlock_add_rule(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/landlock_add_rule.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2017-2020, Mickaël Salaün <mic@digikod.net>; Copyright 2019-2020, ANSSI; Copyright 2021, Microsoft Corp.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/landlock_add_rule.2`; SHA-256 `7011a058695e9125f07eeb9863bc22b4ec3ed1fe02c3d05215b799877c8e2e6a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`landlock_add_rule` - añadir una nueva regla de Landlock a un ruleset

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/landlock.h>  /* Definition of LANDLOCK_* constants */
#include <sys/syscall.h>     /* Definition of SYS_* constants */
```

```
int syscall(SYS_landlock_add_rule, int ruleset_fd,
            enum landlock_rule_type rule_type,
            const void *rule_attr, uint32_t flags);
```

## Descripción

Una regla del bloqueo describe una acción sobre un objeto que el proceso tiene la intención de realizar. Un conjunto de reglas se agrega en un reglamento, que puede restringir el hilo que lo hace, y sus futuros hijos.

La llamada al sistema `landlock_add_rule()` añade una nueva regla de Landlock a un reglamento existente. Vea `landlock(7)` para una visión global.

`ruleset_fd` es un descriptor de ficheros de las reglas de Landlock obtenido con `landlock_create_ruleset(2)`.

`rule_type` identifica el tipo de estructura apuntado por `rule_attr`. Actualmente, Linux soporta los siguientes valores `rule_type`:

`LANDLOCK_RULE_PATH_BENEATH`

: Para estas reglas, el objeto es una jerarquía de archivos, y las acciones relacionadas con el sistema de archivos se definen con derechos de acceso a los sistemas de archivos.

: En este caso, `rule_attr` apunta a la siguiente estructura:

```
struct landlock_path_beneath_attr {

    __u64 allowed_access;

    __s32 parent_fd;
} __attribute__((packed));
    
```

: `allowed_access` contiene un bitmask de acciones permitidas del sistema de archivos, que se pueden aplicar en el `parent_fd` dado (ver acciones del sistema de archivos en `landlock(7)`).

: `parent_fd` es un descriptor de archivos abierto, preferiblemente con el indicador `O_PATH`, que identifica el directorio padre de la jerarquía de archivos o sólo un archivo.

`LANDLOCK_RULE_NET_PORT` (desde Landlock `ABI` version 4)

: Para estas reglas, el objeto es un puerto `TCP`, y las acciones relacionadas se definen con derechos de acceso a la red.

: En este caso, `rule_attr` apunta a la siguiente estructura:

```
struct landlock_net_port_attr {

    __u64 allowed_access;

    __u64 port;
};
    
```

: `allowed_access` contiene un bitmask de acciones de red permitidas, que se pueden aplicar en el puerto dado.

: `port` es el puerto de red en endianness host.

: Cabe señalar que el puerto 0 pasado a `bind(2)` se unirá a un puerto disponible desde la gama de puertos efímeros. Esto se puede configurar en el sysctl `/proc/sys/net/ipv4/ip_local_port_range` (también utilizado para IPv6).

: Una regla de bloqueo con puerto 0 y la `LANDLOCK_ACCESS_NET_BIND_TCP` derecha significa que solicitar atar en el puerto 0 se permite y se traducirá automáticamente a la unión en la gama de puertos correspondientes.

`flags` es una máscara de bits de las siguientes indicadores opcionales:

`LANDLOCK_ADD_RULE_QUIET` (desde Landlock `ABI` version 10)

: Junto con los campos `quiet_`\ en struct `landlock_ruleset_attr`*, esta indicador controla si Landlock registrará mensajes de auditoría cuando el acceso a los objetos cubiertos por esta regla es negado por esta capa.

: Si la tala de registro está habilitada, cuando Landlock niega un acceso, suprimirá el registro si todos los siguientes son verdaderos:

•

: esta capa es la capa más interior que negó el acceso;

•

: todos los accesos negados por esta capa son parte de los campos `quiet_`\ en la estructura relacionada `landlock_ruleset_attr`*;

•

: el objeto (o uno de sus padres, para reglas del sistema de archivos) se marca como "quieta" a través de `LANDLOCK_ADD_RULE_QUIET`.

: Debido a que la tala de troncos solo es suprimida por una capa si la capa niega el acceso, un programa de sandboxed no puede usar esta indicador para "hidir" las negaciones de acceso, sin negarse el acceso en primer lugar.

: El efecto de esta indicador no depende del valor de `allowed_access` en el pasado en `rule_attr`. Cuando esta indicador está presente, también se permite al callador pasar en un `allowed_access` vacío.

## Valor de retorno

En caso de éxito, `landlock_add_rule()` devuelve 0. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`landlock_add_rule()` puede fallar por las siguientes razones:

`EAFNOSUPPORT`

: `rule_type` es `LANDLOCK_RULE_NET_PORT`, pero `TCP` no es compatible con el núcleo de funcionamiento.

`EBADF`

: `ruleset_fd` no es un descriptor de archivos para el hilo actual, o un miembro de `rule_attr` no es un descriptor de archivos como se espera.

`EBADFD`

: `ruleset_fd` no es un descriptor de ficheros descriptor de reglas, o un miembro de `rule_attr` no es el tipo de descriptor de archivos esperado.

`EFAULT`

: `rule_attr` no era una dirección válida.

`EINVAL`

: `flags` no es válido.

`EINVAL`

: Los accesos a las reglas son inconsistentes (es decir, `rule_attr->allowed_access` no es un subconjunto del reglamento manejado accesos).

`EINVAL`

: En `struct landlock_path_beneath_attr`, los accesos de reglas no son aplicables al fichero (es decir, algunos derechos de acceso en `rule_attr->allowed_access` son sólo aplicables a directorios, pero `rule_attr->parent_fd` no se refiere a un directorio).

`EINVAL`

: En `struct landlock_net_port_attr`, el número de puerto es mayor que 65535.

`EINVAL`

: `LANDLOCK_ADD_RULE_QUIET` se pasa pero el ruleset no tiene bits de acceso tranquilos fijados para el tipo de regla correspondiente.

`ENOMSG`

: Accesos vacíos (es decir, `rule_attr->allowed_access` es 0) y sin indicadores.

`EOPNOTSUPP`

: El bloqueo de tierra es compatible con el núcleo pero está deshabilitado en el momento de arranque.

`EPERM`

: `ruleset_fd` no tiene acceso a la libreta de escritura.

## Estándares

Linux.

## Historia

Linux 5.13.

## Ejemplos

Vea `landlock(7)`.

## Véase también

`landlock_create_ruleset(2)`, `landlock_restrict_self(2)`, `landlock(7)`
