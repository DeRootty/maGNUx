# PR_SET_SPECULATION_CTRL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_SPECULATION_CTRL.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-022.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2018, Konrad Rzeszutek Wilk <konrad.wilk@oracle.com>; Copyright 2018, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_SPECULATION_CTRL.2const`; SHA-256 `65726947db53df39d1f68e59c4009b393c202dad3faf0c6a8787e9873f3f803f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_SPECULATION_CTRL` — establecer el estado de una característica problemática de ejecución especulativa para el hilo invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_SPECULATION_CTRL, long misfeature, long val, 0L, 0L);
```

## Descripción

Establece el estado de la característica problemática de ejecución especulativa indicada en `misfeature`. Estos ajustes son atributos de cada hilo.

Actualmente, `misfeature` debe tener uno de los siguientes valores.

- `PR_SPEC_STORE_BYPASS`. Controla la omisión especulativa de operaciones de almacenamiento (speculative store bypass).
- `PR_SPEC_INDIRECT_BRANCH` (desde Linux 4.20). Controla la especulación sobre saltos indirectos.

El argumento `val` proporciona uno de los siguientes valores de control.

- `PR_SPEC_ENABLE`. Activa la característica de ejecución especulativa y desactiva la mitigación.
- `PR_SPEC_DISABLE`. Desactiva la característica de ejecución especulativa y activa la mitigación.
- `PR_SPEC_FORCE_DISABLE`. Tiene el mismo efecto que `PR_SPEC_DISABLE`, pero es irreversible.
- `PR_SPEC_DISABLE_NOEXEC` (desde Linux 5.1). Tiene el mismo efecto que `PR_SPEC_DISABLE`, pero el estado se borra al ejecutar `execve(2)`. Actualmente solo se admite para `PR_SPEC_STORE_BYPASS`.

El parámetro de arranque `spec_store_bypass_disable` también permite controlar la característica de ejecución especulativa. Puede imponer una política de solo lectura que hará que la llamada a `prctl()` falle con `ENXIO`. Para más información, véase `Documentation/admin-guide/kernel-parameters.rst` en el árbol de fuentes del núcleo.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `ENODEV`. El núcleo o la CPU no admite la característica de ejecución especulativa solicitada mediante `misfeature`.
- `ENXIO`. No es posible controlar la característica seleccionada. Véanse en `PR_GET_SPECULATION_CTRL` los campos de bits que permiten determinar qué opción está disponible.
- `EPERM`. Se desactivó la especulación con `PR_SPEC_FORCE_DISABLE` y el invocante intentó volver a activarla.
- `ERANGE`. El valor de `misfeature` no es válido.

## Estándares

Linux.

## Historia

Linux 4.17.

## Véase también

`prctl(2)`, `PR_GET_SPECULATION_CTRL(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
