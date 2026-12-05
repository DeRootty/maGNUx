# 3.7. Opciones que controlan OpenMP y OpenACC

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** texto completo de la sección según el bloque 0016; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.  
**Original:** [gcc/doc/invoke.texi, líneas 5489–5612](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L5489-L5612) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.  
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- @node OpenMP and OpenACC Options
@cindex OpenMP options
@cindex OpenACC options
-->

GCC admite las extensiones OpenMP de los lenguajes C, C++ y Fortran mediante la opción `-fopenmp`. De manera similar, admite las extensiones OpenACC en los tres lenguajes mediante `-fopenacc`. Véanse [OpenMP](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/OpenMP.html) y [OpenACC](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/OpenACC.html) en el manual original para obtener una visión general de estas extensiones.

<!-- @xref{OpenMP} and @ref{OpenACC}
@table @gcctabopt
@opindex foffload
@cindex Offloading targets
@cindex OpenACC offloading targets
@cindex OpenMP offloading targets
-->

### -foffload=disable
### -foffload=default
### -foffload=target-list

Especifica para qué objetivos de descarga de cómputo (*offload targets*) de OpenMP y OpenACC debe generarse código. El comportamiento predeterminado, equivalente a `-foffload=default`, consiste en generar código para todos los objetivos de descarga de cómputo admitidos. La forma `-foffload=disable` genera código únicamente para la ejecución de respaldo en el anfitrión (*host fallback*), mientras que `-foffload=target-list` genera código únicamente para la lista especificada de objetivos de descarga de cómputo, separados por comas.

Los objetivos de descarga de cómputo se especifican en el formato interno de tripletes de objetivo de GCC. Se puede ejecutar el compilador con `-v` para mostrar la lista de objetivos de descarga de cómputo configurados bajo `OFFLOAD_TARGET_NAMES`.

<!-- @opindex foffload-options
@cindex Offloading options
@cindex OpenACC offloading options
@cindex OpenMP offloading options
-->

### -foffload-options=options
### -foffload-options=target-triplet-list=options

Con `-foffload-options=options`, GCC pasa las opciones especificadas (*options*) a los compiladores de todos los objetivos de descarga de cómputo habilitados. Se pueden especificarse opciones que solo se apliquen a uno o varios objetivos concretos utilizando la forma `-foffload-options=target-list=options`. *target-list* es una lista separada por comas, en el mismo formato que el de la opción `-foffload=`.

Ejemplos típicos de líneas de órdenes:

~~~sh
-foffload-options='-fno-math-errno -ffinite-math-only' \
        -foffload-options=nvptx-none=-latomic
-foffload-options=amdgcn-amdhsa=-march=gfx906
~~~

<!-- @opindex fopenacc
@opindex fno-openacc
@cindex OpenACC accelerator programming
-->

### -fopenacc

Habilita el tratamiento de las directivas OpenACC `#pragma acc` en C/C++, `!$acc` en Fortran de formato libre y `!$acc`, `c$acc` y `*$acc` en Fortran de formato fijo. Esta opción implica `-pthread` y, por tanto, solo se admite en los objetivos que ofrecen soporte para `-pthread`.

<!-- @opindex fopenacc-dim -->

### -fopenacc-dim=geom

Especifica las dimensiones de cómputo predeterminadas para las regiones paralelas de descarga de cómputo que no las especifiquen explícitamente. El valor *geom* es una terna de tamaños separados por `:`, en el orden *gang*, *worker* y *vector*. Puede omitirse un tamaño para utilizar un valor predeterminado específico del objetivo.

<!-- @opindex fopenmp
@opindex fno-openmp
@cindex OpenMP parallel
-->

### -fopenmp

Habilita el tratamiento de las directivas OpenMP `#pragma omp`, `[[omp::decl(...)]]`, `[[omp::directive(...)]]` y `[[omp::sequence(...)]]` en C/C++. En Fortran, habilita `!$omp` y el centinela de compilación condicional `!$`. En Fortran de formato fijo, los centinelas también pueden comenzar con `c` o `*`.

Esta opción implica `-pthread` y, por tanto, solo se admite en los objetivos que ofrecen soporte para `-pthread`. `-fopenmp` implica `-fopenmp-simd`.

<!-- @opindex fopenmp-simd
@opindex fno-openmp-simd
@cindex OpenMP SIMD
@cindex SIMD
-->

### -fopenmp-simd

Habilita el tratamiento de las directivas `simd`, `declare simd`, `declare reduction`, `assume`, `ordered`, `scan` y `loop` de OpenMP, así como de las directivas combinadas o compuestas que tienen `simd` como componente, mediante `#pragma omp`, `[[omp::directive(...)]]`, `[[omp::sequence(...)]]` y `[[omp::decl(...)]]` en C/C++, y `!$omp` en Fortran. Además, habilita el centinela de compilación condicional `!$` en Fortran. En Fortran de formato fijo, los centinelas también pueden comenzar con `c` o `*`. Las demás directivas OpenMP se ignoran. A menos que se especifique adicionalmente `-fopenmp`, la región `loop` queda vinculada a la región de tarea actual, independientemente de la cláusula `bind` especificada.

<!-- @opindex fopenmp-target-simd-clone
@opindex fno-openmp-target-simd-clone
@cindex OpenMP target SIMD clone
-->

### -fopenmp-target-simd-clone
### -fopenmp-target-simd-clone=device-type

Además de generar clones SIMD para las funciones marcadas con la directiva `declare simd`, cuando esta opción está activa GCC también genera clones aptos para la vectorización de las funciones marcadas con la directiva OpenMP `declare target`. *device-type* puede ser uno de los valores `none`, `host`, `nohost` y `any`, que corresponden a las palabras clave de la cláusula `device_type` de la directiva `declare target`; los clones se generan para la intersección de los dispositivos especificados. `-fopenmp-target-simd-clone` equivale a `-fopenmp-target-simd-clone=any` y `-fno-openmp-target-simd-clone` equivale a `-fopenmp-target-simd-clone=none`.

Con `-O2` y niveles superiores (pero no con `-Os` ni `-Og`), el valor predeterminado de esta optimización es `-fopenmp-target-simd-clone=nohost`; en los demás casos está desactivada de manera predeterminada.

<!-- @end table -->

---

**Nota editorial (fuera de la traducción):** se adopta «descarga de cómputo» para *offloading* y se mantienen los identificadores técnicos de OpenMP y OpenACC en su forma original. El bloque 0016 cubre las líneas 5489–5612 y cierra la sección. Los ejemplos no se han ejecutado. Las referencias externas y la fidelidad al HTML oficial quedan pendientes de cotejo; las marcas de índice se conservan para su reconstrucción posterior.

**Continuación:** [3.8 — Formato de diagnósticos](03-08-formato-diagnosticos.md), bloques 0017–0020. Véase el [registro de entregas](registro-bloques.md) para el punto actual de la cola.

[Anterior: 3.6](03-06-dialectos-objc.md) · [Índice](README.md) · [Siguiente: 3.8](03-08-formato-diagnosticos.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
