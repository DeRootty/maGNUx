# landlock_create_ruleset(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/landlock_create_ruleset.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2017-2020, Mickaël Salaün <mic@digikod.net>; Copyright 2019-2020, ANSSI; Copyright 2021, Microsoft Corp.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/landlock_create_ruleset.2`; SHA-256 `c4e673a156952d8c87805d00a19f95ff7f90aef1812dbc515b43b3ec8383fcd6`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`landlock_create_ruleset` - crear un nuevo reglamento de Landlock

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

Un reglamento de Landlock identifica un conjunto de reglas (es decir, acciones en objetos). Esta llamada al sistema `landlock_create_ruleset()` crea un nuevo descriptor de archivos que identifica un ruleset. Este descriptor de archivos puede ser utilizado por `landlock_add_rule(2)` y `landlock_restrict_self(2)`. Ver `landlock(7)` para una visión global.

`attr` especifica las propiedades del nuevo reglamento. Se señala a la siguiente estructura:

:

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

: `handled_access_fs` es un bitmask de acciones de sistema de archivos manejados (ver acciones del sistema de archivos en `landlock(7)`).

: `handled_access_net` es un poco máscara de acciones de red manejadas (ver acciones de red en `landlock(7)`).

: `scoped` es un poco máscara de indicadores de alcance (ver indicadores de Scope en `landlock(7)`).

: `quiet_access_fs` es una máscara de acción de sistema de archivos que no debe ser registrada si se establece el indicador silenciosa per-objeto.

: `quiet_access_net` es una máscara de acción de red que no debe ser registrada si se establece el indicador silenciosa per-objeto.

: `quiet_scoped` es una máscara de acciones de alcance que no deben ser registradas.

: Esta estructura define un conjunto de derechos de acceso manejados, un conjunto de acciones sobre diferentes tipos de objetos, que deben ser denegados por defecto cuando se promulgue el reglamento. Vice versa, derechos de acceso que no están específicamente enumerados aquí no van a ser negados por este reglamento cuando se promulgue.

: Por razones históricas, la derecha `LANDLOCK_ACCESS_FS_REFER` siempre es denegada por defecto, incluso cuando su bit no está fijado en `handled_access_fs`. Para añadir nuevas reglas con este derecho de acceso, el bit debe ser fijado explícitamente (ver acciones del sistema de archivos en `landlock(7)`).

: La lista explícita de derechos de acceso manejados es necesaria para razones de compatibilidad atrasadas. En la mayoría de los casos de uso, los procesos que utilizan Landlock `handle` una amplia gama o todos los derechos de acceso que conocen en el tiempo de construcción (y que han probado con un núcleo que los apoyó a todos).

: `quiet_access_fs` y `quiet_access_net` son mascaras de acciones para las cuales una negación por esta capa no activará un registro si el objeto correspondiente (o sus hijos, para reglas del sistema de archivos) está marcado con el bit "quiet" a través de `LANDLOCK_ADD_RULE_QUIET`, incluso si la tala de registro se llevaría a cabo normalmente por `landlock_restrict_self(2)` indicadores. `quiet_scoped` es similar, excepto que no requiere marcar objetos tan tranquilos (si el reglamento se crea con cualquier bits fijados en `quiet_scoped`, entonces la negación de tales recursos de alcance no activará ningún registro). Estos campos 3 están disponibles desde Landlock `ABI` versión 10 (ver indicador de regla silenciosa en `landlock(7)`).

: `quiet_access_fs`, `quiet_access_net` y `quiet_scoped` deben ser subconjuntos de `handled_access_fs`, `handled_access_net` y `scoped` respectivamente.

: Esta estructura puede crecer en futuras versiones de Landlock.

`size` debe ser especificado como `sizeof(struct landlock_ruleset_attr)` por razones de compatibilidad.

`flags` debe ser 0 si `attr` es utilizado. De lo contrario, `flags` se puede configurar a:

`LANDLOCK_CREATE_RULESET_VERSION`

: Devuelve la versión más alta de Landlock `ABI` (a partir de 1). Esta versión puede utilizarse para un enfoque de seguridad de mejor esfuerzo, que se alienta cuando el espacio de usuario no se fija en una versión específica del kernel.

: A menos que se note otra cosa, todas las características documentadas en estas páginas manuales están disponibles con la versión 1.

`LANDLOCK_CREATE_RULESET_ERRATA`

: Regrese un bitmask de problemas fijos para la versión actual Landlock `ABI`. Si el bit N está fijado (es decir, `errata & (1 << (N - 1))`), entonces erratum N se ha fijado en el núcleo de ejecución.

: Además de las versiones `ABI`, las pistas de los mecanismos errata de Landlock fijan para problemas que pueden afectar la compatibilidad atrasada o requieren conciencia del espacio de usuario.

: Sólo comprobar errata si su aplicación se basa específicamente en el comportamiento que cambió debido a la solución.

: La lista completa de errata Landlock está disponible en <`https://docs.kernel.org/userspace-api/landlock.html#landlock-errata` título.

: Esta indicador está disponible en todas las versiones de Linux donde se han fijado los erratas Landlock. Esto incluye específicamente todas las versiones más recientes de bugfix de núcleos estables donde se admite Landlock.

Si `LANDLOCK_CREATE_RULESET_VERSION` o `LANDLOCK_CREATE_RULESET_ERRATA` está establecido, entonces `attr` debe ser `NULL` y `size` debe ser 0.

## Valor de retorno

En caso de éxito, `landlock_create_ruleset()` devuelve un nuevo descriptor de ficheros Landlock ruleset, una versión Landlock `ABI`, o un bitmask de Landlock errata, según `flags`.

En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`landlock_create_ruleset()` puede fallar por las siguientes razones:

`E2BIG`

: `size` es demasiado grande.

`EFAULT`

: `attr` no era una dirección válida.

`EINVAL`

: Desconocido `flags`, o acceso desconocido, o alcance desconocido, o demasiado pequeño `size`.

`EINVAL`

: Non-`NULL` `attr` o non-zero `size` en combinación con `LANDLOCK_CREATE_RULESET_VERSION` o `LANDLOCK_CREATE_RULESET_ERRATA`.

`EINVAL`

: `quiet_access_fs`, `quiet_access_net`, o `quiet_scoped` no es un subconjunto del correspondiente `handled_access_fs`, `handled_access_net`, o `scoped`.

`ENOMSG`

: Los accesos vacíos (es decir, `attr` no especifican ningún derecho de acceso a restringir).

`EOPNOTSUPP`

: El bloqueo de tierra es compatible con el núcleo pero está deshabilitado en el momento de arranque.

## Estándares

Linux.

## Historia

Linux 5.13.

## Ejemplos

Vea `landlock(7)`.

## Véase también

`landlock_add_rule(2)`, `landlock_restrict_self(2)`, `landlock(7)`
