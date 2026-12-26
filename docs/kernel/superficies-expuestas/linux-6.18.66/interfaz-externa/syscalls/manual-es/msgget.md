# msgget(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/msgget.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-028.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/msgget.2`; SHA-256 `6d8443cf92bfac532504e04a5636afa701e10e7017aba305c0e09a4efdcf6312`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`msgget` — obtener el identificador de una cola de mensajes de System V

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/msg.h>
```

```
int msgget(key_t key, int msgflg);
```

## Descripción

La llamada al sistema `msgget()` devuelve el identificador de la cola de mensajes de System V asociada al valor de `key`. Permite obtener el identificador de una cola existente (cuando `msgflg` vale cero y `key` difiere de `IPC_PRIVATE`) o crear una cola nueva.

Se crea una cola nueva en cualquiera de estos dos casos.

- `key` vale `IPC_PRIVATE`.
- `key` es distinta de `IPC_PRIVATE`, no existe ninguna cola con esa clave y `msgflg` incluye `IPC_CREAT`.

Si `msgflg` incluye tanto `IPC_CREAT` como `IPC_EXCL` y ya existe una cola para `key`, `msgget()` falla y establece `errno` en `EEXIST`. El efecto es análogo al de combinar `O_CREAT | O_EXCL` en `open(2)`.

Al crear la cola, los bits menos significativos de `msgflg` definen sus permisos. Estos bits tienen el mismo formato y significado que los permisos del argumento `mode` de `open(2)`. Los permisos de ejecución no se utilizan.

Cuando se crea una cola, su estructura `msqid_ds` (véase `msgctl(2)`) se inicializa de la siguiente forma.

- `msg_perm.cuid` y `msg_perm.uid` reciben el identificador de usuario efectivo del proceso que llama.
- `msg_perm.cgid` y `msg_perm.gid` reciben el identificador de grupo efectivo de ese proceso.
- Los 9 bits menos significativos de `msgflg` se copian en los 9 bits menos significativos de `msg_perm.mode`.
- `msg_qnum`, `msg_lspid`, `msg_lrpid`, `msg_stime` y `msg_rtime` se ponen a 0.
- `msg_ctime` toma la hora actual.
- `msg_qbytes` toma el valor del límite del sistema `MSGMNB`.

Si la cola ya existe, se verifican los permisos y se comprueba si está marcada para su eliminación.

## Valor de retorno

En caso de éxito, `msgget()` devuelve el identificador de la cola de mensajes, un entero no negativo. En caso de error devuelve -1 y establece `errno` para indicar el error.

## Errores

- `EACCES`. Existe una cola para `key`, pero el proceso que llama carece tanto de permiso para acceder a ella como de la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que rige su espacio de nombres IPC.
- `EEXIST`. Se especificaron `IPC_CREAT` e `IPC_EXCL` en `msgflg` y ya existe una cola para `key`.
- `ENOENT`. No existe una cola para `key` y `msgflg` no incluye `IPC_CREAT`.
- `ENOMEM`. Hay que crear una cola, pero el sistema carece de memoria suficiente para la nueva estructura de datos.
- `ENOSPC`. Crear la cola supondría superar el número máximo de colas de mensajes permitido en el sistema (`MSGMNI`).

## Estándares

POSIX.1-2024 XSI.

## Historia

SVr4, SUSv1, POSIX.1-2001 XSI.

### Linux

Hasta Linux 2.3.20, `msgget()` devolvía el error `EIDRM` al operar sobre una cola cuya eliminación estaba programada.

## Notas

`IPC_PRIVATE` es un valor especial de tipo `key_t` que se pasa en `key`. No es un indicador de `msgflg`. Con esta clave, la llamada solo tiene en cuenta los 9 bits menos significativos de `msgflg` y, si tiene éxito, crea una cola de mensajes nueva.

El límite del sistema `MSGMNI` afecta a `msgget()` porque fija el número máximo de colas de mensajes en todo el sistema. Antes de Linux 3.19, el valor predeterminado se calculaba mediante una fórmula basada en la memoria disponible. Desde Linux 3.19 es de 32 000 colas. En Linux se puede consultar y modificar mediante `/proc/sys/kernel/msgmni`.

## Fallos

El nombre `IPC_PRIVATE` quizá sea poco acertado. `IPC_NEW` indicaría con mayor claridad su función.

## Véase también

`msgctl(2)`, `msgrcv(2)`, `msgsnd(2)`, `ftok(3)`, `capabilities(7)`, `mq_overview(7)`, `sysvipc(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
