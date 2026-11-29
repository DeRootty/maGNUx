# 3.20. Opciones específicas del objetivo de compilación

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial, bloques 0095–0096; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [invoke.texi, líneas 21145–21600](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L21145-L21600), blob `9207a021e64224b74d5019719c3d7e39a2663807`. GCC 16.1.0.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0095, invoke.texi 21145–21414 -->

<!-- @node Target-Specific Options -->

<!-- @cindex submodel options -->

<!-- @cindex hardware-specific options -->

<!-- @cindex target-specific options -->

<!-- @cindex machine-specific options -->

<!-- @cindex architecture-specific options -->

<!-- @cindex operating-system-specific options -->

Cada máquina objetivo admitida por GCC puede tener sus propias opciones, por ejemplo, para permitir compilar para una variante concreta de procesador o ABI, o controlar optimizaciones específicas de esa máquina. De igual modo, GCC dispone de opciones específicas de determinados sistemas operativos o entornos de ejecución del objetivo.

Por convención, los nombres de opciones específicas de máquina comienzan por `-m`. Algunas configuraciones del compilador también admiten opciones específicas del objetivo adicionales, normalmente por compatibilidad con otros compiladores de la misma plataforma.

<!-- @c This list is ordered alphanumerically by subsection name. -->

<!-- @c It should be the same order and spelling as these options are listed -->

<!-- @c in Target-Specific Options -->

<!-- @menu -->

**Índice original de objetivos:**

- AArch64
- Adapteva Epiphany
- AMD GCN
- ARC
- ARM
- AVR
- Blackfin
- C6X
- CRIS
- C-SKY
- Cygwin and MinGW
- Darwin
- DEC Alpha
- eBPF
- FR30
- FRV
- FT32
- GNU/Linux
- H8/300
- HPPA
- IA-64
- LM32
- LoongArch
- LynxOS
- M32C
- M32R/D
- M680x0
- MCore
- MicroBlaze
- MIPS
- MMIX
- MN10300
- Moxie
- MSP430
- NDS32
- Nvidia PTX
- OpenRISC
- PDP-11
- Picolibc
- PowerPC
- PRU
- RISC-V
- RL78
- RS/6000 and PowerPC
- RX
- S/390 and zSeries
- SH
- Solaris 2
- SPARC
- System V
- V850
- VAX
- Visium
- VMS
- VxWorks
- x86
- x86 Windows
- Xstormy16
- Xtensa
- zSeries

<!-- @end menu -->

<!-- @node AArch64 Options -->

## AArch64 — Opciones

<!-- @cindex AArch64 Options -->

Estas opciones se definen para implementaciones AArch64:

<!-- @table @gcctabopt -->

<!-- @opindex mabi -->

### -mabi=name

Genera código para el modelo de datos especificado. Los valores permitidos son `ilp32`, para un modelo similar a SysV en el que int, long int y los punteros son de 32 bits, y `lp64`, para un modelo similar a SysV en el que int es de 32 bits, pero long int y los punteros son de 64 bits.

El valor predeterminado depende de la configuración específica del objetivo. Obsérvese que las ABI LP64 e ILP32 no son compatibles en el enlace; debe compilar todo el programa con la misma ABI y enlazar con un conjunto compatible de bibliotecas.

El modelo `ilp32` está obsoleto.

<!-- @opindex mbig-endian -->

### -mbig-endian

Genera código big-endian. Es el valor predeterminado cuando GCC se configura para un objetivo `aarch64_be-*-*`.

<!-- @opindex mlittle-endian -->

### -mlittle-endian

Genera código little-endian. Es el valor predeterminado cuando GCC se configura para un objetivo `aarch64-*-*`, pero no para `aarch64_be-*-*`.

<!-- @opindex menable-sysreg-checking -->

### -menable-sysreg-checking

Genera un mensaje de error si se intenta acceder a un registro del sistema que no está disponible en la arquitectura objetivo.

<!-- @opindex mgeneral-regs-only -->

### -mgeneral-regs-only

Genera código que utiliza únicamente registros de propósito general. Impide al compilador utilizar registros de coma flotante y Advanced SIMD, pero no impone restricciones al ensamblador.

<!-- @opindex mcmodel= -->

<!-- @opindex mcmodel=tiny -->

### -mcmodel=tiny

