# madvise(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/madvise.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote y discrepancia sobre Huge TLB](auditoria-semantica/cotejo-directo-064.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2001, David Gómez <davidge@jazzfree.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/madvise.2`; SHA-256 `bcdd1a7aace056ac91ca843d974b33c0354134aebee23123bbdc1a41bb276269`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 4.

## Nombre

`madvise` - dar consejos sobre el uso de la memoria

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/mman.h>
```

```
int madvise(size_t size;
            void addr[size], size_t size, int advice);
```

Macros de prueba de características requeridas por glibc (véase `feature_test_macros(7)`).

`madvise()`:

```


    Since glibc 2.19:

        _DEFAULT_SOURCE

    Up to and including glibc 2.19:

        _BSD_SOURCE
```

## Descripción

Con `madvise()`, una aplicación da indicaciones al núcleo sobre el intervalo de direcciones que comienza en `addr` y tiene longitud `size`. La llamada opera sobre páginas enteras. Por eso `addr` debe estar alineada con el comienzo de una página y `size` se redondea hacia arriba a un múltiplo del tamaño de página. En general se busca mejorar el rendimiento del sistema o de la aplicación.

Los valores convencionales de `advice` que admitía inicialmente la llamada también existen en otras implementaciones, aunque POSIX no especifica `madvise()`. Después se añadieron valores específicos de Linux.

### Valores convencionales de advice

La aplicación indica cómo prevé utilizar áreas de memoria mapeada o compartida para que el núcleo elija las técnicas de lectura anticipada y de caché. Estas indicaciones pueden afectar al rendimiento. Solo `MADV_DONTNEED` cambia la semántica de la aplicación. Cada valor tiene un análogo en `posix_madvise(3)`, definida por POSIX, con el mismo significado salvo en el caso de `MADV_DONTNEED`.

El argumento `advice` toma uno de los valores siguientes.

`MADV_NORMAL`

: Aplica el tratamiento predeterminado, sin medidas especiales.

`MADV_RANDOM`

: Se prevén accesos aleatorios a las páginas. La lectura anticipada puede resultar menos útil de lo habitual.

`MADV_SEQUENTIAL`

: Se prevén accesos secuenciales. El núcleo puede anticipar la lectura de muchas páginas del intervalo y liberarlas poco después de su uso.

`MADV_WILLNEED`

: Se prevén accesos próximamente. Puede convenir adelantar la lectura de algunas páginas.

`MADV_DONTNEED`

: No se prevén accesos próximos. La aplicación ha terminado por ahora de usar el intervalo y el núcleo puede liberar los recursos asociados.

: Si la operación tiene éxito, cambia el efecto de los accesos posteriores. Estos seguirán siendo posibles. En los mapeos compartidos de archivos, los anónimos compartidos y los mecanismos basados en shmem, como los segmentos de memoria compartida de System V, la memoria se repuebla con el contenido actualizado del archivo subyacente. En los mapeos anónimos privados se obtienen páginas llenas de ceros bajo demanda.

: En mapeos compartidos, el núcleo puede aplazar la liberación de las páginas hasta un momento oportuno. El tamaño del conjunto residente (`RSS`) del proceso que llama se reduce de inmediato.

: Se excluyen las páginas bloqueadas en memoria y las marcadas con el indicador interno `VM_PFNMAP`. Estas últimas pertenecen a áreas especiales que el subsistema de memoria virtual no gestiona. Suelen crearlas controladores de dispositivos que las mapean en el espacio de usuario.

: Desde Linux 5.18 se admiten páginas Huge TLB. En estos mapeos las direcciones deben alinearse con el tamaño de la página Huge TLB subyacente y la longitud se redondea hacia arriba a un múltiplo de ese tamaño.

### Valores de advice específicos de Linux

Los valores siguientes carecen de equivalente en `posix_madvise(3)` de POSIX. Otras implementaciones de `madvise()` pueden ofrecer equivalentes. Algunas operaciones cambian la semántica del acceso a memoria.

`MADV_REMOVE` (desde Linux 2.6.16)

: Libera las páginas del intervalo y el espacio de almacenamiento que las respalda. Equivale a abrir un hueco en la zona correspondiente del almacenamiento (véase `fallocate(2)`). Los accesos posteriores al intervalo devuelven ceros.

: El mapeo debe ser compartido y permitir la escritura. Se excluyen las páginas bloqueadas y las marcadas con `VM_PFNMAP`.

: Al principio solo `tmpfs(5)` admitía `MADV_REMOVE`. Desde Linux 3.5 también lo admite cualquier sistema de archivos que implemente el modo `FALLOC_FL_PUNCH_HOLE` de `fallocate(2)`. En los demás, la operación falla con `EOPNOTSUPP`.

: Linux 4.3 incorporó la compatibilidad con el sistema de archivos Huge TLB.

`MADV_DONTFORK` (desde Linux 2.6.16)

: Impide que el hijo disponga de las páginas del intervalo tras `fork(2)`. Así se evita que la copia en escritura cambie la ubicación física de una página si el padre escribe en ella después de `fork(2)`. Ese traslado causa problemas a los dispositivos que escriben en la página mediante DMA.

`MADV_DOFORK` (desde Linux 2.6.16)

: Anula `MADV_DONTFORK` y restablece la herencia predeterminada del mapeo en `fork(2)`.

`MADV_HWPOISON` (desde Linux 2.6.32)

: Marca como dañadas las páginas que delimitan `addr` y `size`. Las referencias posteriores se tratan como casos de corrupción de memoria por fallo físico. Requiere `CAP_SYS_ADMIN`. El proceso que llama puede recibir `SIGBUS` y la página puede quedar sin mapear.

: Sirve para probar el código que gestiona los errores de memoria. Requiere un núcleo configurado con `CONFIG_MEMORY_FAILURE`.

`MADV_MERGEABLE` (desde Linux 2.6.32)

: Activa la fusión de páginas idénticas (Kernel Samepage Merging, `KSM`) en el intervalo indicado por `addr` y `size`. El núcleo examina periódicamente las áreas de memoria de usuario marcadas como fusionables y sustituye las páginas idénticas por una sola protegida contra escritura. Si algún proceso quiere modificarla, se copia automáticamente. `KSM` solo fusiona páginas anónimas privadas (véase `mmap(2)`).

: `KSM` está pensado para aplicaciones que generan muchas copias de los mismos datos, como los sistemas de virtualización basados en `KVM`. Conviene usarlo con cautela por su posible coste de procesamiento. Véase `Documentation/admin-guide/mm/ksm.rst` en las fuentes de Linux.

: `MADV_MERGEABLE` y `MADV_UNMERGEABLE` requieren `CONFIG_KSM`.

`MADV_UNMERGEABLE` (desde Linux 2.6.32)

: Anula `MADV_MERGEABLE` en el intervalo indicado por `addr` y `size`. `KSM` vuelve a separar las páginas que había fusionado en él.

`MADV_SOFT_OFFLINE` (desde Linux 2.6.33)

: Retira del servicio las páginas del intervalo indicado por `addr` y `size` y conserva su contenido. En el siguiente acceso se verán los mismos datos en un marco de página física nuevo. El marco original deja de usarse y queda fuera de la gestión normal de memoria. La operación es transparente para el proceso que llama y conserva la semántica de sus accesos.

: Sirve para probar el código de gestión de errores de memoria. Requiere `CONFIG_MEMORY_FAILURE`.

`MADV_HUGEPAGE` (desde Linux 2.6.38)

: Habilita las páginas enormes transparentes (Transparent Huge Pages, `THP`) en el intervalo indicado por `addr` y `size`. El núcleo examina periódicamente las áreas candidatas para sustituir sus páginas por páginas enormes. También asigna estas directamente cuando la región está alineada de forma natural con su tamaño (véase `posix_memalign(2)`).

: Está pensado sobre todo para aplicaciones que mapean grandes volúmenes de datos y acceden a regiones amplias de una vez, como los sistemas de virtualización basados en `QEMU`. Es fácil desperdiciar memoria. Si solo se accede a 1 byte de un mapeo de 2 MB, pueden quedar ocupados 2 MB de memoria física en lugar de una página de 4 KB. Véase `Documentation/admin-guide/mm/transhuge.rst`.

: La mayoría de las configuraciones habituales ya ofrecen este comportamiento de forma predeterminada. `MADV_HUGEPAGE` interesa especialmente en sistemas empotrados donde puede ser necesario habilitar `THP` de forma selectiva. Debe usarse solo si el desarrollador conoce de antemano el patrón de acceso y sabe que activar `THP` no supondrá riesgo de aumentar el consumo de memoria de la aplicación.

: Desde Linux 5.4, la búsqueda y sustitución automáticas se aplican a páginas anónimas privadas (véase `mmap(2)`), de shmem y respaldadas por archivos. En todos los casos se exige alineación con el tamaño de página enorme. En mapeos de archivos, incluido tmpfs (véase `tmpfs(2)`), también se exige esa alineación dentro del archivo. Fuera de tmpfs, el archivo no debe estar abierto para escritura y el mapeo debe ser ejecutable.

: El área de memoria virtual (`VMA`) no puede tener las marcas `VM_NOHUGEPAGE`, `VM_HUGETLB`, `VM_IO`, `VM_DONTEXPAND`, `VM_MIXEDMAP` ni `VM_PFNMAP`. Tampoco puede ser memoria de pila ni estar respaldada por un dispositivo `DAX`, salvo que este se haya incorporado en caliente como `RAM` del sistema. El proceso solo puede tener activado `PR_SET_THP_DISABLE` si también está activo `PR_THP_DISABLE_EXCEPT_ADVISED` (véase `prctl(2)`).

: `MADV_HUGEPAGE`, `MADV_NOHUGEPAGE` y `MADV_COLLAPSE` requieren `CONFIG_TRANSPARENT_HUGEPAGE`. Para memoria de archivos o de shmem se requiere además `CONFIG_READ_ONLY_THP_FOR_FS`.

`MADV_NOHUGEPAGE` (desde Linux 2.6.38)

: Garantiza que el intervalo indicado por `addr` y `size` no estará respaldado por páginas enormes transparentes.

`MADV_COLLAPSE` (desde Linux 6.1)

: Intenta consolidar de forma síncrona las páginas de tamaño nativo del intervalo en páginas enormes transparentes (THP). Actúa sobre el estado actual de la memoria del proceso. No establece cambios persistentes ni garantías sobre cómo se mapearán o crearán las páginas o cómo se resolverán los futuros fallos de página.

: Admite páginas anónimas privadas (véase `mmap(2)`), de shmem y respaldadas por archivos. Véanse los requisitos generales de `THP` en `MADV_HUGEPAGE`. Cada `VMA` se trata de forma independiente. Si falla la consolidación de una región del tamaño y la alineación de una página enorme, se puede seguir intentando con el resto. `MADV_COLLAPSE` ajusta automáticamente los límites del intervalo a esa alineación.

: Primero se recuperan las páginas no residentes desde el área de intercambio o resolviendo los fallos de página. A continuación se copian en una página enorme recién asignada. Si las páginas nativas componen una misma página enorme mapeada mediante entradas `PTE` y están bien alineadas, puede consolidarse en el mismo sitio sin otra asignación. Las partes sin mapear se inicializan directamente a 0 en la nueva página. Cada región apta del tamaño y la alineación requeridos debe tener al menos una página respaldada ya por memoria física.

: `MADV_COLLAPSE` es independiente de los ajustes de `sysfs(5)` en `/sys/kernel/mm/transparent_hugepage`, tanto para decidir si procede usar `THP` como para asignar la memoria. Véase `Documentation/admin-guide/mm/transhuge.rst`. En archivos tmpfs también ignora la opción de montaje `huge=`. La asignación puede provocar recuperación directa de memoria, compactación o ambas, con independencia de los indicadores de la `VMA`, aunque se respeta `VM_NOHUGEPAGE`.

: En sistemas con varios nodos `NUMA`, la página enorme se asigna en el nodo que aporta más páginas de tamaño nativo.

: Si todas las regiones del tamaño y la alineación de una página enorme se han consolidado o ya eran THP mapeadas mediante `PMD`, la operación tiene éxito. Esto no garantiza nada sobre otros mapeos de la misma memoria. Si fallan varias regiones, `errno` solo recoge el último error.

`MADV_DONTDUMP` (desde Linux 3.4)

: Excluye del volcado de memoria del proceso las páginas del intervalo indicado por `addr` y `size`. Resulta útil para grandes áreas que se sabe que no aportan información al volcado. `MADV_DONTDUMP` tiene prioridad sobre la máscara de bits de `/proc/pid/coredump_filter` (véase `core(5)`).

`MADV_DODUMP` (desde Linux 3.4)

: Anula el efecto de `MADV_DONTDUMP`.

`MADV_FREE` (desde Linux 4.5)

: La aplicación ya no necesita las páginas del intervalo indicado por `addr` y `size`. El núcleo puede liberarlas o esperar hasta que haya presión de memoria. Una escritura en una página marcada que aún no se haya liberado cancela su liberación.

: Tras el éxito de `MADV_FREE`, los datos antiguos de las páginas modificadas que no se hayan escrito en el almacenamiento se perderán al liberarlas. Las escrituras posteriores tendrán éxito e impedirán que el núcleo descarte las páginas así modificadas, de modo que el proceso siempre verá lo que acaba de escribir. Sin escrituras posteriores, el núcleo podrá liberarlas en cualquier momento. Tras la liberación, los nuevos accesos obtendrán páginas llenas de ceros bajo demanda.

: Solo se aplica a páginas anónimas privadas (véase `mmap(2)`). Antes de Linux 4.12, en sistemas sin área de intercambio las páginas se liberaban de inmediato, independientemente de la presión de memoria.

`MADV_WIPEONFORK` (desde Linux 4.14)

: Tras `fork(2)`, el hijo recibe el intervalo lleno de ceros. En servidores que crean procesos hijo, esto evita transmitir datos sensibles de cada proceso, como semillas de generadores de números pseudoaleatorios (`PRNG`) o secretos criptográficos.

: Solo se aplica a páginas anónimas privadas (véase `mmap(2)`).

: En el hijo creado por `fork(2)`, `MADV_WIPEONFORK` sigue activo para el intervalo. `execve(2)` borra este ajuste.

`MADV_KEEPONFORK` (desde Linux 4.14)

: Anula el efecto de `MADV_WIPEONFORK`.

`MADV_COLD` (desde Linux 5.4)

: Desactiva las páginas del intervalo. Aumenta la probabilidad de recuperarlas si hay presión de memoria. La operación conserva los datos y puede ignorarse en las páginas donde no sea aplicable.

`MADV_PAGEOUT` (desde Linux 5.4)

: Recupera las páginas del intervalo para liberar la memoria que ocupan. Las páginas anónimas pasan al área de intercambio. Las respaldadas por archivos que se hayan modificado se escriben de nuevo en el almacenamiento correspondiente. La indicación puede ignorarse donde no sea aplicable.

`MADV_POPULATE_READ` (desde Linux 5.14)

: Prepara las tablas de páginas para lectura resolviendo por anticipado los fallos de página del intervalo como si se leyera de cada página. Se omite el acceso efectivo a memoria que seguiría a la resolución de cada fallo.

: A diferencia de `MAP_POPULATE`, comunica los errores, permite actuar sobre un mapeo existente completo o parcial y siempre prepara las tablas para lectura. Por ejemplo, permite cargar desde disco todo un archivo mapeado sin marcar sus páginas como modificadas. Así se evita tener que escribirlas de nuevo al expulsarlas de memoria.

: Según el mapeo, el núcleo mapea la página compartida de ceros, reserva memoria por adelantado o lee el archivo subyacente. En archivos con huecos puede haber o no reserva anticipada de bloques. Si la preparación falla, se devuelve un error sin generar `SIGBUS`.

: El éxito indica que todas las tablas de páginas se han preparado para lectura al menos una vez. En caso de fallo, algunas pueden haber quedado preparadas.

: Se excluyen los mapeos sin permiso de lectura y los especiales, como los marcados con los indicadores internos `VM_PFNMAP` o `VM_IO` y las regiones de memoria secreta creadas con `memfd_secret(2)`.

: Si se agota la memoria del sistema, el proceso puede terminar de forma forzosa en cualquier momento.

`MADV_POPULATE_WRITE` (desde Linux 5.14)

: Prepara las tablas de páginas para escritura resolviendo por anticipado los fallos de página del intervalo como si se escribiera en cada página. Se omite el acceso efectivo a memoria que seguiría a la resolución de cada fallo.

: A diferencia de `MAP_POPULATE`, comunica los errores, permite actuar sobre un mapeo existente completo o parcial y siempre prepara las tablas para escritura. Por ejemplo, permite reservar memoria de antemano y resolver la copia en escritura (CoW).

: Según el mapeo, el núcleo reserva memoria por adelantado o lee el archivo subyacente. En archivos con huecos se reservan bloques de antemano. Si la preparación falla, se devuelve un error sin generar `SIGBUS`.

: El éxito indica que todas las tablas de páginas se han preparado para escritura al menos una vez. En caso de fallo, algunas pueden haber quedado preparadas.

: Se excluyen los mapeos sin permiso de escritura y los especiales, como los marcados con los indicadores internos `VM_PFNMAP` o `VM_IO` y las regiones de memoria secreta creadas con `memfd_secret(2)`.

: Si se agota la memoria del sistema, el proceso puede terminar de forma forzosa en cualquier momento.

`MADV_GUARD_INSTALL` (desde Linux 6.13)

: Instala una región de guarda ligera en el intervalo indicado por `addr` y `size`. Cualquier lectura o escritura en él genera `SIGSEGV`.

: Sustituye los mapeos de páginas de memoria que haya en la región y conserva las guardas ligeras preexistentes.

: Antes de Linux 6.15 solo se admitían mapeos anónimos privados con permiso de escritura. Desde Linux 6.15 se admiten tanto mapeos anónimos como respaldados por archivos, incluidos los de solo lectura.

: El mapeo no puede estar bloqueado con `mlock()`, abarcar intervalos hugetlb ni contener mapeos especiales, como los marcados con los indicadores internos `VM_PFNMAP` o `VM_IO` o las regiones de memoria secreta creadas con `memfd_secret(2)`.

: Si el tipo de mapeo no es compatible, se devuelve `EINVAL`.

: Es más eficiente que mapear una región nueva con `PROT_NONE`. Basta modificar las tablas de páginas del mapeo existente, sin crear mapeos ni consumir memoria adicional.

: Las guardas se conservan tras `fork(2)`, salvo en las partes sujetas a `MADV_WIPEONFORK`. Tampoco las eliminan `MADV_DONTNEED`, `MADV_FREE`, `MADV_PAGEOUT` ni `MADV_COLD`.

: Fallan los intentos de aplicar `mlock(2)`, `MADV_POPULATE_READ` o `MADV_POPULATE_WRITE` a estas regiones.

: Si se cambian los atributos del mapeo, se divide o se desmapea en parte, se conservan las guardas de las zonas que sigan mapeadas.

: Si `mremap(2)` mueve el mapeo, las guardas se desplazan con él.

: Las guardas desaparecen al desmapear la región, al destruirse el proceso o al aplicar `MADV_GUARD_REMOVE`.

`MADV_GUARD_REMOVE` (desde Linux 6.13)

: Elimina las guardas ligeras del intervalo indicado por `addr` y `size`.

: Conserva los demás mapeos. Admite los mismos tipos que `MADV_GUARD_INSTALL` y además los bloqueados mediante `mlock()`. En los demás casos devuelve `EINVAL`.

: Una vez retiradas las guardas, esas zonas se comportan como regiones vacías del mapeo que las contiene. En mapeos anónimos privados se obtienen páginas llenas de ceros bajo demanda. En los respaldados por archivos se recupera el contenido actualizado del archivo subyacente.

: Las páginas enormes transparentes que se encuentren se conservan.

## Valor de retorno

En caso de éxito, `madvise()` devuelve cero. En caso de error, devuelve −1 y establece `errno` para indicar la causa.

## Errores

`EACCES`

: `MADV_REMOVE` requiere un mapeo compartido con permiso de escritura y el intervalo no cumple ese requisito.

`EAGAIN`

: Un recurso del núcleo no estaba disponible temporalmente.

`EBADF`

: El mapeo existe, pero el área mapea un objeto que no es un archivo.

`EBUSY`

: Con `MADV_COLLAPSE`, no se pudo contabilizar la página enorme en el cgroup porque se superó su límite.

`EBUSY`

: Con `MADV_SOFT_OFFLINE`, no se pudo retirar del servicio alguna página del intervalo. Puede estar en uso o bloqueada.

`EFAULT`

: Con `MADV_POPULATE_READ` o `MADV_POPULATE_WRITE`, la preparación de las tablas falló porque el acceso real habría generado `SIGBUS` por una causa distinta de una página marcada como dañada por hardware (por ejemplo, mediante `MADV_HWPOISON`).

`EINVAL`

: `addr` no está alineada con una página o `size` es negativo.

`EINVAL`

: El valor de `advice` no es válido.

`EINVAL`

: Con `MADV_COLD` o `MADV_PAGEOUT`, el intervalo incluye páginas bloqueadas, Huge TLB o marcadas con `VM_PFNMAP`.

`EINVAL`

: Con `MADV_DONTNEED` o `MADV_REMOVE`, el intervalo incluye páginas bloqueadas, Huge TLB o marcadas con `VM_PFNMAP`.

`EINVAL`

: Se indicó `MADV_MERGEABLE` o `MADV_UNMERGEABLE` y el núcleo se configuró sin `CONFIG_KSM`.

`EINVAL`

: Con `MADV_FREE` o `MADV_WIPEONFORK`, el intervalo incluye zonas respaldadas por archivos, de tipo Huge TLB o marcadas con `MAP_SHARED` o `VM_PFNMAP`.

`EINVAL`

: Con `MADV_POPULATE_READ` o `MADV_POPULATE_WRITE`, el intervalo incluye zonas con permisos insuficientes o mapeos especiales, como los marcados con `VM_IO` o `VM_PFNMAP` o las regiones de memoria secreta creadas con `memfd_secret(2)`.

`EINVAL`

: Con `MADV_GUARD_INSTALL` o `MADV_GUARD_REMOVE`, el intervalo contiene un mapeo incompatible.

`EIO`

: Con `MADV_WILLNEED`, cargar el área en memoria superaría el tamaño máximo del conjunto residente del proceso.

`ENOMEM`

: Con `MADV_WILLNEED`, faltó memoria para cargar las páginas.

`ENOMEM`

: Con `MADV_COLLAPSE`, faltó memoria para asignar una página enorme.

`ENOMEM`

: Hay direcciones del intervalo sin mapear o fuera del espacio de direcciones del proceso.

`ENOMEM`

: Con `MADV_POPULATE_READ` o `MADV_POPULATE_WRITE`, faltó memoria para preparar las tablas de páginas.

`EPERM`

: Se indicó `MADV_HWPOISON` y el proceso carece de la capacidad `CAP_SYS_ADMIN`.

`EHWPOISON`

: Con `MADV_POPULATE_READ` o `MADV_POPULATE_WRITE`, la preparación de las tablas falló al encontrar una página marcada como dañada por hardware, por ejemplo mediante `MADV_HWPOISON`.

## Versiones

Muchas implementaciones ofrecen esta llamada con diversos valores de `advice`. Suelen admitir al menos los valores convencionales descritos anteriormente, con algunas diferencias de significado.

POSIX.1-2001 describe `posix_madvise(3)` con las constantes `POSIX_MADV_NORMAL`, `POSIX_MADV_RANDOM`, `POSIX_MADV_SEQUENTIAL`, `POSIX_MADV_WILLNEED` y `POSIX_MADV_DONTNEED`, entre otras. Su comportamiento se aproxima al de los valores de nombre similar descritos aquí.

### Linux

Linux exige que `addr` esté alineada con una página y permite que `size` valga cero. Si hay partes del intervalo sin mapear, `madvise()` las omite y aplica la operación al resto, aunque comunica el error `ENOMEM`.

Para comprobar si el núcleo admite un valor de `advice`, se puede usar `madvise(0, 0, advice)`. Devuelve cero si y solo si lo admite.

## Estándares

Ninguno.

## Historia

Apareció en 4.4BSD.

Desde Linux 3.18, la disponibilidad de esta llamada es opcional y depende de `CONFIG_ADVISE_SYSCALLS`.

## Véase también

`getrlimit(2)`, `memfd_secret(2)`, `mincore(2)`, `mmap(2)`, `mprotect(2)`, `msync(2)`, `munmap(2)`, `prctl(2)`, `process_madvise(2)`, `posix_madvise(3)`, `core(5)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
