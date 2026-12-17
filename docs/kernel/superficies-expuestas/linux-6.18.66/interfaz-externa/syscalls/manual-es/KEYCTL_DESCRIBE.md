# KEYCTL_DESCRIBE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_DESCRIBE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_DESCRIBE.2const`; SHA-256 `6d00721de46caa4ca99c2d01563d8c0fd5b91b93bc8e7e7c8987a072b5c79d5e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_DESCRIBE` - describir una clave

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(size_t size;
             SYS_keyctl, KEYCTL_DESCRIBE, key_serial_t key,
             char desc[_Nullable size], size_t size);
```

## Descripción

Obtenga una cadena que describa los atributos de una clave especificada.

La identificación de la clave que se describe se especifica en `key`. La cadena descriptiva se devuelve en el búfer apuntado por `desc`; `size` especifica el tamaño de ese búfer en bytes.

La clave debe conceder el permiso de llamada `view`.

La cadena devuelta está nula-terminada y contiene la siguiente información sobre la clave:

`type`;`uid`;`gid`;`perm`;`description`

En lo anterior, `type` y `description` son cadenas, `uid` y `gid` son cadenas decimales, y `perm` es una máscara de permisos hexadecimal. La cadena descriptiva está escrita con el siguiente formato:

```
%s;%d;%d;%08x;%s
```

Nota: la intención es que la cadena descriptiva debe ser extensible en futuras versiones del núcleo. En particular, el campo `description` no contiene semicolones; debe ser analizado por trabajar hacia atrás desde el extremo de la cadena para encontrar el último semicollón. Esto permite que futuros campos delimitados por semicolon se inserten en la cadena descriptiva en el futuro.

Escribir al búfer se intenta solamente cuando `desc` no es-`NULL` y el tamaño de búfer especificado es lo suficientemente grande para aceptar la cadena descriptiva (incluyendo el byte null terminante). Para determinar si el tamaño de búfer era demasiado pequeño, compruebe para ver si el valor de retorno de la operación es mayor que `size`.

## Valor de retorno

En cuanto al éxito, el tamaño de la descripción (incluyendo el byte null terminante), independientemente del tamaño de la búfer proporcionada.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_describe(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_describe(3)`, `keyctl_describe_alloc(3)`
