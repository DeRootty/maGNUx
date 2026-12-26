# F_GET_RW_HINT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GET_RW_HINT.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-021.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GET_RW_HINT.2const`; SHA-256 `8162a71e80c0b0ab8f7cdc5a2d506fa31a9aede142caaa0927b059918fb64ccf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`F_GET_RW_HINT, F_SET_RW_HINT, F_GET_FILE_RW_HINT, F_SET_FILE_RW_HINT` - consultar o establecer indicaciones de lectura y escritura de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>
```

```
int fcntl(int fd, F_GET_RW_HINT, uint64_t *arg);
int fcntl(int fd, F_SET_RW_HINT, uint64_t *arg);
int fcntl(int fd, F_GET_FILE_RW_HINT, uint64_t *arg);
int fcntl(int fd, F_GET_FILE_RW_HINT, uint64_t *arg);
```

## Descripción

Las indicaciones de duración de las escrituras permiten informar al núcleo de la duración relativa prevista de los datos escritos en un inodo determinado o a través de una descripción de archivo abierto concreta (véase `open(2)`). Aquí, la duración de una escritura es el tiempo que se espera que los datos permanezcan en el soporte antes de que se sobrescriban o se borren.

Una aplicación puede emplear los valores siguientes para separar las escrituras en clases. Así, varios usuarios o aplicaciones que comparten un sistema de almacenamiento pueden agrupar sus patrones de E/S de forma coherente. Estos indicadores no imponen un comportamiento funcional concreto. Las distintas clases de E/S pueden utilizar las indicaciones de duración de cualquier manera, siempre que su uso sea coherente.

Al descriptor de archivo `fd` se le pueden aplicar las siguientes operaciones.

- `F_GET_RW_HINT` devuelve la indicación de lectura y escritura asociada al inodo subyacente al que hace referencia `fd`.
- `F_SET_RW_HINT` establece la indicación de lectura y escritura de ese inodo. Persiste hasta que se modifique explícitamente o se desmonte el sistema de archivos subyacente.
- `F_GET_FILE_RW_HINT` devuelve la indicación de lectura y escritura asociada a la descripción de archivo abierto a la que hace referencia `fd`.
- `F_SET_FILE_RW_HINT` establece la indicación de lectura y escritura de esa descripción de archivo abierto.

Si la descripción de archivo abierto carece de indicación propia, deberá utilizar el valor asignado al inodo, si lo hay.

Se admiten las siguientes indicaciones de lectura y escritura.

- `RWH_WRITE_LIFE_NOT_SET`. No se ha establecido ninguna indicación específica. Es el valor predeterminado.
- `RWH_WRITE_LIFE_NONE`. No se asocia una duración de escritura concreta a este archivo o inodo.

Para los datos escritos en este inodo o a través de esta descripción de archivo abierto se aplican las siguientes previsiones.

- `RWH_WRITE_LIFE_SHORT`. Se espera una duración corta.
- `RWH_WRITE_LIFE_MEDIUM`. Se espera una duración superior a la de los datos escritos con `RWH_WRITE_LIFE_SHORT`.
- `RWH_WRITE_LIFE_LONG`. Se espera una duración superior a la de los datos escritos con `RWH_WRITE_LIFE_MEDIUM`.
- `RWH_WRITE_LIFE_EXTREME`. Se espera una duración superior a la de los datos escritos con `RWH_WRITE_LIFE_LONG`.

Todas las indicaciones específicas de escritura son relativas entre sí. No debería atribuirse un significado absoluto a ninguna de ellas.

> Nota editorial. La sinopsis original repite `F_GET_FILE_RW_HINT` en la cuarta línea. Se conserva esa repetición. El nombre y la descripción también incluyen `F_SET_FILE_RW_HINT`.

## Valor de retorno

Cero.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Vea `fcntl(2)`.

## Estándares

Linux.

## Historia

Linux 4.13.

## Véase también

`fcntl(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