Genera código para el modelo tiny. El programa y sus símbolos definidos estáticamente deben encontrarse a una distancia mutua de 1 MB como máximo. Los programas pueden enlazarse estática o dinámicamente.

<!-- @opindex mcmodel=small -->

### -mcmodel=small

Genera código para el modelo small. El programa y sus símbolos definidos estáticamente deben encontrarse a una distancia mutua de 4 GB como máximo. Los programas pueden enlazarse estática o dinámicamente. Es el modelo predeterminado.

<!-- @opindex mcmodel=large -->

### -mcmodel=large

Genera código para el modelo large. No presupone nada sobre direcciones y tamaños de secciones. Los programas solo pueden enlazarse estáticamente. `-mcmodel=large` es incompatible con `-mabi=ilp32`, `-fpic` y `-fPIC`.

### -mtp=name

<!-- @opindex mtp -->

Especifica el registro del sistema que se utilizará como puntero de hilo. Los valores válidos son `tpidr_el0`, `tpidrro_el0`, `tpidr_el1`, `tpidr_el2`, `tpidr_el3`. Por compatibilidad con versiones anteriores se aceptan también `el0`, `el1`, `el2`, `el3`. El ajuste predeterminado es `tpidr_el0`. Se recomienda compilar todo el código destinado a interoperar con el mismo valor, para evitar acceder a un puntero de hilo distinto desde un nivel de excepción incorrecto.

<!-- @opindex mstrict-align -->

<!-- @opindex mno-strict-align -->

### -mstrict-align

### -mno-strict-align

Evita o permite generar accesos a memoria que podrían no estar alineados con un límite natural de objeto, según la especificación de la arquitectura.

<!-- @opindex momit-leaf-frame-pointer -->

<!-- @opindex mno-omit-leaf-frame-pointer -->

### -momit-leaf-frame-pointer

### -mno-omit-leaf-frame-pointer

Omite o conserva el puntero de marco en funciones hoja. El primer comportamiento es el predeterminado.

<!-- @opindex mstack-protector-guard -->

<!-- @opindex mstack-protector-guard-reg -->

<!-- @opindex mstack-protector-guard-offset -->

### -mstack-protector-guard=guard

### -mstack-protector-guard-reg=reg

### -mstack-protector-guard-offset=offset

Genera código de protección de pila utilizando un canario en guard. Las ubicaciones admitidas son `global` para un canario global o `sysreg` para un canario en un registro del sistema apropiado.

Con la segunda elección, @option{-mstack-protector-guard-reg=reg} y @option{-mstack-protector-guard-offset=offset} especifican además qué registro del sistema sirve como base para leer el canario y desde qué desplazamiento respecto a esa base. No hay registro ni desplazamiento predeterminados, ya que está destinado exclusivamente al kernel Linux.

<!-- @opindex mtls-dialect=desc -->

### -mtls-dialect=desc

Utiliza descriptores TLS como mecanismo de almacenamiento local al hilo para accesos dinámicos a variables TLS. Es el valor predeterminado.

<!-- @opindex mtls-dialect=traditional -->

### -mtls-dialect=traditional

Utiliza TLS tradicional como mecanismo de almacenamiento local al hilo para accesos dinámicos a variables TLS.

<!-- @opindex mtls-size -->

### -mtls-size=size

Especifica el tamaño en bits de los desplazamientos inmediatos TLS. Los valores válidos son 12, 24, 32, 48. Requiere binutils 2.26 o posterior.

<!-- @opindex mfix-cortex-a53-835769 -->

<!-- @opindex mno-fix-cortex-a53-835769 -->

### -mfix-cortex-a53-835769

### -mno-fix-cortex-a53-835769

Habilita o deshabilita la solución alternativa para la errata ARM Cortex-A53 835769. Consiste en insertar una instrucción NOP entre instrucciones de memoria e instrucciones de multiplicación-acumulación de enteros de 64 bits. Se ignora si se especifica una arquitectura o CPU que no necesita la solución.

<!-- @opindex mfix-cortex-a53-843419 -->

<!-- @opindex mno-fix-cortex-a53-843419 -->

### -mfix-cortex-a53-843419

### -mno-fix-cortex-a53-843419

Habilita o deshabilita la solución alternativa para la errata ARM Cortex-A53 843419. Se aplica en tiempo de enlace y este indicador solo transmite la opción correspondiente al enlazador. Se ignora si se especifica una arquitectura o CPU que no la necesita.

