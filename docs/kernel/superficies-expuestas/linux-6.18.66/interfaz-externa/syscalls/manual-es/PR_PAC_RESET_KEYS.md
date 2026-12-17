# PR_PAC_RESET_KEYS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_PAC_RESET_KEYS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_PAC_RESET_KEYS.2const`; SHA-256 `0c3b3c45768c4a941074a4b84b727387987d0b5be3f78abe624f3258257bd346`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_PAC_RESET_KEYS` - restablecer las teclas de autenticación puntero del hilo invocante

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

Reinicie las claves de autenticación puntero del hilo a valores aleatorios frescos generados por el núcleo.

El conjunto de llaves para ser reajustado es especificado por `keys`, que debe ser un OR lógico de cero o más de los siguientes:

`PR_PAC_APIAKEY`

: clave de autenticación de instrucciones A

`PR_PAC_APIBKEY`

: clave de autenticación de instrucciones B

`PR_PAC_APDAKEY`

: clave de autenticación de datos A

`PR_PAC_APDBKEY`

: clave de autenticación de datos B

`PR_PAC_APGAKEY`

: autenticación genérica “A” clave.

: (Sí, amigos, realmente no hay una clave B genérica.)

Como caso especial, si `keys` es cero, todas las teclas se restablecen. Como las nuevas teclas se pueden añadir en el futuro, esta es la forma recomendada para limpiar completamente las teclas existentes al establecer un contexto de ejecución limpia.

No es necesario utilizar `PR_PAC_RESET_KEYS` en preparación para llamar a `execve(2)`, ya que `execve(2)` reinicie todas las teclas de autenticación puntero.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `keys` contiene bits de conjunto que son inválidos o no soportados en esta plataforma.

## Estándares

Linux. arm64 solamente.

## Historia

Linux 5.0 (arm64).

## Advertencias

Debido a que el compilador o entorno de tiempo de ejecución puede estar utilizando algunas o todas las teclas, un exitoso `PR_PAC_RESET_KEYS` puede chocar el proceso invocante. Las condiciones para utilizarlo son seguras y dependientes del sistema. No lo use a menos que sepa lo que está haciendo.

## Véase también

`prctl(2)`

Para más información, consulte el archivo fuente del núcleo `Documentation/arch/arm64/pointer-authentication.rst`.
