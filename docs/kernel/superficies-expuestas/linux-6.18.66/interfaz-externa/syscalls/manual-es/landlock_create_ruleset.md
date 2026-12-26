# landlock_create_ruleset(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/landlock_create_ruleset.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-036.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2017-2020, Mickaël Salaün <mic@digikod.net>; Copyright 2019-2020, ANSSI; Copyright 2021, Microsoft Corp.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/landlock_create_ruleset.2`; SHA-256 `c4e673a156952d8c87805d00a19f95ff7f90aef1812dbc515b43b3ec8383fcd6`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.


## Nombre

`landlock_create_ruleset` — crear un nuevo conjunto de reglas de Landlock

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/landlock.h>  /* Definition of LANDLOCK_* constants */
#include <sys/syscall.h>     /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_landlock_create_ruleset,
            const struct landlock_ruleset_attr *attr,
            size_t size , uint32_t flags);
```

## Descripción

Un conjunto de reglas de Landlock identifica un conjunto de reglas (es decir, acciones sobre objetos). La llamada al sistema `landlock_create_ruleset()` crea un nuevo descriptor de fichero que identifica un conjunto de reglas. Este descriptor puede ser utilizado después por `landlock_add_rule(2)` y `landlock_restrict_self(2)`. Véase `landlock(7)` para una visión general.

`attr` especifica las propiedades del nuevo conjunto de reglas. Apunta a la siguiente estructura:

```
struct landlock_ruleset_attr {

    __u64 handled_access_fs;

    __u64 handled_access_net;

    __u64 scoped;

    __u64 quiet_access_fs;

    __u64 quiet_access_net;

    __u64 quiet_scoped;
};
    
