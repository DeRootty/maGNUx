# getrandom(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getrandom.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-033.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2014, Theodore Ts'o <tytso@mit.edu>; Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getrandom.2`; SHA-256 `ee1629873f274b274a5ca5d0f90cb09aa9f9a8a5b24ee2aff1fe4d0de11badae`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`getrandom` — obtener una secuencia de bytes aleatorios

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/random.h>
```

```
ssize_t getrandom(size_t size;
                  void buf[size], size_t size, unsigned int flags);
```

## Descripción

La llamada al sistema `getrandom()` escribe hasta `size` bytes aleatorios en el búfer al que apunta `buf`. Estos bytes pueden emplearse como semilla para generadores de números aleatorios en espacio de usuario o con fines criptográficos.

De forma predeterminada, `getrandom()` obtiene entropía de `urandom`, la misma fuente que utiliza el dispositivo `/dev/urandom`. El argumento `flags` permite cambiar este comportamiento.

Una vez inicializada la fuente `urandom`, las lecturas de hasta 256 bytes devuelven todos los bytes solicitados y las señales no las interrumpen. Las lecturas mayores carecen de estas garantías. Por ejemplo, si un manejador de señales interrumpe la llamada, esta puede devolver un búfer parcialmente lleno o fallar con `EINTR`.

Si `urandom` aún no se ha inicializado, `getrandom()` se bloquea salvo que se indique `GRND_NONBLOCK` en `flags`.

`flags` es una máscara de bits que puede valer cero o combinar los siguientes indicadores mediante OR bit a bit.

- `GRND_RANDOM`. Selecciona la fuente `random`, la misma que utiliza `/dev/random`, en lugar de `urandom`. Según el manual, la cantidad disponible en `random` está limitada por la entropía que se puede obtener del ruido ambiental. Si hay menos bytes disponibles de los solicitados en `size`, la llamada devuelve solo los disponibles. Si no hay ninguno, el comportamiento depende de `GRND_NONBLOCK`.
- `GRND_NONBLOCK`. Por defecto, `getrandom()` se bloquea al leer de `random` si no hay bytes aleatorios disponibles y al leer de `urandom` si aún no se ha inicializado la reserva de entropía. Con este indicador, en ambos casos devuelve inmediatamente -1 y establece `errno` en `EAGAIN`.

## Valor de retorno

En caso de éxito, `getrandom()` devuelve el número de bytes copiados a `buf`. Puede ser inferior a `size` si se indicó `GRND_RANDOM` en `flags` y la fuente `random` carecía de entropía suficiente, o si una señal interrumpió la llamada.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EAGAIN`. La entropía solicitada no estaba disponible y `getrandom()` se habría bloqueado de no estar activado `GRND_NONBLOCK`.
- `EFAULT`. `buf` apunta fuera del espacio de direcciones accesible.
- `EINTR`. Un manejador de señales interrumpió la llamada. Véase en `signal(7)` cómo se tratan las llamadas a `read(2)` interrumpidas en dispositivos «lentos», con y sin `SA_RESTART`.
- `EINVAL`. Se especificó un indicador no válido en `flags`.
- `ENOSYS`. La función envoltorio de glibc para `getrandom()` determinó que el núcleo no implementa esta llamada al sistema.

## Estándares

Linux.

## Historia

Linux 3.17, glibc 2.25.

## Notas

`random(7)` ofrece una visión general y una comparación de las interfaces para obtener datos aleatorios.

`getrandom()` prescinde de rutas y descriptores de archivo. Esto resulta útil cuando `chroot(2)` oculta las rutas de `/dev` o cuando una aplicación, por ejemplo un demonio durante el arranque, cierra un descriptor que una biblioteca había abierto para `/dev/random` o `/dev/urandom`.

### Número máximo de bytes devueltos

El manual recoge los siguientes límites por llamada para Linux 3.19.

- Con `urandom`, 32 MiB menos un byte en sistemas donde `int` ocupa 32 bits.
- Con `random`, 512 bytes.

### Interrupción por un manejador de señales

Al leer de `urandom` (sin `GRND_RANDOM`), `getrandom()` espera a que se inicialice la reserva de entropía, salvo que se indique `GRND_NONBLOCK`. Si se solicitan más de 256 bytes, espera a que se generen y se transfieran desde la memoria del núcleo a `buf`. Al leer de `random` (con `GRND_RANDOM`), espera a que haya algún byte aleatorio disponible, salvo que se indique `GRND_NONBLOCK`.

Si un manejador de señales interrumpe una llamada bloqueada al leer de `urandom`, el resultado depende de la inicialización de la reserva de entropía y del tamaño solicitado.

- Antes de la inicialización, la llamada falla con `EINTR`.
- Con la reserva inicializada y `size > 256`, puede tener éxito con el búfer parcialmente lleno o fallar con `EINTR`.
- Con la reserva inicializada y `size <= 256`, devuelve todos los bytes solicitados sin fallar con `EINTR`.

Al leer de `random`, un manejador de señales puede interrumpir una solicitud bloqueante de cualquier tamaño. En ese caso la llamada falla con `EINTR`.

El manual recomienda utilizar `getrandom()` para leer de `urandom` en bloques de hasta 256 bytes. El tratamiento especial de los valores pequeños de `size` se diseñó para mantener la compatibilidad con `getentropy(3)` de OpenBSD, que también admite glibc.

**Siempre debe comprobarse el valor devuelto** para detectar errores o lecturas incompletas. Incluso sin `GRND_RANDOM` y con `size` menor o igual que 256, conviene comprobar el recuento aunque nunca deban devolverse menos bytes de los solicitados.

## Fallos

El manual señala un fallo en Linux 3.19. Según la carga de CPU, `getrandom()` puede no responder a las interrupciones hasta haber leído todos los bytes solicitados.

## Véase también

`getentropy(3)`, `random(4)`, `urandom(4)`, `random(7)`, `signal(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
