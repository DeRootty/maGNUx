# landlock_restrict_self(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/landlock_restrict_self.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2017-2020, Mickaël Salaün <mic@digikod.net>; Copyright 2019-2020, ANSSI; Copyright 2021, Microsoft Corp.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/landlock_restrict_self.2`; SHA-256 `d2e79b7b112c84b1617839efc7c733abe7d1a21a1815a89e7445ce3658d5ec2e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`landlock_restrict_self` - Hacer cumplir un reglamento de Landlock

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/landlock.h>  /* Definition of LANDLOCK_* constants */
#include <sys/syscall.h>     /* Definition of SYS_* constants */
```

```
int syscall(SYS_landlock_restrict_self, int ruleset_fd,
            uint32_t flags);
```

## Descripción

Una vez que un reglamento Landlock se pobla con las reglas deseadas, la llamada `landlock_restrict_self()` sistema impone este reglamento sobre el hilo invocante. Ver `landlock(7)` para una visión global.

Un hilo puede ser restringido con múltiples reglas que se componen juntos para formar el dominio Landlock del hilo. Esto puede ser visto como una pila de reglas pero se implementa de una manera más eficiente. Un dominio sólo puede ser actualizado de tal manera que las limitaciones de cada pasado y futuros reglas compuestas restringen el hilo y sus futuros hijos para toda su vida. Es posible entonces aplicar gradualmente políticas de control de acceso ajustadas con múltiples reglas independientes provenientes de diferentes fuentes (por ejemplo, configuración de sistema de entrada, política de sesión de usuario, política de aplicación integrada). Sin embargo, la mayoría de las aplicaciones sólo deben necesitar una llamada a `landlock_restrict_self()` y deben evitar números arbitrarios de tales llamadas debido al límite de reglas compuestas En lugar de ello, se alienta a los desarrolladores a construir un único reglamento personalizado con múltiples llamadas a `landlock_add_rule(2)`.

Para hacer cumplir un reglamento, el callador debe tener la capacidad `CAP_SYS_ADMIN` en su espacio de nombres de usuario, o el hilo debe tener ya el `no_new_privs` bit set. En cuanto a `seccomp(2)`, esto evita escenarios donde los procesos no privilegiados pueden afectar el comportamiento de los niños privilegiados (por ejemplo, debido a binarios set-user-ID). Si ese bit no fue ya establecido por un ancestro de este hilo, el hilo debe hacer

:

```
prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
    
```

`ruleset_fd` es un descriptor de ficheros de las reglas de Landlock obtenido con `landlock_create_ruleset(2)` y totalmente poblado con un conjunto de llamadas a `landlock_add_rule(2)`.

Por defecto, el subsistema de auditoría registra los accesos denegados originados por programas que se aíslan a sí mismos. Tales eventos suelen indicar un comportamiento inesperado, como fallos o intentos de explotación. Sin embargo, para evitar un exceso de registros, las solicitudes de acceso denegadas por un dominio no creado por el programa de origen no se registran por defecto. El motivo es que los programas deberían conocer su propio comportamiento, pero no necesariamente el de otros programas. Esta configuración predeterminada es adecuada para la mayoría de los programas que se aíslan. Para casos específicos, los indicadores siguientes permiten modificar ese comportamiento de registro predeterminado.

Las indicadores `LANDLOCK_RESTRICT_SELF_LOG_SAME_EXEC_OFF` y `LANDLOCK_RESTRICT_SELF_LOG_NEW_EXEC_ON` se aplican al dominio Landlock recién creado.

`LANDLOCK_RESTRICT_SELF_LOG_SAME_EXEC_OFF` (desde Landlock `ABI` version 7)

: Desactiva la tala de accesos negados originados por el hilo creando el dominio Landlock, así como sus hijos, siempre y cuando continúen ejecutando el mismo código ejecutable (es decir, sin una intervención `execve(2)` llamada). Esto se pretende para programas que ejecutan código desconocido sin invocar `execve(2)`, como intérpretes de script. Programas que solo sandbox en sí no deben establecer esta indicador, por lo que los usuarios pueden ser notificados de intentos de acceso no autorizado.

`LANDLOCK_RESTRICT_SELF_LOG_NEW_EXEC_ON` (desde Landlock `ABI` version 7)

: Permite registrar accesos negados después de una llamada `execve(2)`, que ofrezca visibilidad en intentos de acceso no autorizados por programas recién ejecutados dentro del dominio creado Landlock. Esta indicador se recomienda sólo cuando se espera que todos los posibles ejecutables en el dominio cumplan con las restricciones de acceso, ya que las entradas excesivas de registro de auditoría podrían dificultar la identificación de eventos críticos.

`LANDLOCK_RESTRICT_SELF_LOG_SUBDOMAINS_OFF` (desde Landlock `ABI` version 7)

: Desactiva el registro de accesos denegados originados en dominios Landlock anidados y creados por el invocante o sus descendientes. Este indicador debe ajustarse según la configuración en tiempo de ejecución, no codificarse de forma fija, para evitar suprimir eventos de seguridad importantes. Es útil para entornos de ejecución de contenedores o herramientas de aislamiento que pueden lanzar programas que a su vez crean dominios Landlock y que, de otro modo, podrían generar registros excesivos. A diferencia de `LANDLOCK_RESTRICT_SELF_LOG_SAME_EXEC_OFF`, solo afecta a futuros dominios anidados, no al que se está creando. También puede utilizarse con el valor -1 de `ruleset_fd` para silenciar los registros de subdominios sin crear un dominio.

La siguiente indicador apoya la aplicación de las políticas en los procesos multiteleados:

`LANDLOCK_RESTRICT_SELF_TSYNC` (desde Landlock `ABI` version 8)

: Aplica la nueva configuración de Landlock atópicamente a todos los hilos del proceso actual, incluyendo el dominio Landlock y la configuración de registro. Esto anula la configuración de Landlock de los hilos de hermanos, independientemente de los dominios de Landlock previamente establecidos y configuraciones de registro en esos hilos.

: Si el hilo invocante está funcionando con `no_new_privs`, esta operación permite `no_new_privs` en los hilos de hermano también.

## Valor de retorno

En caso de éxito, `landlock_restrict_self()` devuelve 0. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`landlock_restrict_self()` puede fallar por las siguientes razones:

`E2BIG`

: El número máximo de reglas compuestas se alcanza para el hilo invocante. Este límite es actualmente 64.

`EBADF`

: `ruleset_fd` no es un descriptor de archivos para el hilo actual.

`EBADFD`

: `ruleset_fd` no es un descriptor de ficheros descriptor de reglas.

`EINVAL`

: Valor inválido en `flags`.

`EOPNOTSUPP`

: El bloqueo de tierra es compatible con el núcleo pero está deshabilitado en el momento de arranque.

`EPERM`

: `ruleset_fd` no tiene acceso a la línea de reglas subyacentes, o el hilo invocante no está funcionando con `no_new_privs`, o no tiene el `CAP_SYS_ADMIN` en su espacio de nombres de usuario.

## Estándares

Linux.

## Historia

Linux 5.13.

## Ejemplos

Vea `landlock(7)`.

## Véase también

`landlock_create_ruleset(2)`, `landlock_add_rule(2)`, `landlock(7)`
