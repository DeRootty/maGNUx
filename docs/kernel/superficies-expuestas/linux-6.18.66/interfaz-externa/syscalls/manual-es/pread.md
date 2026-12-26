# pread(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pread.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1999, Joseph Samuel Myers <jsm28@cam.ac.uk>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/pread.2`; SHA-256 `cb2cb82d7d9841b58385a9f0f1e15055b74fe6561d6871a3bee701177c7a5352`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`pread, pwrite` - leer o escribir mediante un descriptor de archivo en un desplazamiento determinado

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

Requisitos de macros de prueba de características para glibc (ver `feature_test_macros(7)`):

`pread()`, `pwrite()`:

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L
```

## Descripción

`pread()` lee hasta `count` bytes del descriptor `fd` en el desplazamiento `offset` (desde el inicio del archivo), depositándolos en el búfer que comienza en `buf`. No modifica el desplazamiento del archivo.

`pwrite()` escribe hasta `count` bytes del búfer que comienza en `buf` en el descriptor `fd`, en el desplazamiento `offset`. No modifica el desplazamiento del archivo.

El archivo al que hace referencia `fd` debe admitir el reposicionamiento.

## Valor de retorno

En caso de éxito, `pread()` devuelve el número de bytes leídos (un retorno de cero indica el final del archivo) y `pwrite()` devuelve el número de bytes escritos.

Obsérvese que una llamada exitosa puede transferir menos bytes de los solicitados sin que ello constituya un error (ver `read(2)` y `write(2)`).

En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`pread()` puede fallar y establecer `errno` a cualquier error especificado para `read(2)` o `lseek(2)`. `pwrite()` puede fallar y establecer `errno` a cualquier error especificado para `write(2)` o `lseek(2)`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

Se agregó en Linux 2.1.60; las entradas en la tabla de llamadas al sistema i386 se agregaron en Linux 2.1.69. El soporte de la biblioteca C (incluyendo la emulación utilizando `lseek(2)` en núcleos antiguos sin las llamadas al sistema) se agregó en glibc 2.1.

### Diferencias entre la biblioteca C y el kernel

En Linux, las llamadas al sistema subyacente se renombraron en Linux 2.6: `pread()` se convirtió en `pread64()`, y `pwrite()` se convirtió en `pwrite64()`. Los números de llamada al sistema se mantuvieron iguales. Las funciones envoltorio `pread()` y `pwrite()` de glibc gestionan este cambio de forma transparente.

En algunas arquitecturas de 32 bits difiere la firma de invocación de estas llamadas al sistema, por las razones descritas en `syscall(2)`.

## Notas

Las llamadas `pread()` y `pwrite()` son especialmente útiles en aplicaciones multihilo. Permiten que varios hilos realicen E/S mediante el mismo descriptor sin verse afectados por cambios del desplazamiento de archivo realizados por otros hilos.

## Fallos

`POSIX` requiere que abrir un archivo con el indicador `O_APPEND` no tenga ningún efecto en la ubicación en la que `pwrite()` escribe datos. Sin embargo, en Linux, si se abre un archivo con `O_APPEND`, `pwrite()` anexa datos al final del archivo, independientemente del valor de `offset`.

## Véase también

`lseek(2)`, `read(2)`, `readv(2)`, `write(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
