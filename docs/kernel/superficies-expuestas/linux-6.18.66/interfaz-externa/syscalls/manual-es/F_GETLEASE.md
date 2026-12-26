# F_GETLEASE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GETLEASE.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-027.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GETLEASE.2const`; SHA-256 `3b32f2e044f1afff6824082f7bb2f090809e8488ad6f634ab66dbba1ac5b32b0`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`F_GETLEASE`, `F_SETLEASE` — arrendamientos de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE
#include <fcntl.h>
```

```
int fcntl(int fd, F_SETLEASE, int arg);
int fcntl(int fd, F_GETLEASE);
```

## Descripción

`F_SETLEASE` permite establecer un nuevo arrendamiento (*lease*) y `F_GETLEASE` permite consultar el arrendamiento vigente en la descripción de archivo abierto a la que hace referencia el descriptor `fd`.

El proceso titular recibe una señal cuando otro proceso intenta abrir el archivo con `open(2)` o truncarlo con `truncate(2)`.

### F_SETLEASE

El valor de la variable entera `arg` determina si se establece o se retira un arrendamiento de archivo.

- `F_RDLCK`. Establece un arrendamiento de lectura. Se avisa al proceso que llama cuando se abre el archivo para escritura o se trunca. El descriptor debe haberse abierto en modo de solo lectura.
- `F_WRLCK`. Establece un arrendamiento de escritura. Se avisa al proceso que llama cuando se abre el archivo para lectura o escritura o se trunca. No puede haber otros descriptores abiertos para ese archivo.
- `F_UNLCK`. Retira el arrendamiento que mantiene el proceso sobre el archivo.

Los arrendamientos están asociados a una descripción de archivo abierto (véase `open(2)`). Los descriptores duplicados, por ejemplo mediante `fork(2)` o `dup(2)`, comparten el mismo arrendamiento. Cualquiera de ellos permite modificarlo o liberarlo. La liberación se produce al indicar explícitamente `F_UNLCK` en cualquiera de esos descriptores o al cerrar el último de ellos.

Solo se admiten arrendamientos sobre archivos regulares. Un proceso sin privilegios solo puede establecer un arrendamiento sobre un archivo cuyo UID de propietario coincida con el UID que el proceso utiliza para las operaciones del sistema de archivos. Con la capacidad `CAP_LEASE` puede hacerlo sobre cualquier archivo.

### F_GETLEASE

La operación devuelve el tipo asociado a `fd`. `F_RDLCK` indica lectura, `F_WRLCK` indica escritura y `F_UNLCK` indica que no hay arrendamiento. Se ignora `arg`.

### Ruptura del arrendamiento

Cuando otro proceso efectúa una llamada a `open(2)` o `truncate(2)` incompatible con el arrendamiento que se estableció mediante `F_SETLEASE`, el núcleo bloquea la llamada al sistema de ese proceso y envía al titular una señal (`SIGIO` de forma predeterminada). El titular debe preparar el archivo para el acceso del otro proceso, por ejemplo volcando los búferes de la caché, y después retirar el arrendamiento o reducirlo a lectura.

Para retirar el arrendamiento se utiliza `F_SETLEASE` con `arg` igual a `F_UNLCK`. Si el arrendamiento es de escritura y el otro proceso abre el archivo para lectura, basta con pasar a lectura mediante `F_SETLEASE` con `arg` igual a `F_RDLCK`.

Si el titular no actúa dentro del número de segundos indicado en `/proc/sys/fs/lease-break-time`, el núcleo impone la retirada o la reducción. Desde que se inicia la ruptura, `F_GETLEASE` devuelve el tipo de destino, `F_RDLCK` o `F_UNLCK`, según lo que sea compatible con la operación solicitada. Así ocurre hasta que el titular efectúa el cambio voluntariamente o el núcleo lo impone al vencer el plazo.

Una vez efectuado el cambio, el núcleo permite que continúe la llamada del proceso que solicitó el acceso si sigue bloqueada.

Los demás pasos de la ruptura siguen su curso incluso en los siguientes casos.

- Un manejador de señal interrumpe la llamada a `open(2)` o `truncate(2)` bloqueada. La llamada falla con `EINTR`.
- Una señal termina el proceso solicitante mientras está bloqueado en `open(2)` o `truncate(2)`.
- El solicitante indica `O_NONBLOCK` al llamar a `open(2)`. La llamada falla de inmediato con `EWOULDBLOCK`.

La señal predeterminada, `SIGIO`, puede cambiarse mediante la operación `F_SETSIG` de `fcntl()`. Si se utiliza `F_SETSIG`, incluso para especificar `SIGIO`, y se instala el manejador con `SA_SIGINFO`, este recibe como segundo argumento una estructura `siginfo_t`. Su campo `si_fd` contiene el descriptor del archivo sujeto a el arrendamiento al que ha accedido otro proceso. Esto resulta útil cuando el titular mantiene arrendamientos sobre varios archivos.

## Valor de retorno

`F_GETLEASE` devuelve el tipo de arrendamiento asociado al descriptor de archivo. `F_SETLEASE` devuelve 0.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Véase `fcntl(2)`. También pueden producirse los siguientes errores.

- `EAGAIN`. El archivo está abierto de modo incompatible con el arrendamiento que se solicita.
- `EINVAL`. El sistema de archivos subyacente no admite arrendamientos o `fd` no designa un archivo regular.

## Estándares

Linux.

## Historia

Linux 2.4.

## Véase también

`fcntl(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
