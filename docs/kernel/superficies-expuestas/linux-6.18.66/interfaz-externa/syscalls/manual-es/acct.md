# acct(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/acct.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-026.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/acct.2`; SHA-256 `e69f42255baa748e6684d7bb770e831010abf488d1266b29213d47d697112ab8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`acct` — activar o desactivar la contabilidad de procesos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int acct(const char *_Nullable path);
```

Macros de prueba de características requeridas por glibc (véase `feature_test_macros(7)`):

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

La llamada al sistema `acct()` activa o desactiva la contabilidad de procesos. Si se le pasa la ruta de un archivo existente, se activa la contabilidad. Cada vez que termina un proceso, se añade su registro al final de ese archivo. Si se pasa `NULL`, se desactiva la contabilidad.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EACCES`. Se denegó el permiso de escritura en el archivo, falta el permiso de búsqueda en algún directorio del prefijo de `path` (véase también `path_resolution(7)`) o `path` no designa un archivo regular.
- `EFAULT`. `path` apunta fuera del espacio de direcciones accesible para el proceso.
- `EIO`. Se produjo un error al escribir en el archivo indicado por `path`.
- `EISDIR`. `path` designa un directorio.
- `ELOOP`. Se encontraron demasiados enlaces simbólicos al resolver `path`.
- `ENAMETOOLONG`. La ruta `path` es demasiado larga.
- `ENFILE`. Se alcanzó el límite de archivos abiertos en todo el sistema.
- `ENOENT`. La ruta `path` no existe.
- `ENOMEM`. Se agotó la memoria.
- `ENOSYS`. Al compilar el núcleo se omitió la contabilidad de procesos de BSD. La opción de configuración que controla esta función es `CONFIG_BSD_PROCESS_ACCT`.
- `ENOTDIR`. Un componente de `path` utilizado como directorio no es un directorio.
- `EPERM`. El proceso que llama carece de privilegios para activar la contabilidad de procesos. En Linux se requiere la capacidad `CAP_SYS_PACCT`.
- `EROFS`. `path` designa un archivo de un sistema de archivos de solo lectura.
- `EUSERS`. No quedan estructuras de archivo libres o se ha agotado la memoria.

## Estándares

Ninguno.

## Historia

SVr4, 4.3BSD.

## Notas

Si el sistema falla, no se genera un registro contable para los programas que se estaban ejecutando en ese momento. En particular, los procesos que nunca terminan nunca se contabilizan.

`acct(5)` describe la estructura de los registros que se escriben en el archivo de contabilidad.

## Véase también

`acct(5)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
