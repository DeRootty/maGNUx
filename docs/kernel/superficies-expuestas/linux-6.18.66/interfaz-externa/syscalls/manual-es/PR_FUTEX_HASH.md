# PR_FUTEX_HASH(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_FUTEX_HASH.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_FUTEX_HASH.2const`; SHA-256 `09841a3e0b2738097978a455499bd15172c44a713244dc081cff71635aa65bc2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_FUTEX_HASH` - configurar el privado futex hash

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_FUTEX_HASH, unsigned long op, ...);
```

## Descripción

Configurar los atributos para el hash subyacente utilizado por la familia de operaciones `futex(2)`. El kernel de Linux utiliza un hash para distribuir las solicitudes `futex(2)` no relacionadas a diferentes estructuras de datos para reducir la contención de bloqueo. Las solicitudes no relacionadas son solicitudes que no están relacionadas entre sí porque usan una palabra diferente futex. La estructura de datos mantiene la representación en el canal de la operación y mantiene un seguimiento de los usuarios actuales que están despiertos y espera. El tamaño del hash global se determina en el momento de arranque y se basa en el número de CPU en el sistema. Debido a la colisión de hash, dos solicitudes no relacionadas `futex(2)` pueden compartir el mismo cubo de hash. Esto a su vez puede conducir a demoras de la operación `futex(2)` debido a la contención de bloqueo al acceder a la estructura de datos. Estos retrasos pueden ser problemáticos en un sistema en tiempo real ya que los procesos aleatorios pueden compartir en él

Linux 6.17 implementa un hash privado de todo el proceso que es utilizado por todas las operaciones `futex(2)` que especifican la opción `FUTEX_PRIVATE_FLAG` como parte de la operación. Sin ninguna configuración el kernel asignará 16 hash ranuras una vez que se haya creado el primer hilo. Si el proceso continúa creando hilos, el kernel tratará de redimensionar el hash privado basado en el número de hilos y CPU disponibles en el sistema.

El usuario puede configurar el tamaño del hash privado que también deshabilitará el tamaño automático proporcionado por el núcleo.

El valor en `op` es una de las opciones a continuación.

`PR_FUTEX_HASH_GET_SLOTS`

`PR_FUTEX_HASH_SET_SLOTS`

## Valor de retorno

En caso de éxito, estas llamadas devuelven un valor no negativo. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Estándares

Linux.

## Historia

Linux 6.17.

## Véase también

`prctl(2)`, `futex(2)`, `PR_FUTEX_HASH_GET_SLOTS(2const)`, `PR_FUTEX_HASH_SET_SLOTS(2const)`
