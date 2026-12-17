# F_GET_RW_HINT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GET_RW_HINT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GET_RW_HINT.2const`; SHA-256 `8162a71e80c0b0ab8f7cdc5a2d506fa31a9aede142caaa0927b059918fb64ccf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`F_GET_RW_HINT, F_SET_RW_HINT, F_GET_FILE_RW_HINT, F_SET_FILE_RW_HINT` - obtener/set file read/write hints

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

Puede usarse indicios de vida para informar al núcleo sobre la vida útil esperada relativa de los escritos en un determinado inodo o a través de una descripción de archivo abierta. (Ver `open(2)` para una explicación de descripciones de archivos abiertos.) En este contexto, el término "escribir vida" significa el tiempo esperado que los datos vivirán en los medios, antes de ser sobrescritos o borrados.

Una aplicación puede utilizar los diferentes valores de insinuación especificados a continuación para separar los escritos en diferentes clases de escritura, de modo que múltiples usuarios o aplicaciones que se ejecutan en un solo back-end de almacenamiento pueden agregar sus patrones de I/O de una manera consistente. Sin embargo, no hay semántica funcional implicada por estas indicadores, y diferentes clases de I/O pueden utilizar los insinuaciones de la vida de escritura de manera arbitraria, siempre que los ins.

Las siguientes operaciones se pueden aplicar al descriptor de archivos, `fd`:

`F_GET_RW_HINT`

: Devuelve el valor de la pista de lectura/escritura asociada al inodo subyacente a que se refiere `fd`.

`F_SET_RW_HINT`

: Establece el valor de la indirecta de lectura/escritura asociado con el inodo subyacente a que se refiere `fd`. Este indicio persiste hasta que se modifique explícitamente o el sistema de archivos subyacente no se monta.

`F_GET_FILE_RW_HINT`

: Devuelve el valor de la pista de lectura/escribir asociada a la descripción de archivo abierta a la que se refiere `fd`.

`F_SET_FILE_RW_HINT`

: Establece el valor de la pista de lectura/escribir asociado con la descripción de archivo abierta a la que se refiere `fd`.

Si no se ha asignado una descripción de archivo abierta una pista de lectura/escritura, entonces utilizará el valor asignado al inodo, si es que hay.

Se admiten las siguientes sugerencias de lectura/escritura:

`RWH_WRITE_LIFE_NOT_SET`

: No se ha establecido ninguna pista específica. Este es el valor predeterminado.

`RWH_WRITE_LIFE_NONE`

: No hay vida específica de escritura está asociada con este archivo o inode.

`RWH_WRITE_LIFE_SHORT`

: Los datos escritos a este inodo o a través de esta descripción de archivo abierto se espera que tengan una vida corta.

`RWH_WRITE_LIFE_MEDIUM`

: Los datos escritos a este inodo o a través de esta descripción de archivo abierto se espera que tengan una vida más larga que los datos escritos con `RWH_WRITE_LIFE_SHORT`.

`RWH_WRITE_LIFE_LONG`

: Los datos escritos a este inodo o a través de esta descripción de archivo abierto se espera que tengan una vida más larga que los datos escritos con `RWH_WRITE_LIFE_MEDIUM`.

`RWH_WRITE_LIFE_EXTREME`

: Los datos escritos a este inodo o a través de esta descripción de archivo abierto se espera que tengan una vida más larga que los datos escritos con `RWH_WRITE_LIFE_LONG`.

Todas las sugerencias específicas de escritura son relativas entre sí, y ningún significado absoluto individual debe ser atribuido a ellos.

## Valor de retorno

Cero.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Vea `fcntl(2)`.

## Estándares

Linux.

## Historia

Linux 4.13.

## Véase también

`fcntl(2)`
