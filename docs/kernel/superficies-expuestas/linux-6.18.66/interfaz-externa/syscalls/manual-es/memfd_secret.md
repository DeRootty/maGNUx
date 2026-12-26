# memfd_secret(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/memfd_secret.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-026.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2014, David Herrmann <dh.herrmann@gmail.com>; Copyright 2021, International Business Machines Corp.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/memfd_secret.2`; SHA-256 `cdb9837baf590618a64288b6975ea21301739d00d4c39a599fa93c0d1526d9fb`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`memfd_secret` — crear un archivo anónimo en RAM para acceder a regiones de memoria secreta

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_memfd_secret, unsigned int flags);
```

**Nota.** glibc no ofrece una función envoltorio para `memfd_secret()`, por lo que es necesario usar `syscall(2)`.

## Descripción

`memfd_secret()` crea un archivo anónimo en RAM y devuelve un descriptor que hace referencia a él. El archivo permite crear y utilizar regiones de memoria con mayor protección que los archivos habituales en RAM y los mapeos anónimos de memoria. Se libera automáticamente cuando se cierran todas las referencias abiertas. Su tamaño inicial es 0. Tras la llamada, se debe fijar el tamaño con `ftruncate(2)`.

Solo los procesos con acceso al descriptor pueden ver las áreas de memoria que respaldan el archivo creado con `memfd_secret(2)`. La región se retira de las tablas de páginas del núcleo. Únicamente las tablas de páginas de los procesos que poseen el descriptor mapean la memoria física correspondiente. Por ello, el propio núcleo no puede acceder a esas páginas y, por ejemplo, no se pueden pasar punteros a esa región a las llamadas al sistema.

Para controlar el comportamiento de `memfd_secret()` se pueden combinar los siguientes valores en `flags` mediante OR bit a bit.

- `FD_CLOEXEC`. Activa el cierre al ejecutar otro programa en el nuevo descriptor. Al ejecutar `execve(2)`, la región se elimina del proceso. Véase la descripción de `O_CLOEXEC` en `open(2)`.

El nuevo descriptor que devuelve `memfd_secret()` hace referencia a un archivo anónimo abierto para lectura y escritura (`O_RDWR`) y tiene activado `O_LARGEFILE`.

Se aplican las reglas habituales de `fork(2)` y `execve(2)`. El proceso hijo creado por `fork(2)` hereda una copia del descriptor que hace referencia al mismo archivo. El descriptor se conserva al ejecutar `execve(2)`, salvo que se haya activado el cierre al ejecutar otro programa.

La región queda fijada en memoria como con `mlock(2)`, por lo que nunca se escribe en el área de intercambio. La hibernación queda inhibida mientras exista alguna descripción de archivo abierto de `memfd_secret()`. Al incorporar la región al espacio de direcciones del proceso mediante `mmap(2)`, la implementación no intenta poblar todo el intervalo. Las páginas se asignan a medida que se producen los correspondientes fallos de página. La cantidad de memoria que se puede mapear mediante el descriptor se rige por las mismas reglas que `mlock(2)` y no puede superar `RLIMIT_MEMLOCK`.

## Valor de retorno

En caso de éxito, `memfd_secret()` devuelve un nuevo descriptor de archivo. En caso de error devuelve -1 y establece `errno` para indicar el error.

## Errores

- `EINVAL`. `flags` contiene bits desconocidos.
- `EMFILE`. Se alcanzó el límite de descriptores de archivo abiertos por proceso.
- `ENFILE`. Se alcanzó el límite de archivos abiertos en todo el sistema.
- `ENOMEM`. No había memoria suficiente para crear otro archivo anónimo.
- `ENOSYS`. `memfd_secret()` no está implementada en esta arquitectura o no se habilitó mediante `secretmem_enable=1` en la línea de órdenes del núcleo.

## Estándares

Linux.

## Historia

Linux 5.14.

Antes de Linux 6.5, `memfd_secret()` estaba desactivada de forma predeterminada. Solo estaba disponible si el administrador del sistema la activaba con el parámetro del núcleo `secretmem.enable=y`.

## Notas

`memfd_secret()` está diseñada para que un proceso en espacio de usuario pueda crear un intervalo de memoria inaccesible para los demás, incluido el núcleo. No se garantiza al 100 % que el núcleo sea incapaz de acceder a esas regiones en cualquier circunstancia. Aun así, resulta mucho más difícil extraer datos de ellas.

`memfd_secret()` ofrece las siguientes protecciones.

- Refuerza la protección contra ataques ROP junto con los demás mecanismos de prevención del núcleo. Al carecer el núcleo de una primitiva para acceder a esta memoria, un ataque ROP con un único fragmento de código (*gadget*) no permite extraer los datos. Harían falta suficientes fragmentos para reconstruir las entradas ausentes de las tablas de páginas. Esto dificulta considerablemente el ataque, sobre todo con otras protecciones como el límite de tamaño de la pila del núcleo y la aleatorización de la disposición del espacio de direcciones.
- Evita exponer la memoria de un proceso a otros procesos en espacio de usuario. Una vez asignada la región para el mapeo de `memfd_secret()`, el usuario no puede pasarla por accidente al núcleo para que la transmita a otro destino. Sus páginas son inaccesibles mediante el mapeo directo y `get_user_pages` las rechaza.
- Refuerza la protección ante la explotación de fallos del núcleo. Para acceder a estas áreas desde el núcleo habría que recorrer las tablas de páginas y crear otras nuevas, o iniciar un nuevo proceso privilegiado en espacio de usuario para extraer los secretos mediante `ptrace(2)`.

Mientras haya usuarios activos de `memfd_secret()`, se impide la hibernación para evitar posibles filtraciones de datos de esas regiones a través de la imagen de hibernación.

## Véase también

`fcntl(2)`, `ftruncate(2)`, `mlock(2)`, `memfd_create(2)`, `mmap(2)`, `setrlimit(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