<!-- @opindex mlow-precision-recip-sqrt -->

<!-- @opindex mno-low-precision-recip-sqrt -->

### -mlow-precision-recip-sqrt

### -mno-low-precision-recip-sqrt

Habilita o deshabilita la aproximación de la raíz cuadrada recíproca. Solo tiene efecto junto con `-ffast-math` o `-funsafe-math-optimizations`. Reduce la precisión de los resultados a unos 16 bits en precisión simple y 32 bits en doble precisión.

<!-- @opindex mlow-precision-sqrt -->

<!-- @opindex mno-low-precision-sqrt -->

### -mlow-precision-sqrt

### -mno-low-precision-sqrt

Habilita o deshabilita la aproximación de raíz cuadrada. Solo tiene efecto junto con `-ffast-math` o `-funsafe-math-optimizations`. Reduce la precisión de los resultados a unos 16 bits en precisión simple y 32 bits en doble precisión. Si se habilita, implica `-mlow-precision-recip-sqrt`.

<!-- @opindex mlow-precision-div -->

<!-- @opindex mno-low-precision-div -->

### -mlow-precision-div

### -mno-low-precision-div

Habilita o deshabilita la aproximación de división. Solo tiene efecto junto con `-ffast-math` o `-funsafe-math-optimizations`. Reduce la precisión de los resultados de división a unos 16 bits en precisión simple y 32 bits en doble precisión.

<!-- @opindex mtrack-speculation -->

<!-- @opindex mno-track-speculation -->

### -mtrack-speculation

### -mno-track-speculation

Habilita o deshabilita la generación de código adicional para seguir la ejecución especulativa a través de saltos condicionales. El compilador puede utilizar ese estado de seguimiento al expandir llamadas a `__builtin_speculation_safe_value` para generar una secuencia de código más eficiente.

<!-- @opindex moutline-atomics -->

<!-- @opindex mno-outline-atomics -->

<!-- Bloque 0096, invoke.texi 21415–21600 -->

### -moutline-atomics

### -mno-outline-atomics

Habilita o deshabilita llamadas a auxiliares fuera de línea para implementar operaciones atómicas. Estos auxiliares determinan en ejecución si pueden utilizarse las instrucciones LSE de ARMv8.1-A; si no, utilizan las instrucciones de carga/almacenamiento exclusivos de la ISA ARMv8.0 base.

Solo se aplica al compilar para el conjunto de instrucciones ARMv8.0 base. Si se utiliza una revisión posterior, por ejemplo `-march=armv8.1-a` o `-march=armv8-a+lse`, se utilizan directamente las instrucciones ARMv8.1-Atomics. Lo mismo sucede con `-mcpu=` cuando la CPU seleccionada admite `lse`. Está habilitada de manera predeterminada.

<!-- @opindex mmax-vectorization -->

<!-- @opindex mno-max-vectorization -->

### -mmax-vectorization

### -mno-max-vectorization

Habilita o deshabilita una modificación del modelo de costes del vectorizador que hace que la vectorización siempre parezca rentable. Puede combinarse con `-mautovec-preference`, permitiendo controlar con precisión qué ISA se utiliza para la vectorización automática. A diferencia de `-fno-vect-cost-model` o `-fvect-cost-model=unlimited`, no desactiva la comparación de costes entre modos vectoriales distintos.

<!-- @opindex mautovec-preference -->

### -mautovec-preference=name

Fuerza una estrategia de selección de ISA para vectorización automática. Los posibles valores de name son:

<!-- @table @samp -->

#### default

Utiliza las heurísticas predeterminadas.

#### asimd-only

Utiliza únicamente Advanced SIMD para vectorización automática.

#### sve-only

Utiliza únicamente SVE para vectorización automática.

#### prefer-asimd

Utiliza Advanced SIMD y SVE. Prefiere Advanced SIMD cuando se considera que los costes son iguales.

#### prefer-sve

Utiliza Advanced SIMD y SVE. Prefiere SVE cuando se considera que los costes son iguales.

<!-- @end table -->

Para obtener el mejor rendimiento se recomienda encarecidamente utilizar `-mcpu` o `-mtune` en su lugar. Este parámetro solo debería utilizarse para explorar código.

<!-- @opindex march -->

### -march=name

