# pread(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pread.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1999, Joseph Samuel Myers <jsm28@cam.ac.uk>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/pread.2`; SHA-256 `cb2cb82d7d9841b58385a9f0f1e15055b74fe6561d6871a3bee701177c7a5352`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`pread, pwrite` - leer desde o escribir a un descriptor de archivos en un offset dado

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
ssize_t pread(size_t count;
              int fd, void buf[count], size_t count,
              off_t offset);
ssize_t pwrite(size_t count;
              int fd, const void buf[count], size_t count,
              off_t offset);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`pread()`, `pwrite()`:

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L
```

## Descripción

`pread()` lee hasta `count` bytes desde el descriptor de archivos `fd` en offset `offset` (desde el inicio del archivo) al buffer que comienza a `buf`. El desplazamiento del archivo no se cambia.

`pwrite()` escribe hasta `count` bytes desde el buffer comenzando a `buf` al descriptor de archivos `fd` a offset `offset`. El desplazamiento del archivo no se ha cambiado.

El archivo a que se refiere `fd` debe ser capaz de buscar.

## Valor de retorno

En caso de éxito, `pread()` devuelve el número de bytes leídos (un retorno de cero indica el final del archivo) y `pwrite()` devuelve el número de bytes escritos.

Tenga en cuenta que no es un error para una llamada exitosa para transferir menos bytes de lo solicitado (ver `read(2)` y `write(2)`).

En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`pread()` puede fallar y establecer `errno` a cualquier error especificado para `read(2)` o `lseek(2)`. `pwrite()` puede fallar y establecer `errno` a cualquier error especificado para `write(2)` o `lseek(2)`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

Se agregó en Linux 2.1.60; las entradas en la tabla de llamadas al sistema i386 se agregaron en Linux 2.1.69. El soporte de la biblioteca C (incluyendo la emulación utilizando `lseek(2)` en núcleos antiguos sin las llamadas al sistema) se agregó en glibc 2.1.

### Diferencias de biblioteca/canal C

En Linux, las llamadas al sistema subyacente se renombraron en Linux 2.6: `pread()` se convirtió en `pread64()`, y `pwrite()` se convirtió en `pwrite64()`. Los números de llamada al sistema se mantuvieron iguales. Las funciones de glibc `pread()` y `pwrite()` envolvper transparentemente se ocupan del cambio.

En algunas arquitecturas 32-bit, la firma de llamadas para este sistema difiere, por las razones descritas en `syscall(2)`.

## Notas

Las llamadas `pread()` y `pwrite()` son especialmente útiles en aplicaciones multiteleadas. Permiten que varios hilos realicen I/O en el mismo descriptor de archivos sin ser afectados por cambios en el desplazamiento del archivo por otros hilos.

## Fallos

`POSIX` requiere que abrir un archivo con el indicador `O_APPEND` no tenga ningún efecto en la ubicación en la que `pwrite()` escribe datos. Sin embargo, en Linux, si se abre un archivo con `O_APPEND`, `pwrite()` anexa datos al final del archivo, independientemente del valor de `offset`.

## Véase también

`lseek(2)`, `read(2)`, `readv(2)`, `write(2)`
