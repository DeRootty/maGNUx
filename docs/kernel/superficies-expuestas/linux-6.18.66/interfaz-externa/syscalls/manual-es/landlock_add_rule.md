# landlock_add_rule(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/landlock_add_rule.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 19-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-041.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2017-2020, Mickaël Salaün <mic@digikod.net>; Copyright 2019-2020, ANSSI; Copyright 2021, Microsoft Corp.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/landlock_add_rule.2`; SHA-256 `7011a058695e9125f07eeb9863bc22b4ec3ed1fe02c3d05215b799877c8e2e6a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`landlock_add_rule` - añadir una nueva regla de Landlock a un conjunto de reglas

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

Una regla de Landlock describe una acción que el proceso pretende realizar sobre un objeto. Las reglas se agrupan en un conjunto que puede imponer restricciones al hilo que lo aplica y a sus futuros hijos.

La llamada al sistema `landlock_add_rule()` añade una nueva regla de Landlock a un conjunto de reglas existente. Véase `landlock(7)` para una visión general.

`ruleset_fd` es un descriptor de fichero de un conjunto de reglas de Landlock obtenido mediante `landlock_create_ruleset(2)`.

`rule_type` identifica el tipo de la estructura a la que apunta `rule_attr`. Linux admite actualmente los siguientes valores de `rule_type`.

**`LANDLOCK_RULE_PATH_BENEATH`**

El objeto de estas reglas es una jerarquía de archivos. Los *derechos de acceso al sistema de archivos* definen las acciones correspondientes. En este caso, `rule_attr` apunta a la siguiente estructura.

```
struct landlock_path_beneath_attr {

    __u64 allowed_access;

    __s32 parent_fd;
} __attribute__((packed));
    
```

`allowed_access` contiene una máscara de bits de las acciones permitidas en el sistema de archivos que pueden aplicarse al objeto identificado por `parent_fd` (véase **Filesystem actions** en `landlock(7)`).

`parent_fd` es un descriptor de fichero abierto, preferiblemente con el indicador `O_PATH`, que identifica el directorio padre de la jerarquía de archivos o un único fichero.

**`LANDLOCK_RULE_NET_PORT`** (desde la versión 4 de la ABI de Landlock)

El objeto de estas reglas es un puerto TCP. Los *derechos de acceso a la red* definen las acciones correspondientes. En este caso, `rule_attr` apunta a la siguiente estructura.

```
struct landlock_net_port_attr {

    __u64 allowed_access;

    __u64 port;
};
    
```

`allowed_access` contiene una máscara de bits de las acciones de red permitidas que pueden aplicarse al puerto indicado.

`port` es el puerto de red expresado en el orden de bytes del equipo anfitrión.

Al pasar el puerto 0 a `bind(2)`, el socket se vincula a un puerto disponible del intervalo de puertos efímeros. Este intervalo puede configurarse mediante el parámetro sysctl `/proc/sys/net/ipv4/ip_local_port_range`, que también se utiliza para IPv6.

Una regla de Landlock con el puerto 0 y el derecho `LANDLOCK_ACCESS_NET_BIND_TCP` permite solicitar la vinculación al puerto 0. La solicitud se traduce automáticamente en una vinculación a un puerto del intervalo correspondiente.

`flags` es una máscara de bits que admite el siguiente indicador opcional.

**`LANDLOCK_ADD_RULE_QUIET`** (desde la versión 10 de la ABI de Landlock)

Junto con los campos `quiet_*` de `struct landlock_ruleset_attr`, este indicador controla si Landlock registra mensajes de auditoría cuando esta capa deniega el acceso a los objetos cubiertos por la regla.

Si el registro está habilitado y Landlock deniega un acceso, se suprimirá el mensaje cuando se cumplan simultáneamente estas tres condiciones.

- Esta capa es la más interna de las que denegaron el acceso.
- Todos los accesos denegados por esta capa están incluidos en los campos `quiet_*` de la estructura `landlock_ruleset_attr` correspondiente.
- El objeto, o uno de sus antecesores en el caso de las reglas del sistema de archivos, está marcado como «quiet» mediante `LANDLOCK_ADD_RULE_QUIET`.

Una capa solo suprime el registro si ella misma deniega el acceso. Por tanto, un programa ejecutado en un entorno aislado no puede usar el indicador para «ocultar» denegaciones de acceso sin denegarse antes ese acceso a sí mismo.

El efecto del indicador es independiente del valor de `allowed_access` en la estructura que se pasa mediante `rule_attr`. Si se especifica el indicador, también se permite al invocante pasar un conjunto vacío en `allowed_access`.

## Valor de retorno

En caso de éxito, `landlock_add_rule()` devuelve 0. En caso de error, devuelve -1 y establece `errno` para indicar el error.

## Errores

`landlock_add_rule()` puede fallar por los motivos siguientes.

- `EAFNOSUPPORT`. `rule_type` es `LANDLOCK_RULE_NET_PORT`, pero el núcleo en ejecución no admite TCP.
- `EBADF`. `ruleset_fd` no es un descriptor de fichero del hilo actual o algún miembro de `rule_attr` que debería ser un descriptor de fichero no lo es.
- `EBADFD`. `ruleset_fd` no es un descriptor de un conjunto de reglas o un miembro de `rule_attr` no es un descriptor del tipo esperado.
- `EFAULT`. `rule_attr` no era una dirección válida.
- `EINVAL`. El valor de `flags` no es válido.
- `EINVAL`. Los accesos de la regla son incoherentes porque `rule_attr->allowed_access` no es un subconjunto de los accesos gestionados por el conjunto de reglas.
- `EINVAL`. En `struct landlock_path_beneath_attr`, los accesos de la regla no son aplicables al fichero. Algunos derechos de `rule_attr->allowed_access` solo se aplican a directorios, pero `rule_attr->parent_fd` no identifica un directorio.
- `EINVAL`. En `struct landlock_net_port_attr`, el número de puerto es mayor que 65535.
- `EINVAL`. Se pasó `LANDLOCK_ADD_RULE_QUIET`, pero el conjunto de reglas no tiene activado ningún bit de acceso silencioso para el tipo de regla correspondiente.
- `ENOMSG`. El conjunto de accesos está vacío (`rule_attr->allowed_access` vale 0) y no se especificó ningún indicador.
- `EOPNOTSUPP`. El núcleo admite Landlock, pero se deshabilitó durante el arranque.
- `EPERM`. `ruleset_fd` no permite escribir en el conjunto de reglas subyacente.

## Estándares

Linux.

## Historia

Linux 5.13.

## Ejemplos

Vea `landlock(7)`.

## Véase también

`landlock_create_ruleset(2)`, `landlock_restrict_self(2)`, `landlock(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