Especifica el nombre de la arquitectura objetivo y, opcionalmente, uno o varios modificadores de características. Tiene la forma `-march=arch{+[no]feature}*`.

La tabla siguiente resume los valores permitidos de arch y las características que habilitan de manera predeterminada:

<!-- @multitable @columnfractions 0.20 0.20 0.60 -->

| arch (valor) | Arquitectura | Incluye por defecto |
| --- | --- | --- |
| `armv8-a` | Armv8-A | `+fp`, `+simd` |
| `armv8.1-a` | Armv8.1-A | `armv8-a`, `+crc`, `+lse`, `+rdma` |
| `armv8.2-a` | Armv8.2-A | `armv8.1-a` |
| `armv8.3-a` | Armv8.3-A | `armv8.2-a`, `+pauth`, `+fcma`, `+jscvt` |
| `armv8.4-a` | Armv8.4-A | `armv8.3-a`, `+flagm`, `+fp16fml`, `+dotprod`, `+rcpc2` |
| `armv8.5-a` | Armv8.5-A | `armv8.4-a`, `+sb`, `+ssbs`, `+predres`, `+frintts`, `+flagm2` |
| `armv8.6-a` | Armv8.6-A | `armv8.5-a`, `+bf16`, `+i8mm` |
| `armv8.7-a` | Armv8.7-A | `armv8.6-a`, `+wfxt`, `+xs` |
| `armv8.8-a` | Armv8.8-a | `armv8.7-a`, `+mops` |
| `armv8.9-a` | Armv8.9-a | `armv8.8-a` |
| `armv9-a` | Armv9-A | `armv8.5-a`, `+sve`, `+sve2` |
| `armv9.1-a` | Armv9.1-A | `armv9-a`, `+bf16`, `+i8mm` |
| `armv9.2-a` | Armv9.2-A | `armv9.1-a`, `+wfxt`, `+xs` |
| `armv9.3-a` | Armv9.3-A | `armv9.2-a`, `+mops` |
| `armv9.4-a` | Armv9.4-A | `armv9.3-a`, `+sve2p1` |
| `armv9.5-a` | Armv9.5-A | `armv9.4-a`, `cpa`, `+faminmax`, `+lut` |
| `armv8-r` | Armv8-R | `armv8-r` |

<!-- @end multitable -->

El valor `native` está disponible en GNU/Linux AArch64 nativo y hace que el compilador seleccione la arquitectura del anfitrión. No tiene efecto si el compilador no puede reconocerla. Si se proporciona `-march=native` sin otra opción `-mcpu` o `-mtune`, GCC selecciona la CPU anfitriona tanto para el ajuste de rendimiento como para las características de arquitectura. Es decir, `-march=native` se trata como `-mcpu=native`.

Los valores permitidos de feature se enumeran en la subsección «Modificadores de características de -march y -mcpu». Si se especifican modificadores contradictorios, se utiliza el situado más a la derecha.

GCC utiliza name para determinar qué instrucciones puede emitir al generar ensamblador. Si se especifica `-march` sin `-mtune` ni `-mcpu`, el código se ajusta para funcionar bien en una variedad de procesadores que implementan la arquitectura objetivo.

<!-- @opindex mtune -->

### -mtune=name

