# PR_PAC_RESET_KEYS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_PAC_RESET_KEYS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_PAC_RESET_KEYS.2const`; SHA-256 `0c3b3c45768c4a941074a4b84b727387987d0b5be3f78abe624f3258257bd346`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_PAC_RESET_KEYS` - restablecer las claves de autenticación de punteros (PAC) del hilo invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_PAC_RESET_KEYS, unsigned long keys, 0L, 0L, 0L);
```

## Descripción

Restablece de forma segura las claves de autenticación de punteros del hilo a nuevos valores aleatorios generados por el kernel.

El conjunto de claves a restablecer se especifica mediante `keys`, que debe ser una combinación OR de cero o más de los siguientes indicadores:

`PR_PAC_APIAKEY`

: clave de autenticación de instrucciones A

`PR_PAC_APIBKEY`

: clave de autenticación de instrucciones B

`PR_PAC_APDAKEY`

: clave de autenticación de datos A

`PR_PAC_APDBKEY`

: clave de autenticación de datos B

`PR_PAC_APGAKEY`

: clave de autenticación genérica A.

: (Sí, amigos, realmente no hay una clave B genérica.)

Como caso especial, si `keys` vale cero, se restablecen todas las claves. Puesto que pueden añadirse nuevas claves en el futuro, es la forma recomendada de eliminar por completo las claves existentes al establecer un contexto limpio de ejecución.

No es necesario utilizar `PR_PAC_RESET_KEYS` en preparación para llamar a `execve(2)`, porque `execve(2)` restablece todas las claves de autenticación de punteros.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `keys` contiene bits activados que no son válidos o no se admiten en esta plataforma.

## Estándares

Linux. arm64 solamente.

## Historia

Linux 5.0 (arm64).

## Advertencias

Como el compilador o el entorno de ejecución pueden estar usando algunas o todas las claves, una operación `PR_PAC_RESET_KEYS` que tiene éxito puede provocar la terminación anómala del proceso invocante. Las condiciones para utilizarla de forma segura son complejas y dependen del sistema. No debe usarse sin conocer dichas condiciones.

## Véase también

`prctl(2)`

Para más información, consulte el archivo fuente del núcleo `Documentation/arch/arm64/pointer-authentication.rst`.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
