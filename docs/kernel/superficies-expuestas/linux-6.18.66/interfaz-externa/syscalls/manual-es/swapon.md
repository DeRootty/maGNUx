# swapon(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/swapon.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/swapon.2`; SHA-256 `2a94b2cbf9c9a76655ac3783de73d31cf0c96f76eec00e1184cb08331f4de957`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`swapon, swapoff` - inicio/stop intercambio a fichero/dispositivo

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

`swapon()` establece la zona de intercambio al dispositivo de archivo o bloque especificado por `path`. `swapoff()` detiene el intercambio al archivo o dispositivo de bloque especificado por `path`.

Si el indicador `SWAP_FLAG_PREFER` se especifica en el argumento `swapon()` `swapflags`, la nueva área de intercambio tendrá una prioridad más alta que la predeterminada. La prioridad se codifica dentro de `swapflags` como:

```
(prio << SWAP_FLAG_PRIO_SHIFT) & SWAP_FLAG_PRIO_MASK
```

Si el indicador `SWAP_FLAG_DISCARD` se especifica en el argumento `swapon()` `swapflags`, las páginas de swap liberadas serán descartadas antes de ser reutilizadas, si el dispositivo swap admite la operación de descarte o de trío. (Esto puede mejorar el rendimiento en algunos dispositivos de estado sólido, pero a menudo no lo hace.) Vea también `NOTES`.

Estas funciones pueden ser utilizadas sólo por un proceso privilegiado (uno con capacidad `CAP_SYS_ADMIN`).

### Prioridad

Cada área de intercambio tiene una prioridad, ya sea alta o baja. La prioridad predeterminada es baja. Dentro de las áreas de baja prioridad, las áreas más nuevas son incluso menor prioridad que las áreas de mayor edad.

Todas las prioridades establecidas con `swapflags` son de alta prioridad, superior a la predeterminada. Pueden tener cualquier valor no negativo elegido por el llamante. Los números superiores significan mayor prioridad.

Las páginas de súbito se asignan de las áreas en orden prioritario, prioridad máxima. En las áreas con diferentes prioridades, se agota una zona de mayor prioridad antes de utilizar una zona de menor prioridad. Si dos o más áreas tienen la misma prioridad, y es la máxima prioridad disponible, las páginas se asignan de forma redonda entre ellas.

En Linux 1.3.6, el núcleo generalmente sigue estas reglas, pero hay excepciones.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBUSY`

: (para `swapon()`) La `path` especificada ya se está utilizando como área de intercambio.

`EINVAL`

: El archivo `path` existe, pero no se refiere a un archivo regular ni a un dispositivo de bloque;

`EINVAL`

: (`swapon()`) La ruta indicada no contiene una firma de intercambio válida o reside en un sistema de archivos en memoria como `tmpfs(5)`.

`EINVAL` (desde Linux 3.4)

: (`swapon()`) Se especificó un valor inválido de indicador en `swapflags`.

`EINVAL`

: (`swapoff()`) `path` no es actualmente una zona de intercambio.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENOENT`

: El archivo `path` no existe.

`ENOMEM`

: El sistema no tiene suficiente memoria para empezar a intercambiar.

`EPERM`

: El callador no tiene la capacidad `CAP_SYS_ADMIN`. Alternativamente, el número máximo de archivos de swap ya están en uso; véase `NOTES` abajo.

## Estándares

Linux.

## Historia

El argumento `swapflags` fue introducido en Linux 1.3.2.

## Notas

La partición o la ruta debe prepararse con `mkswap(8)`.

Hay un límite superior en el número de archivos de swap que pueden ser utilizados, definido por la constante del núcleo `MAX_SWAPFILES`. Antes de Linux 2.4.10, `MAX_SWAPFILES` tiene el valor 8; ya que Linux 2.4.10, tiene el valor 32. Desde Linux 2.6.18, el límite se disminuye 2 (thus 30), desde Linux 5.19, el límite se disminuye 3 (thus: 29) si el núcleo se construye con el `CONFIG_MIGRATION` opción (que reserva dos entradas de tablas de intercambio para las características de migración de página `mbind(2)` y `migrate_pages(2)`). Desde Linux 2.6.32, el límite se reduce aún más 1 si el núcleo está construido con el `CONFIG_MEMORY_FAILURE` Opción. Desde Linux 5.14, el límite se reduce aún más por 4 si el núcleo se construye con la opción `CONFIG_DEVICE_PRIVATE`. Desde Linux 5.19, el límite se disminuye aún más por 1 si el núcleo se construye con la opción `CONFIG_PTE_MARKER`.

Se introdujo el disco de páginas de swap en Linux 2.6.29, y luego se hizo condicional en el indicador `SWAP_FLAG_DISCARD` en Linux 2.6.36, que todavía descarta toda la zona de swap cuando se llama `swapon()`, incluso si ese bit de el indicador no está establecido.

## Véase también

`mkswap(8)`, `swapoff(8)`, `swapon(8)`
