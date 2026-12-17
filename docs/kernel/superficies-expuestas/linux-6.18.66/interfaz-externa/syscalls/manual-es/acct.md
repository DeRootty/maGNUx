# acct(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/acct.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/acct.2`; SHA-256 `e69f42255baa748e6684d7bb770e831010abf488d1266b29213d47d697112ab8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`acct` - conmutar la contabilidad del proceso encendido o apagado

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int acct(const char *_Nullable path);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`acct()`:

```


    Since glibc 2.21:

        _DEFAULT_SOURCE

    In glibc 2.19 and 2.20:

        _DEFAULT_SOURCE || (_XOPEN_SOURCE && _XOPEN_SOURCE < 500)

    Up to and including glibc 2.19:

        _BSD_SOURCE || (_XOPEN_SOURCE && _XOPEN_SOURCE < 500)
```

## Descripción

La llamada al sistema `acct()` permite o deshabilita la contabilidad de procesos. Si se llama con el nombre de ruta de un archivo existente como su argumento, se activa la contabilidad, y los registros de cada proceso de terminación se adjuntan al archivo como se termina. Un argumento de `NULL` causa que la contabilidad sea apagada.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Se niega el permiso de escritura para el archivo especificado, o se deniega el permiso de búsqueda para uno de los directorios en la ruta prefijo de `path` (ver también `path_resolution(7)`), o `path` no es un archivo regular.

`EFAULT`

: `path` puntos fuera de su espacio de dirección accesible.

`EIO`

: Error escribiendo al archivo `path`.

`EISDIR`

: `path` es un directorio.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos para resolver `path`.

`ENAMETOOLONG`

: `path` era demasiado largo.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENOENT`

: El `path` especificado no existe.

`ENOMEM`

: Fuera de memoria.

`ENOSYS`

: `BSD` no se ha habilitado la contabilidad de procesos cuando se compiló el núcleo del sistema operativo. El parámetro de configuración del kernel controlando esta función es `CONFIG_BSD_PROCESS_ACCT`.

`ENOTDIR`

: Un componente utilizado como directorio en `path` no es en realidad un directorio.

`EPERM`

: El proceso de convocatoria no tiene suficientes privilegios para permitir la contabilidad de procesos. En Linux, se requiere la capacidad `CAP_SYS_PACCT`.

`EROFS`

: `path` se refiere a un archivo en un sistema de archivos sólo lectura.

`EUSERS`

: No hay más estructuras de archivos libres o nos quedamos sin memoria.

## Estándares

Ninguno.

## Historia

SVr4, 4.3BSD.

## Notas

No se produce ninguna contabilidad para programas que se ejecutan cuando se produce un fallo del sistema. En particular, los procesos no de determinación nunca se contabilizan.

La estructura de los registros escritos al fichero contable se describe en `acct(5)`.

## Véase también

`acct(5)`
