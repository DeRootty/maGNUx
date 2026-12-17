# nice(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/nice.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/nice.2`; SHA-256 `cff0cd7bd37c5b4d2118f502eb248ff120f996b4622bdb3d4790895a89260498`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`nice` - prioridad del proceso de cambio

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int nice(int inc);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`nice()`:

```


    _XOPEN_SOURCE

        || /* Since glibc 2.19: */ _DEFAULT_SOURCE

        || /* glibc <= 2.19: */ _BSD_SOURCE || _SVID_SOURCE
```

## Descripción

`nice()` añade `inc` al buen valor para el hilo invocante. (Un valor más alto agradable significa una prioridad menor.)

La gama del valor agradable es +19 (bajo prioridad) a -20 (alta prioridad). Los intentos de establecer un buen valor fuera de la gama se sujetan a la gama.

Tradicionalmente, sólo un proceso privilegiado podría reducir el buen valor (es decir, establecer una prioridad más alta). Sin embargo, puesto que Linux 2.6.12, un proceso no privilegiado puede disminuir el buen valor de un proceso objetivo que tiene un límite adecuado `RLIMIT_NICE` suave; ver `getrlimit(2)` para detalles.

## Valor de retorno

En caso de éxito, se devuelve el nuevo valor agradable (pero véase `VERSIONS` abajo). En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

Una llamada exitosa puede devolver legítimamente -1. Para detectar un error, establecer `errno` a 0 antes de la llamada, y comprobar si no es cero después de `nice()` devuelve -1.

## Errores

`EPERM`

: El proceso de convocatoria intentó aumentar su prioridad al suministrar un `inc` negativo pero tiene privilegios insuficientes. Bajo Linux, se requiere la capacidad `CAP_SYS_NICE`. (Pero vea la discusión del límite de recursos `RLIMIT_NICE` en `setrlimit(2)`.)

## Versiones

### Diferencias de biblioteca/canal C

`POSIX.1` especifica que `nice()` debe devolver el nuevo valor agradable. Sin embargo, la llamada sistema Linux crudo devuelve 0 en éxito. Asimismo, la función de envoltura `nice()` proporcionada en glibc 2.2.3 y devoluciones anteriores 0 en éxito.

Desde glibc 2.2.4, la función `nice()` wrapper proporcionada por glibc proporciona conformidad a `POSIX.1` llamando a `getpriority(2)` para obtener el nuevo valor agradable, que luego se devuelve al callador.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.3BSD.

## Notas

Para más detalles sobre el buen valor, consulte `sched(7)`.

`Note`: la adición de la función "autogrupo" en Linux 2.6.38 significa que el valor agradable ya no tiene su efecto tradicional en muchas circunstancias. Para más detalles, consulte `sched(7)`.

## Véase también

`nice(1)`, `renice(1)`, `fork(2)`, `getpriority(2)`, `getrlimit(2)`, `setpriority(2)`, `capabilities(7)`, `sched(7)`
