# swapon(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/swapon.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-026.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/swapon.2`; SHA-256 `2a94b2cbf9c9a76655ac3783de73d31cf0c96f76eec00e1184cb08331f4de957`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`swapon`, `swapoff` — activar o desactivar el intercambio en un archivo o dispositivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/swap.h>
```

```
int swapon(const char *path, int swapflags);
int swapoff(const char *path);
```

## Descripción

`swapon()` activa como área de intercambio el archivo o dispositivo de bloques indicado por `path`. `swapoff()` deja de utilizarlo para el intercambio.

Si se incluye `SWAP_FLAG_PREFER` en el argumento `swapflags` de `swapon()`, la nueva área tendrá una prioridad superior a la predeterminada. La prioridad se codifica en `swapflags` mediante la expresión siguiente.

```
(prio << SWAP_FLAG_PRIO_SHIFT) & SWAP_FLAG_PRIO_MASK
```

Si se incluye `SWAP_FLAG_DISCARD` en `swapflags` al llamar a `swapon()` y el dispositivo admite la operación de descarte o TRIM, se descartan las páginas de intercambio liberadas antes de reutilizarlas. Esto puede mejorar el rendimiento de algunas unidades de estado sólido, aunque a menudo no lo mejora. Véanse también las notas.

Solo los procesos privilegiados que tengan la capacidad `CAP_SYS_ADMIN` pueden usar estas funciones.

### Prioridad

Cada área de intercambio tiene prioridad alta o baja. La predeterminada es baja. Entre las áreas de prioridad baja, las más recientes tienen menos prioridad que las antiguas.

Toda prioridad fijada mediante `swapflags` es alta y supera a la predeterminada. El proceso que llama puede elegir cualquier valor no negativo. Cuanto mayor sea el número, mayor será la prioridad.

Las páginas de intercambio se asignan por orden de prioridad decreciente. Se agota el área de mayor prioridad antes de utilizar otra de prioridad inferior. Si dos o más áreas comparten la máxima prioridad disponible, las asignaciones se reparten entre ellas por turnos cíclicos (*round-robin*).

Desde Linux 1.3.6, el núcleo suele seguir estas reglas, aunque hay excepciones.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EBUSY` (`swapon()`). Ya se utiliza `path` como área de intercambio.
- `EINVAL`. La ruta `path` existe, pero no designa un archivo regular ni un dispositivo de bloques.
- `EINVAL` (`swapon()`). La ruta indicada carece de una firma de intercambio válida o reside en un sistema de archivos en memoria como `tmpfs(5)`.
- `EINVAL` (`swapon()`, desde Linux 3.4). Se indicó un valor de indicador no válido en `swapflags`.
- `EINVAL` (`swapoff()`). En este momento `path` no es un área de intercambio.
- `ENFILE`. Se alcanzó el límite de archivos abiertos en todo el sistema.
- `ENOENT`. El archivo indicado por `path` no existe.
- `ENOMEM`. El sistema carece de memoria suficiente para iniciar el intercambio.
- `EPERM`. El proceso que llama carece de la capacidad `CAP_SYS_ADMIN` o ya se utiliza el número máximo de archivos de intercambio. Véanse las notas.

## Estándares

Linux.

## Historia

El argumento `swapflags` fue introducido en Linux 1.3.2.

## Notas

La partición o la ruta debe prepararse con `mkswap(8)`.

La constante del núcleo `MAX_SWAPFILES` limita el número de archivos de intercambio que se pueden utilizar. Su valor era 8 antes de Linux 2.4.10 y es 32 desde esa versión. Las opciones de compilación del núcleo pueden reducir el límite.

- Con `CONFIG_MIGRATION`, la reducción es de 2 desde Linux 2.6.18 (quedan 30) y de 3 desde Linux 5.19 (quedan 29). El original indica que esta opción reserva dos entradas de la tabla de intercambio para la migración de páginas mediante `mbind(2)` y `migrate_pages(2)`.
- Con `CONFIG_MEMORY_FAILURE`, se resta además 1 desde Linux 2.6.32.
- Con `CONFIG_DEVICE_PRIVATE`, se restan además 4 desde Linux 5.14.
- Con `CONFIG_PTE_MARKER`, se resta además 1 desde Linux 5.19.

Linux 2.6.29 introdujo el descarte de páginas de intercambio. En Linux 2.6.36 pasó a depender del indicador `SWAP_FLAG_DISCARD`. Aun así, esa versión descarta toda el área de intercambio al llamar a `swapon()`, incluso si ese bit está desactivado.

## Véase también

`mkswap(8)`, `swapoff(8)`, `swapon(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
