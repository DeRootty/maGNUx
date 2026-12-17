# msgget(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/msgget.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/msgget.2`; SHA-256 `6d8443cf92bfac532504e04a5636afa701e10e7017aba305c0e09a4efdcf6312`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`msgget` - conseguir un identificador de la cola del mensaje del sistema V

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

La llamada al sistema `msgget()` devuelve el identificador de la cola del mensaje del Sistema V asociado con el valor del argumento `key`. Puede ser utilizado para obtener el identificador de una cola de mensaje creada previamente (cuando `msgflg` es cero y `key` no tiene el valor `IPC_PRIVATE`), o para crear un nuevo conjunto.

Se crea una nueva cola de mensajes si `key` tiene el valor `IPC_PRIVATE` o `key` no es `IPC_PRIVATE`, no hay cola de mensaje con la tecla dada `key` existe, y `IPC_CREAT` se especifica en `msgflg`.

Si `msgflg` especifica tanto `IPC_CREAT` como `IPC_EXCL` y una cola de mensaje ya existe para `key`, entonces `msgget()` falla con `errno` set a `EEXIST`. (Esto es análogo al efecto de la combinación `O_CREAT | O_EXCL` para `open(2)`.)

Al crearse, los bits menos significativos del argumento `msgflg` definen los permisos de la cola del mensaje. Estos bits de permiso tienen el mismo formato y semántica que los permisos especificados para el argumento `mode` de `open(2)`. (Los permisos de ejecución no se utilizan.)

Si se crea una nueva cola de mensajes, entonces se inicializa la estructura de datos asociada `msqid_ds` (véase `msgctl(2)`) de la siguiente manera:

•

: `msg_perm.cuid` y `msg_perm.uid` se establecen a la identificación efectiva del usuario del proceso invocante.

•

: `msg_perm.cgid` y `msg_perm.gid` se establecen al grupo efectivo ID del proceso invocante.

•

: Los bits menos significativos 9 de `msg_perm.mode` se fijan en los bits menos significativos 9 de `msgflg`.

•

: `msg_qnum`, `msg_lspid`, `msg_lrpid`, `msg_stime`, y `msg_rtime` se fijan a 0.

•

: `msg_ctime` se establece a la hora actual.

•

: `msg_qbytes` se establece en el límite del sistema `MSGMNB`.

Si la cola de mensaje ya existe los permisos son verificados, y se hace un cheque para ver si está marcada para la destrucción.

## Valor de retorno

En caso de éxito, `msgget()` devuelve el identificador de la cola de mensajes (un entero no negativo). En el fallo, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Existe una cola de mensajes para `key`, pero el proceso invocante no tiene permiso para acceder a la cola, y no tiene la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que gobierna su espacio de nombres `IPC`.

`EEXIST`

: `IPC_CREAT` y `IPC_EXCL` fueron especificados en `msgflg`, pero ya existe una cola de mensaje para `key`.

`ENOENT`

: No hay cola de mensaje para `key` y `msgflg` no especificaron `IPC_CREAT`.

`ENOMEM`

: Hay que crear una cola de mensaje, pero el sistema no tiene suficiente memoria para la nueva estructura de datos.

`ENOSPC`

: Se debe crear una cola de mensajes, pero se superaría el límite del sistema para el número máximo de colas de mensajes (`MSGMNI`).

## Estándares

`POSIX.1`-2024 `XSI`.

## Historia

SVr4, SUSv1, `POSIX.1`2001`XSI`.

### Linux

Hasta Linux 2.3.20, Linux devolvería `EIDRM` para una `msgget()` en una cola de mensaje programada para la eliminación.

## Notas

`IPC_PRIVATE` no es un campo de indicador, sino un tipo `key_t`. Si este valor especial se utiliza para `key`, la llamada al sistema ignora todo pero el menor número de 9 bits de `msgflg` y crea una nueva cola de mensaje (en el éxito).

A continuación se indica un límite de sistema de recursos de cola de mensajes que afectan a una llamada `msgget()`:

`MSGMNI`

: Limite a nivel de sistema en el número de colas de mensajes. Antes de Linux 3.19, el valor predeterminado de este límite se calculó utilizando una fórmula basada en la memoria del sistema disponible. Desde Linux 3.19, el valor predeterminado es 32,000. En Linux, este límite se puede leer y modificar a través de `/proc/sys/kernel/msgmni`.

## Fallos

La elección de nombre `IPC_PRIVATE` fue quizás desafortunada, `IPC_NEW` mostraría más claramente su función.

## Véase también

`msgctl(2)`, `msgrcv(2)`, `msgsnd(2)`, `ftok(3)`, `capabilities(7)`, `mq_overview(7)`, `sysvipc(7)`
