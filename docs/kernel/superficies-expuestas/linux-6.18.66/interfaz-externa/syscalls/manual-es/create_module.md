# create_module(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/create_module.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Free Software Foundation, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/create_module.2`; SHA-256 `4a02d96e546dd9d4bfb111ce8e0582b4d463d578986be5eb313c07abf6325074`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`create_module` - crear una entrada de módulo cargable

## Sinopsis

```
#include <linux/module.h>
```

```
[[deprecated]] caddr_t create_module(const char *name, size_t size);
```

## Descripción

`Note`: Esta llamada al sistema está presente sólo antes de Linux 2.6.

`create_module()` intenta crear una entrada de módulos cargables y reservar la memoria del núcleo que será necesaria para mantener el módulo. Esta llamada al sistema requiere privilegio.

## Valor de retorno

En caso de éxito, devuelve la dirección del kernel en la que residirá el módulo. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EEXIST`

: Ya existe un módulo con ese nombre.

`EFAULT`

: `name` está fuera del espacio de dirección accesible del programa.

`EINVAL`

: El tamaño solicitado es demasiado pequeño incluso para la información de encabezado del módulo.

`ENOMEM`

: El núcleo no pudo asignar un bloque contiguo de memoria lo suficientemente grande para el módulo.

`ENOSYS`

: `create_module()` no es compatible en esta versión del kernel (por ejemplo, Linux 2.6 o posterior).

`EPERM`

: El callador no fue privilegiado (no tenía la capacidad `CAP_SYS_MODULE`).

## Estándares

Linux.

## Historia

Retirado en Linux 2.6.

Esta llamada obsoleta del sistema no es compatible con glibc. No se proporciona ninguna declaración en cabeceras glibc, pero, a través de un quirk de historia, versiones glibc antes glibc 2.23 exportó un `ABI` para esta llamada al sistema. Por lo tanto, para utilizar esta llamada al sistema, fue suficiente para declarar manualmente la interfaz en su código; alternativamente, usted podría invocar la llamada al sistema utilizando `syscall(2)`.

## Véase también

`delete_module(2)`, `init_module(2)`, `query_module(2)`
