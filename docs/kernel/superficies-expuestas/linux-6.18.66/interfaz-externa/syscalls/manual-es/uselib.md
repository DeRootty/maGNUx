# uselib(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/uselib.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques de código del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/uselib.2`; SHA-256 `51334b1ae7bbba2fb655b55c48e523d58cec5b14dbbcc63ce25bb12902d18784`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`uselib` - cargar una biblioteca compartida

## Sinopsis

```
#include <unistd.h>
```

```
[[deprecated]] int uselib(const char *library);
```

## Descripción

La llamada al sistema `uselib()` permite cargar una biblioteca compartida para que la utilice el proceso invocante. Recibe un nombre de ruta. La dirección de carga se obtiene de la propia biblioteca. La biblioteca puede tener cualquier formato binario reconocido.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Además de todos los códigos de error devueltos por `open(2)` y `mmap(2)`, también se puede devolver lo siguiente:

`EACCES`

: La biblioteca especificada por `library` no tiene permiso de lectura o ejecución, o el invocante carece de permiso de búsqueda para uno de los directorios en el prefijo de ruta. (Ver también `path_resolution(7)`.)

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENOEXEC`

: El archivo especificado por `library` no es ejecutable de un tipo conocido; por ejemplo, no tiene los números mágicos correctos.

## Estándares

Linux.

## Historia

glibc no admite esta llamada obsoleta al sistema. Sus cabeceras no proporcionan ninguna declaración, aunque por una peculiaridad histórica las versiones anteriores a glibc 2.23 exportaban una ABI para ella. Por tanto, para utilizarla bastaba declarar manualmente la interfaz en el código; como alternativa, se podía invocar mediante `syscall(2)`.

En versiones antiguas de libc (anteriores a glibc 2.0), `uselib()` se utilizaba para cargar las bibliotecas compartidas cuyos nombres figuraban en una matriz de nombres del binario.

Desde Linux 3.15, esta llamada al sistema está disponible sólo cuando el kernel está configurado con la opción `CONFIG_USELIB`.

## Véase también

`ar(1)`, `gcc(1)`, `ld(1)`, `ldd(1)`, `mmap(2)`, `open(2)`, `dlopen(3)`, `capabilities(7)`, `ld.so(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