Especifica el nombre del procesador objetivo para el que GCC debe ajustar el rendimiento del código. Los valores permitidos son: `generic`, `cortex-a35`, `cortex-a53`, `cortex-a55`, `cortex-a57`, `cortex-a72`, `cortex-a73`, `cortex-a75`, `cortex-a76`, `cortex-a76ae`, `cortex-a77`, `cortex-a65`, `cortex-a65ae`, `cortex-a34`, `cortex-a78`, `cortex-a78ae`, `cortex-a78c`, `ares`, `exynos-m1`, `emag`, `falkor`, `oryon-1`, `neoverse-512tvb`, `neoverse-e1`, `neoverse-n1`, `neoverse-n2`, `neoverse-v1`, `neoverse-v2`, `grace`, `neoverse-v3`, `neoverse-v3ae`, `armagicpu`, `neoverse-n3`, `olympus`, `cortex-a725`, `cortex-x925`, `qdf24xx`, `saphira`, `phecda`, `xgene1`, `vulcan`, `octeontx`, `octeontx81`, `octeontx83`, `octeontx2`, `octeontx2t98`, `octeontx2t96`, `octeontx2t93`, `octeontx2f95`, `octeontx2f95n`, `octeontx2f95mm`, `a64fx`, `fujitsu-monaka`, `thunderx`, `thunderxt88`, `thunderxt88p1`, `thunderxt81`, `tsv110`, `hip12`, `thunderxt83`, `thunderx2t99`, `thunderx3t110`, `zeus`, `cortex-a57.cortex-a53`, `cortex-a72.cortex-a53`, `cortex-a73.cortex-a35`, `cortex-a73.cortex-a53`, `cortex-a75.cortex-a55`, `cortex-a76.cortex-a55`, `cortex-r82`, `cortex-r82ae`, `cortex-x1`, `cortex-x1c`, `cortex-x2`, `cortex-x3`, `cortex-x4`, `cortex-a510`, `cortex-a520`, `cortex-a520ae`, `cortex-a710`, `cortex-a715`, `cortex-a720`, `cortex-a720ae`, `ampere1`, `ampere1a`, `ampere1b`, `ampere1c`, `cobalt-100`, `apple-m1`, `apple-m2`, `apple-m3`, `apple-m4`, `apple-m5`, `c1-nano`, `c1-pro`, `c1-premium`, `c1-ultra`, `native`.

Los valores `cortex-a57.cortex-a53`, `cortex-a72.cortex-a53`, `cortex-a73.cortex-a35`, `cortex-a73.cortex-a53`, `cortex-a75.cortex-a55`, `cortex-a76.cortex-a55`, `apple-m1`, `apple-m2`, `apple-m3`, `gb10` indican que GCC debe ajustar para un sistema big.LITTLE.

El valor `neoverse-512tvb` indica que GCC debe ajustar para núcleos Neoverse que (a) implementan SVE y (b) tienen un ancho de banda vectorial total de 512 bits por ciclo. Es decir, núcleos que pueden ejecutar cuatro instrucciones aritméticas Advanced SIMD de 128 bits por ciclo y un número equivalente de instrucciones aritméticas SVE por ciclo (dos para SVE de 256 bits y cuatro para SVE de 128 bits). Es más general que ajustar para un núcleo concreto como Neoverse V1, pero más específico que el ajuste predeterminado descrito a continuación.

Además, en sistemas GNU/Linux AArch64 nativos, `native` ajusta el rendimiento al anfitrión. No tiene efecto si el compilador no puede reconocer el procesador del anfitrión.

Cuando no se especifica ninguna de `-mtune=`, `-mcpu=` o `-march=`, el código se ajusta para funcionar bien en una variedad de procesadores objetivo.

No puede añadirse a esta opción un sufijo de modificadores de características.

<!-- @opindex mcpu -->

### -mcpu=name

Especifica el nombre del procesador objetivo, opcionalmente con uno o varios modificadores de características. Tiene la forma `-mcpu=cpu{+[no]feature}*`, donde los valores permitidos de cpu coinciden con los de `-mtune`. Los de feature se documentan en la subsección «Modificadores de características de -march y -mcpu». En caso de conflicto, prevalece el modificador situado más a la derecha.

GCC utiliza name para determinar qué instrucciones puede emitir al generar ensamblador (como `-march`) y el procesador para el que ajustar el rendimiento (como `-mtune`). Cuando se combina con `-march` o `-mtune`, estas opciones prevalecen sobre la parte correspondiente.

`-mcpu=neoverse-512tvb` es especial: no alude a un núcleo concreto, sino a todos los Neoverse que (a) implementan SVE y (b) tienen un ancho de banda vectorial total de 512 bits por ciclo. Salvo anulación mediante `-march`, genera código ejecutable en Neoverse V1, el primer núcleo Neoverse con esas propiedades. Salvo anulación mediante `-mtune`, ajusta el código del mismo modo que `-mtune=neoverse-512tvb`.

<!-- @opindex moverride -->

---

**Nota editorial:** se conservan las marcas Texinfo como comentarios y las opciones en el orden de la fuente; las variantes se presentan como encabezados consecutivos. La tabla de arquitecturas conserva sus valores originales. Revisión humana y cotejo HTML pendientes.

**Punto de continuación:** bloque `0097-03-20-invoke.texi`.

[Anterior: 3.19](03-19-desarrolladores.md) · [Índice](README.md)
