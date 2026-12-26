# F_GETDELEG(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GETDELEG.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-027.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GETDELEG.2const`; SHA-256 `6c5f6a1dbc6c04c9dfe1dc786c28858d1f365491bab2882d14a82fd38752fccf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`F_GETDELEG`, `F_SETDELEG` — delegaciones de archivos y directorios

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE
#include <fcntl.h>
```

```
int fcntl(int fd, F_SETDELEG, const struct delegation *deleg);
int fcntl(int fd, F_GETDELEG, struct delegation *deleg);
```

```
struct delegation {
	__u32  d_flags;
	__u16  d_type;
	__u16  __pad;
};
```

## Descripción

`F_SETDELEG` permite establecer una nueva delegación y `F_GETDELEG` permite consultar la delegación vigente en la descripción de archivo abierto a la que hace referencia el descriptor `fd`.

El proceso titular recibe una señal cuando otro proceso intenta abrir el archivo con `open(2)` o truncarlo con `truncate(2)`, o intenta eliminar con `unlink(2)` o renombrar con `rename(2)` la entrada de directorio (*dentry*) por la que se abrió originalmente el archivo.

También se admiten delegaciones sobre descriptores de directorio. Se avisa al titular cuando se crea, elimina o renombra una entrada dentro del directorio.

### F_SETDELEG

El valor de `deleg->d_type` determina si se establece o se retira una delegación de archivo o directorio.

- `F_RDLCK`. Establece una delegación de lectura. Se avisa al proceso que llama cuando se abre el archivo para escritura, se trunca, se elimina su enlace o se cambia su nombre. El descriptor debe haberse abierto en modo de solo lectura. Si `fd` designa un directorio, se avisa de los cambios en los nombres de los archivos que contiene y del cambio de nombre del propio directorio.
- `F_WRLCK`. Establece una delegación de escritura. Se avisa al proceso que llama cuando se abre el archivo para lectura o escritura, se trunca, se renombra o se elimina su enlace. No puede haber otros descriptores abiertos para ese archivo. El archivo debe estar abierto para escritura. No se admiten delegaciones de escritura sobre descriptores de directorio.
- `F_UNLCK`. Retira la delegación que mantiene el proceso sobre el archivo.

Al igual que los arrendamientos, las delegaciones están asociadas a una descripción de archivo abierto (véase `open(2)`). Los descriptores duplicados, por ejemplo mediante `fork(2)` o `dup(2)`, comparten la misma delegación. Cualquiera de ellos permite modificarla o liberarla. La liberación se produce al indicar explícitamente `F_UNLCK` en cualquiera de esos descriptores o al cerrar el último de ellos.

Un proceso sin privilegios solo puede establecer una delegación sobre un archivo cuyo UID de propietario coincida con el UID que el proceso utiliza para las operaciones del sistema de archivos. Con la capacidad `CAP_LEASE` puede hacerlo sobre cualquier archivo o directorio.

### F_GETDELEG

La operación escribe en `deleg->d_type` el tipo asociado a `fd`. `F_RDLCK` indica lectura, `F_WRLCK` indica escritura y `F_UNLCK` indica que no hay delegación.

### Ruptura de la delegación

Cuando otro proceso realiza una operación incompatible con la delegación que se estableció mediante `F_SETDELEG`, el núcleo bloquea la llamada al sistema de ese proceso y envía al titular una señal (`SIGIO` de forma predeterminada). El titular debe preparar el archivo para el acceso del otro proceso, por ejemplo volcando los búferes de la caché, y después retirar la delegación o reducirla a lectura.

Para retirar la delegación se utiliza `F_SETDELEG` con `deleg->d_type` igual a `F_UNLCK`. Si la delegación es de escritura y el otro proceso abre el archivo para lectura, basta con pasar a lectura mediante `F_SETDELEG` con `deleg->d_type` igual a `F_RDLCK`.

Si el titular no actúa dentro del número de segundos indicado en `/proc/sys/fs/lease-break-time`, el núcleo impone la retirada o la reducción. Desde que se inicia la ruptura, `F_GETDELEG` indica en `deleg->d_type` el tipo de destino, `F_RDLCK` o `F_UNLCK`, según lo que sea compatible con la operación solicitada. Así ocurre hasta que el titular efectúa el cambio voluntariamente o el núcleo lo impone al vencer el plazo.

Una vez efectuado el cambio, el núcleo permite que continúe la llamada del proceso que solicitó el acceso si sigue bloqueada.

Los demás pasos de la ruptura siguen su curso incluso en los siguientes casos.

- Un manejador de señal interrumpe la llamada al sistema bloqueada. La llamada falla con `EINTR`.
- Una señal termina el proceso solicitante mientras está bloqueado en `open(2)` o `truncate(2)`.
- El solicitante indica `O_NONBLOCK` al llamar a `open(2)`. La llamada falla de inmediato con `EWOULDBLOCK`.

La señal predeterminada, `SIGIO`, puede cambiarse mediante `F_SETSIG(2const)`. Si se utiliza `F_SETSIG`, incluso para especificar `SIGIO`, y se instala el manejador con `SA_SIGINFO`, este recibe como segundo argumento una estructura `siginfo_t`. Su campo `si_fd` contiene el descriptor del archivo sujeto a la delegación al que ha accedido otro proceso. Esto resulta útil cuando el titular mantiene delegaciones sobre varios archivos.

## Notas

Las delegaciones se diseñaron para implementar en el servidor NFS de Linux las delegaciones de NFSv4 (RFC 8881).

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error. Si `F_GETDELEG` tiene éxito, también actualiza el campo `deleg->d_type`.

## Errores

Véase `fcntl(2)`. También pueden producirse los siguientes errores.

- `EAGAIN`. El archivo está abierto de modo incompatible con la delegación que se solicita.
- `EINVAL`. Se intentó establecer una delegación `F_WRLCK` sobre un descriptor `fd` de directorio.
- `EINVAL`. `fd` no designa un archivo ni un directorio.
- `EINVAL`. El sistema de archivos subyacente no admite delegaciones.

## Estándares

Linux, IETF RFC 8881.

## Historia

Linux 6.19.

## Véase también

`fcntl(2)`, `F_SETLEASE(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
