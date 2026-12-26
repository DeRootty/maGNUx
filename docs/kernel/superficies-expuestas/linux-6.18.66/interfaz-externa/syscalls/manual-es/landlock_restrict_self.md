# landlock_restrict_self(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/landlock_restrict_self.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-027.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2017-2020, Mickaël Salaün <mic@digikod.net>; Copyright 2019-2020, ANSSI; Copyright 2021, Microsoft Corp.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/landlock_restrict_self.2`; SHA-256 `d2e79b7b112c84b1617839efc7c733abe7d1a21a1815a89e7445ce3658d5ec2e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`landlock_restrict_self` — aplicar un conjunto de reglas de Landlock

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

Una vez añadidas las reglas deseadas a un conjunto de reglas de Landlock, la llamada al sistema `landlock_restrict_self()` aplica ese conjunto al hilo que la invoca. Véase `landlock(7)` para una visión general.

Un hilo puede estar sujeto a varios conjuntos de reglas que se combinan para formar su dominio de Landlock. Puede imaginarse como una pila de conjuntos de reglas, aunque la implementación es más eficiente. El dominio solo puede actualizarse de manera que las restricciones de cada conjunto incorporado, tanto antes como en el futuro, se apliquen durante toda la vida del hilo y de sus futuros hijos.

Así se pueden aplicar gradualmente políticas de control de acceso a medida mediante conjuntos independientes de distintos orígenes, como la configuración del sistema de inicio, la política de sesión del usuario o la política integrada en la aplicación. Para la mayoría de las aplicaciones debería bastar una llamada a `landlock_restrict_self()`. Dado el límite de conjuntos que se pueden combinar, conviene evitar un número arbitrario de llamadas. Se recomienda construir un único conjunto a medida mediante varias llamadas a `landlock_add_rule(2)`.

Para aplicar un conjunto de reglas, el hilo debe tener la capacidad `CAP_SYS_ADMIN` en su espacio de nombres de usuario o tener ya activado el bit `no_new_privs`. Como en `seccomp(2)`, esto evita que procesos sin privilegios alteren el comportamiento de procesos hijos privilegiados, por ejemplo cuando se ejecutan binarios con el bit set-user-ID. Si ningún antecesor del hilo ha activado ese bit de `no_new_privs`, el hilo debe efectuar la llamada siguiente.

```
prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
    
```

`ruleset_fd` es el descriptor de un conjunto de reglas de Landlock obtenido mediante `landlock_create_ruleset(2)`. Las reglas se incorporan al conjunto mediante sucesivas llamadas a `landlock_add_rule(2)` hasta completarlo.

De forma predeterminada, el subsistema de auditoría registra las denegaciones de acceso que se originan en programas que se aíslan a sí mismos. Suelen indicar comportamientos inesperados, como fallos o intentos de explotación. Para evitar un volumen excesivo de registros, se omiten de forma predeterminada las denegaciones impuestas por un dominio que no creó el programa que solicitó el acceso. Se espera que los programas conozcan su propio comportamiento, aunque quizá desconozcan el de otros programas. Esta configuración es adecuada para la mayoría de los programas que se aíslan a sí mismos.

Los indicadores siguientes permiten modificar el registro en casos concretos. Los dos primeros se aplican al dominio de Landlock recién creado.

- `LANDLOCK_RESTRICT_SELF_LOG_SAME_EXEC_OFF` (desde la versión 7 de la ABI de Landlock). Desactiva el registro de accesos denegados al hilo que crea el dominio y a sus hijos mientras sigan ejecutando el mismo código ejecutable, sin una llamada intermedia a `execve(2)`. Está pensado para programas que ejecutan código desconocido sin invocar `execve(2)`, como los intérpretes de scripts. Los programas que solo se aíslan a sí mismos deberían dejar este indicador desactivado para que los usuarios puedan detectar intentos de acceso no autorizado en los registros del sistema.
- `LANDLOCK_RESTRICT_SELF_LOG_NEW_EXEC_ON` (desde la versión 7 de la ABI de Landlock). Activa el registro de accesos denegados tras una llamada a `execve(2)`. Permite observar los intentos de acceso no autorizado de los nuevos programas ejecutados dentro del dominio creado. Solo se recomienda si se espera que todos los posibles ejecutables del dominio respeten las restricciones de acceso. Un exceso de entradas de auditoría podría dificultar la detección de sucesos críticos.
- `LANDLOCK_RESTRICT_SELF_LOG_SUBDOMAINS_OFF` (desde la versión 7 de la ABI de Landlock). Desactiva el registro de accesos denegados que se originen en dominios anidados creados por quien llama o por sus descendientes. Para evitar que se oculten sucesos de seguridad importantes, conviene configurarlo en tiempo de ejecución y evitar fijarlo en el código. Es útil para entornos de ejecución de contenedores y herramientas de aislamiento que inician programas que, a su vez, crean dominios de Landlock y podrían generar demasiados registros. A diferencia de `LANDLOCK_RESTRICT_SELF_LOG_SAME_EXEC_OFF`, solo afecta a los futuros dominios anidados y deja intacto el que se está creando. Con `ruleset_fd` igual a -1 permite silenciar los registros de subdominios sin crear un dominio.

El siguiente indicador permite aplicar políticas en procesos con varios hilos.

- `LANDLOCK_RESTRICT_SELF_TSYNC` (desde la versión 8 de la ABI de Landlock). Aplica de forma atómica la nueva configuración de Landlock a todos los hilos del proceso actual, incluidos el dominio y la configuración del registro. Sustituye la configuración de los demás hilos con independencia de los dominios y ajustes de registro que tuvieran antes. Si el hilo que llama tiene activado `no_new_privs`, la operación también lo activa en los demás hilos.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `E2BIG`. El hilo que llama ha alcanzado el número máximo de conjuntos de reglas que se pueden combinar. El límite actual es 64.
- `EBADF`. `ruleset_fd` no es un descriptor de archivo del hilo actual.
- `EBADFD`. `ruleset_fd` no es un descriptor de un conjunto de reglas.
- `EINVAL`. El valor de `flags` no es válido.
- `EOPNOTSUPP`. El núcleo admite Landlock, pero se desactivó durante el arranque.
- `EPERM`. Según la enumeración del original, `ruleset_fd` carece de acceso de lectura al conjunto de reglas subyacente, el hilo que llama no tiene activado `no_new_privs` o carece de `CAP_SYS_ADMIN` en su espacio de nombres de usuario.

## Estándares

Linux.

## Historia

Linux 5.13.

## Ejemplos

Véase `landlock(7)`.

## Véase también

`landlock_create_ruleset(2)`, `landlock_add_rule(2)`, `landlock(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
