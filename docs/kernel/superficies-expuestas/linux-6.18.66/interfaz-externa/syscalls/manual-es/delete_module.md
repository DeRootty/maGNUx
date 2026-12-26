# delete_module(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/delete_module.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-032.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2012, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/delete_module.2`; SHA-256 `4599bf70c2527c91e82efba6901d9d18bdb0fe869e905a7cb232c5ac7a6d03fe`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`delete_module` — descargar un módulo del núcleo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>            /* Definition of O_* constants */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_delete_module, const char *name, unsigned int flags);
```

**Nota.** glibc no proporciona una función envoltorio para `delete_module()`, por lo que se utiliza `syscall(2)`.

## Descripción

La llamada al sistema `delete_module()` intenta retirar la entrada del módulo cargable en desuso identificado por `name`. Si el módulo tiene una función `exit`, esta se ejecuta antes de descargarlo. El argumento `flags` modifica el comportamiento de la llamada, que requiere privilegios.

La retirada del módulo sigue estas reglas.

1. Si otros módulos cargados dependen de este módulo, es decir, hacen referencia a símbolos definidos en él, la llamada falla.
2. En caso contrario, si el recuento de referencias del módulo (el número de procesos que lo utilizan en ese momento) es cero, el módulo se descarga inmediatamente.
3. Si el recuento es distinto de cero, el comportamiento depende de los bits de `flags`. En el uso habitual (véanse las notas) siempre se indica `O_NONBLOCK` y se puede añadir `O_TRUNC`.

Cuando quedan referencias, las combinaciones de `flags` tienen los siguientes efectos.

- `flags == O_NONBLOCK`. La llamada retorna de inmediato con un error.
- `flags == (O_NONBLOCK | O_TRUNC)`. El módulo se descarga de inmediato aunque queden referencias.
- `(flags & O_NONBLOCK) == 0`. Si se omite `O_NONBLOCK`, se siguen estos pasos.
  1. Se marca el módulo para impedir nuevas referencias.
  2. Si el recuento de referencias es distinto de cero, el proceso que llama entra en un estado de espera no interrumpible (`TASK_UNINTERRUPTIBLE`). La llamada se desbloquea cuando el recuento llega a cero.
  3. El módulo se descarga de la forma habitual.

`O_TRUNC` tiene un efecto adicional. Por defecto, el intento de retirar un módulo que tiene una función `init` pero carece de función `exit` falla. Si se especifica `O_TRUNC`, se omite este requisito.

**Usar `O_TRUNC` es peligroso.** Si el núcleo se compiló sin `CONFIG_MODULE_FORCE_UNLOAD`, el indicador se ignora sin aviso. Según el manual, esta opción suele estar activada. El uso del indicador deja en el núcleo la marca de descarga forzada `TAINT_FORCED_RMMOD`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EBUSY`. El módulo no está activo porque aún se está inicializando o ya está marcado para su retirada. También se produce si tiene función `init` pero carece de función `exit` y no se indicó `O_TRUNC` en `flags`.
- `EFAULT`. `name` apunta fuera del espacio de direcciones accesible del proceso.
- `ENOENT`. No existe ningún módulo con ese nombre.
- `EPERM`. Quien llama carece de la capacidad `CAP_SYS_MODULE` o la descarga de módulos está desactivada (véase `/proc/sys/kernel/modules_disabled` en `proc(5)`).
- `EWOULDBLOCK`. Otros módulos dependen de este o bien se indicó `O_NONBLOCK` en `flags`, el recuento de referencias es distinto de cero y se omitió `O_TRUNC`.

## Estándares

Linux.

## Historia

glibc no ofrece soporte para la llamada al sistema `delete_module()`. Sus cabeceras no incluyen una declaración, aunque por razones históricas las versiones anteriores a glibc 2.23 exportaban una ABI para esta llamada. En esas versiones basta con declarar manualmente la interfaz en el código. Otra posibilidad es invocar la llamada mediante `syscall(2)`.

### Linux 2.4 y versiones anteriores

En Linux 2.4 y versiones anteriores, la llamada solo aceptaba un argumento.

`int delete_module(const char *name);`

Si `name` es `NULL`, se retiran todos los módulos en desuso marcados para limpieza automática.

Esta página no detalla otras diferencias de comportamiento de `delete_module()` en Linux 2.4 y versiones anteriores.

## Notas

La espera no interrumpible que puede producirse al omitir `O_NONBLOCK` en `flags` se considera indeseable porque impide terminar el proceso mientras permanece en ese estado. En Linux 3.7, indicar `O_NONBLOCK` era opcional. El manual apuntaba que probablemente sería obligatorio en versiones posteriores del núcleo.

## Véase también

`create_module(2)`, `init_module(2)`, `query_module(2)`, `lsmod(8)`, `modprobe(8)`, `rmmod(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