```

- `handled_access_fs` es una máscara de bits de las acciones del sistema de archivos gestionadas (véase **Filesystem actions** en `landlock(7)`).
- `handled_access_net` es una máscara de bits de las acciones de red gestionadas (véase **Network actions** en `landlock(7)`).
- `scoped` es una máscara de bits de los indicadores de alcance (véase **Scope flags** en `landlock(7)`).
- `quiet_access_fs` es una máscara de bits de las acciones del sistema de archivos que no deberían registrarse si está establecido el indicador de silencio del objeto.
- `quiet_access_net` es una máscara de bits de las acciones de red que no deberían registrarse si está establecido el indicador de silencio del objeto.
- `quiet_scoped` es una máscara de bits de las acciones sujetas a restricciones de alcance que no deberían registrarse.

Esta estructura define un conjunto de *derechos de acceso gestionados*, un conjunto de acciones sobre distintos tipos de objetos, que deberían denegarse de forma predeterminada cuando se aplique el conjunto de reglas. A la inversa, el conjunto de reglas no denegará los derechos de acceso que no se enumeren específicamente aquí cuando se aplique.

Por motivos históricos, el derecho `LANDLOCK_ACCESS_FS_REFER` siempre se deniega de forma predeterminada, incluso cuando su bit no está establecido en `handled_access_fs`. Para añadir nuevas reglas con este derecho de acceso, sigue siendo necesario establecer explícitamente dicho bit (véase **Filesystem actions** en `landlock(7)`).

Es necesario enumerar explícitamente los *derechos de acceso gestionados* por razones de compatibilidad hacia atrás. En la mayoría de los casos de uso, los procesos que utilizan Landlock *gestionarán* una amplia gama de derechos de acceso, o todos los que conozcan en el momento de la compilación (y que hayan probado con un núcleo compatible con todos ellos).

`quiet_access_fs` y `quiet_access_net` son máscaras de bits de acciones para las que una denegación por esta capa no generará un registro si el objeto correspondiente (o sus descendientes, en las reglas del sistema de archivos) está marcado con el bit «quiet» mediante `LANDLOCK_ADD_RULE_QUIET`, incluso si normalmente se generaría un registro según los indicadores de `landlock_restrict_self(2)`. `quiet_scoped` es similar, salvo que no requiere marcar ningún objeto como silencioso (si el conjunto de reglas se crea con algún bit establecido en `quiet_scoped`, la denegación de esos recursos sujetos a restricciones de alcance no generará registro alguno). Estos tres campos están disponibles desde la versión 10 de la ABI de Landlock (véase **Quiet rule flag** en `landlock(7)`).

`quiet_access_fs`, `quiet_access_net` y `quiet_scoped` deben ser subconjuntos de `handled_access_fs`, `handled_access_net` y `scoped`, respectivamente.

Esta estructura puede crecer en futuras versiones de Landlock.

Por razones de compatibilidad, `size` debe especificarse como `sizeof(struct landlock_ruleset_attr)`.

`flags` debe ser 0 si se utiliza `attr`. De lo contrario, `flags` puede establecerse a:

- `LANDLOCK_CREATE_RULESET_VERSION`: devuelve la versión más alta de la ABI de Landlock que se admite (a partir de 1). Esta versión puede utilizarse para aplicar un enfoque de seguridad de mejor esfuerzo, que se recomienda cuando el espacio de usuario no está ligado a una versión concreta del núcleo. Salvo que se indique lo contrario, todas las características documentadas en estas páginas de manual están disponibles con la versión 1.
- `LANDLOCK_CREATE_RULESET_ERRATA`: devuelve una máscara de bits de los problemas corregidos para la versión actual de la ABI de Landlock. Si el bit N está establecido (es decir, `errata & (1 << (N - 1))`), la errata N se ha corregido en el núcleo en ejecución. Además de las versiones de la ABI, el mecanismo de erratas de Landlock registra las correcciones de problemas que pueden afectar a la compatibilidad hacia atrás o que el espacio de usuario necesita conocer. Solo se deben consultar las erratas si la aplicación depende específicamente de un comportamiento que cambió debido a la corrección. La lista completa figura en <https://docs.kernel.org/userspace-api/landlock.html#landlock-errata>. Este indicador está disponible en todas las versiones de Linux en las que se hayan corregido erratas de Landlock; esto incluye específicamente todas las versiones de corrección de fallos más recientes de los núcleos estables compatibles con Landlock.

Si se establece `LANDLOCK_CREATE_RULESET_VERSION` o `LANDLOCK_CREATE_RULESET_ERRATA`, `attr` debe ser NULL y `size` debe ser 0.

## Valor de retorno

En caso de éxito, `landlock_create_ruleset()` devuelve un nuevo descriptor de fichero del conjunto de reglas de Landlock, una versión de la ABI de Landlock o una máscara de bits de erratas de Landlock, según `flags`.

En caso de error, devuelve -1 y establece `errno` para indicar el error.

## Errores

`landlock_create_ruleset()` puede fallar por los siguientes motivos:

- `E2BIG`: `size` es demasiado grande.
- `EFAULT`: `attr` no era una dirección válida.
- `EINVAL`: indicadores `flags` desconocidos, acceso desconocido, alcance desconocido o `size` demasiado pequeño.
- `EINVAL`: `attr` distinto de NULL o `size` distinto de cero en combinación con `LANDLOCK_CREATE_RULESET_VERSION` o `LANDLOCK_CREATE_RULESET_ERRATA`.
- `EINVAL`: `quiet_access_fs`, `quiet_access_net` o `quiet_scoped` no es un subconjunto del correspondiente `handled_access_fs`, `handled_access_net` o `scoped`.
- `ENOMSG`: accesos vacíos (es decir, `attr` no especificaba ningún derecho de acceso que restringir).
- `EOPNOTSUPP`: el núcleo admite Landlock, pero se desactivó en el arranque.

## Estándares

Linux.

## Historia

Linux 5.13.

## Ejemplos

Véase `landlock(7)`.

## Véase también

`landlock_add_rule(2)`, `landlock_restrict_self(2)`, `landlock(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
