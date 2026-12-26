# close(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/close.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. La comparación contextual con el original, incluida la sinopsis y todas las secciones, se registra en el [cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/close.2`; SHA-256 `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`close` — cerrar un descriptor de archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`).

## Sinopsis

```
#include <unistd.h>
```

```
int close(int fd);
```

## Descripción

`close()` cierra un descriptor de archivo, de modo que deja de referirse a cualquier archivo y puede reutilizarse. Se eliminan todos los bloqueos de registros (véase `fcntl(2)`) mantenidos sobre el archivo al que estaba asociado y pertenecientes al proceso, independientemente del descriptor empleado para adquirir el bloqueo. Esto acarrea consecuencias desafortunadas y conviene extremar la precaución al usar bloqueos consultivos de registros. Véase `fcntl(2)` para conocer los riesgos y consecuencias, así como los bloqueos sobre descripciones de archivo abierto (probablemente preferibles).

Si `fd` es el último descriptor que se refiere a la descripción de archivo abierto subyacente (véase `open(2)`), se liberan los recursos asociados a esa descripción; si el descriptor era la última referencia a un archivo eliminado mediante `unlink(2)`, el archivo se elimina.

## Valor de retorno

`close()` devuelve cero en caso de éxito. En caso de error devuelve -1 y establece `errno` para indicar el error.

## Errores

- `EBADF`: `fd` no es un descriptor de archivo abierto válido.
- `EINTR`: una señal interrumpió la llamada a `close()`; véase `signal(7)`.
- `EIO`: se produjo un error de E/S.
- `ENOSPC` o `EDQUOT`: en NFS, estos errores normalmente no se notifican en la primera escritura que supera el espacio de almacenamiento disponible, sino en una llamada posterior a `write(2)`, `fsync(2)` o `close()`.

Véase ADVERTENCIAS para entender por qué no se debería volver a intentar `close()` tras un error.

## Estándares

POSIX.1-2008.

## Historia

4.3BSD, SVr4, POSIX.1-1988.

## Notas

El indicador de descriptor de archivo close-on-exec puede utilizarse para que el descriptor se cierre automáticamente si `execve(2)` tiene éxito; véase `fcntl(2)`.

## Advertencias

Que el cierre tenga éxito no garantiza que los datos se hayan grabado correctamente en disco, pues el kernel utiliza la caché de búferes para diferir las escrituras. Habitualmente los sistemas de archivos no vuelcan los búferes cuando se cierra un archivo. Si se necesita asegurar el almacenamiento físico de los datos en el disco subyacente, utilícese `fsync(2)`. (A partir de ese momento dependerá del hardware del disco).

### Procesos multihilo y `close()`

Probablemente sea imprudente cerrar descriptores de archivo mientras puedan estar siendo usados por llamadas al sistema en otros hilos del mismo proceso. Como un descriptor puede reutilizarse, hay condiciones de carrera poco evidentes que pueden causar efectos secundarios indeseados.

Considérese además este escenario en el que dos hilos operan sobre el mismo descriptor de archivo:

1. Un hilo está bloqueado en una llamada al sistema de E/S sobre el descriptor. Por ejemplo, intenta escribir mediante `write(2)` en una tubería que ya está llena, o leer mediante `read(2)` de un socket de flujo que en ese momento no tiene datos disponibles.
2. Otro hilo cierra el descriptor.

El comportamiento varía entre sistemas. En algunos, al cerrarse el descriptor, la llamada al sistema bloqueada retorna inmediatamente con un error.

En Linux (y quizá en otros sistemas) el comportamiento es distinto: la llamada al sistema de E/S bloqueada mantiene una referencia a la descripción de archivo abierto subyacente, que la conserva abierta hasta que termine la llamada de E/S. (Véase `open(2)` para conocer las descripciones de archivo abierto). Por tanto, la llamada bloqueada en el primer hilo puede completarse exitosamente después de `close()` en el segundo.

### Tratamiento de los errores devueltos por `close()`

Un programador cuidadoso comprobará el valor de retorno de `close()`, pues es muy posible que los errores de una operación anterior de `write(2)` no se notifiquen hasta el último `close()` que libera la descripción de archivo abierto. No comprobar el retorno al cerrar un archivo puede provocar pérdida silenciosa de datos. Esto se observa especialmente con NFS y las cuotas de disco.

Sin embargo, un retorno de fallo solo debería utilizarse con fines de diagnóstico (advertir a la aplicación de que todavía puede haber E/S pendiente o de que puede haber fallado una operación de E/S) o de corrección (por ejemplo, escribir nuevamente el archivo o crear una copia de seguridad).

Volver a intentar `close()` después de que devuelva un fallo es incorrecto, ya que podría cerrar un descriptor reutilizado por otro hilo. Esto puede ocurrir porque el kernel de Linux **siempre** libera el descriptor en una fase temprana del cierre, dejándolo disponible para reutilización; los pasos que pueden devolver un error, como volcar datos al sistema de archivos o dispositivo, se producen más tarde.

Muchas otras implementaciones también cierran siempre el descriptor (salvo en caso de `EBADF`, que indica un descriptor inválido), aun cuando luego notifiquen un error al retornar de `close()`. POSIX.1-2008 no especificaba este punto.

Un programador cuidadoso que desee conocer los errores de E/S puede preceder `close()` de una llamada a `fsync(2)`.

El error `EINTR` constituye un caso algo especial. Respecto de `EINTR`, POSIX.1-2008 decía:

> Si una señal que ha de capturarse interrumpe `close()`, este deberá retornar -1, con `errno` establecido a `EINTR`; el estado de `fd` queda sin especificar.

Esto permite el comportamiento de Linux y muchas otras implementaciones, donde, como con otros errores que puede notificar `close()`, se garantiza el cierre del descriptor. Pero también permite que la implementación devuelva `EINTR` y mantenga abierto el descriptor. (Según su documentación, `close()` de HP-UX hace eso). El invocante debe entonces llamar de nuevo a `close()` para cerrar el descriptor y evitar fugas de descriptores. Esta divergencia plantea un serio obstáculo a las aplicaciones portables: en muchas implementaciones no debe volver a llamarse a `close()` después de `EINTR`, y en al menos una debe volver a llamarse.

POSIX.1-2024 estandarizó el comportamiento de HP-UX, por lo que Linux y muchas otras implementaciones no son conformes. No hay planes para cambiar el comportamiento de Linux.

## Véase también

`close_range(2)`, `fcntl(2)`, `fsync(2)`, `open(2)`, `shutdown(2)`, `unlink(2)`, `fclose(3)`.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
