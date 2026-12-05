# 3.20. Opciones específicas del objetivo de compilación

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción completa según la cola Texinfo, bloques 0095–0164; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [invoke.texi, líneas 21145–37451](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L21145-L37451), blob `9207a021e64224b74d5019719c3d7e39a2663807`; [avr-mmcu.texi, líneas 1–83](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/avr-mmcu.texi#L1-L83), blob `37c4a41d53fd55f7ea4e561dc4ded7ecbe2cf435`; [riscv-ext.texi, líneas 1–753](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/riscv-ext.texi#L1-L753), blob `36b4dff31ff4d58e45aa3a1a9730d3fd5a75ba7e`; [riscv-mcpu.texi, líneas 1–97](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/riscv-mcpu.texi#L1-L97), blob `f7b03a8f40fb14652322fd4d2df5e6b38f74bd75`; [riscv-mtune.texi, líneas 1–67](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/riscv-mtune.texi#L1-L67), blob `6865bd6fbf708f36e4cfe41c20876fbca2991922`. GCC 16.1.0.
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

El valor predeterminado depende de la configuración específica del objetivo. Cabe señalar que las ABI LP64 e ILP32 no son compatibles en el enlace; se debe compilar todo el programa con la misma ABI y enlazar con un conjunto compatible de bibliotecas.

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

Con la segunda elección, `-mstack-protector-guard-reg=reg` y `-mstack-protector-guard-offset=offset` especifican además qué registro del sistema sirve como base para leer el canario y desde qué desplazamiento respecto a esa base. No hay registro ni desplazamiento predeterminados, ya que está destinado exclusivamente al kernel Linux.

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


<!-- Bloque 0097, invoke.texi 21601–21826 -->

### -moverride=string

Anula decisiones de ajuste tomadas por el backend en respuesta a `-mtune=`. No se garantiza que la sintaxis, la semántica y los valores aceptados de string sean coherentes entre versiones.

Solo está destinada al desarrollo de GCC.

<!-- @opindex mpc-relative-literal-loads -->

<!-- @opindex mno-pc-relative-literal-loads -->

### -mpc-relative-literal-loads

### -mno-pc-relative-literal-loads

Habilita o deshabilita cargas de literales relativas al PC. Las agrupaciones de literales se acceden mediante una sola instrucción y se emiten después de cada función. Limita el tamaño máximo de las funciones a 1 MB. Está habilitada de manera predeterminada para `-mcmodel=tiny`.

<!-- @opindex msign-return-address -->

### -msign-return-address=scope

Selecciona el ámbito de funciones al que se aplicará la firma de direcciones de retorno. Los valores permitidos son `none` (deshabilita la firma), `non-leaf` (habilita la firma de punteros para funciones no hoja) y `all` (firma todas las funciones). El valor predeterminado es `none`. Esta opción ha quedado obsoleta en favor de `-mbranch-protection`.

<!-- @opindex mbranch-protection -->

### -mbranch-protection=features

Selecciona las características de protección de saltos que se utilizarán. features puede tener una de las formas siguientes:

`none` es el valor predeterminado y desactiva todas las protecciones de saltos.

`standard` activa todos los tipos de protección de saltos. Si una característica tiene opciones de ajuste adicionales, `standard` la establece en su nivel estándar.

`pac-ret` activa la firma de direcciones de retorno en su nivel estándar: firma las funciones que guardan la dirección de retorno en memoria (las funciones no hoja prácticamente siempre lo hacen), utilizando la clave A.

`pac-ret+leaf` extiende la firma `pac-ret` a las funciones hoja.

`pac-ret+b-key` o `pac-ret+leaf+b-key` permiten firmar las funciones con la clave B en lugar de la A.

`bti` activa el mecanismo de identificación de destinos de salto.

`gcs` activa la generación de código compatible con pila de control protegida.

<!-- @opindex mharden-sls -->

### -mharden-sls=opts

Habilita el endurecimiento del compilador contra la especulación en línea recta (SLS). opts es una lista separada por comas de las siguientes opciones:

<!-- @table @samp -->

#### retbr

#### blr

<!-- @end table -->

Además, `-mharden-sls=all` habilita todo el endurecimiento SLS y `-mharden-sls=none` lo deshabilita por completo.

<!-- @opindex mearly-ra -->

### -mearly-ra=scope

Determina cuándo habilitar una pasada temprana de asignación de registros. Se ejecuta antes de la planificación de instrucciones e intenta encontrar una asignación sin derrames de registros para código de coma flotante y vectorial. También intenta aprovechar instrucciones de varios registros con paso, como LD1 y ST1 con paso de SME2.

Los valores posibles de scope son all, que ejecuta la pasada en todas las funciones; strided, que la ejecuta en funciones con acceso a instrucciones de varios registros con paso; y none, que la deshabilita.

`-mearly-ra=all` es el valor predeterminado para `-O2` y superiores, y para `-Os`. En los demás casos el valor predeterminado es `-mearly-ra=none`.

<!-- @opindex mearly-ldp-fusion -->

<!-- @opindex mno-early-ldp-fusion -->

### -mearly-ldp-fusion

### -mno-early-ldp-fusion

Habilita la copia de la pasada AArch64 de fusión de pares de carga/almacenamiento que se ejecuta antes de asignar registros. Habilitada por defecto en `-O` y superiores.

<!-- @opindex mlate-ldp-fusion -->

<!-- @opindex mno-late-ldp-fusion -->

### -mlate-ldp-fusion

### -mno-late-ldp-fusion

Habilita la copia de la pasada AArch64 de fusión de pares de carga/almacenamiento que se ejecuta después de asignar registros. Habilitada por defecto en `-O` y superiores.

<!-- @opindex mnarrow-gp-writes -->

### -mnarrow-gp-writes

Habilita la conversión de escrituras de registros de propósito general de 64 bits en operaciones equivalentes de 32 bits cuando se sabe que los 32 bits superiores son cero. La pasada puede controlarse mediante -mnarrow-gp-writes y está activa a partir de -O2, pero no se habilita de manera predeterminada excepto para `-mcpu=olympus`.

<!-- @opindex msve-vector-bits -->

### -msve-vector-bits=bits

Especifica el número de bits de un registro vectorial SVE. Solo tiene efecto cuando SVE está habilitado.

GCC admite dos formas de generación de código SVE: salida independiente de la longitud vectorial, que funciona con cualquier tamaño de registro vectorial, y salida específica de la longitud vectorial, que permite al compilador formular supuestos sobre la longitud cuando es útil para optimizar. Los valores posibles de `bits` son `scalable`, `128`, `256`, `512`, `1024` y `2048`. `scalable` selecciona salida independiente de la longitud. Actualmente `-msve-vector-bits=128` también genera salida independiente de la longitud para objetivos big-endian. Los demás valores generan código específico de la longitud. Su comportamiento puede cambiar en futuras versiones y no debe confiarse en ningún valor salvo `scalable` para generar código portable entre distintas longitudes vectoriales SVE del hardware.

El valor predeterminado es `-msve-vector-bits=scalable`, que produce código independiente de la longitud vectorial.

<!-- @end table -->

### `-march` and `-mcpu` — Modificadores de características

<!-- @anchor{aarch64-feature-modifiers} -->

<!-- @cindex @option{-march} feature modifiers -->

<!-- @cindex @option{-mcpu} feature modifiers -->

Los modificadores utilizados con `-march` y `-mcpu` pueden ser cualquiera de los siguientes y sus inversos `nofeature`:

<!-- @table @samp -->

### crc

Habilita la extensión CRC. Activada por defecto para `-march=armv8.1-a`.

### crypto

Habilita la extensión criptográfica. También habilita instrucciones Advanced SIMD y de coma flotante.

### fp

Habilita instrucciones de coma flotante. Activada por defecto para todos los valores posibles de `-march` y `-mcpu`.

### simd

Habilita instrucciones Advanced SIMD. También habilita instrucciones de coma flotante. Activada por defecto para todos los valores posibles de `-march` y `-mcpu`.

### sve

Habilita instrucciones de Scalable Vector Extension. También habilita Advanced SIMD y coma flotante.

### lse

Habilita instrucciones Large System Extension. Activada por defecto para `-march=armv8.1-a`.

### rdma

Habilita instrucciones Round Double Multiply Accumulate. Activada por defecto para `-march=armv8.1-a`.

### fp16

Habilita la extensión FP16. También habilita instrucciones de coma flotante.

### fp16fml

Habilita la extensión FP16 fmla. También habilita extensiones FP16 e instrucciones de coma flotante. Activada por defecto para `-march=armv8.4-a`. No se admite en arquitecturas anteriores a Armv8.2-A.

### rcpc

Habilita la extensión RCpc. Permite utilizar instrucciones LDAPR con semántica atómica de carga con adquisición y transmite la extensión al ensamblador, permitiendo utilizar sus instrucciones en sentencias asm en línea.

### dotprod

Habilita la extensión de producto escalar. También habilita Advanced SIMD.

### aes

Habilita la extensión criptográfica aes y pmull de Armv8-a. También habilita Advanced SIMD.

### sha2

Habilita la extensión criptográfica sha2 de Armv8-a. También habilita Advanced SIMD.

### sha3

Habilita la extensión criptográfica sha512 y sha3. También habilita Advanced SIMD. No se admite en arquitecturas anteriores a Armv8.2-A.

### sm4

Habilita la extensión criptográfica sm3 y sm4. También habilita Advanced SIMD. No se admite en arquitecturas anteriores a Armv8.2-A.

### profile

Habilita la extensión Statistical Profiling. Solo la habilita en el ensamblador y no afecta a la generación de código.

### rng

Habilita las instrucciones de números aleatorios de Armv8.5-a. Solo habilita la extensión en el ensamblador y no afecta a la generación de código.

### memtag

Habilita las extensiones Memory Tagging de Armv8.5-a. No se admite en arquitecturas anteriores a Armv8.5-A.

### sb

Habilita la instrucción Speculation Barrier de Armv8-a. Solo habilita la extensión en el ensamblador y no afecta a la generación de código. Activada por defecto para `-march=armv8.5-a`.

### ssbs

Habilita la instrucción Speculative Store Bypass Safe de Armv8-a. Solo habilita la extensión en el ensamblador y no afecta a la generación de código. Activada por defecto para `-march=armv8.5-a`.

### predres

Habilita las instrucciones Execution and Data Prediction Restriction de Armv8-a. Solo habilita la extensión en el ensamblador y no afecta a la generación de código. Activada por defecto para `-march=armv8.5-a`.

### sve2

Habilita Scalable Vector Extension 2 de Armv8-a. También habilita instrucciones SVE.

### sve2-bitperm

Habilita instrucciones SVE2 bitperm. También habilita SVE2.

### sve2-sm4

Habilita instrucciones SVE2 sm4. También habilita SVE2.

### sve2-aes

Habilita instrucciones SVE2 aes. También habilita SVE2.

### sve2-sha3

Habilita instrucciones SVE2 sha3. También habilita SVE2.

### sve2p1

Habilita instrucciones SVE2.1. También habilita SVE2.

### tme

Habilita la extensión de memoria transaccional.

### i8mm

Habilita instrucciones de multiplicación matricial de enteros de 8 bits. También habilita Advanced SIMD y coma flotante. Activada por defecto para `-march=armv8.6-a`. No se admite en arquitecturas anteriores a Armv8.2-A.

### f32mm

Habilita instrucciones de multiplicación matricial de coma flotante de 32 bits. También habilita SVE. No se admite en arquitecturas anteriores a Armv8.2-A.

### f64mm

Habilita instrucciones de multiplicación matricial de coma flotante de 64 bits. También habilita SVE. No se admite en arquitecturas anteriores a Armv8.2-A.

<!-- Bloque 0098, invoke.texi 21827–22089 -->

### bf16

Habilita instrucciones brain de coma flotante de media precisión. También habilita Advanced SIMD y coma flotante. Activada por defecto para `-march=armv8.6-a`. No se admite en arquitecturas anteriores a Armv8.2-A.

### ls64

Habilita instrucciones atómicas de carga y almacenamiento de 64 bytes para aceleradores.

### mops

Habilita instrucciones para acelerar operaciones de memoria como `memcpy`, `memmove`, `memset`. Activada por defecto para `-march=armv8.8-a`.

### flagm

Habilita la extensión de instrucciones Flag Manipulation.

### flagm2

Habilita las instrucciones FlagM2 de conversión de indicadores.

### pauth

Habilita la extensión Pointer Authentication.

### cssc

Habilita las instrucciones Common Short Sequence Compression.

### cmpbr

Habilita las instrucciones más cortas de comparación y salto, `cbb`, `cbh` y `cb`.

### sme

Habilita Scalable Matrix Extension.

### sme-i16i64

Habilita la extensión FEAT_SME_I16I64 de SME. También habilita instrucciones SME.

### sme-f64f64

Habilita la extensión FEAT_SME_F64F64 de SME. También habilita instrucciones SME.

### sme2

Habilita Scalable Matrix Extension 2. También habilita instrucciones SME.

### sme-f8f16

Habilita la extensión FEAT_SME_F8F16 de SME. También habilita instrucciones SME2 y FP8.

### sme-f8f32

Habilita la extensión FEAT_SME_F8F32 de SME. También habilita instrucciones SME2 y FP8.

### sme-b16b16

Habilita la extensión FEAT_SME_B16B16 de SME. También habilita instrucciones SME2 y SVE_B16B16.

### sme-f16f16

Habilita la extensión FEAT_SME_F16F16 de SME. También habilita instrucciones SME2.

### sme2p1

Habilita Scalable Matrix Extension versión 2.1. También habilita instrucciones SME2.

### fcma

Habilita extensiones SIMD para números complejos.

### jscvt

Habilita la instrucción de conversión JavaScript `fjcvtzs`.

### frintts

Habilita instrucciones de redondeo de coma flotante a valores enteros.

### wfxt

Habilita instrucciones `wfet` y `wfit`.

### xs

Habilita la extensión de atributo de memoria XS.

### lse128

Habilita la extensión LSE128 de instrucciones atómicas de 128 bits. También habilita LSE.

### d128

Habilita soporte de instrucciones de lectura/escritura de registros del sistema de 128 bits. También habilita LSE128.

### gcs

Habilita soporte de la extensión Guarded Control Stack de Armv9.4-a.

### the

Habilita soporte de la extensión de endurecimiento de traducción de Armv8.9-a/9.4-a.

### rcpc2

Habilita la extensión RCpc2.

### rcpc3

Habilita la extensión RCpc3 (Release Consistency).

### fp8

Habilita la extensión fp8 (coma flotante de 8 bits).

### fp8fma

Habilita la extensión de multiplicación-acumulación fp8 (coma flotante de 8 bits).

### ssve-fp8fma

Habilita la extensión de multiplicación-acumulación fp8 (coma flotante de 8 bits) en modo streaming.

### fp8dot4

Habilita la extensión de producto escalar de cuatro vías de fp8 (coma flotante de 8 bits) a precisión simple.

### ssve-fp8dot4

Habilita la extensión de producto escalar de cuatro vías de fp8 (coma flotante de 8 bits) a precisión simple en modo streaming.

### fp8dot2

Habilita la extensión de producto escalar de dos vías de fp8 (coma flotante de 8 bits) a media precisión.

### ssve-fp8dot2

Habilita la extensión de producto escalar de dos vías de fp8 (coma flotante de 8 bits) a media precisión en modo streaming.

### faminmax

Habilita la extensión Floating Point Absolute Maximum/Minimum.

### lut

Habilita la extensión Lookup Table.

### sme-lutv2

Habilita la extensión SME Lookup Table v2 (LUTv2).

### cpa

Habilita las instrucciones Checked Pointer Arithmetic.

### sve-b16b16

Habilita la extensión SVE de coma flotante brain (`bf16`) sin ampliación. Solo tiene efecto cuando `sve2` o `sme2` también están habilitadas.

### sve-bfscale

Habilita la extensión SVE_BFSCALE.

### poe2

Habilita Permission Overlays Extension 2.

### tev

Habilita TIndex Exception-like Vector Extension.

### tlbid

Habilita TLBI Domains Extension.

### gcie

Habilita la extensión de interfaz de CPU GICv5 (Generic Interrupt Controller).

### mpamv2

Habilita registros de sistema MPAMv2.

### lscp

Habilita la extensión de pares de carga con adquisición y almacenamiento con liberación.

### mops-go

Habilita variantes de instrucciones MOPS que operan únicamente sobre etiquetas. También habilita instrucciones de aceleración de operaciones de memoria y Memory Tagging Extensions de Armv8.5-a.

### sve2p3

Habilita SVE2.3. También habilita instrucciones SVE2.2.

### sme2p3

Habilita SME2.3. También habilita instrucciones SME2.2.

### f16f32dot

Habilita instrucciones f16f32dot de Armv9.7-a. También habilita Advanced SIMD, coma flotante e instrucciones FP16 de Armv8.2-a.

### sve-b16mm

Habilita SVE B16MM Extension. También habilita SVE, Advanced SIMD y coma flotante.

### mtetc

Habilita operaciones sobre bloques de etiquetas de caché de datos. También habilita Memory Tagging Extensions de Armv8.5-a.

### f16f32mm

Habilita instrucciones f16f32mm de Armv9.7-a. También habilita Advanced SIMD, coma flotante e instrucciones FP16 de Armv8.2-a.

### f16mm

Habilita instrucciones f16mm. También habilita Advanced SIMD, coma flotante e instrucciones FP16 de Armv8.2-a.

<!-- @end table -->

La característica `crypto` implica `aes`, `sha2` y `simd`, que implica `fp`. A la inversa, `nofp` implica `nosimd`, que implica `nocrypto`, `noaes` y `nosha2`.

<!-- @node Adapteva Epiphany Options -->

## Adapteva Epiphany — Opciones

Estas opciones `-m` se definen para Adapteva Epiphany:

<!-- @table @gcctabopt -->

<!-- @opindex mhalf-reg-file -->

<!-- @opindex mno-half-reg-file -->

### -mhalf-reg-file

### -mno-half-reg-file

No asigna ningún registro del intervalo `r32`...`r63`. Permite ejecutar el código en variantes de hardware que carecen de esos registros.

<!-- @opindex mprefer-short-insn-regs -->

<!-- @opindex mno-prefer-short-insn-regs -->

### -mprefer-short-insn-regs

### -mno-prefer-short-insn-regs

Asigna preferentemente registros que permiten generar instrucciones cortas. Esto puede aumentar el número de instrucciones, de modo que puede reducir o incrementar el tamaño total del código.

<!-- @opindex mbranch-cost -->

### -mbranch-cost=num

Establece el coste de los saltos en aproximadamente num instrucciones «simples». Es únicamente una heurística y no se garantizan resultados coherentes entre versiones.

<!-- @opindex mcmove -->

<!-- @opindex mno-cmove -->

### -mcmove

### -mno-cmove

Habilita la generación de movimientos condicionales.

<!-- @opindex mnops -->

### -mnops=num

Emite num NOP antes de cada segunda instrucción generada.

<!-- @opindex mno-soft-cmpsf -->

<!-- @opindex msoft-cmpsf -->

### -mno-soft-cmpsf

### -msoft-cmpsf

Para comparaciones de coma flotante de precisión simple, emite una instrucción `fsub` y comprueba los indicadores. Es más rápido que una comparación por software, pero puede producir resultados incorrectos en presencia de NaN o cuando se comparan dos números pequeños distintos cuya diferencia se calcula como cero. El valor predeterminado es `-msoft-cmpsf`, que utiliza comparaciones por software más lentas, pero conformes a IEEE.

<!-- @opindex mstack-offset -->

### -mstack-offset=num

Establece el desplazamiento entre la parte superior de la pila y su puntero. Por ejemplo, 8 significa que los ocho bytes del intervalo `sp+0...sp+7` pueden utilizarse en funciones hoja sin asignación de pila. Valores distintos de `8` o `16` no se han probado y probablemente no funcionen. La opción cambia la ABI: compilar un programa con un desplazamiento de pila distinto del utilizado para las bibliotecas generalmente no funciona. Puede servir para evaluar si otro desplazamiento produce mejor código, pero para construir programas funcionales con otro desplazamiento se recomienda configurar la cadena de herramientas con `--with-stack-offset=num`.

<!-- @opindex mno-round-nearest -->

<!-- @opindex mround-nearest -->

### -mno-round-nearest

### -mround-nearest

`-mno-round-nearest` hace que el planificador presuponga que se ha establecido el modo de redondeo por truncamiento. El valor predeterminado es `-mround-nearest`.

<!-- @opindex mlong-calls -->

<!-- @opindex mno-long-calls -->

### -mlong-calls

Salvo indicación contraria mediante un atributo, presupone que todas las llamadas pueden estar fuera del intervalo de desplazamiento de las instrucciones `b` / `bl` y, por tanto, carga la dirección de función en un registro antes de efectuar una llamada (por lo demás directa). Es el valor predeterminado.

<!-- @opindex mshort-calls -->

<!-- @opindex mno-short-calls -->

### -mshort-calls

Salvo indicación contraria mediante un atributo, presupone que todas las llamadas directas están dentro del intervalo de las instrucciones `b` / `bl`, por lo que las utiliza para llamadas directas.

El valor predeterminado es `-mlong-calls`. Cabe señalar que `-mlong-calls` equivale a `-mno-short-calls`, y `-mno-long-calls` equivale a `-mshort-calls`.

<!-- @opindex msmall16 -->

<!-- @opindex mno-small16 -->

### -msmall16

### -mno-small16

Presupone que las direcciones pueden cargarse como valores sin signo de 16 bits. No se aplica a direcciones de funciones para las que esté en vigor la semántica de `-mlong-calls`.

<!-- @opindex mfp-mode -->

### -mfp-mode=mode

Establece el modo predominante de la unidad de coma flotante. Determina el modo de coma flotante proporcionado y esperado al llamar y retornar de funciones. Hacer que coincida con el modo que se necesita predominantemente al inicio de funciones puede reducir el tamaño y mejorar la velocidad de los programas evitando cambios de modo innecesarios.

mode puede establecerse en uno de los valores siguientes:

<!-- @table @samp -->

#### caller

Cualquier modo al entrar en la función es válido y se conserva o restaura al retornar y al llamar a otras funciones. Es útil para compilar bibliotecas u otras unidades que podrían incorporarse a programas con distintos modos predominantes de FPU, cuando la conveniencia de utilizar un solo archivo objeto compensa la sobrecarga de tamaño y velocidad de cambios de modo adicionales frente a una elección más específica.


<!-- Bloque 0099, invoke.texi 22090–22454 -->

#### truncate

Es el modo utilizado para cálculos de coma flotante con redondeo por truncamiento (es decir, hacia cero). Incluye la conversión de coma flotante a entero.

#### round-nearest

Es el modo utilizado para cálculos de coma flotante con redondeo al más próximo, al par en caso de empate.

#### int

Es el modo utilizado para realizar cálculos de enteros en la FPU, por ejemplo, multiplicación entera o multiplicación-acumulación entera.

<!-- @end table -->

El valor predeterminado es `-mfp-mode=caller`.

<!-- @opindex mmay-round-for-trunc -->

<!-- @opindex mno-may-round-for-trunc -->

### -mmay-round-for-trunc

### -mno-may-round-for-trunc

Permite sustituir el truncamiento de coma flotante a entero por redondeo para ahorrar cambios de modo. Deshabilitada por defecto.

<!-- @opindex mfp-iarith -->

<!-- @opindex mno-fp-iarith -->

### -mfp-iarith

### -mno-fp-iarith

Habilita el uso de la unidad de coma flotante para suma y resta de enteros. Deshabilitada por defecto.

<!-- @opindex mno-split-lohi -->

<!-- @opindex msplit-lohi -->

<!-- @opindex mno-post-inc -->

<!-- @opindex mpost-inc -->

<!-- @opindex mno-postmodify -->

<!-- @opindex mpost-modify -->

### -msplit-lohi

### -mno-split-lohi

### -mpost-inc

### -mno-post-inc

### -mpost-modify

### -mno-post-modify

Ajustes de generación de código que controlan respectivamente la división de cargas de 32 bits, la generación de direcciones con postincremento y la generación de direcciones con modificación posterior. Los valores predeterminados son `msplit-lohi`, `-mpost-inc` y `-mpost-modify`.

<!-- @opindex mno-vect-double -->

<!-- @opindex mvect-double -->

### -mno-vect-double

Cambia el modo SIMD preferido a SImode. El valor predeterminado es `-mvect-double`, que utiliza DImode como modo SIMD preferido.

<!-- @opindex max-vect-align -->

### -max-vect-align=num

Alineación máxima de los tipos en modo vectorial SIMD. num puede ser 4 u 8; el valor predeterminado es 8. Cabe señalar que esto cambia la ABI, aunque muchas interfaces de funciones de biblioteca no se ven afectadas si no utilizan modos vectoriales SIMD en lugares que afecten al tamaño o alineación de los tipos pertinentes.

<!-- @opindex msplit-vecmove-early -->

<!-- @opindex mno-split-vecmove-early -->

### -msplit-vecmove-early

### -mno-split-vecmove-early

Divide movimientos vectoriales en movimientos de una sola palabra antes de la recarga. En teoría puede mejorar la asignación de registros, pero hasta ahora parece ocurrir generalmente lo contrario.

<!-- @opindex m1reg- -->

### -m1reg-reg

Especifica un registro para contener la constante −1, lo que acelera la carga de constantes negativas pequeñas y ciertas máscaras de bits. Los valores permitidos de reg son `r43` y `r63`, que especifican su uso como registro fijo, y `none`, que indica que no se utiliza ningún registro para este fin. El valor predeterminado es `-m1reg-none`.

<!-- @end table -->

<!-- @node AMD GCN Options -->

## AMD GCN — Opciones

<!-- @cindex AMD GCN Options -->

Estas opciones se definen específicamente para el port AMD GCN.

<!-- @table @gcctabopt -->

<!-- @opindex march -->

<!-- @opindex mtune -->

### -march=gpu

### -mtune=gpu

Establece el tipo de arquitectura o ajuste para gpu. Los valores admitidos de gpu son:

<!-- @table @samp -->

#### gfx900

Compila para dispositivos GCN5 Vega 10 (gfx900).

#### gfx902

Compila para dispositivos GCN5 Vega gfx902. (Experimental)

#### gfx904

Compila para dispositivos GCN5 Vega gfx904. (Experimental)

#### gfx906

Compila para dispositivos GCN5 Vega 20 (gfx906).

#### gfx908

Compila para dispositivos de la serie CDNA1 Instinct MI100 (gfx908).

#### gfx909

Compila para dispositivos GCN5 Vega gfx909. (Experimental)

#### gfx90a

Compila para dispositivos de la serie CDNA2 Instinct MI200 (gfx90a).

#### gfx90c

Compila para dispositivos GCN5 Vega 7 (gfx90c).

#### gfx942

Compila para dispositivos de la serie CDNA3 Instinct MI300 (gfx942). (Experimental)

#### gfx950

Compila para dispositivos CDNA3 gfx950. (Experimental)

#### gfx9-generic

Compila código genérico para dispositivos Vega, ejecutable en el siguiente subconjunto de dispositivos GFX9: gfx900, gfx902, gfx904, gfx906, gfx909 y gfx90c.

#### gfx9-4-generic

Compila código genérico para dispositivos CDNA3, ejecutable en el siguiente subconjunto de dispositivos GFX9: gfx942 y gfx950. (Experimental)

#### gfx1030

Compila para dispositivos RDNA2 gfx1030 (serie GFX10).

#### gfx1031

Compila para dispositivos RDNA2 gfx1031 (serie GFX10). (Experimental)

#### gfx1032

Compila para dispositivos RDNA2 gfx1032 (serie GFX10). (Experimental)

#### gfx1033

Compila para dispositivos RDNA2 gfx1033 (serie GFX10). (Experimental)

#### gfx1034

Compila para dispositivos RDNA2 gfx1034 (serie GFX10). (Experimental)

#### gfx1035

Compila para dispositivos RDNA2 gfx1035 (serie GFX10). (Experimental)

#### gfx1036

Compila para dispositivos RDNA2 gfx1036 (serie GFX10).

#### gfx10-3-generic

Compila código genérico para dispositivos GFX10-3, ejecutable en gfx1030, gfx1031, gfx1032, gfx1033, gfx1034, gfx1035 y gfx1036.

#### gfx1100

Compila para dispositivos RDNA3 gfx1100 (serie GFX11).

#### gfx1101

Compila para dispositivos RDNA3 gfx1101 (serie GFX11). (Experimental)

#### gfx1102

Compila para dispositivos RDNA3 gfx1102 (serie GFX11). (Experimental)

#### gfx1103

Compila para dispositivos RDNA3 gfx1103 (serie GFX11).

#### gfx1150

Compila para dispositivos RDNA3 gfx1150 (serie GFX11). (Experimental)

#### gfx1151

Compila para dispositivos RDNA3 gfx1151 (serie GFX11). (Experimental)

#### gfx1152

Compila para dispositivos RDNA3 gfx1152 (serie GFX11). (Experimental)

#### gfx1153

Compila para dispositivos RDNA3 gfx1153 (serie GFX11). (Experimental)

#### gfx11-generic

Compila código genérico para dispositivos GFX11, ejecutable en gfx1100, gfx1101, gfx1102, gfx1103, gfx1150, gfx1151, gfx1152 y gfx1153.

<!-- @end table -->

<!-- @opindex mgang-private-size -->

### -mgang-private-size=bytes

Establece la cantidad de memoria local data-share (LDS) que se reservará para variables privadas de gang. El valor predeterminado es 512.

<!-- @opindex msram-ecc -->

### -msram-ecc=on

### -msram-ecc=off

### -msram-ecc=any

Compila binarios adecuados para dispositivos con SRAM-ECC habilitada, deshabilitada o en cualquiera de ambos modos. En ciertos dispositivos puede habilitarse por proceso. El código compilado debe coincidir con el modo del dispositivo. El valor predeterminado es `any` para dispositivos que lo admiten.

<!-- @opindex mxnack -->

### -mxnack=on

### -mxnack=off

### -mxnack=any

Compila binarios adecuados para dispositivos con XNACK habilitada, deshabilitada o en cualquiera de ambos modos. Algunos dispositivos requieren siempre XNACK y otros permiten al usuario configurarla. El código compilado debe coincidir con el modo del dispositivo. El valor predeterminado es `-mxnack=any` en dispositivos que admiten Unified Shared Memory y `-mxnack=no` en los demás.

<!-- @opindex Wopenacc-dims -->

<!-- @opindex Wno-openacc-dims -->

### -Wopenacc-dims

### -Wno-openacc-dims

Controla las advertencias sobre dimensiones OpenACC inválidas.

<!-- @end table -->

<!-- @node ARC Options -->

## ARC — Opciones

<!-- @cindex ARC options -->

Las opciones siguientes controlan la variante de arquitectura para la que se compila el código:

<!-- @c architecture variants -->

<!-- @table @gcctabopt -->

<!-- @opindex mbarrel-shifter -->

<!-- @opindex mno-barrel-shifter -->

### -mbarrel-shifter

Genera instrucciones admitidas por el desplazador de barril (barrel shifter). Es el valor predeterminado salvo que esté en vigor `-mcpu=ARC601` o `-mcpu=ARCEM`.

<!-- @opindex mjli-always -->

<!-- @opindex mno-mjli-always -->

### -mjli-always

Fuerza las llamadas a funciones mediante la instrucción jli_s. Solo es válida para ARCv2.

<!-- @opindex mcpu -->

### -mcpu=cpu

Establece tipo de arquitectura, uso de registros y parámetros de planificación de instrucciones para cpu. Existen también opciones abreviadas como alias por compatibilidad y comodidad. Los valores admitidos son:

<!-- @table @samp -->

<!-- @opindex mA6 -->

<!-- @opindex mARC600 -->

#### arc600

Compila para ARC600. Alias: `-mA6`, `-mARC600`.

<!-- @opindex mARC601 -->

#### arc601

Compila para ARC601. Alias: `-mARC601`.

<!-- @opindex mA7 -->

<!-- @opindex mARC700 -->

#### arc700

Compila para ARC700. Alias: `-mA7`, `-mARC700`. Es el valor predeterminado si se configura con `--with-cpu=arc700`.

#### arcem

Compila para ARC EM.

#### archs

Compila para ARC HS.

#### em

Compila para CPU ARC EM sin extensiones de hardware.

#### em4

Compila para CPU ARC EM4.

#### em4_dmips

Compila para CPU ARC EM4 DMIPS.

#### em4_fpus

Compila para CPU ARC EM4 DMIPS con extensión de coma flotante de precisión simple.

#### em4_fpuda

Compila para CPU ARC EM4 DMIPS con instrucciones de coma flotante de precisión simple y asistencia de doble precisión.

#### hs

Compila para CPU ARC HS sin extensiones de hardware salvo instrucciones atómicas.

#### hs34

Compila para CPU ARC HS34.

#### hs38

Compila para CPU ARC HS38.

#### hs38_linux

Compila para CPU ARC HS38 con todas las extensiones de hardware activadas.

#### hs4x

Compila para CPU ARC HS4x.

#### hs4xd

Compila para CPU ARC HS4xD.

#### hs4x_rel31

Compila para CPU ARC HS4x versión 3.10a.

#### arc600_norm

Compila para CPU ARC 600 con instrucciones `norm` habilitadas.

#### arc600_mul32x16

Compila para CPU ARC 600 con `norm` y multiplicación de 32×16 bits habilitadas.

#### arc600_mul64

Compila para CPU ARC 600 con `norm` e instrucciones de la familia `mul64` habilitadas.

#### arc601_norm

Compila para CPU ARC 601 con instrucciones `norm` habilitadas.

#### arc601_mul32x16

Compila para CPU ARC 601 con `norm` y multiplicación de 32×16 bits habilitadas.

#### arc601_mul64

Compila para CPU ARC 601 con `norm` e instrucciones de la familia `mul64` habilitadas.

#### nps400

Compila para ARC 700 en chip NPS400.

#### em_mini

Compila para configuración minimalista ARC EM con conjunto reducido de registros.

<!-- @end table -->

<!-- @opindex mdpfp -->

<!-- @opindex mno-dpfp -->

<!-- @opindex mdpfp-compact -->

<!-- @opindex mno-dpfp-compact -->

### -mdpfp

### -mdpfp-compact

Genera instrucciones FPX de doble precisión, ajustadas para la implementación compacta.

<!-- @opindex mdpfp-fast -->

<!-- @opindex mno-dpfp-fast -->

### -mdpfp-fast

Genera instrucciones FPX de doble precisión, ajustadas para la implementación rápida.

<!-- @opindex mno-dpfp-lrsr -->

<!-- @opindex mdpfp-lrsr -->

### -mno-dpfp-lrsr

### -mdpfp-lrsr

Controla si las instrucciones `lr` y `sr` utilizan registros auxiliares de la extensión FPX. Habilitada por defecto.

<!-- @opindex mea -->

<!-- @opindex mno-ea -->

<!-- Bloque 0100, invoke.texi 22455–22782 -->

### -mea

Genera instrucciones aritméticas extendidas. Actualmente solo se admiten `divaw`, `adds`, `subs` y `sat16`. Solo válida para `-mcpu=ARC700`.

<!-- @opindex mmul32x16 -->

<!-- @opindex mno-mul32x16 -->

### -mmul32x16

Genera instrucciones de multiplicación y multiplicación-acumulación de 32×16 bits.

<!-- @opindex mmul64 -->

<!-- @opindex mno-mul64 -->

### -mmul64

Genera instrucciones `mul64` y `mulu64`. Solo válida para `-mcpu=ARC600`.

<!-- @opindex mnorm -->

<!-- @opindex mno-norm -->

### -mnorm

Genera instrucciones `norm`. Es el valor predeterminado si está en vigor `-mcpu=ARC700`.

<!-- @opindex mspfp -->

<!-- @opindex mno-spfp -->

<!-- @opindex mspfp-compact -->

<!-- @opindex mno-spfp-compact -->

### -mspfp

### -mspfp-compact

Genera instrucciones FPX de precisión simple, ajustadas para la implementación compacta.

<!-- @opindex mspfp-fast -->

<!-- @opindex mno-spfp-fast -->

### -mspfp-fast

Genera instrucciones FPX de precisión simple, ajustadas para la implementación rápida.

<!-- @opindex msimd -->

<!-- @opindex mno-simd -->

### -msimd

Habilita la generación de instrucciones ARC SIMD mediante funciones incorporadas específicas del objetivo. Solo válida para `-mcpu=ARC700`.

<!-- @opindex msoft-float -->

### -msoft-float

Esta opción se ignora; solo se proporciona por compatibilidad. De manera predeterminada se emite código de coma flotante por software, que puede anularse mediante opciones FPX: `-mspfp`, `-mspfp-compact` o `-mspfp-fast` para precisión simple, y `-mdpfp`, `-mdpfp-compact` o `-mdpfp-fast` para doble precisión.

<!-- @opindex mswap -->

<!-- @opindex mno-swap -->

### -mswap

Genera instrucciones `swap`.

<!-- @opindex matomic -->

<!-- @opindex mno-atomic -->

### -matomic

Habilita el uso de la extensión de carga bloqueada/almacenamiento condicional para implementar funciones incorporadas de memoria atómica. No disponible para núcleos ARC 6xx ni ARC EM.

<!-- @opindex mdiv-rem -->

<!-- @opindex mno-div-rem -->

### -mdiv-rem

Habilita instrucciones `div` y `rem` para núcleos ARCv2.

<!-- @opindex mcode-density -->

<!-- @opindex mno-code-density -->

### -mcode-density

### -mno-code-density

Habilita instrucciones de densidad de código para ARC EM. Activada por defecto para ARC HS.

<!-- @opindex mll64 -->

<!-- @opindex mno-ll64 -->

### -mll64

Habilita operaciones dobles de carga/almacenamiento para núcleos ARC HS.

<!-- @opindex mtp-regno -->

### -mtp-regno=regno

Especifica el número de registro del puntero de hilo.

<!-- @opindex mbitops -->

<!-- @opindex mno-bitops -->

### -mbitops

Habilita el uso de operaciones de bits NPS400.

<!-- @opindex mcmem -->

<!-- @opindex mno-cmem -->

### -mcmem

Habilita el uso de la extensión xld/xst de NPS400.

<!-- @opindex mmpy-option -->

### -mmpy-option=multo

Compila código ARCv2 con una opción de diseño del multiplicador. Puede especificarse mediante una cadena o un valor numérico para multo. `wlh1` es el valor predeterminado. Se reconocen los valores siguientes:

<!-- @table @samp -->

#### 0

#### none

No hay multiplicador disponible.

#### 1

#### w

Multiplicador 16×16, completamente segmentado (pipelined). Se habilitan `mpyw` y `mpyuw`.

#### 2

#### wlh1

Multiplicador 32×32, completamente segmentado (una etapa). Se habilitan adicionalmente `mpy`, `mpyu`, `mpym`, `mpymu` y `mpy_s`.

#### 3

#### wlh2

Multiplicador 32×32, completamente segmentado (dos etapas). Se habilitan adicionalmente `mpy`, `mpyu`, `mpym`, `mpymu` y `mpy_s`.

#### 4

#### wlh3

Dos multiplicadores 16×16, bloqueantes y secuenciales. Se habilitan adicionalmente `mpy`, `mpyu`, `mpym`, `mpymu` y `mpy_s`.

#### 5

#### wlh4

Un multiplicador 16×16, bloqueante y secuencial. Se habilitan adicionalmente `mpy`, `mpyu`, `mpym`, `mpymu` y `mpy_s`.

#### 6

#### wlh5

Un multiplicador 32×4, bloqueante y secuencial. Se habilitan adicionalmente `mpy`, `mpyu`, `mpym`, `mpymu` y `mpy_s`.

#### 7

#### plus_dmpy

Compatibilidad SIMD de ARC HS.

#### 8

#### plus_macd

Compatibilidad SIMD de ARC HS.

#### 9

#### plus_qmacw

Compatibilidad SIMD de ARC HS.

<!-- @end table -->

Esta opción solo está disponible para núcleos ARCv2.

<!-- @opindex mfpu -->

### -mfpu=fpu

Habilita soporte de extensiones de hardware de coma flotante específicas para núcleos ARCv2. Los valores admitidos de fpu son:

<!-- @table @samp -->

#### fpus

Habilita soporte de extensiones de hardware de coma flotante de precisión simple.

#### fpud

Habilita soporte de extensiones de hardware de coma flotante de doble precisión. También habilita la extensión de precisión simple. No disponible para ARC EM.

#### fpuda

Habilita soporte de extensiones de hardware de coma flotante de doble precisión mediante instrucciones de asistencia de doble precisión. También habilita la extensión de precisión simple. Solo disponible para ARC EM.

#### fpuda_div

Habilita soporte de extensiones de hardware de coma flotante de doble precisión mediante instrucciones de asistencia de doble precisión. También habilita las extensiones de coma flotante de precisión simple, raíz cuadrada y división. Solo disponible para ARC EM.

#### fpuda_fma

Habilita soporte de extensiones de hardware de coma flotante de doble precisión mediante instrucciones de asistencia de doble precisión. También habilita las extensiones de precisión simple y multiplicación y suma fusionadas. Solo disponible para ARC EM.

#### fpuda_all

Habilita soporte de extensiones de hardware de coma flotante de doble precisión mediante instrucciones de asistencia de doble precisión. También habilita todas las extensiones de hardware de precisión simple. Solo disponible para ARC EM.

#### fpus_div

Habilita soporte de extensiones de hardware de coma flotante de precisión simple, raíz cuadrada y división.

#### fpud_div

Habilita soporte de extensiones de hardware de coma flotante de doble precisión, raíz cuadrada y división. Incluye la opción `fpus_div`. No disponible para ARC EM.

#### fpus_fma

Habilita soporte de extensiones de hardware de coma flotante de precisión simple y multiplicación y suma fusionadas.

#### fpud_fma

Habilita soporte de extensiones de hardware de coma flotante de doble precisión y multiplicación y suma fusionadas. Incluye la opción `fpus_fma`. No disponible para ARC EM.

#### fpus_all

Habilita soporte de todas las extensiones de hardware de coma flotante de precisión simple.

#### fpud_all

Habilita soporte de todas las extensiones de hardware de coma flotante de precisión simple y doble. No disponible para ARC EM.

<!-- @end table -->

<!-- @opindex mirq-ctrl-saved -->

### -mirq-ctrl-saved=register-range, blink, lp_count

Especifica registros de propósito general que el procesador guarda/restaura automáticamente al entrar y salir de una interrupción. register-range se especifica como dos registros separados por un guion. El intervalo siempre comienza por `r0`, con límite superior en el registro `fp`. blink y lp_count son opcionales. Solo válida para núcleos ARC EM y ARC HS.

<!-- @opindex mrgf-banked-regs -->

### -mrgf-banked-regs=number

Especifica el número de registros replicados en el segundo banco de registros al entrar en una interrupción rápida. Las interrupciones rápidas tienen el nivel de prioridad más alto P0. Solo guardan los registros PC y STATUS32 para evitar transacciones de memoria durante las secuencias de entrada y salida. Utilícese esta opción si se utilizan interrupciones rápidas en un procesador de la familia ARC V2. Valores permitidos: 4, 8, 16 y 32.

<!-- @opindex mlpc-width -->

### -mlpc-width=width

Especifica la anchura del registro `lp_count`. Los valores válidos de width son 8, 16, 20, 24, 28 y 32 bits. La anchura predeterminada es fija de 32 bits. Si es inferior a 32, el compilador no intenta transformar los bucles del programa para utilizar el mecanismo de bucle sin retardo salvo que se sepa que `lp_count` puede contener el valor necesario del contador. Según la anchura, el compilador y la biblioteca de ejecución podrían seguir utilizando el mecanismo para diversas necesidades. Define la macro `__ARC_LPC_WIDTH__` con el valor de width.

<!-- @opindex mrf16 -->

<!-- @opindex mno-rf16 -->

### -mrf16

Indica al compilador que genere código para un banco de 16 registros. Define la macro de preprocesador `__ARC_RF16__`.

<!-- @opindex mbranch-index -->

<!-- @opindex mno-branch-index -->

### -mbranch-index

Habilita el uso de instrucciones `bi` o `bih` para implementar tablas de salto.

<!-- @end table -->

Las opciones siguientes se transmiten al ensamblador y también definen símbolos de macro del preprocesador.

<!-- @c Flags used by the assembler, but for which we define preprocessor -->

<!-- @c macro symbols as well. -->

<!-- @table @gcctabopt -->

<!-- @c ARC700 4.10 extension instruction -->

<!-- @opindex mlock -->

<!-- @opindex mno-lock -->

### -mlock

Se transmite al ensamblador para habilitar la extensión de carga bloqueada/almacenamiento condicional. También establece el símbolo de preprocesador `__Xlock`.

<!-- @c ARC700 4.10 extension instruction -->

<!-- @opindex mswape -->

<!-- @opindex mno-swape -->

### -mswape

Se transmite al ensamblador para habilitar la instrucción de extensión de intercambio del orden de bytes. También establece el símbolo de preprocesador `__Xswape`.

<!-- @opindex mxy -->

<!-- @opindex mno-xy -->

### -mxy

Se transmite al ensamblador para habilitar la extensión de memoria XY. También establece el símbolo de preprocesador `__Xxy`.

<!-- @end table -->

Las opciones siguientes controlan cómo se anota el código ensamblador:

<!-- @c Assembly annotation options -->

<!-- @table @gcctabopt -->

<!-- @opindex misize -->

<!-- @opindex mno-isize -->

### -misize

Anota instrucciones ensamblador con direcciones estimadas.

<!-- @end table -->

Las opciones siguientes se transmiten al enlazador:

<!-- @c options passed through to the linker -->

<!-- @table @gcctabopt -->

<!-- @opindex marclinux -->

<!-- @opindex mno-arclinux -->

### -marclinux

### -mno-arclinux

Se transmite al enlazador para especificar el uso de la emulación `arclinux`. Está habilitada de manera predeterminada en cadenas de herramientas construidas para objetivos `arc-linux-uclibc` y `arceb-linux-uclibc` cuando no se solicita generación de perfiles.

<!-- @opindex marclinux_prof -->

<!-- @opindex mno-arclinux_prof -->


<!-- Bloque 0101, invoke.texi 22783–23070 -->

### -marclinux_prof

### -mno-arclinux_prof

Se transmite al enlazador para especificar el uso de la emulación `arclinux_prof`. Está habilitada de manera predeterminada en cadenas de herramientas construidas para objetivos `arc-linux-uclibc` y `arceb-linux-uclibc` cuando se solicita generación de perfiles.

<!-- @end table -->

Las opciones siguientes controlan la semántica del código generado:

<!-- @c semantically relevant code generation options -->

<!-- @table @gcctabopt -->

<!-- @opindex mlong-calls -->

<!-- @opindex mno-long-calls -->

### -mlong-calls

Genera llamadas indirectas mediante registros, proporcionando así acceso a todo el intervalo de direcciones de 32 bits.

<!-- @opindex mmedium-calls -->

<!-- @opindex mno-medium-calls -->

### -mmedium-calls

### -mno-medium-calls

No utiliza un intervalo de direccionamiento inferior a 25 bits para llamadas, que es el desplazamiento disponible para una instrucción incondicional de salto y enlace. Se suprime la ejecución condicional de llamadas a funciones para permitir utilizar el intervalo de 25 bits, en vez del de 21 bits del salto y enlace condicional. Es el valor predeterminado en cadenas de herramientas construidas para objetivos `arc-linux-uclibc` y `arceb-linux-uclibc`.

<!-- @opindex G -->

### -G num

Coloca las definiciones de datos visibles externamente en una sección de datos pequeños si no superan num bytes. El valor predeterminado de num es 4 para cualquier configuración ARC, u 8 cuando se dispone de operaciones dobles de carga/almacenamiento.

<!-- @opindex mno-sdata -->

<!-- @opindex msdata -->

### -mno-sdata

No genera referencias sdata. Es el valor predeterminado en cadenas de herramientas construidas para objetivos `arc-linux-uclibc` y `arceb-linux-uclibc`.

<!-- @opindex mvolatile-cache -->

<!-- @opindex mno-volatile-cache -->

### -mvolatile-cache

### -mno-volatile-cache

Controla cómo se accede a las referencias volatile. El valor predeterminado es `-mvolatile-cache`, que utiliza accesos ordinarios a memoria con caché para referencias volatile. Utilícese `-mno-volatile-cache` para habilitar la elusión de caché en referencias volatile.

<!-- @end table -->

Las opciones siguientes ajustan con precisión la generación de código:

<!-- @c code generation tuning options -->

<!-- @table @gcctabopt -->

<!-- @opindex mauto-modify-reg -->

<!-- @opindex mno-auto-modify-reg -->

### -mauto-modify-reg

Habilita el uso de modificación previa/posterior con desplazamiento mediante registro.

<!-- @opindex mno-brcc -->

<!-- @opindex mbrcc -->

### -mno-brcc

### -mbrcc

Controla una pasada específica del objetivo en `arc_reorg` para generar instrucciones de comparación y salto (`brcc`), habilitada de manera predeterminada. No afecta a la generación de esas instrucciones impulsada por la pasada de combinación.

<!-- @opindex mcase-vector-pcrel -->

<!-- @opindex mno-case-vector-pcrel -->

### -mcase-vector-pcrel

Utiliza tablas de casos switch relativas al PC para permitir acortar dichas tablas. Es el valor predeterminado para `-Os`.

<!-- @opindex mno-cond-exec -->

### -mno-cond-exec

Deshabilita la pasada específica de ARCompact que genera instrucciones de ejecución condicional.

Debido a la planificación de ranuras de retardo y a las interacciones entre números de operandos, tamaños de literales, longitudes de instrucciones y soporte de ejecución condicional, la pasada independiente del objetivo para generar ejecución condicional resulta a menudo insuficiente. Por ello, el port ARC conserva una pasada especial que intenta encontrar más oportunidades de generación de ejecución condicional después de la asignación de registros, el acortamiento de saltos y la planificación de ranuras de retardo. Generalmente, aunque no siempre, mejora el rendimiento y el tamaño de código a costa de tiempo adicional de compilación; de ahí la opción de desactivarla. Si las instrucciones de llamada superan su intervalo de desplazamiento permitido por hacerse condicionales, debería considerar utilizar `-mmedium-calls` en su lugar.

<!-- @opindex mearly-cbranchsi -->

<!-- @opindex mno-early-cbranchsi -->

### -mearly-cbranchsi

Habilita el uso del patrón `cbranchsi` antes de la recarga.

<!-- @opindex mindexed-loads -->

<!-- @opindex mno-indexed-loads -->

### -mindexed-loads

Habilita el uso de cargas indexadas. Puede resultar problemático porque algunos optimizadores presuponen entonces que existen almacenamientos indexados, lo cual no es cierto.

<!-- @opindex mlra-priority-none -->

### -mlra-priority-none

No indica ninguna prioridad para los registros del objetivo.

<!-- @opindex mlra-priority-compact -->

### -mlra-priority-compact

Indica prioridad de registros del objetivo para r0..r3 / r12..r15.

<!-- @opindex mlra-priority-noncompact -->

### -mlra-priority-noncompact

Reduce la prioridad de registros del objetivo para r0..r3 / r12..r15.

<!-- @opindex mmillicode -->

<!-- @opindex mno-millicode -->

### -mmillicode

Al optimizar para tamaño mediante `-Os`, los prólogos y epílogos que tienen que guardar o restaurar muchos registros suelen acortarse utilizando una llamada a una función especial de libgcc; se denomina llamada millicode. Dado que estas llamadas pueden causar problemas de rendimiento o de enlace al enlazar de forma no estándar, esta opción permite activar o desactivar su generación.

<!-- @opindex mcode-density-frame -->

<!-- @opindex mno-code-density-frame -->

### -mcode-density-frame

Permite al compilador emitir instrucciones `enter` y `leave`. Solo son válidas para CPU con la característica code-density.

<!-- @opindex msize-level -->

### -msize-level=level

Ajusta con precisión la optimización de tamaño respecto a longitudes de instrucciones y alineación. Los valores reconocidos de level son:

<!-- @table @samp -->

#### 0

Sin optimización de tamaño. Este nivel está obsoleto y se trata como `1`.

#### 1

Se utilizan instrucciones cortas cuando surge la oportunidad.

#### 2

Además, se omite la alineación de bucles y de código después de barreras.

#### 3

Además, se omite la alineación opcional de datos y se habilita la opción `Os`.

<!-- @end table -->

El valor predeterminado es `3` cuando está en vigor `-Os`. En caso contrario, el comportamiento cuando no se establece equivale al nivel `1`.

<!-- @opindex mtune -->

### -mtune=cpu

Establece parámetros de planificación de instrucciones para cpu, anulando los implícitos en `-mcpu=`.

Los valores admitidos de cpu son:

<!-- @table @samp -->

#### ARC600

Ajusta para CPU ARC600.

#### ARC601

Ajusta para CPU ARC601.

#### ARC700

Ajusta para CPU ARC700 con bloque multiplicador estándar.

#### ARC700-xmac

Ajusta para CPU ARC700 con bloque XMAC.

#### ARC725D

Ajusta para CPU ARC725D.

#### ARC750D

Ajusta para CPU ARC750D.

#### core3

Ajusta para CPU de tipo ARCv2 core3. Habilita el uso de la instrucción `dbnz`.

#### release31a

Ajusta para ARC4x versión 3.10a.

<!-- @end table -->

<!-- @opindex mmultcost -->

### -mmultcost=num

Coste supuesto de una instrucción de multiplicación, donde `4` equivale a una instrucción normal.

<!-- @end table -->

<!-- @node ARM Options -->

## ARM — Opciones

<!-- @cindex ARM options -->

Estas opciones `-m` se definen para el port ARM:

<!-- @table @gcctabopt -->

<!-- @opindex mabi -->

### -mabi=name

Genera código para la ABI especificada. Los valores permitidos son `apcs-gnu`, `atpcs`, `aapcs` y `aapcs-linux`.

<!-- @opindex mapcs-frame -->

<!-- @opindex mno-apcs-frame -->

### -mapcs-frame

Genera un marco de pila conforme al ARM Procedure Call Standard para todas las funciones, incluso cuando no es estrictamente necesario para ejecutar correctamente el código. Especificar `-fomit-frame-pointer` junto con esta opción hace que no se generen marcos de pila para funciones hoja. El valor predeterminado es `-mno-apcs-frame`. Esta opción está obsoleta.

<!-- @opindex mapcs -->

### -mapcs

Es sinónimo de `-mapcs-frame` y está obsoleta.

<!-- @opindex mthumb-interwork -->

<!-- @opindex mno-thumb-interwork -->

### -mthumb-interwork

Genera código que admite llamadas entre los conjuntos de instrucciones ARM y Thumb. Sin esta opción, en arquitecturas anteriores a v5, los dos conjuntos no pueden utilizarse de forma fiable dentro de un programa. El valor predeterminado es `-mno-thumb-interwork`, dado que `-mthumb-interwork` genera código ligeramente mayor. En configuraciones AAPCS esta opción carece de significado.

<!-- @opindex msched-prolog -->

<!-- @opindex mno-sched-prolog -->

### -msched-prolog

### -mno-sched-prolog

Permite o impide reordenar instrucciones en el prólogo de función, o fusionarlas con instrucciones del cuerpo de la función. Con `-mno-sched-prolog`, todas las funciones comienzan con un conjunto reconocible de instrucciones (o, en realidad, con uno elegido de un conjunto reducido de prólogos diferentes), y esta información puede utilizarse para localizar el comienzo de las funciones dentro de una pieza de código ejecutable. El valor predeterminado es `-msched-prolog`.

<!-- @opindex mfloat-abi -->

### -mfloat-abi=name

Especifica qué ABI de coma flotante se utiliza. Los valores permitidos son `soft`, `softfp` y `hard`.

Especificar `soft` hace que GCC genere salida con llamadas a bibliotecas para operaciones de coma flotante. `softfp` permite generar código con instrucciones de hardware de coma flotante, pero sigue utilizando las convenciones de llamada soft-float. `hard` permite generar instrucciones de coma flotante y utiliza convenciones de llamada específicas de la FPU.

El valor predeterminado depende de la configuración específica del objetivo. Cabe señalar que las ABI hard-float y soft-float no son compatibles en el enlace; se debe compilar todo el programa con la misma ABI y enlazar con un conjunto compatible de bibliotecas.

<!-- @opindex mgeneral-regs-only -->

### -mgeneral-regs-only

Genera código que utiliza únicamente registros de propósito general. Impide al compilador utilizar registros de coma flotante y Advanced SIMD, pero no impone restricciones al ensamblador.

<!-- @opindex mlittle-endian -->

### -mlittle-endian

Genera código para un procesador que funciona en modo little-endian. Es el valor predeterminado de todas las configuraciones estándar.

<!-- @opindex mbig-endian -->

### -mbig-endian

Genera código para un procesador que funciona en modo big-endian; el valor predeterminado es compilar código para un procesador little-endian.

<!-- @opindex mbe8 -->

<!-- @opindex mbe32 -->

<!-- Bloque 0102, invoke.texi 23071–23395 -->

### -mbe8

### -mbe32

Al enlazar una imagen big-endian, selecciona entre los formatos BE8 y BE32. No tiene efecto para imágenes little-endian y se ignora. El valor predeterminado depende de la arquitectura objetivo seleccionada. Para ARMv6 y posteriores es BE8, para arquitecturas anteriores es BE32. ARM ha declarado obsoleto el formato BE32.

<!-- @opindex march -->

### -march=name[+extension...]

Especifica el nombre de la arquitectura ARM objetivo. GCC utiliza este nombre para determinar qué instrucciones puede emitir al generar código ensamblador. Puede utilizarse conjuntamente con `-mcpu=` o en su lugar.

Los nombres permitidos son: `armv4t`, `armv5t`, `armv5te`, `armv6`, `armv6j`, `armv6k`, `armv6kz`, `armv6t2`, `armv6z`, `armv6zk`, `armv7`, `armv7-a`, `armv7ve`, `armv8-a`, `armv8.1-a`, `armv8.2-a`, `armv8.3-a`, `armv8.4-a`, `armv8.5-a`, `armv8.6-a`, `armv9-a`, `armv7-r`, `armv8-r`, `armv6-m`, `armv6s-m`, `armv7-m`, `armv7e-m`, `armv8-m.base`, `armv8-m.main`, `armv8.1-m.main`, `iwmmxt`, `iwmmxt2`.

Además, se reconocen las siguientes arquitecturas que carecen de soporte para el estado de ejecución Thumb, pero su soporte está obsoleto: `armv4`.

Muchas arquitecturas admiten extensiones. Pueden añadirse agregando `+extension` al nombre de arquitectura. Las opciones de extensión se procesan en orden y las capacidades se acumulan. Una extensión también habilita las extensiones base necesarias de las que depende. Por ejemplo, `+crypto` habilita siempre `+simd`. La excepción a la construcción aditiva son las extensiones con prefijo `+no...`: deshabilitan la opción especificada y cualquier otra extensión que pueda depender de su presencia.

Por ejemplo, `-march=armv7-a+simd+nofp+vfpv4` equivale a escribir `-march=armv7-a+vfpv4`, ya que `+simd` queda totalmente deshabilitada por `+nofp`, que aparece después.

La mayoría de los nombres de extensión son genéricos, pero su efecto depende de la arquitectura a la que se aplican. Por ejemplo, `+simd` puede aplicarse tanto a `armv7-a` como a `armv8-a`, pero habilitará las extensiones Advanced SIMD (Neon) originales de ARMv7-A para `armv7-a` y la variante ARMv8-A para `armv8-a`.

La tabla siguiente enumera las extensiones admitidas para cada arquitectura. Las arquitecturas no mencionadas no admiten extensiones.

<!-- @table @samp -->

#### armv5te

#### armv6

#### armv6j

#### armv6k

#### armv6kz

#### armv6t2

#### armv6z

#### armv6zk

<!-- @table @samp -->

##### +fp

Las instrucciones de coma flotante VFPv2. La extensión `+vfpv2` puede utilizarse como alias.

##### +nofp

Deshabilita las instrucciones de coma flotante.

<!-- @end table -->

#### armv7

El subconjunto común de las arquitecturas ARMv7-A, ARMv7-R y ARMv7-M.

<!-- @table @samp -->

##### +fp

Las instrucciones de coma flotante VFPv3, con 16 registros de doble precisión. `+vfpv3-d16` puede utilizarse como alias. Cabe señalar que la arquitectura ARMv7-M base no admite coma flotante, pero esta es compatible tanto con ARMv7-A como con ARMv7-R.

##### +nofp

Deshabilita las instrucciones de coma flotante.

<!-- @end table -->

#### armv7-a

<!-- @table @samp -->

##### +mp

La extensión de multiprocesamiento.

##### +sec

La extensión de seguridad.

##### +fp

Las instrucciones de coma flotante VFPv3, con 16 registros de doble precisión. `+vfpv3-d16` puede utilizarse como alias.

##### +simd

Advanced SIMD (Neon) v1 y las instrucciones de coma flotante VFPv3. `+neon` y `+neon-vfpv3` pueden utilizarse como alias.

##### +vfpv3

Las instrucciones de coma flotante VFPv3, con 32 registros de doble precisión.

##### +vfpv3-d16-fp16

Las instrucciones de coma flotante VFPv3, con 16 registros de doble precisión y operaciones de conversión de coma flotante de media precisión.

##### +vfpv3-fp16

Las instrucciones de coma flotante VFPv3, con 32 registros de doble precisión y operaciones de conversión de coma flotante de media precisión.

##### +vfpv4-d16

Las instrucciones de coma flotante VFPv4, con 16 registros de doble precisión.

##### +vfpv4

Las instrucciones de coma flotante VFPv4, con 32 registros de doble precisión.

##### +neon-fp16

Advanced SIMD (Neon) v1 y las instrucciones de coma flotante VFPv3, con operaciones de conversión de coma flotante de media precisión.

##### +neon-vfpv4

Advanced SIMD (Neon) v2 y las instrucciones de coma flotante VFPv4.

##### +nosimd

Deshabilita las instrucciones Advanced SIMD (no deshabilita la coma flotante).

##### +nofp

Deshabilita las instrucciones de coma flotante y Advanced SIMD.

<!-- @end table -->

#### armv7ve

La versión extendida de la arquitectura ARMv7-A con soporte de virtualización.

<!-- @table @samp -->

##### +fp

Las instrucciones de coma flotante VFPv4, con 16 registros de doble precisión. `+vfpv4-d16` puede utilizarse como alias.

##### +simd

Advanced SIMD (Neon) v2 y las instrucciones de coma flotante VFPv4. `+neon-vfpv4` puede utilizarse como alias.

##### +vfpv3-d16

Las instrucciones de coma flotante VFPv3, con 16 registros de doble precisión.

##### +vfpv3

Las instrucciones de coma flotante VFPv3, con 32 registros de doble precisión.

##### +vfpv3-d16-fp16

Las instrucciones de coma flotante VFPv3, con 16 registros de doble precisión y operaciones de conversión de coma flotante de media precisión.

##### +vfpv3-fp16

Las instrucciones de coma flotante VFPv3, con 32 registros de doble precisión y operaciones de conversión de coma flotante de media precisión.

##### +vfpv4-d16

Las instrucciones de coma flotante VFPv4, con 16 registros de doble precisión.

##### +vfpv4

Las instrucciones de coma flotante VFPv4, con 32 registros de doble precisión.

##### +neon

Advanced SIMD (Neon) v1 y las instrucciones de coma flotante VFPv3. `+neon-vfpv3` puede utilizarse como alias.

##### +neon-fp16

Advanced SIMD (Neon) v1 y las instrucciones de coma flotante VFPv3, con operaciones de conversión de coma flotante de media precisión.

##### +nosimd

Deshabilita las instrucciones Advanced SIMD (no deshabilita la coma flotante).

##### +nofp

Deshabilita las instrucciones de coma flotante y Advanced SIMD.

<!-- @end table -->

#### armv8-a

<!-- @table @samp -->

##### +crc

Las instrucciones de comprobación de redundancia cíclica (CRC).

##### +simd

Las instrucciones Advanced SIMD y de coma flotante de ARMv8-A.

##### +crypto

Las instrucciones criptográficas.

##### +nocrypto

Deshabilita las instrucciones criptográficas.

##### +nofp

Deshabilita las instrucciones de coma flotante, Advanced SIMD y criptográficas.

##### +sb

Instrucción de barrera de especulación.

##### +predres

Instrucciones de restricción de predicción de ejecución y datos.

<!-- @end table -->

#### armv8.1-a

<!-- @table @samp -->

##### +simd

Las instrucciones Advanced SIMD y de coma flotante de ARMv8.1-A.

##### +crypto

Las instrucciones criptográficas. También habilita las instrucciones Advanced SIMD y de coma flotante.

##### +nocrypto

Deshabilita las instrucciones criptográficas.

##### +nofp

Deshabilita las instrucciones de coma flotante, Advanced SIMD y criptográficas.

##### +sb

Instrucción de barrera de especulación.

##### +predres

Instrucciones de restricción de predicción de ejecución y datos.

<!-- @end table -->

#### armv8.2-a

#### armv8.3-a

<!-- @table @samp -->

##### +fp16

Las instrucciones de procesamiento de datos de coma flotante de media precisión. También habilita las instrucciones Advanced SIMD y de coma flotante.

##### +fp16fml

La extensión fmla de coma flotante de media precisión. También habilita la extensión de coma flotante de media precisión y las instrucciones Advanced SIMD y de coma flotante.

##### +simd

Las instrucciones Advanced SIMD y de coma flotante de ARMv8.1-A.

##### +crypto

Las instrucciones criptográficas. También habilita las instrucciones Advanced SIMD y de coma flotante.

##### +dotprod

Habilita la extensión de producto escalar. También habilita las instrucciones Advanced SIMD.

##### +nocrypto

Deshabilita la extensión criptográfica.

##### +nofp

Deshabilita las instrucciones de coma flotante, Advanced SIMD y criptográficas.

##### +sb

Instrucción de barrera de especulación.

##### +predres

Instrucciones de restricción de predicción de ejecución y datos.

##### +i8mm

Instrucciones de multiplicación matricial de enteros de 8 bits. También habilita instrucciones Advanced SIMD y de coma flotante.

##### +bf16

Instrucciones brain de coma flotante de media precisión. También habilita instrucciones Advanced SIMD y de coma flotante.

<!-- @end table -->

#### armv8.4-a

<!-- @table @samp -->

##### +fp16

Las instrucciones de procesamiento de datos de coma flotante de media precisión. También habilita las instrucciones Advanced SIMD y de coma flotante, así como la extensión de producto escalar y la extensión fmla de coma flotante de media precisión.

##### +simd

Las instrucciones Advanced SIMD y de coma flotante de ARMv8.3-A, así como la extensión de producto escalar.

##### +crypto

Las instrucciones criptográficas. También habilita instrucciones Advanced SIMD y de coma flotante, así como la extensión de producto escalar.

##### +nocrypto

Deshabilita la extensión criptográfica.

##### +nofp

Deshabilita las instrucciones de coma flotante, Advanced SIMD y criptográficas.

##### +sb

Instrucción de barrera de especulación.

##### +predres

Instrucciones de restricción de predicción de ejecución y datos.

##### +i8mm

Instrucciones de multiplicación matricial de enteros de 8 bits. También habilita instrucciones Advanced SIMD y de coma flotante.

##### +bf16

Instrucciones brain de coma flotante de media precisión. También habilita instrucciones Advanced SIMD y de coma flotante.

<!-- @end table -->

#### armv8.5-a

<!-- @table @samp -->

##### +fp16

Las instrucciones de procesamiento de datos de coma flotante de media precisión. También habilita instrucciones Advanced SIMD y de coma flotante, así como la extensión de producto escalar y la extensión fmla de coma flotante de media precisión.


<!-- Bloque 0103, invoke.texi 23396–23662 -->

##### +simd

Las instrucciones Advanced SIMD y de coma flotante de ARMv8.3-A, así como la extensión de producto escalar.

##### +crypto

Las instrucciones criptográficas. También habilita las instrucciones Advanced SIMD y de coma flotante, así como la extensión de producto escalar.

##### +nocrypto

Deshabilita la extensión criptográfica.

##### +nofp

Deshabilita las instrucciones de coma flotante, Advanced SIMD y criptográficas.

##### +i8mm

Instrucciones de multiplicación matricial de enteros de 8 bits. También habilita Advanced SIMD y coma flotante.

##### +bf16

Instrucciones de coma flotante brain de media precisión. También habilita Advanced SIMD y coma flotante.

<!-- @end table -->

#### armv8.6-a

<!-- @table @samp -->

##### +fp16

Las instrucciones de procesamiento de datos de coma flotante de media precisión. También habilita las instrucciones Advanced SIMD y de coma flotante, así como la extensión de producto escalar y la extensión fmla de coma flotante de media precisión.

##### +simd

Las instrucciones Advanced SIMD y de coma flotante de ARMv8.3-A, así como la extensión de producto escalar.

##### +crypto

Las instrucciones criptográficas. También habilita las instrucciones Advanced SIMD y de coma flotante, así como la extensión de producto escalar.

##### +nocrypto

Deshabilita la extensión criptográfica.

##### +nofp

Deshabilita las instrucciones de coma flotante, Advanced SIMD y criptográficas.

##### +i8mm

Instrucciones de multiplicación matricial de enteros de 8 bits. También habilita Advanced SIMD y coma flotante.

##### +bf16

Instrucciones de coma flotante brain de media precisión. También habilita Advanced SIMD y coma flotante.

<!-- @end table -->

#### armv7-r

<!-- @table @samp -->

##### +fp.sp

Las instrucciones de coma flotante VFPv3 de precisión simple. La extensión `+vfpv3xd` puede utilizarse como alias.

##### +fp

Las instrucciones VFPv3 de coma flotante con 16 registros de doble precisión. La extensión +vfpv3-d16 puede utilizarse como alias.

##### +vfpv3xd-d16-fp16

Las instrucciones VFPv3 de precisión simple con 16 registros de doble precisión y operaciones de conversión de coma flotante de media precisión.

##### +vfpv3-d16-fp16

Las instrucciones VFPv3 con 16 registros de doble precisión y operaciones de conversión de coma flotante de media precisión.

##### +nofp

Deshabilita la extensión de coma flotante.

##### +idiv

Las instrucciones de división entera en estado ARM.

##### +noidiv

Deshabilita la extensión de división entera en estado ARM.

<!-- @end table -->

#### armv7e-m

<!-- @table @samp -->

##### +fp

Las instrucciones VFPv4 de coma flotante de precisión simple.

##### +fpv5

Las instrucciones FPv5 de coma flotante de precisión simple.

##### +fp.dp

Las instrucciones FPv5 de coma flotante de precisión simple y doble.

##### +nofp

Deshabilita las extensiones de coma flotante.

<!-- @end table -->

#### armv8.1-m.main

<!-- @table @samp -->

##### +dsp

Las instrucciones DSP.

##### +mve

Las instrucciones enteras de M-Profile Vector Extension (MVE).

##### +mve.fp

Las instrucciones enteras y de coma flotante de precisión simple de MVE.

##### +fp

Las instrucciones de coma flotante de precisión simple.

##### +fp.dp

Las instrucciones de coma flotante de precisión simple y doble.

##### +nofp

Deshabilita la extensión de coma flotante.

##### +cdecp0, +cdecp1, ... , +cdecp7

Habilita Custom Datapath Extension (CDE) en los coprocesadores seleccionados mediante los números de las opciones, en el intervalo de 0 a 7.

##### +pacbti

Habilita Pointer Authentication y Branch Target Identification.

<!-- @end table -->

#### armv8-m.main

<!-- @table @samp -->

##### +dsp

Las instrucciones DSP.

##### +nodsp

Deshabilita la extensión DSP.

##### +fp

Las instrucciones de coma flotante de precisión simple.

##### +fp.dp

Las instrucciones de coma flotante de precisión simple y doble.

##### +nofp

Deshabilita la extensión de coma flotante.

##### +cdecp0, +cdecp1, ... , +cdecp7

Habilita Custom Datapath Extension (CDE) en los coprocesadores seleccionados mediante los números de las opciones, en el intervalo de 0 a 7.

<!-- @end table -->

#### armv8-r

<!-- @table @samp -->

##### +crc

Las instrucciones de comprobación de redundancia cíclica (CRC).

##### +fp.sp

Las instrucciones FPv5 de coma flotante de precisión simple.

##### +simd

Las instrucciones Advanced SIMD y de coma flotante de ARMv8-A.

##### +crypto

Las instrucciones criptográficas.

##### +nocrypto

Deshabilita las instrucciones criptográficas.

##### +nofp

Deshabilita las instrucciones de coma flotante, Advanced SIMD y criptográficas.

<!-- @end table -->

<!-- @end table -->

`-march=native` hace que el compilador detecte automáticamente la arquitectura del equipo de construcción. Actualmente solo se admite en GNU/Linux y no se reconocen todas las arquitecturas. Si falla la detección automática, la opción no tiene efecto.

`-march=unset` hace que el compilador ignore todas las opciones `-march=...` anteriores de la línea de órdenes y se comporte como si nunca se hubieran proporcionado. Es útil para evitar advertencias sobre opciones de CPU y arquitectura en conflicto cuando producen especificaciones distintas.

<!-- @opindex mtune -->

### -mtune=name

Esta opción especifica el procesador ARM objetivo para el que GCC debe ajustar el rendimiento del código. En algunas implementaciones ARM permite obtener un mejor rendimiento. Los nombres permitidos son: `arm7tdmi`, `arm7tdmi-s`, `arm710t`, `arm720t`, `arm740t`, `strongarm`, `strongarm110`, `strongarm1100`, `strongarm1110`, `arm8`, `arm810`, `arm9`, `arm9e`, `arm920`, `arm920t`, `arm922t`, `arm946e-s`, `arm966e-s`, `arm968e-s`, `arm926ej-s`, `arm940t`, `arm9tdmi`, `arm10tdmi`, `arm1020t`, `arm1026ej-s`, `arm10e`, `arm1020e`, `arm1022e`, `arm1136j-s`, `arm1136jf-s`, `mpcore`, `mpcorenovfp`, `arm1156t2-s`, `arm1156t2f-s`, `arm1176jz-s`, `arm1176jzf-s`, `generic-armv7-a`, `cortex-a5`, `cortex-a7`, `cortex-a8`, `cortex-a9`, `cortex-a12`, `cortex-a15`, `cortex-a17`, `cortex-a32`, `cortex-a35`, `cortex-a53`, `cortex-a55`, `cortex-a57`, `cortex-a72`, `cortex-a73`, `cortex-a75`, `cortex-a76`, `cortex-a76ae`, `cortex-a77`, `cortex-a78`, `cortex-a78ae`, `cortex-a78c`, `cortex-a710`, `ares`, `cortex-r4`, `cortex-r4f`, `cortex-r5`, `cortex-r7`, `cortex-r8`, `cortex-r52`, `cortex-r52plus`, `cortex-m0`, `cortex-m0plus`, `cortex-m1`, `cortex-m3`, `cortex-m4`, `cortex-m7`, `cortex-m23`, `cortex-m33`, `cortex-m35p`, `cortex-m52`, `cortex-m55`, `cortex-m85`, `cortex-x1`, `cortex-x1c`, `cortex-m1.small-multiply`, `cortex-m0.small-multiply`, `cortex-m0plus.small-multiply`, `exynos-m1`, `marvell-pj4`, `neoverse-n1`, `neoverse-n2`, `neoverse-v1`, `xscale`, `iwmmxt`, `iwmmxt2`, `ep9312`, `fa526`, `fa626`, `fa606te`, `fa626te`, `fmp626`, `fa726te`, `star-mc1`, `xgene1`.

Además, esta opción puede indicar que GCC ajuste el rendimiento para un sistema big.LITTLE. Los nombres permitidos son: `cortex-a15.cortex-a7`, `cortex-a17.cortex-a7`, `cortex-a57.cortex-a53`, `cortex-a72.cortex-a53`, `cortex-a72.cortex-a35`, `cortex-a73.cortex-a53`, `cortex-a75.cortex-a55`, `cortex-a76.cortex-a55`.

`-mtune=generic-arch` especifica que GCC debe ajustar el rendimiento para una combinación de procesadores de la arquitectura arch. Se pretende generar código que funcione bien en los procesadores más populares del momento, equilibrando optimizaciones favorables para algunas CPU y evitando problemas de rendimiento de otras. Los efectos pueden cambiar en futuras versiones de GCC a medida que cambien los modelos de CPU.

`-mtune` permite las mismas opciones de extensión que `-mcpu`, pero estas no afectan al ajuste del código generado.

`-mtune=native` hace que el compilador detecte automáticamente la CPU del equipo de construcción. Actualmente solo se admite en GNU/Linux y no se reconocen todas las arquitecturas. Si falla la detección, la opción no tiene efecto.

<!-- @opindex mcpu -->

### -mcpu=name[+extension...]

Especifica el nombre del procesador ARM objetivo. GCC lo utiliza para deducir la arquitectura ARM objetivo (como si se especificara mediante `-march`) y el tipo de procesador ARM para ajustar el rendimiento (como si se especificara mediante `-mtune`). Cuando se utiliza junto con `-march` o `-mtune`, estas prevalecen sobre la parte correspondiente.

Muchas CPU admitidas implementan extensiones arquitectónicas opcionales. En tal caso suelen habilitarse de manera predeterminada. Si existen implementaciones que carecen de ellas, la sintaxis de extensiones permite deshabilitar las omitidas. Para coma flotante y Advanced SIMD (Neon), también deben considerarse `-mfloat-abi` y `-mfpu`: las instrucciones de coma flotante y Advanced SIMD solo se utilizan si `-mfloat-abi` no se establece en `soft`; cualquier valor de `-mfpu` distinto de `auto` anula las extensiones de coma flotante y SIMD disponibles.

Por ejemplo, `cortex-a9` tiene tres configuraciones principales: solo enteros, con unidad de coma flotante, o con coma flotante y Advanced SIMD. De manera predeterminada se habilitan todas las instrucciones, pero `+nosimd` y `+nofp` permiten deshabilitar únicamente SIMD o tanto SIMD como coma flotante, respectivamente.

Los nombres permitidos son los mismos que para `-mtune`.

Las siguientes opciones de extensión son comunes a las CPU enumeradas:

<!-- @table @samp -->

<!-- Bloque 0104, invoke.texi 23663–23880 -->

#### +nodsp

Deshabilita las instrucciones DSP en `cortex-m33`, `cortex-m35p`, `cortex-m52`, `cortex-m55` y `cortex-m85`. También deshabilita las instrucciones enteras y de coma flotante de precisión simple de MVE en `cortex-m52`, `cortex-m55` y `cortex-m85`.

#### +nopacbti

Deshabilita Pointer Authentication y Branch Target Identification en `cortex-m52` y `cortex-m85`.

#### +nomve

Deshabilita las instrucciones enteras y de coma flotante de precisión simple de MVE en `cortex-m52`, `cortex-m55` y `cortex-m85`.

#### +nomve.fp

Deshabilita las instrucciones de coma flotante de precisión simple de MVE en `cortex-m52`, `cortex-m55` y `cortex-m85`.

#### +cdecp0, +cdecp1, ... , +cdecp7

Habilita CDE en los coprocesadores seleccionados mediante los números de las opciones, de 0 a 7, en `cortex-m52`, `cortex-m55`, `cortex-m85` y `star-mc1`.

#### +nofp

Deshabilita la coma flotante en `arm9e`, `arm946e-s`, `arm966e-s`, `arm968e-s`, `arm10e`, `arm1020e`, `arm1022e`, `arm926ej-s`, `arm1026ej-s`, `cortex-r5`, `cortex-r7`, `cortex-r8`, `cortex-m4`, `cortex-m7`, `cortex-m33`, `cortex-m35p`, `cortex-m52`, `cortex-m55` y `cortex-m85`. Deshabilita la coma flotante y SIMD en `generic-armv7-a`, `cortex-a5`, `cortex-a7`, `cortex-a8`, `cortex-a9`, `cortex-a12`, `cortex-a15`, `cortex-a17`, `cortex-a15.cortex-a7`, `cortex-a17.cortex-a7`, `cortex-a32`, `cortex-a35`, `cortex-a53` y `cortex-a55`.

#### +nofp.dp

Deshabilita el componente de doble precisión de la coma flotante en `cortex-r5`, `cortex-r7`, `cortex-r8`, `cortex-r52`, `cortex-r52plus`, `cortex-m7`.

#### +nosimd

Deshabilita SIMD (pero no coma flotante) en `generic-armv7-a`, `cortex-a5`, `cortex-a7`, `cortex-a9`.

#### +crypto

Habilita las instrucciones criptográficas en `cortex-a32`, `cortex-a35`, `cortex-a53`, `cortex-a55`, `cortex-a57`, `cortex-a72`, `cortex-a73`, `cortex-a75`, `exynos-m1`, `xgene1`, `cortex-a57.cortex-a53`, `cortex-a72.cortex-a53`, `cortex-a73.cortex-a35`, `cortex-a73.cortex-a53`, `cortex-a75.cortex-a55`.

<!-- @end table -->

Además, el pseudoobjetivo `generic-armv7-a` utiliza por defecto VFPv3 con 16 registros de doble precisión. Admite las opciones de extensión `mp`, `sec`, `vfpv3-d16`, `vfpv3`, `vfpv3-d16-fp16`, `vfpv3-fp16`, `vfpv4-d16`, `vfpv4`, `neon`, `neon-vfpv3`, `neon-fp16`, `neon-vfpv4`. Sus significados son los mismos que para las extensiones de `-march=armv7-a`.

`-mcpu=generic-arch` también se admite y equivale a `-march=arch -mtune=generic-arch`. Véase `-mtune` para más información.

`-mcpu=native` hace que el compilador detecte automáticamente la CPU del equipo de construcción. Actualmente solo se admite en GNU/Linux y no se reconocen todas las arquitecturas. Si falla la detección, la opción no tiene efecto.

`-mcpu=unset` hace que el compilador ignore todas las opciones `-mcpu=...` anteriores y se comporte como si nunca se hubieran proporcionado. Es útil para evitar advertencias sobre opciones de CPU y arquitectura en conflicto cuando producen especificaciones distintas.

<!-- @opindex mfpu -->

### -mfpu=name

Especifica qué hardware de coma flotante (o emulación de hardware) está disponible en el objetivo. Los nombres permitidos son `auto`, `vfpv2`, `vfpv3`, `vfpv3-fp16`, `vfpv3-d16`, `vfpv3-d16-fp16`, `vfpv3xd`, `vfpv3xd-fp16`, `neon-vfpv3`, `neon-fp16`, `vfpv4`, `vfpv4-d16`, `fpv4-sp-d16`, `neon-vfpv4`, `fpv5-d16`, `fpv5-sp-d16`, `fp-armv8`, `neon-fp-armv8` y `crypto-neon-fp-armv8`. Cabe señalar que `neon` es alias de `neon-vfpv3` y `vfp` de `vfpv2`.

El ajuste `auto` es el predeterminado y es especial. Hace que el compilador seleccione las instrucciones de coma flotante y Advanced SIMD según `-mcpu` y `-march`.

Si el hardware seleccionado incluye NEON (por ejemplo, `-mfpu=neon`), la pasada de vectorización automática de GCC no genera operaciones de coma flotante salvo que se especifique también `-funsafe-math-optimizations`. Esto se debe a que el hardware NEON no implementa completamente IEEE 754 para aritmética de coma flotante (en particular trata los valores desnormalizados como cero), de modo que usar NEON puede provocar pérdida de precisión.

También puede establecerse la FPU por función mediante el atributo `target("fpu=")` (véase «Atributos ARM») o pragmas (véase Function Specific Option Pragmas).

<!-- @opindex mfp16-format -->

### -mfp16-format=name

Especifica el formato del tipo de coma flotante de media precisión `__fp16`. Los nombres permitidos son `none`, `ieee` y `alternative`; el predeterminado es `none`, en cuyo caso no se define el tipo `__fp16`. Véase Half-Precision para más información.

<!-- @opindex mstructure-size-boundary -->

### -mstructure-size-boundary=n

Los tamaños de todas las estructuras y uniones se redondean hacia arriba a un múltiplo del número de bits establecido. Los valores permitidos son 8, 32 y 64. El predeterminado varía según la cadena de herramientas. Para COFF es 8. Solo se permite 64 si la ABI subyacente lo admite.

Un número mayor puede producir código más rápido y eficiente, pero también aumentar el tamaño del programa. Los valores diferentes son potencialmente incompatibles. No puede esperarse necesariamente que código compilado con un valor funcione con código o bibliotecas compilados con otro si intercambian información mediante estructuras o uniones.

Esta opción está obsoleta.

<!-- @opindex mabort-on-noreturn -->

<!-- @opindex mno-abort-on-noreturn -->

### -mabort-on-noreturn

Genera una llamada a `abort` al final de una función `noreturn`. Se ejecuta si la función intenta retornar.

<!-- @opindex mlong-calls -->

<!-- @opindex mno-long-calls -->

### -mlong-calls

### -mno-long-calls

Indica al compilador que efectúe llamadas a funciones cargando primero su dirección en un registro y realizando después una llamada a subrutina mediante dicho registro. Se necesita si la función objetivo queda fuera del intervalo de direccionamiento de 64 megabytes de la instrucción de llamada basada en desplazamientos.

Incluso si se activa, no todas las llamadas se convierten en llamadas largas. La heurística es que las funciones estáticas, las que tienen el atributo `short_call`, las situadas en el ámbito de `#pragma no_long_calls` y las ya compiladas dentro de la unidad actual no se convierten. Las excepciones son las definiciones débiles, las funciones con atributos `long_call` o `section` y las situadas dentro del ámbito de `#pragma long_calls`, que siempre se convierten.

No se habilita por defecto. `-mno-long-calls` restaura el comportamiento predeterminado, igual que situar las llamadas en el ámbito de `#pragma long_calls_off`. Estas opciones no afectan a la generación de llamadas mediante punteros a funciones.

<!-- @opindex msingle-pic-base -->

<!-- @opindex mno-single-pic-base -->

### -msingle-pic-base

Trata el registro utilizado para direccionamiento PIC como de solo lectura, en lugar de cargarlo en el prólogo de cada función. El sistema de ejecución es responsable de inicializarlo con un valor apropiado antes de que comience la ejecución.

<!-- @opindex mpic-register -->

### -mpic-register=reg

Especifica el registro de direccionamiento PIC. Para una base PIC estándar se utiliza cualquier registro apropiado elegido por el compilador. Para una base PIC única, el predeterminado es `R9` si el objetivo se basa en EABI o está habilitada la comprobación de pila; en caso contrario, `R10`.

<!-- @opindex mpic-data-is-text-relative -->

<!-- @opindex mno-pic-data-is-text-relative -->

### -mpic-data-is-text-relative

Presupone que el desplazamiento entre segmentos de texto y datos es fijo en tiempo de enlace estático. Permite utilizar direccionamiento relativo al PC para datos que se sabe que residen en el segmento de datos. Para objetivos distintos de VxWorks RTP se habilita por defecto. Si se deshabilita en esos objetivos, habilita `-msingle-pic-base` de manera predeterminada.

<!-- @opindex mpoke-function-name -->

<!-- @opindex mno-poke-function-name -->

### -mpoke-function-name

Escribe el nombre de cada función en la sección de texto, inmediatamente antes del prólogo. El código generado es similar a este:

<!-- @smallexample -->

~~~asm
     t0
         .ascii "arm_poke_function_name", 0
         .align
     t1
         .word 0xff000000 + (t1 - t0)
     arm_poke_function_name
         mov     ip, sp
         stmfd   sp!, {fp, ip, lr, pc}
         sub     fp, ip, #4
~~~

<!-- @end smallexample -->

Al realizar un rastreo de pila, el código puede examinar el valor de `pc` almacenado en `fp + 0`. Si la función de rastreo examina entonces `pc - 12` y los 8 bits superiores están establecidos, sabemos que hay un nombre de función incrustado inmediatamente antes de esa ubicación, de longitud `((pc[-3]) & 0xff000000)`.

<!-- @opindex marm -->

<!-- @opindex mthumb -->


<!-- Bloque 0105, invoke.texi 23881–24074 -->

### -mthumb

### -marm

Selecciona entre generar código que se ejecuta en estado ARM o Thumb. El valor predeterminado de la mayoría de configuraciones es ARM, pero puede modificarse configurando GCC con `--with-mode=`state.

También puede anularse el modo ARM o Thumb por función mediante los atributos `target("thumb")` y `target("arm")` (véase ARM Attributes) o pragmas (véase Function Specific Option Pragmas).

<!-- @opindex mtpcs-frame -->

<!-- @opindex mno-tpcs-frame -->

### -mtpcs-frame

Genera un marco de pila conforme al Thumb Procedure Call Standard para todas las funciones no hoja. (Una función hoja no llama a otras funciones). El valor predeterminado es `-mno-tpcs-frame`.

<!-- @opindex mtpcs-leaf-frame -->

<!-- @opindex mno-tpcs-leaf-frame -->

### -mtpcs-leaf-frame

Genera un marco de pila conforme al Thumb Procedure Call Standard para todas las funciones hoja. (Una función hoja no llama a otras funciones). El valor predeterminado es `-mno-apcs-leaf-frame`.

<!-- @opindex mcallee-super-interworking -->

<!-- @opindex mno-callee-super-interworking -->

### -mcallee-super-interworking

Proporciona a todas las funciones visibles externamente del archivo compilado una cabecera de instrucciones ARM que cambia al modo Thumb antes de ejecutar el resto de la función. Permite llamarlas desde código que no admite interworking. Esta opción no es válida en configuraciones AAPCS porque interworking se habilita de manera predeterminada.

<!-- @opindex mcaller-super-interworking -->

<!-- @opindex mno-caller-super-interworking -->

### -mcaller-super-interworking

Permite que las llamadas a través de punteros a funciones (incluidas las funciones virtuales) se ejecuten correctamente independientemente de que el código objetivo se haya compilado para interworking. Si se habilita, hay una pequeña sobrecarga al ejecutar una llamada mediante puntero a función. Esta opción no es válida en configuraciones AAPCS porque interworking se habilita de manera predeterminada.

<!-- @opindex mtp -->

### -mtp=name

Especifica el modelo de acceso al puntero de almacenamiento local al hilo. El modelo `soft` genera llamadas a `__aeabi_read_tp`. Otros modelos admitidos son `tpidrurw`, `tpidruro` y `tpidrprw`, que obtienen el puntero directamente del registro del sistema correspondiente (admitidos desde arm6k). Se accede a estos registros mediante la interfaz del coprocesador CP15 y se admite `cp15` como alias de conveniencia de `tpidruro`. `auto` utiliza el mejor método disponible para el procesador seleccionado. El valor predeterminado es `auto`.

<!-- @opindex mtls-dialect -->

### -mtls-dialect=dialect

Especifica el dialecto para acceder al almacenamiento local al hilo. Se admiten dos: `gnu` y `gnu2`. El primero selecciona el esquema GNU original para los modelos TLS dinámicos locales y globales. El segundo selecciona el esquema de descriptores GNU, que proporciona mejor rendimiento para bibliotecas compartidas. Es compatible con el esquema original, pero requiere nuevo soporte de ensamblador, enlazador y bibliotecas. Los modelos TLS initial exec y local exec no se ven afectados y utilizan siempre el esquema original.

<!-- @opindex mword-relocations -->

<!-- @opindex mno-word-relocations -->

### -mword-relocations

Genera únicamente reubicaciones absolutas sobre valores del tamaño de una palabra (es decir, R_ARM_ABS32). Está habilitada de manera predeterminada en objetivos (uClinux, SymbianOS) cuyo cargador de ejecución impone esta restricción, y cuando se especifica `-fpic` o `-fPIC`. Entra en conflicto con `-mslow-flash-data`.

<!-- @opindex mfix-cortex-m3-ldrd -->

<!-- @opindex mno-fix-cortex-m3-ldrd -->

### -mfix-cortex-m3-ldrd

Algunos núcleos Cortex-M3 pueden provocar corrupción de datos al utilizar instrucciones `ldrd` con registros de destino y base solapados. Esta opción evita generarlas. Se habilita por defecto al especificar `-mcpu=cortex-m3`.

<!-- @opindex mfix-cortex-a57-aes-1742098 -->

<!-- @opindex mno-fix-cortex-a57-aes-1742098 -->

<!-- @opindex mfix-cortex-a72-aes-1655431 -->

<!-- @opindex mno-fix-cortex-a72-aes-1655431 -->

### -mfix-cortex-a57-aes-1742098

### -mno-fix-cortex-a57-aes-1742098

### -mfix-cortex-a72-aes-1655431

### -mno-fix-cortex-a72-aes-1655431

Habilita (deshabilita) la mitigación de una errata de Cortex-A57 y Cortex-A72 que afecta a las instrucciones criptográficas AES. Se habilita de manera predeterminada cuando se especifica `-mcpu=cortex-a57` o `-mcpu=cortex-a72`.

<!-- @opindex munaligned-access -->

<!-- @opindex mno-unaligned-access -->

### -munaligned-access

### -mno-unaligned-access

Habilita (o deshabilita) la lectura y escritura de valores de 16 y 32 bits desde direcciones no alineadas a 16 o 32 bits. De manera predeterminada, el acceso no alineado se deshabilita para todas las arquitecturas anteriores a ARMv6, todas las ARMv6-M y ARMv8-M Baseline, y se habilita para todas las demás. Si no está habilitado, se accede a las palabras de estructuras de datos empaquetadas byte a byte.

El atributo ARM `Tag_CPU_unaligned_access` se establece en verdadero o falso en el archivo objeto generado según esta opción. Si se habilita el acceso no alineado, también se define el símbolo de preprocesador `__ARM_FEATURE_UNALIGNED`.

<!-- @opindex mslow-flash-data -->

<!-- @opindex mno-slow-flash-data -->

### -mslow-flash-data

Presupone que cargar datos de la memoria flash es más lento que obtener instrucciones. Por tanto, minimiza la carga de literales para mejorar el rendimiento. Solo se admite al compilar para ARMv7 M-profile y está desactivada de manera predeterminada. Entra en conflicto con `-mword-relocations`.

<!-- @opindex masm-syntax-unified -->

<!-- @opindex mno-asm-syntax-unified -->

### -masm-syntax-unified

Presupone que el ensamblador en línea utiliza sintaxis unificada. Actualmente está desactivada por defecto, lo que implica sintaxis dividida. No afecta a Thumb2, aunque esto podría cambiar en futuras versiones de GCC. La sintaxis dividida debe considerarse obsoleta.

<!-- @opindex mrestrict-it -->

<!-- @opindex mno-restrict-it -->

### -mrestrict-it

Restringe la generación de bloques IT para ajustarse a las reglas de ARMv8-A. Solo pueden contener una instrucción de 16 bits de un conjunto seleccionado. Está habilitada por defecto en modo Thumb de ARMv8-A.

<!-- @opindex mpure-code -->

<!-- @opindex mno-pure-code -->

### -mpure-code

No permite colocar datos constantes en secciones de código. Además, al compilar para formato objeto ELF, asigna a todas las secciones de texto el atributo específico del procesador `SHF_ARM_PURECODE`. Solo está disponible al generar código no PIC para objetivos M-profile.

<!-- @opindex mcmse -->

### -mcmse

Genera código seguro conforme a «ARMv8-M Security Extensions: Requirements on Development Tools Engineering Specification», disponible en https://developer.arm.com/documentation/ecm0359818/latest/.

<!-- @opindex mfix-cmse-cve-2021-35465 -->

<!-- @opindex mno-fix-cmse-cve-2021-35465 -->

### -mfix-cmse-cve-2021-35465

Mitiga un posible problema de seguridad de la instrucción `VLLDM` en algunos dispositivos M-profile al utilizar CMSE (CVE-2021-365465). Se habilita por defecto al utilizar `-mcpu=` con `cortex-m33`, `cortex-m35p`, `cortex-m52`, `cortex-m55`, `cortex-m85` o `star-mc1`. `-mno-fix-cmse-cve-2021-35465` permite deshabilitar la mitigación.

<!-- @opindex mstack-protector-guard -->

<!-- @opindex mstack-protector-guard-offset -->

### -mstack-protector-guard=guard

### -mstack-protector-guard-offset=offset

Genera código de protección de pila utilizando un canario en guard. Las ubicaciones admitidas son `global` para un canario global o `tls` para un canario accesible mediante el registro TLS. `-mstack-protector-guard-offset=` se utiliza con `-fstack-protector-guard=tls` y no está destinada a código de espacio de usuario.

<!-- @opindex mfdpic -->

<!-- @opindex mno-fdpic -->

### -mfdpic

### -mno-fdpic

Selecciona la ABI FDPIC, que utiliza descriptores de función de 64 bits para representar punteros a funciones. Cuando el compilador se configura para objetivos `arm-*-uclinuxfdpiceabi`, se habilita por defecto e implica `-fPIE` si no se proporciona ninguna opción relativa a PIC/PIE. En otros objetivos solo habilita las características de generación de código específicas de FDPIC, y el usuario debe proporcionar explícitamente las opciones PIC/PIE necesarias.

Cabe señalar que no se admite el enlace estático porque seguiría interviniendo el enlazador dinámico cuando el programa se autorreubica. Si se acepta ese comportamiento, utilícese -static y -Wl,-dynamic-linker.

La opción opuesta `-mno-fdpic` resulta útil (y necesaria) para construir el kernel Linux utilizando la misma cadena de herramientas (`arm-*-uclinuxfdpiceabi`) que la empleada para construir programas de espacio de usuario.

<!-- @opindex mbranch-protection -->

<!-- Bloque 0106, invoke.texi 24075–24150 -->

### -mbranch-protection=features

Habilita las características de protección de saltos (solo armv8.1-m.main).

features puede tener una de las formas siguientes:

`none` genera código sin protección de saltos ni firma de direcciones de retorno.

`standard` genera código con todas las características de protección de saltos habilitadas en su nivel estándar.

`pac-ret` genera código con firma de direcciones de retorno en su nivel estándar: firma todas las funciones que guardan la dirección de retorno en memoria.

`pac-ret+leaf` extiende la firma `pac-ret` a las funciones hoja incluso si no escriben la dirección de retorno en memoria.

`bti` añade instrucciones de punto de aterrizaje en los destinos permitidos de instrucciones de salto indirecto.

Si no se habilita el soporte para la extensión de arquitectura `+pacbti` (por ejemplo, mediante `-march=`), todas las operaciones de protección de saltos y firma de direcciones de retorno se limitan a instrucciones definidas en el espacio de NOP arquitectónicos. El código generado sigue siendo retrocompatible con versiones anteriores de la arquitectura, pero la seguridad adicional puede habilitarse durante la ejecución en procesadores que admitan `PACBTI`.

La aplicación de restricciones de destinos de salto mediante BTI solo puede habilitarse en ejecución si todo el código de la aplicación se compiló al menos con `-mbranch-protection=bti`.

Cualquier valor distinto de `none` solo se admite en armv8-m.main o posteriores.

El valor predeterminado genera código sin protección de saltos ni firma de direcciones de retorno.

<!-- @opindex mvectorize-with-neon-quad -->

<!-- @opindex mvectorize-with-neon-double -->

### -mvectorize-with-neon-quad

### -mvectorize-with-neon-double

Controla si la vectorización utiliza registros NEON de cuádruple o doble palabra. El valor predeterminado es `-mvectorize-with-neon-quad`.

<!-- @end table -->

<!-- @node AVR Options -->

## AVR — Opciones

<!-- @cindex AVR Options -->

Estas opciones se definen para implementaciones AVR:

<!-- @table @gcctabopt -->

<!-- @opindex mmcu -->

### -mmcu=mcu

Especifica la arquitectura del conjunto de instrucciones (ISA) o el tipo de dispositivo AVR. El valor predeterminado es `avr2`.

Se admiten los dispositivos e ISA AVR siguientes. **Nota:** el soporte completo de un dispositivo consta del código de arranque `crtmcu.o`, una cabecera de dispositivo `avr/io*.h`, una biblioteca de dispositivo `libmcu.a` y un archivo [device-specs](https://gcc.gnu.org/wiki/avr-gcc#spec-files) `specs-mcu`. Solo este último lo proporciona el compilador para los mcu admitidos que se enumeran a continuación. El resto lo proporciona [AVR-LibC](https://github.com/avrdudes/avr-libc/) o los archivos [atpack](https://gcc.gnu.org/wiki/avr-gcc#atpack) del fabricante del hardware.

<!-- @c Auto-generated.  Re-build when new devices are added to avr-mcus.def -->

<!-- @c by running "make avr-mcus" in $builddir/gcc. -->

<!-- @include avr-mmcu.texi -->

<!-- Bloque 0107, avr-mmcu.texi 1–78 -->

<!-- @c Copyright (C) 2012-2026 Free Software Foundation, Inc. -->

<!-- @c This is part of the GCC manual. -->

<!-- @c For copying conditions, see the file gcc/doc/include/fdl.texi. -->

<!-- @c This file is generated automatically using -->

<!-- @c gcc/config/avr/gen-avr-mmcu-texi.cc from: -->

<!-- @c	 gcc/config/avr/avr-arch.h -->

<!-- @c	 gcc/config/avr/avr-devices.cc -->

<!-- @c	 gcc/config/avr/avr-mcus.def -->

<!-- @c Please do not edit manually. -->

<!-- @table @code -->

<!-- @anchor{avr2} -->

#### avr2

Dispositivos «Classic» con hasta 8 KiB de memoria de programa.

**mcu =** `attiny22`, `attiny26`, `at90s2313`, `at90s2323`, `at90s2333`, `at90s2343`, `at90s4414`, `at90s4433`, `at90s4434`, `at90c8534`, `at90s8515`, `at90s8535`.

<!-- @anchor{avr25} -->

#### avr25

Dispositivos «Classic» con hasta 8 KiB de memoria de programa y la instrucción `MOVW`.

**mcu =** `attiny13`, `attiny13a`, `attiny24`, `attiny24a`, `attiny25`, `attiny261`, `attiny261a`, `attiny2313`, `attiny2313a`, `attiny43u`, `attiny44`, `attiny44a`, `attiny45`, `attiny48`, `attiny441`, `attiny461`, `attiny461a`, `attiny4313`, `attiny84`, `attiny84a`, `attiny85`, `attiny87`, `attiny88`, `attiny828`, `attiny841`, `attiny861`, `attiny861a`, `ata5272`, `ata6616c`, `at86rf401`.

<!-- @anchor{avr3} -->

#### avr3

Dispositivos «Classic» con entre 16 y 64 KiB de memoria de programa.

**mcu =** `at76c711`, `at43usb355`.

<!-- @anchor{avr31} -->

#### avr31

Dispositivos «Classic» con 128 KiB de memoria de programa.

**mcu =** `atmega103`, `at43usb320`.

<!-- @anchor{avr35} -->

#### avr35

Dispositivos «Classic» con entre 16 y 64 KiB de memoria de programa y la instrucción `MOVW`.

**mcu =** `attiny167`, `attiny1634`, `atmega8u2`, `atmega16u2`, `atmega32u2`, `ata5505`, `ata6617c`, `ata664251`, `at90usb82`, `at90usb162`.

<!-- @anchor{avr4} -->

#### avr4

Dispositivos «Enhanced» con hasta 8 KiB de memoria de programa.

**mcu =** `atmega48`, `atmega48a`, `atmega48p`, `atmega48pa`, `atmega48pb`, `atmega8`, `atmega8a`, `atmega8hva`, `atmega88`, `atmega88a`, `atmega88p`, `atmega88pa`, `atmega88pb`, `atmega8515`, `atmega8535`, `ata5795`, `ata6285`, `ata6286`, `ata6289`, `ata6612c`, `at90pwm1`, `at90pwm2`, `at90pwm2b`, `at90pwm3`, `at90pwm3b`, `at90pwm81`.

<!-- @anchor{avr5} -->

#### avr5

Dispositivos «Enhanced» con entre 16 y 64 KiB de memoria de programa.

**mcu =** `atmega16`, `atmega16a`, `atmega16hva`, `atmega16hva2`, `atmega16hvb`, `atmega16hvbrevb`, `atmega16m1`, `atmega16u4`, `atmega161`, `atmega162`, `atmega163`, `atmega164a`, `atmega164p`, `atmega164pa`, `atmega165`, `atmega165a`, `atmega165p`, `atmega165pa`, `atmega168`, `atmega168a`, `atmega168p`, `atmega168pa`, `atmega168pb`, `atmega169`, `atmega169a`, `atmega169p`, `atmega169pa`, `atmega32`, `atmega32a`, `atmega32c1`, `atmega32hvb`, `atmega32hvbrevb`, `atmega32m1`, `atmega32u4`, `atmega32u6`, `atmega323`, `atmega324a`, `atmega324p`, `atmega324pa`, `atmega324pb`, `atmega325`, `atmega325a`, `atmega325p`, `atmega325pa`, `atmega328`, `atmega328p`, `atmega328pb`, `atmega329`, `atmega329a`, `atmega329p`, `atmega329pa`, `atmega3250`, `atmega3250a`, `atmega3250p`, `atmega3250pa`, `atmega3290`, `atmega3290a`, `atmega3290p`, `atmega3290pa`, `atmega406`, `atmega64`, `atmega64a`, `atmega64c1`, `atmega64hve`, `atmega64hve2`, `atmega64m1`, `atmega64rfr2`, `atmega640`, `atmega644`, `atmega644a`, `atmega644p`, `atmega644pa`, `atmega644rfr2`, `atmega645`, `atmega645a`, `atmega645p`, `atmega649`, `atmega649a`, `atmega649p`, `atmega6450`, `atmega6450a`, `atmega6450p`, `atmega6490`, `atmega6490a`, `atmega6490p`, `ata5790`, `ata5790n`, `ata5791`, `ata6613c`, `ata6614q`, `ata5782`, `ata5831`, `ata8210`, `ata8510`, `ata5787`, `ata5835`, `ata5700m322`, `ata5702m322`, `at90pwm161`, `at90pwm216`, `at90pwm316`, `at90can32`, `at90can64`, `at90scr100`, `at90usb646`, `at90usb647`, `at94k`, `m3000`.

<!-- @anchor{avr51} -->

#### avr51

Dispositivos «Enhanced» con 128 KiB de memoria de programa.

**mcu =** `atmega128`, `atmega128a`, `atmega128rfa1`, `atmega128rfr2`, `atmega1280`, `atmega1281`, `atmega1284`, `atmega1284p`, `atmega1284rfr2`, `at90can128`, `at90usb1286`, `at90usb1287`.

<!-- @anchor{avr6} -->

#### avr6

Dispositivos «Enhanced» con PC de 3 bytes, es decir, con más de 128 KiB de memoria de programa.

**mcu =** `atmega256rfr2`, `atmega2560`, `atmega2561`, `atmega2564rfr2`.

<!-- @anchor{avrxmega2} -->

#### avrxmega2

Dispositivos «XMEGA» con más de 8 KiB y hasta 64 KiB de memoria de programa.

**mcu =** `atxmega8e5`, `atxmega16a4`, `atxmega16a4u`, `atxmega16c4`, `atxmega16d4`, `atxmega16e5`, `atxmega32a4`, `atxmega32a4u`, `atxmega32c3`, `atxmega32c4`, `atxmega32d3`, `atxmega32d4`, `atxmega32e5`, `avr64da28`, `avr64da28s`, `avr64da32`, `avr64da32s`, `avr64da48`, `avr64da48s`, `avr64da64`, `avr64da64s`, `avr64db28`, `avr64db32`, `avr64db48`, `avr64db64`, `avr64dd14`, `avr64dd20`, `avr64dd28`, `avr64dd32`, `avr64du28`, `avr64du32`, `avr64ea28`, `avr64ea32`, `avr64ea48`, `avr64sd28`, `avr64sd32`, `avr64sd48`.

<!-- @anchor{avrxmega3} -->

#### avrxmega3

Dispositivos «XMEGA» con hasta 64 KiB de memoria de programa y RAM combinadas, y memoria de programa visible en el espacio de direcciones RAM.

**mcu =** `attiny202`, `attiny204`, `attiny212`, `attiny214`, `attiny402`, `attiny404`, `attiny406`, `attiny412`, `attiny414`, `attiny416`, `attiny416auto`, `attiny417`, `attiny424`, `attiny426`, `attiny427`, `attiny804`, `attiny806`, `attiny807`, `attiny814`, `attiny816`, `attiny817`, `attiny824`, `attiny826`, `attiny827`, `attiny1604`, `attiny1606`, `attiny1607`, `attiny1614`, `attiny1616`, `attiny1617`, `attiny1624`, `attiny1626`, `attiny1627`, `attiny3214`, `attiny3216`, `attiny3217`, `attiny3224`, `attiny3226`, `attiny3227`, `atmega808`, `atmega809`, `atmega1608`, `atmega1609`, `atmega3208`, `atmega3209`, `atmega4808`, `atmega4809`, `avr16dd14`, `avr16dd20`, `avr16dd28`, `avr16dd32`, `avr16du14`, `avr16du20`, `avr16du28`, `avr16du32`, `avr16ea28`, `avr16ea32`, `avr16ea48`, `avr16eb14`, `avr16eb20`, `avr16eb28`, `avr16eb32`, `avr16la14`, `avr16la20`, `avr16la28`, `avr16la32`, `avr32da28`, `avr32da28s`, `avr32da32`, `avr32da32s`, `avr32da48`, `avr32da48s`, `avr32db28`, `avr32db32`, `avr32db48`, `avr32dd14`, `avr32dd20`, `avr32dd28`, `avr32dd32`, `avr32du14`, `avr32du20`, `avr32du28`, `avr32du32`, `avr32ea28`, `avr32ea32`, `avr32ea48`, `avr32eb14`, `avr32eb20`, `avr32eb28`, `avr32eb32`, `avr32la14`, `avr32la20`, `avr32la28`, `avr32la32`, `avr32sd20`, `avr32sd28`, `avr32sd32`.

<!-- @anchor{avrxmega4} -->

#### avrxmega4

Dispositivos «XMEGA» con más de 64 KiB y hasta 128 KiB de memoria de programa.

**mcu =** `atxmega64a3`, `atxmega64a3u`, `atxmega64a4u`, `atxmega64b1`, `atxmega64b3`, `atxmega64c3`, `atxmega64d3`, `atxmega64d4`, `avr128da28`, `avr128da28s`, `avr128da32`, `avr128da32s`, `avr128da48`, `avr128da48s`, `avr128da64`, `avr128da64s`, `avr128db28`, `avr128db32`, `avr128db48`, `avr128db64`.

<!-- @anchor{avrxmega5} -->

#### avrxmega5

Dispositivos «XMEGA» con más de 64 KiB y hasta 128 KiB de memoria de programa y más de 64 KiB de RAM.

**mcu =** `atxmega64a1`, `atxmega64a1u`.

<!-- @anchor{avrxmega6} -->

#### avrxmega6

Dispositivos «XMEGA» con más de 128 KiB de memoria de programa.

**mcu =** `atxmega128a3`, `atxmega128a3u`, `atxmega128b1`, `atxmega128b3`, `atxmega128c3`, `atxmega128d3`, `atxmega128d4`, `atxmega192a3`, `atxmega192a3u`, `atxmega192c3`, `atxmega192d3`, `atxmega256a3`, `atxmega256a3b`, `atxmega256a3bu`, `atxmega256a3u`, `atxmega256c3`, `atxmega256d3`, `atxmega384c3`, `atxmega384d3`.

<!-- @anchor{avrxmega7} -->

#### avrxmega7

Dispositivos «XMEGA» con más de 128 KiB de memoria de programa y más de 64 KiB de RAM.

**mcu =** `atxmega128a1`, `atxmega128a1u`, `atxmega128a4u`.

<!-- @anchor{avrtiny} -->

#### avrtiny

Dispositivos de núcleo Tiny «Reduced Tiny» con solo 16 registros de propósito general y entre 512 B y 4 KiB de memoria de programa.

**mcu =** `attiny4`, `attiny5`, `attiny9`, `attiny10`, `attiny102`, `attiny104`, `attiny20`, `attiny40`.

<!-- Bloque 0108, avr-mmcu.texi 79–83 -->

<!-- @anchor{avr1} -->

#### avr1

Esta ISA está implementada por el núcleo AVR mínimo y solo se admite para ensamblador.

**mcu =** `attiny11`, `attiny12`, `attiny15`, `attiny28`, `at90s1200`.

<!-- @end table -->


<!-- Bloque 0109, invoke.texi 24151–24384 -->

<!-- @opindex mabsdata -->

### -mabsdata

Presupone que todos los datos con almacenamiento estático son accesibles mediante instrucciones LDS / STS. Solo tiene efecto en dispositivos Tiny reducidos como ATtiny40. Véase también el atributo de variable `absdata` (AVR Attributes).

<!-- @opindex mcvt -->

### -mcvt

Utiliza una tabla de vectores compacta. Algunos dispositivos admiten una CVT con solo cuatro entradas: 0=Reset, 1=NMI, 2=IRQ de prioridad 1, 3=IRQ de prioridad 0. Enlaza código de arranque de `crtmcu-cvt.o` en lugar del habitual `crtmcu.o`. Además de proporcionar una tabla compacta, el código de arranque establece el bit `CPUINT_CTRLA.CPUINT_CVT`, que habilita la CVT en el dispositivo.

Si no desea que el código de arranque establezca `CPUINT_CTRLA.CPUINT_CVT`, puede satisfacer el símbolo `__init_cvt` para que el código correspondiente deje de incorporarse desde `libmcu.a`. Por ejemplo, puede enlazar con `-Wl,--defsym,__init_cvt=0`.

El código de arranque CVT está disponible desde [AVR-LibC v2.3](https://github.com/avrdudes/avr-libc/issues/1010).

<!-- @opindex mdouble -->

<!-- @opindex mlong-double -->

### -mdouble=bits

### -mlong-double=bits

Establece el tamaño (en bits) del tipo `double` o `long double`, respectivamente. Los valores posibles de bits son 32 y 64. Que se admita un valor específico depende de las opciones de configuración `--with-double=` y `--with-long-double=` ([opciones de configuración](https://gcc.gnu.org/install/configure.html#avr)); lo mismo se aplica a los valores predeterminados.

<!-- @opindex mgas-isr-prologues -->

### -mgas-isr-prologues

Las rutinas de servicio de interrupción (ISR) pueden utilizar la pseudoinstrucción `__gcc_isr` admitida por GNU Binutils. Si se habilita esta opción, todavía puede deshabilitarse para ISR individuales mediante el atributo de función `no_gccisr` (AVR Attributes). Se activa de manera predeterminada si está habilitada la optimización (pero no con `-Og`; véase Optimize Options) y GNU Binutils admite [PR21683](https://sourceware.org/PR21683).

<!-- @opindex mint8 -->

### -mint8

Presupone que `int` es un entero de 8 bits. Afecta al tamaño de todos los tipos: `char` ocupa 1 byte, `int` 1 byte, `long` 2 bytes y `long long` 4 bytes. Esta opción no se ajusta a los estándares C, pero reduce el tamaño del código.

<!-- @opindex mmain-is-OS_task -->

### -mmain-is-OS_task

No guarda registros en `main`. El efecto es el mismo que añadir el atributo `OS_task` (AVR Attributes) a `main`. Se activa de manera predeterminada si se habilita la optimización.

<!-- @opindex mno-call-main -->

<!-- @opindex mcall-main -->

### -mno-call-main

No ejecuta `main` mediante

<!-- @example -->

~~~text
XCALL  main
XJMP   exit
~~~

<!-- @end example -->

En su lugar, coloca `main` en la sección [`.init9`](https://avrdudes.github.io/avr-libc/avr-libc-user-manual/mem_sections.html#sec_dot_init), de manera que no se requiere una llamada. Al establecer esta opción, el usuario afirma que `main` no retornará.

Puede utilizarse en dispositivos con recursos muy limitados para ahorrar unos pocos bytes de código y espacio de pila. Funciona como se espera desde [AVR-LibC v2.3](https://github.com/avrdudes/avr-libc/issues/1012). Con versiones anteriores no habrá ganancia de rendimiento.

<!-- @opindex mno-interrupts -->

### -mno-interrupts

El código generado no es compatible con interrupciones de hardware. El tamaño del código es menor.

<!-- @opindex mrelax -->

### -mrelax

Intenta sustituir la instrucción `CALL` o `JMP` por la más corta `RCALL` o `RJMP`, respectivamente, cuando procede. Establecer `-mrelax` solo añade `--mlink-relax` a la línea de órdenes del ensamblador y `--relax` a la del enlazador.

El enlazador efectúa la relajación de saltos porque no se conocen sus desplazamientos antes de ubicar el código. Por tanto, el ensamblador generado por el compilador es el mismo, pero las instrucciones del ejecutable pueden diferir de las del código ensamblador.

Debe habilitarse la relajación si se necesitan stubs del enlazador; véase la sección sobre `EIND` y stubs más adelante.

<!-- @opindex mpmem-wrap-around -->

<!-- @opindex mno-pmem-wrap-around -->

### -mpmem-wrap-around

Habilita el retorno circular del contador de programa durante la relajación del enlace.

<!-- @opindex mrodata-in-ram -->

### -mrodata-in-ram

### -mno-rodata-in-ram

Ubica las secciones `.rodata` de datos de solo lectura en RAM o en memoria de programa, respectivamente. Para la mayoría de los dispositivos no hay elección y esta opción actúa más bien como una aserción.

Desde la versión 14 y para dispositivos AVR64* y AVR128*, `.rodata` se ubica por defecto en flash, siempre que se disponga del soporte necesario de GNU Binutils ([PR31124](https://sourceware.org/PR31124)). En ese caso, `-mrodata-in-ram` permite volver a la disposición anterior con `.rodata` en RAM.

<!-- @opindex mtiny-stack -->

### -mtiny-stack

Solo modifica los 8 bits inferiores del puntero de pila.

<!-- @opindex mfract-convert-truncate -->

### -mfract-convert-truncate

Permite utilizar truncamiento en lugar de redondeo hacia cero para tipos fraccionarios de punto fijo.

<!-- @opindex nodevicelib -->

### -nodevicelib

No enlaza con la biblioteca específica del dispositivo de AVR-LibC `libmcu.a`.

Cabe señalar que desde AVR-LibC v2.3 esa biblioteca contiene código esencial para el funcionamiento correcto de un programa. En particular, contiene partes del código de arranque como [ `__init_sp` ](https://github.com/avrdudes/avr-libc/issues/1011) para inicializar el puntero de pila con el símbolo `__stack`, [ `__init_cvt` ](https://github.com/avrdudes/avr-libc/issues/1010) para configurar el hardware para utilizar una tabla de vectores compacta con `-mcvt`, [ `__call_main` ](https://github.com/avrdudes/avr-libc/issues/1012) para llamar a `main` y `exit`, y [ `__do_flmap_init` ](https://github.com/avrdudes/avr-libc/issues/931) para configurar FLMAP según el símbolo `__flmap`.

<!-- @opindex nodevicespecs -->

### -nodevicespecs

No añade `-specs=device-specs/specs-mcu` a la línea de órdenes del controlador. El usuario asume la responsabilidad de suministrar a los subprocesos, como el compilador propiamente dicho, el ensamblador y el enlazador, opciones apropiadas. Esto significa que debe proporcionar su archivo specs de dispositivo privado mediante `-specs=path-to-specs-file`. Ya no se necesita `-mmcu=mcu`.

También se puede sustituir la forma anterior de especificar archivos device-specs personalizados, que requería `-B some-path` apuntando a un directorio con una carpeta denominada `device-specs` que contenía un archivo `specs-mcu`, donde mcu se especificaba mediante `-mmcu=mcu`.

<!-- @opindex Waddr-space-convert -->

<!-- @opindex Wno-addr-space-convert -->

### -Waddr-space-convert

Advierte de conversiones entre espacios de direcciones cuando el espacio resultante no está contenido en el espacio de origen.

<!-- @opindex Wmisspelled-isr -->

<!-- @opindex Wno-misspelled-isr -->

### -Wmisspelled-isr

Advierte si la ISR está mal escrita, es decir, si carece del prefijo __vector. Habilitada por defecto.

<!-- @end table -->

### Opciones de optimización AVR

Las opciones siguientes son puramente de optimización. Las opciones anteriores `-mgas-isr-prologues`, `-mmain-is-OS_task`, `-mno-call-main` y `-mrelax` son solo *casi* opciones de optimización, ya que en raras ocasiones importa la diferencia en generación de código.

<!-- @table @gcctabopt -->

<!-- @opindex maccumulate-args -->

### -maccumulate-args

Acumula argumentos salientes de funciones y adquiere/libera el espacio de pila necesario una sola vez en el prólogo/epílogo de la función. Sin esta opción, los argumentos salientes se introducen en la pila antes de llamar y se extraen después. Véase también `-fdefer-pop` (Optimize Options).

Extraer argumentos después de llamar puede ser costoso en AVR, por lo que acumular espacio de pila puede reducir los ejecutables al no tener que retirar argumentos después de cada llamada.

Puede reducir el tamaño del código de funciones que realizan varias llamadas a funciones que reciben sus argumentos en la pila, como las funciones del tipo printf.

<!-- @opindex mbranch-cost -->

### -mbranch-cost=cost

Establece el coste de los saltos condicionales en cost. Los valores razonables son enteros pequeños no negativos. El valor predeterminado es 0.

<!-- @opindex mcall-prologues -->

### -mcall-prologues

Los prólogos/epílogos de funciones se expanden como llamadas a subrutinas apropiadas. El tamaño del código es menor.

<!-- @opindex mfuse-add -->

### -mfuse-add

### -mno-fuse-add

### -mfuse-add=level

Optimiza accesos indirectos a memoria en dispositivos Tiny reducidos. El valor predeterminado es `level=1` con `-Og` y `-O1`, y `level=2` con optimizaciones superiores. Los valores válidos son `0`, `1` y `2`.

<!-- @opindex mfuse-move -->

### -mfuse-move

### -mno-fuse-move

### -mfuse-move=level

Ejecuta una pasada de optimización posterior a la recarga que intenta fusionar instrucciones de movimiento y dividir instrucciones multibyte en operaciones de 8 bits. Por defecto utiliza `level=3` con `-O1`, y `level=23` con optimizaciones superiores. Los valores válidos van de `0` a `23`, un valor de base mixta 3:2:2:2. Cada dígito controla un aspecto de la optimización.

<!-- @opindex mfuse-move2 -->

### -mfuse-move2

Ejecuta una pasada de optimización posterior a la combinación que intenta fusionar instrucciones de movimiento.

<!-- @opindex mstrict-X -->

<!-- Bloque 0110, invoke.texi 24385–24664 -->

### -mstrict-X

Utiliza el registro de direcciones `X` de la manera propuesta por el hardware. Esto significa que solo se utiliza en direccionamiento indirecto, con postincremento o predecremento.

Sin esta opción, `X` puede utilizarse de la misma manera que `Y` o `Z`, lo que se emula mediante instrucciones adicionales. Por ejemplo, cargar un valor con direccionamiento `X+const`, con una pequeña constante no negativa `const < 64`, en un registro Rn, se realiza como sigue:

<!-- @example -->

~~~text
adiw r26, const   ; X += const
ld   Rn, X        ; Rn = *X
sbiw r26, const   ; X -= const
~~~

<!-- @end example -->

<!-- @opindex msplit-bit-shift -->

### -msplit-bit-shift

Divide los desplazamientos de bits multibyte de magnitud constante en un desplazamiento de bytes y un desplazamiento residual de bits. Esta optimización se activa por defecto en `-O2` y superiores, incluido `-Os`, pero no `-Oz`. La división de desplazamientos constantes múltiplos de 8 se controla mediante `-mfuse-move`.

<!-- @opindex msplit-ldst -->

### -msplit-ldst

Divide cargas y almacenamientos multibyte en varias cargas y almacenamientos de bytes. Se activa por defecto en `-O2` y superiores.

<!-- @opindex muse-nonzero-bits -->

### -muse-nonzero-bits

Habilita optimizaciones que solo son posibles cuando ciertos bits de un registro son siempre cero. Se activa por defecto en `-O2` y superiores.

<!-- @end table -->

<!-- @anchor{eind} -->

### `EIND` y dispositivos con más de 128 Ki bytes de flash

<!-- @cindex @code{EIND} -->

Los punteros de la implementación tienen 16 bits de anchura. La dirección de una función o etiqueta se representa como dirección de palabra, por lo que saltos y llamadas indirectos pueden dirigirse a cualquier dirección de código dentro del intervalo de 64 Ki palabras.

Para facilitar saltos indirectos en dispositivos con más de 128 Ki bytes de memoria de programa existe un registro de función especial llamado `EIND`, que actúa como parte más significativa de la dirección objetivo al utilizar instrucciones `EICALL` o `EIJMP`.

El compilador maneja los saltos y llamadas indirectos en estos dispositivos como sigue, con ciertas limitaciones:

<!-- @itemize @bullet -->

<!-- @item -->

El compilador nunca establece `EIND`.

<!-- @item -->

El compilador utiliza `EIND` implícitamente en instrucciones `EICALL`/`EIJMP`, o puede leerlo directamente para emular una llamada/salto indirecto mediante una instrucción `RET`.

<!-- @item -->

El compilador presupone que `EIND` nunca cambia durante el código de arranque ni durante la aplicación. En particular, no se guarda/restaura en prólogos/epílogos de funciones o rutinas de servicio de interrupción.

<!-- @item -->

Para llamadas indirectas a funciones y goto calculados, el enlazador genera *stubs*. Son puntos de salto a veces llamados *trampolines*. Así, la llamada/salto indirecto se dirige a un stub, que contiene un salto directo a la dirección deseada.

<!-- @item -->

Debe activarse la relajación del enlazador para que genere correctamente los stubs en todas las situaciones. Véanse la opción del compilador `-mrelax` y la del enlazador `--relax`. Existen casos límite en que el enlazador debería generar stubs, pero aborta sin relajación y sin mensaje de error útil.

<!-- @item -->

El script de enlace predeterminado está dispuesto para código con `EIND = 0`. Si el código debe funcionar con `EIND != 0`, debe utilizarse un script de enlace personalizado para colocar las secciones cuyos nombres comienzan por `.trampolines` en el segmento al que apunta `EIND`.

<!-- @item -->

El código de arranque de libgcc nunca establece `EIND`. Cabe señalar que el código de arranque combina código de libgcc y AVR-LibC. Para el efecto de AVR-LibC en `EIND`, véase el [manual de usuario de AVR-LibC](https://avrdudes.github.io/avr-libc/avr-libc-user-manual/).

<!-- @item -->

Es legítimo que código de arranque específico del usuario configure `EIND` tempranamente, por ejemplo, mediante código de inicialización situado en la sección `.init3`. Este se ejecuta antes del código general de arranque que inicializa RAM y llama a constructores, pero después de la parte de AVR-LibC que establece `EIND` en el segmento en que se ubica la tabla de vectores.

<!-- @example -->

~~~text
#include <avr/io.h>

static void
__attribute__((section(".init3"),naked,used,no_instrument_function))
init3_set_eind (void)
{
  __asm volatile ("ldi r24,pm_hh8(__trampolines_start)\n\t"
                  "out %i0,r24" :: "n" (&EIND) : "r24","memory");
}
~~~

<!-- @end example -->

<!-- @noindent -->

El símbolo `__trampolines_start` se define en el script de enlace.

<!-- @item -->

El enlazador genera automáticamente stubs si se cumplen las dos condiciones siguientes:

<!-- @itemize @minus -->

- Se toma la dirección de una etiqueta mediante el modificador `gs` (abreviatura de *generate stubs*) de este modo:

<!-- @example -->

~~~text
LDI r24, lo8(gs(func))
LDI r25, hi8(gs(func))
~~~

<!-- @end example -->

- La ubicación final de esa etiqueta está en un segmento de código *fuera* del segmento en que están los stubs.

<!-- @end itemize -->

<!-- @item -->

El compilador emite estos modificadores `gs` para etiquetas de código en las situaciones siguientes:

<!-- @itemize @minus -->

- Al tomar la dirección de una función o etiqueta de código.

- Goto calculado.

- Si se utiliza la función de guardado de prólogo, véase la opción de línea de órdenes `-mcall-prologues`.

- Tablas de despacho switch/case. Si no desea tales tablas, puede especificar la opción de línea de órdenes `-fno-jump-tables`.

- Constructores/destructores C y C++ llamados durante el arranque y cierre.

- Si las herramientas encuentran un modificador `gs()` explicado anteriormente.

<!-- @end itemize -->

<!-- @item -->

Los saltos a direcciones no simbólicas como el siguiente *no* se admiten:

<!-- @example -->

~~~text
int main (void)
{
    /* Call function at word address 0x2 */
    return ((int(*)(void)) 0x2)();
}
~~~

<!-- @end example -->

En su lugar debe configurarse un stub, es decir, debe llamarse a la función mediante un símbolo (`func_4` en el ejemplo):

<!-- @example -->

~~~text
int main (void)
{
    extern int func_4 (void);

    /* Call function at byte address 0x4 */
    return func_4();
}
~~~

<!-- @end example -->

y enlazar la aplicación con `-Wl,--defsym,func_4=0x4`. Alternativamente puede definirse `func_4` en el script de enlace.

<!-- @end itemize -->

<!-- @anchor{ramp} -->

### Manejo de los registros de función especial `RAMPD`, `RAMPX`, `RAMPY` y `RAMPZ`

<!-- @cindex @code{RAMPD} -->

<!-- @cindex @code{RAMPX} -->

<!-- @cindex @code{RAMPY} -->

<!-- @cindex @code{RAMPZ} -->

Algunos dispositivos AVR admiten memorias mayores que el intervalo de 64 KiB accesible con punteros de 16 bits. Para acceder a ubicaciones fuera de ese intervalo se utiliza el contenido de un registro `RAMP` como parte alta de la dirección: se concatena el registro de direcciones `X`, `Y` o `Z` con el registro de función especial `RAMPX`, `RAMPY` o `RAMPZ`, respectivamente, para obtener una dirección ancha. De modo similar, `RAMPD` se utiliza junto al direccionamiento directo.

<!-- @itemize -->

<!-- @item -->

El código de arranque inicializa los registros de función especial `RAMP` a cero.

<!-- @item -->

Si se utiliza un espacio de direcciones con nombre (AVR Named Address Spaces) distinto del genérico o `__flash`, se establece `RAMPZ` según sea necesario antes de la operación.

<!-- @item -->

Si el dispositivo admite RAM mayor de 64 KiB y el compilador necesita cambiar `RAMPZ` para realizar una operación, se restablece `RAMPZ` a cero después de ella.

<!-- @item -->

Si el dispositivo dispone de un registro `RAMP` específico, el prólogo/epílogo de ISR guarda/restaura ese SFR y lo inicializa a cero si el código ISR podría utilizarlo (implícitamente).

<!-- @item -->

GCC no admite RAM mayor de 64 KiB para objetivos AVR. Si se utiliza ensamblador en línea para leer ubicaciones fuera del intervalo de direcciones de 16 bits y cambia uno de los registros `RAMP`, debe restablecerlo a cero después del acceso.

<!-- @end itemize -->

<!-- @anchor{avr-macros} -->

### Macros incorporadas de AVR

GCC define varias macros incorporadas para que el código del usuario pueda comprobar la presencia o ausencia de características. Casi todas las macros siguientes se deducen de las capacidades del dispositivo y, por tanto, se activan mediante la opción de línea de órdenes `-mmcu=`.

Para más macros incorporadas específicas de AVR, véanse AVR Named Address Spaces y AVR Built-in Functions.

<!-- @table @code -->

### __AVR_ARCH__

Macro incorporada que se resuelve en un número decimal que identifica la arquitectura y depende de `-mmcu=mcu`. Los valores posibles son:

`2`, `25`, `3`, `31`, `35`, `4`, `5`, `51`, `6`

para mcu=`avr2`, `avr25`, `avr3`, `avr31`, `avr35`, `avr4`, `avr5`, `avr51`, `avr6`,

respectivamente, y

`100`, `102`, `103`, `104`, `105`, `106`, `107`

para mcu=`avrtiny`, `avrxmega2`, `avrxmega3`, `avrxmega4`, `avrxmega5`, `avrxmega6`, `avrxmega7`, respectivamente. Si mcu especifica un dispositivo, la macro se establece en consecuencia. Por ejemplo, con `-mmcu=atmega8` se define como `4`.

### __AVR_Device__

Establecer `-mmcu=device` define esta macro incorporada que refleja el nombre del dispositivo. Por ejemplo, `-mmcu=atmega8` define `__AVR_ATmega8__`, `-mmcu=attiny261a` define `__AVR_ATtiny261A__`, etc.

Los nombres de las macros incorporadas siguen el esquema `__AVR_Device__`, donde Device es el nombre del dispositivo según el manual de usuario AVR. La diferencia entre Device en la macro y device en `-mmcu=device` es que este último siempre está en minúsculas.

Si device no es un dispositivo sino únicamente una arquitectura de núcleo como `avr51`, esta macro no se define.

### __AVR_DEVICE_NAME__

Establecer `-mmcu=device` define esta macro incorporada con el nombre del dispositivo. Por ejemplo, con `-mmcu=atmega8` se define como `atmega8`.

Si device no es un dispositivo sino únicamente una arquitectura de núcleo como `avr51`, esta macro no se define.


<!-- Bloque 0111, invoke.texi 24665–24923 -->

### __AVR_CVT__

El código se compila con la opción `-mcvt` para utilizar una tabla de vectores compacta.

### __AVR_XMEGA__

El dispositivo o arquitectura pertenece a la familia de dispositivos XMEGA.

### __AVR_HAVE_ADIW__

El dispositivo dispone de las instrucciones `ADIW` y `SBIW`.

### __AVR_HAVE_ELPM__

El dispositivo dispone de la instrucción `ELPM`.

### __AVR_HAVE_ELPMX__

El dispositivo dispone de las instrucciones `ELPM Rn,Z` y `ELPM Rn,Z+`.

### __AVR_HAVE_LPMX__

El dispositivo dispone de las instrucciones `LPM Rn,Z` y `LPM Rn,Z+`.

### __AVR_HAVE_MOVW__

El dispositivo dispone de la instrucción `MOVW` para realizar movimientos de 16 bits entre registros.

### __AVR_HAVE_MUL__

El dispositivo dispone de un multiplicador hardware.

### __AVR_HAVE_JMP_CALL__

El dispositivo dispone de las instrucciones `JMP` y `CALL`. Es el caso de los dispositivos con más de 8 KiB de memoria de programa.

### __AVR_HAVE_EIJMP_EICALL__

### __AVR_3_BYTE_PC__

El dispositivo dispone de las instrucciones `EIJMP` y `EICALL`. Es el caso de dispositivos con más de 128 KiB de memoria de programa. Esto también significa que el contador de programa (PC) tiene 3 bytes de anchura.

### __AVR_2_BYTE_PC__

El contador de programa (PC) tiene 2 bytes de anchura. Es el caso de dispositivos con hasta 128 KiB de memoria de programa.

### __AVR_HAVE_8BIT_SP__

### __AVR_HAVE_16BIT_SP__

El compilador trata el registro de puntero de pila (SP) como un registro de 8 o 16 bits, respectivamente. La opción `-mtiny-stack` afecta a la definición de estas macros.

### __AVR_HAVE_SPH__

### __AVR_SP8__

El dispositivo dispone del registro de función especial SPH (parte alta del puntero de pila) o tiene un puntero de pila de 8 bits, respectivamente. La definición de estas macros se ve afectada por `-mmcu=` y, para `-mmcu=avr2` y `-mmcu=avr25`, también por `-msp8`.

### __AVR_HAVE_RAMPD__

### __AVR_HAVE_RAMPX__

### __AVR_HAVE_RAMPY__

### __AVR_HAVE_RAMPZ__

El dispositivo dispone del registro de función especial `RAMPD`, `RAMPX`, `RAMPY` o `RAMPZ`, respectivamente.

### __NO_INTERRUPTS__

Esta macro refleja la opción de línea de órdenes `-mno-interrupts`.

### __AVR_ERRATA_SKIP__

### __AVR_ERRATA_SKIP_JMP_CALL__

Algunos dispositivos AVR (AT90S8515, ATmega103) no deben saltar instrucciones de 32 bits debido a una errata de hardware. Las instrucciones de salto son `SBRS`, `SBRC`, `SBIS`, `SBIC` y `CPSE`. La segunda macro solo se define si también está establecida `__AVR_HAVE_JMP_CALL__`.

### __AVR_ISA_RMW__

El dispositivo dispone de instrucciones de lectura-modificación-escritura (XCH, LAC, LAS y LAT).

### __AVR_SFR_OFFSET__=offset

Las instrucciones que pueden direccionar directamente registros de función especial de E/S, como `IN`, `OUT`, `SBI`, etc., pueden utilizar una dirección diferente de la empleada por una instrucción de acceso a RAM como `LD` o `STS`. Este desplazamiento depende de la arquitectura del dispositivo y debe restarse de la dirección RAM para obtener la dirección de E/S correspondiente.

### __AVR_SHORT_CALLS__

Está establecida la opción de línea de órdenes `-mshort-calls`.

### __AVR_PM_BASE_ADDRESS__=addr

Algunos dispositivos admiten lectura de memoria flash mediante instrucciones `LD*`. La memoria flash se ve en el espacio de direcciones de datos con un desplazamiento de `__AVR_PM_BASE_ADDRESS__`. Si no se define esta macro, la característica no está disponible. Si se define, el espacio de direcciones es lineal y no es necesario colocar `.rodata` en RAM. Esto lo gestiona el archivo de descripción de enlace predeterminado y actualmente está disponible para `avrtiny` y `avrxmega3`. Aún más cómodo, no es necesario utilizar espacios de direcciones como `__flash` ni características como el atributo `progmem` y `pgm_read_*`.

### __AVR_HAVE_FLMAP__

Esta macro se define si se cumplen las siguientes condiciones:

<!-- @itemize @bullet -->

<!-- @item The device has the @code{NVMCTRL_CTRLB.FLMAP} bitfield. -->
- El dispositivo dispone del campo de bits `NVMCTRL_CTRLB.FLMAP`.

Esto se aplica a los dispositivos AVR64* y AVR128*.

<!-- @item It's not known at assembler-time which emulation will be used. -->
- No se conoce en tiempo de ensamblado qué emulación se utilizará.

<!-- @end itemize -->

Esto implica que el compilador se configuró con GNU Binutils que implementan [PR31124](https://sourceware.org/PR31124).

### __AVR_RODATA_IN_RAM__

Esta macro no está definida cuando se compila el código para una arquitectura de núcleo.

Cuando se compila para un dispositivo, la macro se define como 1 si las secciones `.rodata` de datos de solo lectura se sitúan en RAM, y como 0 en caso contrario.

### __WITH_AVRLIBC__

El compilador está configurado para utilizarse junto con AVR-LibC. Véase la opción de configuración `--with-avrlibc`.

### __HAVE_SIGNAL_N__

El compilador admite los atributos de función `signal(num)` e `interrupt(num)` (véase Atributos AVR) con un argumento num que especifica el número de la rutina de servicio de interrupción.

### __HAVE_DOUBLE_MULTILIB__

Se define si `-mdouble=` actúa como opción multilib.

### __HAVE_DOUBLE32__

### __HAVE_DOUBLE64__

Se define si el compilador admite double de 32 o 64 bits, respectivamente. La disposición efectiva se especifica mediante `-mdouble=`.

### __DEFAULT_DOUBLE__

El tamaño en bits de `double` si no se establece `-mdouble=`. Para comprobar la disposición de `double` en un programa, utilícese la macro incorporada `__SIZEOF_DOUBLE__`.

### __HAVE_LONG_DOUBLE32__

### __HAVE_LONG_DOUBLE64__

### __HAVE_LONG_DOUBLE_MULTILIB__

### __DEFAULT_LONG_DOUBLE__

Igual que lo anterior, pero para `long double` en lugar de `double`.

### __WITH_DOUBLE_COMPARISON__

Refleja la opción de configuración `--with-double-comparison={tristate|bool|libf7}` y se define como `2` o `3`. Véanse las [opciones de configuración](https://gcc.gnu.org/install/configure.html#avr).

### __WITH_LIBF7_LIBGCC__

### __WITH_LIBF7_MATH__

### __WITH_LIBF7_MATH_SYMBOLS__

Refleja la opción de configuración `--with-libf7={libgcc|math|math-symbols}` ([opciones de configuración](https://gcc.gnu.org/install/configure.html#avr)).

<!-- @end table -->

### Opciones internas de AVR

Las opciones siguientes se utilizan internamente por el compilador y para comunicar los archivos specs de dispositivo con el compilador propiamente dicho. No es necesario establecerlas a mano; en particular, no son opciones de optimización. Utilizarlas incorrectamente puede producir código subóptimo o incorrecto. Se documentan por exhaustividad y para comprender mejor los archivos [device specs](https://gcc.gnu.org/wiki/avr-gcc#spec-files).

<!-- @table @gcctabopt -->

<!-- @opindex mn-flash -->

### -mn-flash=num

Presupone que la memoria flash tiene un tamaño de num veces 64 KiB. Esto determina qué espacios de direcciones `__flashN` están disponibles.

<!-- @opindex mflmap -->

### -mflmap

El dispositivo dispone del campo de bits `FLMAP` situado en el registro de función especial `NVMCTRL_CTRLB`.

<!-- @opindex mrmw -->

### -mrmw

Presupone que el dispositivo admite las instrucciones de lectura-modificación-escritura `XCH`, `LAC`, `LAS` y `LAT`.

<!-- @opindex mshort-calls -->

### -mshort-calls

Presupone que `RJMP` y `RCALL` pueden dirigirse a toda la memoria de programa. Se utiliza para generar y seleccionar multilibs para dispositivos de arquitectura `avrxmega3`.

<!-- @opindex mskip-bug -->

### -mskip-bug

Genera código sin saltos (`CPSE`, `SBRS`, `SBRC`, `SBIS`, `SBIC`) sobre instrucciones de 32 bits.

<!-- @opindex msp8 -->

### -msp8

Trata el registro de puntero de pila como un registro de 8 bits, es decir, presupone que su byte alto es cero. El compilador utiliza esta opción para seleccionar y construir multilibs para arquitecturas `avr2` y `avr25`, que mezclan dispositivos con y sin `SPH`.

<!-- @end table -->

<!-- @node Blackfin Options -->

## Blackfin — Opciones

<!-- @cindex Blackfin Options -->

<!-- @table @gcctabopt -->

<!-- @opindex mcpu= -->

### -mcpu=cpu[-sirevision]

Especifica el nombre del procesador Blackfin objetivo. Actualmente cpu puede ser uno de: `bf512`, `bf514`, `bf516`, `bf518`, `bf522`, `bf523`, `bf524`, `bf525`, `bf526`, `bf527`, `bf531`, `bf532`, `bf533`, `bf534`, `bf536`, `bf537`, `bf538`, `bf539`, `bf542`, `bf544`, `bf547`, `bf548`, `bf549`, `bf542m`, `bf544m`, `bf547m`, `bf548m`, `bf549m`, `bf561`, `bf592`.

La revisión de silicio opcional sirevision especifica la revisión del procesador Blackfin objetivo. Se habilitan todas las soluciones alternativas disponibles para dicha revisión. Si sirevision es `none`, no se habilita ninguna; si es `any`, se habilitan todas las del procesador objetivo. La macro `__SILICON_REVISION__` se define con dos dígitos hexadecimales que representan los números mayor y menor de revisión del silicio. Con `none` no se define; con `any` se define como `0xffff`. Si no se utiliza sirevision, GCC presupone la revisión de silicio más reciente conocida del procesador objetivo.

GCC define una macro de preprocesador para la cpu especificada. Para la cadena de herramientas `bfin-elf`, esta opción hace que se enlace el BSP de hardware proporcionado por libgloss si no se indica `-msim`.

Sin esta opción se utiliza `bf532` de manera predeterminada.

Cabe señalar que el soporte de `bf561` es incompleto. Para `bf561` solo se define la macro de preprocesador.

<!-- @opindex msim -->

### -msim

Especifica que el programa se ejecutará en el simulador. Hace que se enlace el BSP del simulador proporcionado por libgloss. Solo tiene efecto para la cadena de herramientas `bfin-elf`. Algunas otras opciones, como `-mid-shared-library` y `-mfdpic`, implican `-msim`.

<!-- @opindex momit-leaf-frame-pointer -->

<!-- @opindex mno-omit-leaf-frame-pointer -->

<!-- Bloque 0112, invoke.texi 24924–25185 -->

### -momit-leaf-frame-pointer

No conserva el puntero de marco en un registro para funciones hoja. Evita las instrucciones para guardar, establecer y restaurar punteros de marco, y deja un registro adicional disponible en funciones hoja.

<!-- @opindex mspecld-anomaly -->

<!-- @opindex mno-specld-anomaly -->

### -mspecld-anomaly

### -mno-specld-anomaly

Cuando se habilita, el compilador garantiza que el código generado no contenga cargas especulativas después de instrucciones de salto. Si se utiliza esta opción, se define `__WORKAROUND_SPECULATIVE_LOADS`.

<!-- @opindex mcsync-anomaly -->

<!-- @opindex mno-csync-anomaly -->

### -mcsync-anomaly

### -mno-csync-anomaly

Cuando se habilita, el compilador garantiza que el código generado no contenga instrucciones CSYNC o SSYNC demasiado pronto después de saltos condicionales. Si se utiliza, se define `__WORKAROUND_SPECULATIVE_SYNCS`.

<!-- @opindex mlow64k -->

<!-- @opindex mno-low64k -->

### -mlow64k

### -mno-low64k

Cuando se habilita, el compilador puede aprovechar que el programa completo cabe en los 64k inferiores de memoria. El comportamiento predeterminado presupone que el programa tiene tamaño arbitrario (`-mno-low64k`).

<!-- @opindex mstack-check-l1 -->

<!-- @opindex mno-stack-check-l1 -->

### -mstack-check-l1

Realiza comprobación de pila utilizando información colocada por el kernel uClinux en memoria scratchpad L1.

<!-- @opindex mid-shared-library -->

<!-- @opindex mno-id-shared-library -->

### -mid-shared-library

### -mno-id-shared-library

Genera código que admite bibliotecas compartidas mediante el método de ID de biblioteca. Permite ejecución in situ y bibliotecas compartidas en un entorno sin gestión de memoria virtual. Implica `-fPIC`. Con un objetivo `bfin-elf`, implica `-msim`. El valor predeterminado es `-mno-id-shared-library`, que genera código sin presuponer bibliotecas compartidas basadas en ID.

<!-- @opindex mleaf-id-shared-library -->

<!-- @opindex mno-leaf-id-shared-library -->

### -mleaf-id-shared-library

### -mno-leaf-id-shared-library

Genera código que admite bibliotecas compartidas mediante el método de ID de biblioteca, pero presupone que esta biblioteca o ejecutable no se enlazará con ninguna otra biblioteca compartida basada en ID. Permite utilizar código más rápido para saltos y llamadas.

El valor predeterminado es `-mno-leaf-id-shared-library`, que no presupone que el código compilado no se enlazará con bibliotecas compartidas basadas en ID. Se genera código más lento para instrucciones de salto y llamada.

<!-- @opindex mshared-library-id -->

### -mshared-library-id=n

Especifica el número de identificación de la biblioteca compartida basada en ID que se compila. Especificar 0 genera código más compacto; otros valores fuerzan la asignación de ese número a la biblioteca actual, pero no mejoran la eficiencia espacial ni temporal respecto a omitir la opción.

<!-- @opindex msep-data -->

<!-- @opindex mno-sep-data -->

### -msep-data

### -mno-sep-data

Genera código que permite situar el segmento de datos en una zona de memoria distinta del segmento de texto. Permite ejecución in situ en un entorno sin gestión de memoria virtual al eliminar reubicaciones relativas a la sección de texto. El valor predeterminado es `-mno-sep-data`, que indica a GCC que genere código que presupone que el segmento de datos sigue al de texto.

<!-- @opindex mlong-calls -->

<!-- @opindex mno-long-calls -->

### -mlong-calls

### -mno-long-calls

Indica al compilador que realice llamadas a funciones cargando primero su dirección en un registro y efectuando después una llamada a subrutina mediante dicho registro. Se necesita si la función objetivo queda fuera del intervalo de direccionamiento de 24 bits de la versión de la instrucción de llamada basada en desplazamientos.

No se habilita por defecto. `-mno-long-calls` restaura el comportamiento predeterminado. Estas opciones no afectan a la generación de llamadas mediante punteros a funciones.

<!-- @opindex mfast-fp -->

<!-- @opindex mno-fast-fp -->

### -mfast-fp

Enlaza con la biblioteca rápida de coma flotante. Esta relaja algunas reglas del estándar IEEE de coma flotante para comprobar entradas frente a Not-a-Number (NaN), en beneficio del rendimiento.

<!-- @opindex minline-plt -->

<!-- @opindex mno-inline-plt -->

### -minline-plt

Habilita la expansión en línea de entradas PLT en llamadas a funciones cuyo enlace local no se conoce. No tiene efecto sin `-mfdpic`.

<!-- @opindex mmulticore -->

<!-- @opindex mno-multicore -->

### -mmulticore

Construye una aplicación autónoma para procesadores Blackfin multinúcleo. Hace que se utilicen archivos de arranque y scripts de enlace adecuados para multinúcleo y define la macro `__BFIN_MULTICORE`. Solo puede utilizarse con `-mcpu=bf561[-sirevision]`.

Puede utilizarse con `-mcorea` o `-mcoreb`, que seleccionan el modelo de una aplicación por núcleo. Sin ellas se utiliza el modelo de una sola aplicación y dos núcleos. En este modelo, la función principal del núcleo B debe llamarse `coreb_main`.

Si no se utiliza esta opción, se emplea el modelo de aplicación de un único núcleo.

<!-- @opindex mcorea -->

<!-- @opindex mno-corea -->

### -mcorea

Construye una aplicación autónoma para el núcleo A de BF561 cuando se utiliza el modelo de una aplicación por núcleo. Se emplean archivos de arranque y scripts de enlace adecuados y se define `__BFIN_COREA`. Solo puede utilizarse junto con `-mmulticore`.

<!-- @opindex mcoreb -->

<!-- @opindex mno-coreb -->

### -mcoreb

Construye una aplicación autónoma para el núcleo B de BF561 con el modelo de una aplicación por núcleo. Se emplean archivos de arranque y scripts de enlace adecuados y se define `__BFIN_COREB`. Debe utilizarse `coreb_main` en lugar de `main`. Solo puede utilizarse junto con `-mmulticore`.

<!-- @opindex msdram -->

<!-- @opindex mno-sdram -->

### -msdram

Construye una aplicación autónoma para SDRAM. Se emplean archivos de arranque y scripts de enlace adecuados para colocar la aplicación en SDRAM y se define `__BFIN_SDRAM`. El cargador debe inicializar SDRAM antes de cargar la aplicación.

<!-- @opindex micplb -->

<!-- @opindex mno-icplb -->

### -micplb

Presupone que las ICPLB están habilitadas en ejecución. Afecta a determinadas soluciones alternativas para anomalías. Para objetivos Linux se presupone por defecto que están habilitadas; para aplicaciones autónomas el valor predeterminado es desactivado.

<!-- @end table -->

<!-- @node C6X Options -->

## C6X — Opciones

<!-- @cindex C6X Options -->

<!-- @table @gcctabopt -->

<!-- @opindex march -->

### -march=name

Especifica el nombre de la arquitectura objetivo. GCC lo utiliza para determinar qué clase de instrucciones puede emitir al generar ensamblador. Los nombres permitidos son: `c62x`, `c64x`, `c64x+`, `c67x`, `c67x+`, `c674x`.

<!-- @opindex mbig-endian -->

### -mbig-endian

Genera código para un objetivo big-endian.

<!-- @opindex mlittle-endian -->

### -mlittle-endian

Genera código para un objetivo little-endian. Es el valor predeterminado.

<!-- @opindex msim -->

### -msim

Selecciona archivos de arranque y script de enlace apropiados para el simulador.

<!-- @opindex msdata=default -->

### -msdata=default

Coloca los datos globales y estáticos pequeños en la sección `.neardata`, apuntada por el registro `B14`. Coloca los datos globales y estáticos pequeños no inicializados en `.bss`, adyacente a `.neardata`. Coloca los datos pequeños de solo lectura en `.rodata`. Las secciones correspondientes para datos grandes son `.fardata`, `.far` y `.const`.

<!-- @opindex msdata=all -->

### -msdata=all

Coloca todos los datos, no solo los objetos pequeños, en las secciones reservadas para datos pequeños y utiliza direccionamiento relativo al registro `B14` para acceder a ellos.

<!-- @opindex msdata=none -->

### -msdata=none

No utiliza las secciones reservadas para datos pequeños y emplea direcciones absolutas para todos los datos. Coloca todos los datos globales y estáticos inicializados en `.fardata`, los no inicializados en `.far` y todos los datos constantes en `.const`.

<!-- @opindex mdsbt -->

<!-- @opindex mno-dsbt -->

### -mdsbt

Compila para la ABI de bibliotecas compartidas DSBT. Es necesaria para compilar con `-fpic` o `-fPIC` e implica `-fpic`.

<!-- @opindex mlong-calls -->

<!-- @opindex mno-long-calls -->

### -mlong-calls

Evita generar llamadas relativas al PC; utiliza indirección en su lugar.

<!-- @end table -->

<!-- @node CRIS Options -->

## CRIS — Opciones

<!-- @cindex CRIS Options -->

Estas opciones se definen específicamente para los ports CRIS.

<!-- @table @gcctabopt -->

<!-- @opindex march -->

<!-- @opindex mcpu -->

### -march=architecture-type

### -mcpu=architecture-type

Genera código para la arquitectura especificada. Las opciones de architecture-type son `v3`, `v8` y `v10`, para ETRAX 4, ETRAX 100 y ETRAX 100 LX, respectivamente. El valor predeterminado es `v0`.

<!-- @opindex mtune -->

### -mtune=architecture-type

Ajusta para architecture-type todo lo aplicable al código generado salvo la ABI y el conjunto de instrucciones disponibles. Las opciones son las mismas que para `-march=architecture-type`.

<!-- @opindex mmax-stackframe -->

### -mmax-stackframe=n

Advierte cuando el marco de pila de una función supera n bytes.

<!-- @opindex metrax4 -->

<!-- @opindex metrax100 -->

<!-- @opindex mno-etrax4 -->

<!-- @opindex mno-etrax100 -->

### -metrax4

### -metrax100

Las opciones `-metrax4` y `-metrax100` son sinónimos de `-march=v3` y `-march=v8`, respectivamente.

<!-- @opindex mmul-bug-workaround -->

<!-- @opindex mno-mul-bug-workaround -->

### -mmul-bug-workaround

### -mno-mul-bug-workaround

Aplica una solución alternativa a un defecto de las instrucciones `muls` y `mulu` en los modelos de CPU a los que afecta. Deshabilitada por defecto.

<!-- @opindex mpdebug -->

<!-- @opindex mno-pddebug -->


<!-- Bloque 0113, invoke.texi 25186–25496 -->

### -mpdebug

Habilita información detallada de depuración específica de CRIS en el código ensamblador. También desactiva el indicador de código formateado `#NO_APP` dirigido al ensamblador al principio del archivo.

<!-- @opindex mcc-init -->

<!-- @opindex mno-cc-init -->

### -mcc-init

No utiliza los resultados de códigos de condición de la instrucción anterior; emite siempre instrucciones de comparación y prueba antes de utilizar códigos de condición.

<!-- @opindex mno-side-effects -->

<!-- @opindex mside-effects -->

### -mno-side-effects

No emite instrucciones con efectos secundarios en modos de direccionamiento distintos del postincremento.

<!-- @opindex mstack-align -->

<!-- @opindex mno-stack-align -->

<!-- @opindex mdata-align -->

<!-- @opindex mno-data-align -->

<!-- @opindex mconst-align -->

<!-- @opindex mno-const-align -->

### -mstack-align

### -mno-stack-align

### -mdata-align

### -mno-data-align

### -mconst-align

### -mno-const-align

Estas opciones (las formas `no-`) disponen (eliminan la disposición) para que el marco de pila, los datos individuales y las constantes estén alineados al tamaño máximo de un único acceso a datos del modelo de CPU elegido. El valor predeterminado es la alineación de 32 bits. No afectan a detalles de ABI como la disposición de estructuras.

<!-- @opindex m32-bit -->

<!-- @opindex m16-bit -->

<!-- @opindex m8-bit -->

### -m32-bit

### -m16-bit

### -m8-bit

De manera similar a las opciones anteriores de alineación de pila, datos y constantes, estas disponen que el marco de pila, los datos escribibles y las constantes estén alineados a 32, 16 u 8 bits. El valor predeterminado es 32 bits.

<!-- @opindex mno-prologue-epilogue -->

<!-- @opindex mprologue-epilogue -->

### -mno-prologue-epilogue

### -mprologue-epilogue

Con `-mno-prologue-epilogue` se omiten los prólogos y epílogos normales que establecen el marco de pila y no se generan instrucciones ni secuencias de retorno. Utilícese esta opción únicamente junto con inspección visual del código compilado: no se generan advertencias ni errores cuando es necesario guardar registros preservados por las llamadas o asignar almacenamiento para variables locales.

<!-- @opindex mbest-lib-options -->

<!-- @opindex moverride-best-lib-options -->

### -mbest-lib-options

### -moverride-best-lib-options

`-mbest-lib-options` selecciona las opciones que habilitan más características de las permitidas por otras opciones. No tiene forma `no-`, pero `-moverride-best-lib-options` la deshabilita independientemente del orden relativo de ambas en la línea de órdenes.

<!-- @opindex mtrap-using-break8 -->

<!-- @opindex mno-trap-using-break8 -->

### -mtrap-using-break8

Emite trampas como `break 8`. Es el valor predeterminado para CRIS v3 y posteriores. Si se deshabilita, se utilizan llamadas a `abort`.

<!-- @opindex mtrap-unaligned-atomic -->

<!-- @opindex mno-trap-unaligned-atomic -->

### -mtrap-unaligned-atomic

Emite comprobaciones que hacen que se ejecuten instrucciones `break 8` al aplicar funciones incorporadas atómicas a memoria desalineada.

<!-- @opindex munaligned-atomic-may-use-library -->

<!-- @opindex mno-unaligned-atomic-may-use-library -->

### -munaligned-atomic-may-use-library

Gestiona las funciones incorporadas atómicas que podrían aplicarse a datos no alineados llamando a funciones de biblioteca. Anula `-mtrap-unaligned-atomic`.

<!-- @opindex sim -->

### -sim

Dispone el enlace con funciones de entrada/salida de una biblioteca de simulador. El código, los datos inicializados y los datos inicializados a cero se asignan consecutivamente.

<!-- @opindex sim2 -->

### -sim2

Como `-sim`, pero transmite opciones al enlazador para situar los datos inicializados en 0x40000000 y los inicializados a cero en 0x80000000.

<!-- @end table -->

<!-- @node C-SKY Options -->

## C-SKY — Opciones

<!-- @cindex C-SKY Options -->

GCC admite estas opciones al compilar para procesadores C-SKY V2.

<!-- @table @gcctabopt -->

<!-- @opindex march= -->

### -march=arch

Especifica la arquitectura C-SKY objetivo. Los valores válidos de arch son `ck801`, `ck802`, `ck803`, `ck807` y `ck810`. El predeterminado es `ck810`.

<!-- @opindex mcpu= -->

### -mcpu=cpu

Especifica el procesador C-SKY objetivo. Los valores válidos de cpu son: `ck801`, `ck801t`, `ck802`, `ck802t`, `ck802j`, `ck803`, `ck803h`, `ck803t`, `ck803ht`, `ck803f`, `ck803fh`, `ck803e`, `ck803eh`, `ck803et`, `ck803eht`, `ck803ef`, `ck803efh`, `ck803ft`, `ck803eft`, `ck803efht`, `ck803r1`, `ck803hr1`, `ck803tr1`, `ck803htr1`, `ck803fr1`, `ck803fhr1`, `ck803er1`, `ck803ehr1`, `ck803etr1`, `ck803ehtr1`, `ck803efr1`, `ck803efhr1`, `ck803ftr1`, `ck803eftr1`, `ck803efhtr1`, `ck803s`, `ck803st`, `ck803se`, `ck803sf`, `ck803sef`, `ck803seft`, `ck807e`, `ck807ef`, `ck807`, `ck807f`, `ck810e`, `ck810et`, `ck810ef`, `ck810eft`, `ck810`, `ck810v`, `ck810f`, `ck810t`, `ck810fv`, `ck810tv`, `ck810ft`, `ck810ftv`.

<!-- @opindex mbig-endian -->

<!-- @opindex mlittle-endian -->

### -mbig-endian

### -mlittle-endian

Selecciona código big-endian o little-endian. El valor predeterminado es little-endian.

<!-- @opindex mfloat-abi -->

### -mfloat-abi=name

Especifica qué ABI de coma flotante se utiliza. Los valores permitidos son `soft`, `softfp` y `hard`.

`soft` hace que GCC genere salida con llamadas a biblioteca para operaciones de coma flotante. `softfp` permite generar código con instrucciones hardware de coma flotante, pero sigue utilizando las convenciones de llamada soft-float. `hard` permite generar instrucciones de coma flotante y utiliza convenciones de llamada específicas de FPU.

El valor predeterminado depende de la configuración específica del objetivo. Las ABI hard-float y soft-float no son compatibles en el enlace; se debe compilar todo el programa con la misma ABI y enlazar con un conjunto compatible de bibliotecas.

<!-- @opindex mdouble-float -->

<!-- @opindex mno-double-float -->

### -mdouble-float

### -mno-double-float

Cuando está en vigor `-mhard-float`, habilita la generación de instrucciones de coma flotante de doble precisión. Es el valor predeterminado salvo al compilar para CK803.

<!-- @opindex mfdivdu -->

<!-- @opindex mno-fdivdu -->

### -mfdivdu

### -mno-fdivdu

Cuando está en vigor `-mhard-float`, habilita la generación de instrucciones `frecipd`, `fsqrtd` y `fdivd`. Es el valor predeterminado salvo al compilar para CK803.

<!-- @opindex mfpu= -->

### -mfpu=fpu

Selecciona el procesador de coma flotante. Solo puede utilizarse con `-mhard-float`. Los valores de fpu son `fpv2_sf` (equivalente a `-mno-double-float -mno-fdivdu`), `fpv2` (`-mdouble-float -mno-divdu`) y `fpv2_divd` (`-mdouble-float -mdivdu`).

<!-- @opindex melrw -->

<!-- @opindex mno-elrw -->

### -melrw

### -mno-elrw

Habilita la instrucción `lrw` extendida. Activada por defecto para CK801 y desactivada en los demás casos.

<!-- @opindex mistack -->

<!-- @opindex mno-istack -->

### -mistack

### -mno-istack

Habilita instrucciones de pila de interrupciones; desactivada por defecto.

Se requiere `-mistack` para gestionar los atributos de función `interrupt` e `isr` (véase Atributos C-SKY).

<!-- @opindex mmp -->

<!-- @opindex mno-mp -->

### -mmp

### -mno-mp

Habilita instrucciones de multiprocesador; desactivada por defecto.

<!-- @opindex mcp -->

<!-- @opindex mno-cp -->

### -mcp

### -mno-cp

Habilita instrucciones de coprocesador; desactivada por defecto.

<!-- @opindex mcache -->

<!-- @opindex mno-cache -->

### -mcache

### -mno-cache

Habilita instrucciones de coprocesador; desactivada por defecto.

<!-- @opindex msecurity -->

<!-- @opindex mno-security -->

### -msecurity

### -mno-security

Habilita instrucciones de seguridad C-SKY; desactivada por defecto.

<!-- @opindex mtrust -->

<!-- @opindex mno-trust -->

### -mtrust

### -mno-trust

Habilita instrucciones de confianza C-SKY; desactivada por defecto.

<!-- @opindex mdsp -->

<!-- @opindex mno-dsp -->

<!-- @opindex medsp -->

<!-- @opindex mno-edsp -->

<!-- @opindex mvdsp -->

<!-- @opindex mno-vdsp -->

### -mdsp

### -mno-dsp

### -medsp

### -mno-edsp

### -mvdsp

### -mno-vdsp

Habilita instrucciones C-SKY DSP, Enhanced DSP o Vector DSP, respectivamente. Todas desactivadas por defecto.

<!-- @opindex mdiv -->

<!-- @opindex mno-div -->

### -mdiv

### -mno-div

Genera instrucciones de división. Desactivada por defecto.

<!-- @opindex msmart -->

<!-- @opindex mno-smart -->

### -msmart

### -mno-smart

Genera código para Smart Mode, utilizando solo los registros numerados de 0 a 7 para permitir instrucciones de 16 bits. Se ignora para CK801, donde es el comportamiento requerido, y está activada por defecto para CK802. En otros objetivos está desactivada por defecto.

<!-- @opindex mhigh-registers -->

<!-- @opindex mno-high-registers -->

### -mhigh-registers

### -mno-high-registers

Genera código utilizando los registros altos numerados de 16 a 31. No se admite en CK801, CK802 ni CK803 y está habilitada por defecto en otros procesadores.

<!-- @opindex manchor -->

<!-- @opindex mno-anchor -->

### -manchor

### -mno-anchor

Genera código utilizando direcciones de símbolos de anclaje globales.

<!-- @opindex mpushpop -->

<!-- @opindex mno-pushpop -->

### -mpushpop

### -mno-pushpop

Genera código utilizando instrucciones `push` y `pop`. Activada por defecto.

<!-- @opindex mmultiple-stld -->

<!-- @opindex mno-multiple-stld -->

### -mmultiple-stld

### -mno-multiple-stld

Genera código utilizando instrucciones `stm` y `ldm`. No se admite en CK801, pero se habilita por defecto en otros procesadores.

<!-- @opindex mconstpool -->

<!-- @opindex mno-constpool -->

### -mconstpool

### -mno-constpool

Crea agrupaciones de constantes en el compilador en lugar de delegarlo al ensamblador. Es el valor predeterminado y necesario para generar código correcto en CK801 y CK802, y opcional en otros procesadores.

<!-- @opindex mstack-size -->

<!-- @opindex mno-stack-size -->

### -mstack-size

### -mno-stack-size

Emite directivas `.stack_size` para cada función en la salida ensamblador. Desactivada por defecto.

<!-- @opindex mccrt -->

<!-- @opindex mno-ccrt -->

### -mccrt

### -mno-ccrt

Genera código para el runtime del compilador C-SKY en lugar de libgcc. Desactivada por defecto.

<!-- @opindex mbranch-cost= -->

### -mbranch-cost=n

Establece el coste de los saltos en aproximadamente n instrucciones. El valor predeterminado es 1.

<!-- @opindex msched-prolog -->

<!-- Bloque 0114, invoke.texi 25497–25735 -->

### -msched-prolog

### -mno-sched-prolog

Permite la planificación de secuencias de prólogo y epílogo de funciones. Su uso puede producir código que no cumpla los requisitos de prólogo de la ABI C-SKY V2 y que no pueda depurarse ni rastrearse hacia atrás. Deshabilitada por defecto.

<!-- @opindex msim -->

<!-- @opindex mno-sim -->

### -msim

### -mno-sim

Enlaza la biblioteca libsemi.a, que es compatible con el simulador. Solo aplicable al compilador ELF.

<!-- @end table -->

<!-- @node Cygwin and MinGW Options -->

## Cygwin y MinGW — Opciones

<!-- @cindex Cygwin and MinGW Options -->

<!-- @cindex Options for Cygwin and MinGW -->

Estas opciones adicionales están disponibles para objetivos Microsoft Windows:

<!-- @table @gcctabopt -->

<!-- @opindex mconsole -->

### -mconsole

Especifica que se generará una aplicación de consola, indicando al enlazador que establezca el tipo de subsistema de la cabecera PE requerido para aplicaciones de consola. Disponible para objetivos Cygwin y MinGW y habilitada por defecto en ellos.

<!-- @opindex mcrtdll -->

### -mcrtdll=library

Preprocesa, compila o enlaza con la DLL de runtime C `library` especificada. Ajusta las macros predefinidas `__CRTDLL__`, `__MSVCRT__`, `_UCRT` y `__MSVCRT_VERSION__` para la CRT `library` indicada, selecciona su archivo de arranque y enlaza con ella. Los nombres de bibliotecas CRT reconocidos para el preprocesador son: `crtdll*`, `msvcrt10*`, `msvcrt20*`, `msvcrt40*`, `msvcr40*`, `msvcrtd*`, `msvcrt-os*`, `msvcr70*`, `msvcr71*`, `msvcr80*`, `msvcr90*`, `msvcr100*`, `msvcr110*`, `msvcr120*` y `ucrt*`. Si no se especifica, se utiliza la biblioteca de importación predeterminada de MinGW `msvcrt` para el enlace y no se realiza ningún otro ajuste del preprocesador. Esta biblioteca es solo un enlace simbólico a (o una copia de) otra biblioteca de importación CRT de MinGW elegida durante la compilación de MinGW. La biblioteca de importación `msvcrt-os` corresponde a la DLL CRT del sistema Windows `msvcrt.dll` y en la mayoría de los casos es la biblioteca de importación predeterminada de MinGW. En general, cambiar la DLL CRT requiere recompilar toda la CRT de MinGW. Esta opción solo está destinada a experimentación y pruebas. Disponible para objetivos MinGW.

<!-- @opindex mdll -->

### -mdll

Disponible para objetivos Cygwin y MinGW. Especifica que se generará una DLL (biblioteca de enlace dinámico), lo que permite seleccionar el objeto de arranque del runtime y el punto de entrada requeridos.

<!-- @opindex mnop-fun-dllimport -->

<!-- @opindex mno-nop-fun-dllimport -->

### -mnop-fun-dllimport

Disponible para objetivos Cygwin y MinGW. Especifica que debe ignorarse el atributo `dllimport`.

<!-- @opindex mthreads -->

### -mthreads

Admite el manejo de excepciones seguro para hilos en MinGW. Los programas que dependen de él deben compilar y enlazar todo el código con `-mthreads`. Al compilar, define `-D_MT`; al enlazar, incorpora la biblioteca auxiliar de hilos `-lmingwthrd`, que limpia los datos de manejo de excepciones por hilo.

<!-- @opindex municode -->

<!-- @opindex mno-unicode -->

### -municode

Disponible para objetivos MinGW-w64. Hace que se predefina la macro `UNICODE` y selecciona código de arranque del runtime compatible con Unicode.

<!-- @opindex mwin32 -->

<!-- @opindex mno-win32 -->

### -mwin32

Disponible para objetivos Cygwin y MinGW. Establece en el preprocesador las macros predefinidas habituales de Microsoft Windows, pero no influye en la elección de biblioteca de runtime ni de código de arranque.

<!-- @opindex mwindows -->

<!-- @opindex mno-windows -->

### -mwindows

Disponible para objetivos Cygwin y MinGW. Especifica que se generará una aplicación GUI, indicando al enlazador que establezca el tipo de subsistema de la cabecera PE apropiado.

<!-- @opindex fno-set-stack-executable -->

<!-- @opindex fset-stack-executable -->

### -fno-set-stack-executable

Disponible para objetivos MinGW. Especifica que no se establece el indicador ejecutable de la pila utilizada por funciones anidadas. Es necesario para binarios que se ejecutan en modo kernel de Microsoft Windows, donde no está disponible la API User32, utilizada para establecer permisos de ejecución.

<!-- @opindex fno-writable-relocated-rdata -->

<!-- @opindex fwritable-relocated-rdata -->

### -fwritable-relocated-rdata

Disponible para objetivos MinGW y Cygwin. Especifica que los datos reubicados de una sección de solo lectura se coloquen en `.data`. Es necesario para runtimes antiguos que no admiten modificar secciones `.rdata` para pseudorreubicación.

<!-- @opindex mpe-aligned-commons -->

### -mpe-aligned-commons

Disponible para objetivos Cygwin y MinGW. Especifica que se utilice al generar código la extensión GNU del formato PE que permite alinear correctamente variables COMMON. Se habilita por defecto si GCC detecta que el ensamblador del objetivo encontrado durante la configuración admite la característica.

<!-- @opindex muse-libstdc-wrappers -->

### -muse-libstdc-wrappers

Utiliza envoltorios de la DLL Cygwin para admitir los operadores C++ `new` y `delete`.

<!-- @end table -->

Véanse también las opciones estándar en «Opciones x86».

<!-- @node Darwin Options -->

## Darwin — Opciones

<!-- @cindex Darwin options -->

Estas opciones se definen para todas las arquitecturas que ejecutan el sistema operativo Darwin.

FSF GCC en Darwin no crea archivos objeto «fat»; crea un archivo objeto para la única arquitectura para la que se construyó GCC. El GCC de Apple en Darwin sí crea archivos «fat» si se utilizan varias opciones `-arch`; lo hace ejecutando varias veces el compilador o enlazador y uniendo los resultados con `lipo`.

El subtipo del archivo creado (como `ppc7400`, `ppc970` o `i686`) se determina mediante los indicadores que especifican la ISA objetivo de GCC, como `-mcpu` o `-march`. Puede utilizarse `-force_cpusubtype_ALL` para anularlo.

Las herramientas Darwin se comportan de manera diferente ante una discrepancia de ISA. El ensamblador `as` solo permite instrucciones válidas para el subtipo del archivo que genera, por lo que no se pueden poner instrucciones de 64 bits en un objeto `ppc750`. El enlazador de bibliotecas compartidas `/usr/bin/libtool` falla y emite un error si se solicita crear una biblioteca de subtipo menos restrictivo que sus archivos de entrada (por ejemplo, introducir un objeto `ppc970` en una biblioteca `ppc7400`). El enlazador de ejecutables `ld` asigna silenciosamente al ejecutable el subtipo más restrictivo de cualquiera de sus entradas.

<!-- @table @gcctabopt -->

<!-- @opindex F -->

### -Fdir

Añade el directorio de frameworks dir al principio de la lista de directorios donde buscar cabeceras. Estos directorios se intercalan con los especificados mediante opciones `-I` y se examinan de izquierda a derecha.

Un directorio de frameworks contiene frameworks. Un framework es un directorio cuyo nombre termina en `.framework` y que contiene directamente un directorio `Headers` y/o `PrivateHeaders`. Su nombre es el nombre del directorio sin `.framework`. Las cabeceras asociadas al framework se encuentran en uno de esos directorios; se busca primero en `Headers`. Un subframework es un directorio de framework situado en el directorio `Frameworks` de un framework. Las inclusiones de cabeceras de subframeworks solo pueden aparecer en una cabecera del framework que lo contiene o de un subframework hermano. Dos subframeworks son hermanos si están en el mismo framework. Un subframework no debería tener el mismo nombre que un framework; se emite una advertencia si se incumple. Actualmente un subframework no puede contener subframeworks; en el futuro podría ampliarse el mecanismo para admitirlo. Los frameworks estándar se encuentran en `/System/Library/Frameworks` y `/Library/Frameworks`. Un ejemplo de inclusión es `#include <Framework/header.h>`, donde `Framework` es el nombre del framework y `header.h` se encuentra en `PrivateHeaders` o `Headers`.

<!-- @opindex iframework -->

### -iframeworkdir

Como `-F`, salvo que el directorio se trata como directorio del sistema. La principal diferencia es que con `-iframework` el compilador no advierte sobre construcciones contenidas en las cabeceras encontradas mediante dir. Solo válida para la familia de lenguajes C.

<!-- @opindex arch -->

### -arch name

Genera salida para la arquitectura name. Como se ha descrito, GCC genera salida para la arquitectura para la que se configuró, utilizando sus opciones habituales para seleccionar variantes de subarquitectura. `-arch` se acepta por compatibilidad, pero se diagnostica un error si name no coincide con la arquitectura objetivo que GCC reconoce.

<!-- @opindex dependency-file -->

### -dependency-file filename

Alias de la opción del preprocesador `-MF filename`. Véase «Opciones del preprocesador».

<!-- @opindex fapple-kext -->

<!-- @opindex fno-apple-kext -->

### -fapple-kext

Genera código para extensiones cargables del kernel Darwin.

<!-- @opindex gused -->

### -gused

Emite información de depuración de los símbolos utilizados. Para el formato de depuración stabs habilita `-feliminate-unused-debug-symbols`. Habilitada por defecto.

<!-- @opindex gfull -->

### -gfull

Emite información de depuración para todos los símbolos y tipos.

<!-- @opindex matt-stubs -->

<!-- @opindex mno-att-stubs -->

### -matt-stubs

### -mno-att-stubs

Habilita stubs PIC de estilo AT&T. Es el valor predeterminado cuando lo admite la arquitectura objetivo (actualmente solo x86).

<!-- @opindex mconstant-cfstrings -->

<!-- @opindex mno-constant-cfstrings -->

<!-- @opindex fconstant-cfstrings -->

<!-- @opindex fno-constant-cfstrings -->


<!-- Bloque 0115, invoke.texi 25736–26025 -->

### -mconstant-cfstrings

### -fconstant-cfstrings

Cuando se utiliza el runtime NeXT (el predeterminado en estos sistemas), anula cualquier ajuste de `-fconstant-string-class` y hace que los literales `@"..."` se dispongan como cadenas constantes CoreFoundation.

`-fconstant-cfstrings` es un alias de `-mconstant-cfstrings`.

<!-- @opindex mdynamic-no-pic -->

<!-- @opindex mno-dynamic-no-pic -->

### -mdynamic-no-pic

Genera código adecuado para ejecutables (no bibliotecas compartidas). Es incompatible con `-fpic`, `-fPIC`, `-fpie` o `-fPIE`.

<!-- @opindex mfix-and-continue -->

<!-- @opindex mno-fix-and-continue -->

<!-- @opindex ffix-and-continue -->

<!-- @opindex findirect-data -->

### -mfix-and-continue

### -ffix-and-continue

### -findirect-data

Genera código adecuado para desarrollo de respuesta rápida, por ejemplo, para permitir que GDB cargue dinámicamente archivos `.o` en programas que ya están ejecutándose. `-findirect-data` y `-ffix-and-continue` se proporcionan por compatibilidad con versiones anteriores.

<!-- @opindex mkernel -->

<!-- @opindex mno-kernel -->

### -mkernel

Habilita el modo de desarrollo de kernel. `-mkernel` establece `-static`, `-fno-common`, `-fno-use-cxa-atexit`, `-fno-exceptions`, `-fno-non-call-exceptions`, `-fapple-kext`, `-fno-weak` y `-fno-rtti` donde sean aplicables. Este modo establece también `-mno-altivec`, `-msoft-float`, `-fno-builtin` y `-mlong-branch` para objetivos PowerPC.

<!-- @opindex mmacosx-version-min -->

<!-- @opindex asm_macosx_version_min -->

### -mmacosx-version-min=version

### -asm_macosx_version_min=version

`-mmacosx-version-min` especifica que la versión más antigua de MacOS X en la que se ejecutará este ejecutable es version. Los valores típicos admitidos para version incluyen `12`, `10.12` y `10.5.8`.

Si el compilador se construyó para utilizar por defecto las cabeceras del sistema, el valor predeterminado de esta opción es la versión del sistema en el que se ejecuta el compilador; en caso contrario, se eligen por defecto opciones compatibles con tantos sistemas y bases de código como sea posible.

`-asm_macosx_version_min=version` es similar, pero el controlador GCC transmite la información de version únicamente al ensamblador.

<!-- @opindex mone-byte-bool -->

### -mone-byte-bool

Anula los valores predeterminados de `bool` para que `sizeof(bool)==1`. Por defecto `sizeof(bool)` es `4` al compilar para Darwin/PowerPC y `1` al compilar para Darwin/x86, por lo que no tiene efecto en x86.

**Advertencia:** `-mone-byte-bool` hace que GCC genere código que no es compatible binariamente con el generado sin esa opción. Su uso puede requerir recompilar todos los demás módulos de un programa, incluidas las bibliotecas del sistema. Utilícela para ajustarse a un modelo de datos no predeterminado.

<!-- @opindex msymbol-stubs -->

<!-- @opindex mno-symbol-stubs -->

### -msymbol-stubs

### -mno-symbol-stubs

Fuerza la generación de stubs de indirección de símbolos externos para referencias PIC. De manera predeterminada se habilita automáticamente si la versión del enlazador objetivo (`-mtarget-linker`) es lo suficientemente antigua como para requerirlos.

<!-- @opindex mtarget-linker -->

### -mtarget-linker=version

### -mtarget-linker version

Especifica la versión de `ld64` objetivo, anulando cualquier versión especificada en la configuración de GCC. Las versiones más recientes del enlazador admiten mejoras de generación de código en algunos casos, por ejemplo, para código PIC.

<!-- @opindex ObjC -->

### -ObjC

Equivale a `-x objective-c`; especifica que la entrada es código fuente Objective-C.

<!-- @opindex ObjC++ -->

### -ObjC++

Equivale a `-x objective-c++`; especifica que la entrada es código fuente Objective-C++.

<!-- @opindex Wnonportable-cfstrings -->

<!-- @opindex Wno-nonportable-cfstrings -->

### -Wnonportable-cfstrings

### -Wno-nonportable-cfstrings

Advierte si los objetos de cadena constante CoreFoundation contienen caracteres no portables. Esta advertencia está habilitada por defecto.

<!-- @opindex all_load -->

### -all_load

Carga todos los miembros de las bibliotecas estáticas de archivos agrupados. Véase man ld(1) para más información.

<!-- @opindex arch_errors_fatal -->

### -arch_errors_fatal

Hace fatales los errores relacionados con archivos de arquitectura incorrecta.

<!-- @opindex bind_at_load -->

### -bind_at_load

Hace que el archivo de salida se marque de modo que el enlazador dinámico resuelva todas las referencias indefinidas cuando se cargue o inicie el archivo.

<!-- @opindex bundle -->

### -bundle

Produce un archivo en formato de bundle Mach-O. Véase man ld(1) para más información.

<!-- @opindex bundle_loader -->

### -bundle_loader executable

Especifica el ejecutable que cargará el archivo de salida de construcción que se está enlazando. Véase man ld(1) para más información.

<!-- @opindex dynamiclib -->

### -dynamiclib

Al recibir esta opción, GCC produce una biblioteca dinámica en lugar de un ejecutable durante el enlace, utilizando la orden Darwin `libtool`.

<!-- @opindex force_cpusubtype_ALL -->

### -force_cpusubtype_ALL

Hace que el archivo de salida de GCC tenga el subtipo `ALL`, en lugar de uno controlado por `-mcpu` o `-march`.

<!-- @opindex nodefaultrpaths -->

### -nodefaultrpaths

No añade rutas de ejecución predeterminadas para los directorios de bibliotecas del compilador a ejecutables, módulos o bibliotecas dinámicas. En macOS 10.5 y posteriores se añade por defecto la ruta de ejecución incrustada salvo que el usuario añada `-nodefaultrpaths` a la orden de enlace. Las rutas de ejecución son necesarias (y por ello obligatorias) para construir en macOS 10.11 o posterior.

<!-- @opindex nodefaultexport -->

### -nodefaultexport

No añade exportaciones predeterminadas de símbolos a módulos o bibliotecas dinámicas.

<!-- @opindex allowable_client -->

<!-- @opindex client_name -->

<!-- @opindex compatibility_version -->

<!-- @opindex current_version -->

<!-- @opindex dead_strip -->

<!-- @opindex dylib_file -->

<!-- @opindex dylinker -->

<!-- @opindex dylinker_install_name -->

<!-- @opindex dynamic -->

<!-- @opindex exported_symbols_list -->

<!-- @opindex filelist -->

<!-- @opindex flat_namespace -->

<!-- @opindex force_flat_namespace -->

<!-- @opindex framework -->

<!-- @opindex headerpad_max_install_names -->

<!-- @opindex image_base -->

<!-- @opindex init -->

<!-- @opindex install_name -->

<!-- @opindex keep_private_externs -->

<!-- @opindex pagezero_size -->

<!-- @opindex read_only_relocs -->

<!-- @opindex sectalign -->

<!-- @opindex sectcreate -->

<!-- @opindex seg_addr_table -->

<!-- @opindex seg1addr -->

<!-- @opindex segaddr -->

<!-- @opindex segprot -->

<!-- @opindex segs_read_only_addr -->

<!-- @opindex segs_read_write_addr -->

<!-- @opindex sub_library -->

<!-- @opindex sub_umbrella -->

<!-- @opindex twolevel_namespace -->

<!-- @opindex twolevel_namespace_hints -->

<!-- @opindex umbrella -->

<!-- @opindex undefined -->

<!-- @opindex unexported_symbols_list -->

<!-- @opindex weak_framework -->

<!-- @opindex weak_reference_mismatches -->

<!-- @opindex whatsloaded -->

<!-- @opindex whyload -->

### -allowable_client  client_name

### -client_name

### -compatibility_version

### -current_version

### -dead_strip

### -dylib_file

### -dylinker

### -dylinker_install_name

### -dynamic

### -exported_symbols_list

### -filelist

<!-- @need 800 -->

### -flat_namespace

### -force_flat_namespace

### -framework

### -headerpad_max_install_names

### -image_base

### -init symbol-name

### -install_name

### -keep_private_externs

<!-- @need 800 -->

### -pagezero_size

### -preload

<!-- @need 800 -->

### -read_only_relocs

### -sectalign

### -sectcreate

### -seg_addr_table

### -seg1addr

### -segaddr

<!-- @need 800 -->

### -segprot

### -segs_read_only_addr

### -segs_read_write_addr

### -sub_library

<!-- @need 800 -->

### -sub_umbrella

### -twolevel_namespace

### -twolevel_namespace_hints

### -umbrella

### -undefined

### -unexported_symbols_list

### -weak_framework

### -weak_reference_mismatches

### -whatsloaded

### -whyload

Estas opciones se transmiten al enlazador Darwin. La página de manual del enlazador Darwin las describe detalladamente.

<!-- @end table -->

<!-- @node DEC Alpha Options -->

## DEC Alpha — Opciones

Estas opciones `-m` se definen para implementaciones DEC Alpha:

<!-- @table @gcctabopt -->

<!-- @opindex mno-soft-float -->

<!-- @opindex msoft-float -->

### -mno-soft-float

### -msoft-float

Utiliza (no utiliza) las instrucciones hardware de coma flotante para operaciones de coma flotante. Cuando se especifica `-msoft-float`, se utilizan funciones de `libgcc.a` para realizar dichas operaciones. Salvo que se sustituyan por rutinas que emulen las operaciones de coma flotante, o se compilen de modo que llamen a tales rutinas de emulación, estas rutinas emiten operaciones de coma flotante. Si se compila para un Alpha sin operaciones de coma flotante, hay que asegurarse de que la biblioteca se construya sin llamarlas.

Cabe señalar que las implementaciones Alpha sin operaciones de coma flotante deben disponer de registros de coma flotante.

<!-- @opindex mfp-regs -->

<!-- @opindex mno-fp-regs -->

### -mfp-regs

### -mno-fp-regs

Genera código que utiliza (no utiliza) el conjunto de registros de coma flotante. `-mno-fp-regs` implica `-msoft-float`. Si no se utiliza el conjunto de registros de coma flotante, los operandos de coma flotante se pasan en registros enteros como si fueran enteros y los resultados se pasan en `$0` en lugar de `$f0`. Es una secuencia de llamadas no estándar, por lo que toda función con argumento o valor de retorno de coma flotante llamada por código compilado con `-mno-fp-regs` debe compilarse también con esa opción.

Un uso típico es construir un kernel que no utilice registros de coma flotante y, por tanto, no necesite guardarlos ni restaurarlos.

<!-- @opindex mieee -->

### -mieee

La arquitectura Alpha implementa hardware de coma flotante optimizado para el máximo rendimiento. Cumple en su mayor parte el estándar IEEE de coma flotante; sin embargo, para el cumplimiento íntegro necesita asistencia por software. Esta opción genera código plenamente conforme a IEEE salvo que no se mantiene el indicador de inexactitud (véase más abajo). Si se activa, se define durante la compilación la macro de preprocesador `_IEEE_FP`. El código resultante es menos eficiente, pero puede manejar correctamente números desnormalizados y valores IEEE excepcionales como NaN e infinito positivo/negativo. Otros compiladores Alpha denominan esta opción `-ieee_with_no_inexact`.

<!-- @opindex mieee-with-inexact -->

<!-- Bloque 0116, invoke.texi 26026–26294 -->

### -mieee-with-inexact

Como `-mieee`, salvo que el código generado también mantiene el indicador IEEE de inexactitud. Al activarla, el código generado implementa aritmética plenamente conforme a IEEE. Además de `_IEEE_FP`, se define la macro de preprocesador `_IEEE_FP_EXACT`. En algunas implementaciones Alpha el código resultante puede ejecutarse considerablemente más despacio que el generado por defecto. Puesto que muy poco código depende del indicador de inexactitud, normalmente no se debería especificar esta opción. Otros compiladores Alpha la denominan `-ieee_with_inexact`.

<!-- @opindex mfp-trap-mode -->

### -mfp-trap-mode=trap-mode

Controla qué trampas relacionadas con coma flotante están habilitadas. Otros compiladores Alpha denominan esta opción `-fptm trap-mode`. El modo de trampa puede tener uno de cuatro valores:

<!-- @table @samp -->

#### n

Es el ajuste predeterminado (normal). Solo se habilitan las trampas que no pueden deshabilitarse por software (por ejemplo, división por cero).

#### u

Además de las trampas habilitadas por `n`, habilita las de subdesbordamiento.

#### su

Como `u`, pero las instrucciones se marcan para que sea seguro completarlas por software (véase el manual de arquitectura Alpha).

#### sui

Como `su`, pero se habilitan también las trampas de inexactitud.

<!-- @end table -->

<!-- @opindex mfp-rounding-mode -->

### -mfp-rounding-mode=rounding-mode

Selecciona el modo de redondeo IEEE. Otros compiladores Alpha denominan esta opción `-fprm rounding-mode`. rounding-mode puede ser:

<!-- @table @samp -->

#### n

Modo de redondeo IEEE normal. Los números de coma flotante se redondean hacia el número de máquina más próximo o hacia el número de máquina par en caso de empate.

#### m

Redondea hacia menos infinito.

#### c

Modo de redondeo por truncamiento. Los números de coma flotante se redondean hacia cero.

#### d

Modo de redondeo dinámico. Un campo del registro de control de coma flotante (fpcr, véase el manual de referencia de arquitectura Alpha) controla el modo vigente. La biblioteca C inicializa este registro para redondear hacia más infinito. Así, salvo que el programa modifique fpcr, `d` corresponde a redondear hacia más infinito.

<!-- @end table -->

<!-- @opindex mtrap-precision -->

### -mtrap-precision=trap-precision

En la arquitectura Alpha, las trampas de coma flotante son imprecisas. Sin asistencia por software es imposible recuperarse de una trampa de coma flotante y normalmente debe terminarse la ejecución del programa. GCC puede generar código que ayude a los manejadores de trampas del sistema operativo a determinar la ubicación exacta que provocó una trampa de coma flotante. Según los requisitos de una aplicación, pueden seleccionarse distintos niveles de precisión:

<!-- @table @samp -->

#### p

Precisión de programa. Es el valor predeterminado e implica que un manejador de trampas solo puede identificar qué programa provocó una excepción de coma flotante.

#### f

Precisión de función. El manejador puede determinar la función que provocó una excepción de coma flotante.

#### i

Precisión de instrucción. El manejador puede determinar la instrucción exacta que provocó una excepción de coma flotante.

<!-- @end table -->

Otros compiladores Alpha proporcionan las opciones equivalentes `-scope_safe` y `-resumption_safe`.

<!-- @opindex mieee-conformant -->

### -mieee-conformant

Marca el código generado como conforme a IEEE. No debe utilizarse salvo que también se especifique `-mtrap-precision=i` y `-mfp-trap-mode=su` o `-mfp-trap-mode=sui`. Su único efecto es emitir la línea `.eflag 48` en el prólogo de función del archivo ensamblador generado.

<!-- @opindex mbuild-constants -->

### -mbuild-constants

Normalmente GCC examina una constante entera de 32 o 64 bits para ver si puede construirla a partir de constantes menores en dos o tres instrucciones. Si no puede, emite la constante como literal y genera código para cargarla del segmento de datos en ejecución.

Utilícese esta opción para exigir que GCC construya todas las constantes enteras mediante código, aunque sean necesarias más instrucciones (el máximo es seis).

Normalmente se utiliza para construir un cargador dinámico de bibliotecas compartidas. Siendo él mismo una biblioteca compartida, debe reubicarse en memoria antes de poder encontrar las variables y constantes de su propio segmento de datos.

<!-- @opindex mbwx -->

<!-- @opindex mno-bwx -->

<!-- @opindex mcix -->

<!-- @opindex mno-cix -->

<!-- @opindex mfix -->

<!-- @opindex mno-fix -->

<!-- @opindex mmax -->

<!-- @opindex mno-max -->

### -mbwx

### -mno-bwx

### -mcix

### -mno-cix

### -mfix

### -mno-fix

### -mmax

### -mno-max

Indica si GCC debe generar código que utilice los conjuntos opcionales de instrucciones BWX, CIX, FIX y MAX. Por defecto utiliza los conjuntos admitidos por el tipo de CPU especificado mediante `-mcpu=` o el de la CPU en que se construyó GCC si no se especifica ninguno.

<!-- @opindex msafe-bwa -->

<!-- @opindex mno-safe-bwa -->

### -msafe-bwa

### -mno-safe-bwa

Indica si, en ausencia del conjunto opcional BWX, GCC debe generar código seguro para múltiples hilos y señales asíncronas en accesos a memoria de bytes y palabras alineadas.

<!-- @opindex msafe-partial -->

<!-- @opindex mno-safe-partial -->

### -msafe-partial

### -mno-safe-partial

Indica si GCC debe generar código seguro para múltiples hilos y señales asíncronas para accesos parciales a memoria, incluidos accesos por partes a datos no alineados y accesos por bloques a las partes iniciales y finales de tipos agregados u otros objetos que no comiencen y terminen, respectivamente, en un límite de datos alineado de 64 bits.

<!-- @opindex mfloat-vax -->

<!-- @opindex mfloat-ieee -->

### -mfloat-vax

### -mfloat-ieee

Genera código que utiliza (no utiliza) aritmética de coma flotante VAX F y G en lugar de precisión simple y doble IEEE.

<!-- @opindex mexplicit-relocs -->

<!-- @opindex mno-explicit-relocs -->

### -mexplicit-relocs

### -mno-explicit-relocs

Los ensambladores Alpha antiguos no permitían generar reubicaciones de símbolos salvo mediante macros del ensamblador. El uso de estas macros no permite una planificación óptima de instrucciones. GNU Binutils desde la versión 2.12 admite una sintaxis nueva que permite al compilador marcar explícitamente qué reubicaciones deben aplicarse a qué instrucciones. Es útil principalmente para depuración, dado que GCC detecta las capacidades del ensamblador cuando se construye y ajusta el valor predeterminado en consecuencia.

<!-- @opindex msmall-data -->

<!-- @opindex mlarge-data -->

### -msmall-data

### -mlarge-data

Cuando está en vigor `-mexplicit-relocs`, se accede a datos estáticos mediante reubicaciones relativas a gp. Con `-msmall-data`, los objetos de hasta 8 bytes se colocan en una zona de datos pequeños (secciones `.sdata` y `.sbss`) y se accede mediante reubicaciones de 16 bits respecto al registro `$gp`. Esto limita el tamaño de dicha zona a 64 KB, pero permite acceder directamente a las variables mediante una sola instrucción.

El valor predeterminado es `-mlarge-data`. Con esta opción, la zona de datos se limita a algo menos de 2 GB. Los programas que necesitan más de 2 GB de datos deben utilizar `malloc` o `mmap` para asignarlos en el heap en lugar del segmento de datos del programa.

Al generar código para bibliotecas compartidas, `-fpic` implica `-msmall-data` y `-fPIC` implica `-mlarge-data`.

<!-- @opindex msmall-text -->

<!-- @opindex mlarge-text -->

### -msmall-text

### -mlarge-text

Con `-msmall-text`, el compilador presupone que el código de todo el programa (o biblioteca compartida) cabe en 4 MB y, por tanto, es alcanzable mediante una instrucción de salto. Con `-msmall-data`, puede presuponer que todos los símbolos locales comparten el mismo valor `$gp` y reducir de 4 a 1 el número de instrucciones necesarias para una llamada de función.

El valor predeterminado es `-mlarge-text`.

<!-- @opindex mcpu -->

### -mcpu=cpu_type

Establece el conjunto de instrucciones y los parámetros de planificación de instrucciones para el tipo de máquina cpu_type. Se puede especificar el nombre de estilo `EV` o el número de chip correspondiente. GCC admite parámetros de planificación para las familias EV4, EV5 y EV6 y selecciona los valores predeterminados del conjunto de instrucciones según el procesador especificado. Si no especifica ninguno, GCC utiliza por defecto el procesador en el que se construyó el compilador.

Los valores admitidos de cpu_type son:

<!-- @table @samp -->

#### ev4

#### ev45

#### 21064

Planifica como EV4 y no tiene extensiones del conjunto de instrucciones.

#### ev5

#### 21164

Planifica como EV5 y no tiene extensiones del conjunto de instrucciones.

#### ev56

#### 21164a

Planifica como EV5 y admite la extensión BWX.

#### pca56

#### 21164pc

#### 21164PC

Planifica como EV5 y admite las extensiones BWX y MAX.

#### ev6

#### 21264

Planifica como EV6 y admite las extensiones BWX, FIX y MAX.

#### ev67

#### 21264a

Planifica como EV6 y admite las extensiones BWX, CIX, FIX y MAX.

<!-- @end table -->

Las cadenas de herramientas nativas admiten también el valor `native`, que selecciona la mejor opción de arquitectura para el procesador anfitrión. `-mcpu=native` no tiene efecto si GCC no reconoce el procesador.

<!-- @opindex mtune -->

### -mtune=cpu_type

Establece únicamente los parámetros de planificación de instrucciones para el tipo de máquina cpu_type. No cambia el conjunto de instrucciones.

Las cadenas de herramientas nativas admiten también `native`, que selecciona la mejor opción de arquitectura para el procesador anfitrión. `-mtune=native` no tiene efecto si GCC no reconoce el procesador.

<!-- @opindex mmemory-latency -->

### -mmemory-latency=time

Establece la latencia que el planificador debe presuponer para las referencias típicas a memoria tal como las percibe la aplicación. Esta cifra depende en gran medida de los patrones de acceso a memoria utilizados por la aplicación y del tamaño de la caché externa de la máquina.

Las opciones válidas para time son:

<!-- @table @samp -->

#### number

Un número decimal que representa ciclos de reloj.


<!-- Bloque 0117, invoke.texi 26295–26679 -->

#### L1

#### L2

#### L3

#### main

El compilador contiene estimaciones del número de ciclos de reloj de hardware EV4 y EV5 «típico» para las cachés de nivel 1, 2 y 3 (también llamadas Dcache, Scache y Bcache), así como para la memoria principal. Cabe señalar que L3 solo es válido para EV5.

<!-- @end table -->

<!-- @opindex mtls-kernel -->

<!-- @opindex mno-tls-kernel -->

### -mtls-kernel

Emite `rdval` en lugar de `rduniq` para el puntero de hilo.

<!-- @opindex mtls-size -->

### -mtls-size=bitsize

Especifica el tamaño en bits de los desplazamientos inmediatos TLS. Los valores válidos de bitsize son 16, 32 y 64; el predeterminado es 32.

<!-- @opindex mlong-double-128 -->

<!-- @opindex mlong-double-64 -->

### -mlong-double-128

### -mlong-double-64

Especifica el tamaño del tipo `long double`. Cabe señalar que `-mlong-double-128` es incompatible con la coma flotante VAX.

<!-- @end table -->

<!-- @node eBPF Options -->

## eBPF — Opciones

<!-- @cindex eBPF Options -->

<!-- @table @gcctabopt -->

<!-- @opindex mframe-limit -->

### -mframe-limit=bytes

Especifica el límite estricto de tamaños de marco, en bytes. Actualmente el valor especificado debe ser menor o igual que `32767`. El predeterminado es el límite impuesto por la versión del kernel Linux objetivo.

<!-- @opindex mbig-endian -->

### -mbig-endian

Genera código para un objetivo big-endian.

<!-- @opindex mlittle-endian -->

### -mlittle-endian

Genera código para un objetivo little-endian. Es el valor predeterminado.

<!-- @opindex mjmpext -->

<!-- @opindex mno-jmpext -->

### -mjmpext

### -mno-jmpext

Habilita o deshabilita la generación de instrucciones de salto condicional adicionales. Habilitada para CPU v2 y posteriores.

<!-- @opindex mjmp32 -->

<!-- @opindex mno-jmp32 -->

### -mjmp32

### -mno-jmp32

Habilita o deshabilita la generación de instrucciones de salto de 32 bits. Habilitada para CPU v3 y posteriores.

<!-- @opindex malu32 -->

<!-- @opindex mno-alu32 -->

### -malu32

### -mno-alu32

Habilita o deshabilita la generación de instrucciones ALU de 32 bits. Habilitada para CPU v3 y posteriores.

<!-- @opindex mv3-atomics -->

<!-- @opindex mno-v3-atomics -->

### -mv3-atomics

### -mno-v3-atomics

Habilita o deshabilita las instrucciones de operaciones atómicas generales introducidas en CPU v3. Habilitada para CPU v3 y posteriores.

<!-- @opindex mbswap -->

<!-- @opindex mno-bswap -->

### -mbswap

### -mno-bswap

Habilita o deshabilita las instrucciones de intercambio de bytes. Habilitada para CPU v4 y posteriores.

<!-- @opindex msdiv -->

<!-- @opindex mno-sdiv -->

### -msdiv

### -mno-sdiv

Habilita o deshabilita las instrucciones de división y módulo con signo. Habilitada para CPU v4 y posteriores.

<!-- @opindex msmov -->

<!-- @opindex mno-smov -->

### -msmov

### -mno-smov

Habilita o deshabilita las instrucciones de movimiento y carga de memoria con extensión de signo. Habilitada para CPU v4 y posteriores.

<!-- @opindex mcpu -->

### -mcpu=version

Especifica qué versión de la ISA eBPF se utilizará como objetivo. Las versiones más recientes pueden no ser admitidas por todos los kernels. El valor predeterminado es `v4`.

Los valores admitidos de version son:

<!-- @table @samp -->

#### v1

La primera ISA eBPF estable sin características especiales ni extensiones.

#### v2

Admite las extensiones de salto, como en `-mjmpext`.

#### v3

Todas las características de v2, además de:

<!-- @itemize @minus -->

<!-- @item 32-bit jump operations, as in @option{-mjmp32} -->
- Operaciones de salto de 32 bits, como en `-mjmp32`

<!-- @item 32-bit ALU operations, as in @option{-malu32} -->
- Operaciones ALU de 32 bits, como en `-malu32`

<!-- @item general atomic operations, as in @option{-mv3-atomics} -->
- Operaciones atómicas generales, como en `-mv3-atomics`

<!-- @end itemize -->

#### v4

Todas las características de v3, además de:

<!-- @itemize @minus -->

<!-- @item Byte swap instructions, as in @option{-mbswap} -->
- Instrucciones de intercambio de bytes, como en `-mbswap`

<!-- @item Signed division and modulus instructions, as in @option{-msdiv} -->
- Instrucciones de división y módulo con signo, como en `-msdiv`

<!-- @item Sign-extending move and memory load instructions, as in @option{-msmov} -->
- Instrucciones de movimiento y carga de memoria con extensión de signo, como en `-msmov`

<!-- @end itemize -->

<!-- @end table -->

<!-- @opindex mco-re -->

<!-- @opindex mno-co-re -->

### -mco-re

### -mno-co-re

Habilita o deshabilita el soporte BPF Compile Once - Run Everywhere (CO-RE). Se habilita por defecto al generar información de depuración BTF para el objetivo BPF (`-gbtf`).

<!-- @opindex mxbpf -->

<!-- @opindex mno-xbpf -->

### -mxbpf

Genera código para una versión ampliada de BPF, que relaja algunas de las restricciones impuestas por la arquitectura BPF:

<!-- @itemize @minus -->

<!-- @item Save and restore callee-saved registers at function entry and -->
- Guarda y restaura los registros preservados por la función llamada a la entrada y salida de la función, respectivamente.

<!-- @end itemize -->

<!-- @opindex masm=@var{dialect} -->

### -masm=dialect

Emite instrucciones ensamblador utilizando el dialecto eBPF seleccionado. El predeterminado es `pseudoc`.

Los valores admitidos de dialect son:

<!-- @table @samp -->

#### normal

Emite el dialecto ensamblador normal.

#### pseudoc

Emite el dialecto ensamblador seudo-C.

<!-- @end table -->

<!-- @opindex minline-memops-threshold -->

### -minline-memops-threshold=bytes

Especifica un umbral de tamaño en bytes, en el cual o por debajo del cual memmove, memcpy y memset se expanden siempre en línea. Las operaciones de tamaño superior tendrían que implementarse mediante una llamada de biblioteca en lugar de expansión en línea; pero como BPF no admite llamadas a bibliotecas, superar el umbral provoca un error en tiempo de compilación. El valor predeterminado es `1024` bytes.

<!-- @opindex Wco-re -->

### -Wco-re

Habilita advertencias en situaciones en que está habilitada -mco-re, pero podría no ser posible generar código compatible con CO-RE.

<!-- @end table -->

<!-- @node FR30 Options -->

## FR30 — Opciones

<!-- @cindex FR30 Options -->

Estas opciones se definen específicamente para el port FR30.

<!-- @table @gcctabopt -->

<!-- @opindex msmall-model -->

<!-- @opindex mno-small-model -->

### -msmall-model

Utiliza el modelo de espacio de direcciones pequeño. Puede producir código más pequeño, pero presupone que todos los valores simbólicos y direcciones caben en un intervalo de 20 bits.

<!-- @opindex mno-lsim -->

### -mno-lsim

Presupone que se ha proporcionado el soporte de runtime y que, por tanto, no es necesario incluir la biblioteca del simulador (`libsim.a`) en la línea de órdenes del enlazador.

<!-- @end table -->

<!-- @node FRV Options -->

## FRV — Opciones

<!-- @cindex FRV Options -->

<!-- @table @gcctabopt -->

<!-- @opindex mgpr-32 -->

### -mgpr-32

Utiliza solo los primeros 32 registros de propósito general.

<!-- @opindex mgpr-64 -->

### -mgpr-64

Utiliza los 64 registros de propósito general.

<!-- @opindex mfpr-32 -->

### -mfpr-32

Utiliza solo los primeros 32 registros de coma flotante.

<!-- @opindex mfpr-64 -->

### -mfpr-64

Utiliza los 64 registros de coma flotante.

<!-- @opindex mhard-float -->

### -mhard-float

Utiliza instrucciones hardware para operaciones de coma flotante.

<!-- @opindex msoft-float -->

### -msoft-float

Utiliza rutinas de biblioteca para operaciones de coma flotante.

<!-- @opindex malloc-cc -->

### -malloc-cc

Asigna dinámicamente registros de códigos de condición.

<!-- @opindex mfixed-cc -->

### -mfixed-cc

No intenta asignar dinámicamente registros de códigos de condición; solo utiliza `icc0` y `fcc0`.

<!-- @opindex mdword -->

<!-- @opindex mno-dword -->

### -mdword

### -mno-dword

Controla si la ABI utiliza instrucciones de doble palabra.

<!-- @opindex mdouble -->

<!-- @opindex mno-double -->

### -mdouble

### -mno-double

Habilita o deshabilita el uso de instrucciones de coma flotante de doble precisión.

<!-- @opindex mmedia -->

<!-- @opindex mno-media -->

### -mmedia

### -mno-media

Habilita o deshabilita el uso de instrucciones multimedia.

<!-- @opindex mmuladd -->

<!-- @opindex mno-muladd -->

### -mmuladd

### -mno-muladd

Habilita o deshabilita el uso de instrucciones de multiplicación y suma/resta.

<!-- @opindex mfdpic -->

<!-- @opindex mno-fdpic -->

### -mfdpic

Selecciona la ABI FDPIC, que utiliza descriptores de función para representar punteros a funciones. Sin opciones relacionadas con PIC/PIE, implica `-fPIE`. Con `-fpic` o `-fpie`, presupone que las entradas GOT y los datos pequeños están dentro de un intervalo de 12 bits respecto a la dirección base de GOT; con `-fPIC` o `-fPIE`, los desplazamientos GOT se calculan con 32 bits. Con un objetivo `bfin-elf`, implica `-msim`.

<!-- @opindex minline-plt -->

<!-- @opindex mno-inline-plt -->

### -minline-plt

Habilita la expansión en línea de entradas PLT en llamadas a funciones cuyo enlace local no se conoce. No tiene efecto sin `-mfdpic`. Se habilita por defecto al optimizar para velocidad y compilar para bibliotecas compartidas (es decir, `-fPIC` o `-fpic`), o cuando está presente en la línea de órdenes una opción de optimización como `-O3` o superior.

<!-- @opindex mTLS -->

### -mTLS

Presupone un segmento TLS grande al generar código local al hilo.

<!-- @opindex mtls -->

### -mtls

No presupone un segmento TLS grande al generar código local al hilo.

<!-- @opindex mgprel-ro -->

<!-- @opindex mno-gprel-ro -->

### -mgprel-ro

Habilita el uso de reubicaciones `GPREL` en la ABI FDPIC para datos que se sabe que están en secciones de solo lectura. Se habilita por defecto, excepto para `-fpic` o `-fpie`: aunque puede ayudar a reducir el tamaño de la tabla global de desplazamientos, cambia una instrucción por cuatro. Con `-fPIC` o `-fPIE`, cambia tres instrucciones por cuatro, una de las cuales puede compartirse entre varios símbolos, y evita necesitar una entrada GOT para el símbolo referenciado, por lo que es más probable que sea ventajoso. Si no lo es, puede deshabilitarse con `-mno-gprel-ro`.

<!-- @opindex multilib-library-pic -->

### -multilib-library-pic

Enlaza con las bibliotecas PIC (de biblioteca, no FD). Está implícita en `-mlibrary-pic`, así como en `-fPIC` y `-fpic` sin `-mfdpic`. Nunca debería ser necesario utilizarla explícitamente.

<!-- @opindex mlinked-fp -->

<!-- @opindex mno-linked-fp -->

### -mlinked-fp

Sigue el requisito EABI de crear siempre un puntero de marco cuando se asigna un marco de pila. Está habilitada por defecto y puede deshabilitarse con `-mno-linked-fp`.

<!-- @opindex mlong-calls -->

<!-- @opindex mno-long-calls -->

### -mlong-calls

Utiliza direccionamiento indirecto para llamar a funciones fuera de la unidad de compilación actual. Permite situarlas en cualquier lugar del espacio de direcciones de 32 bits.

<!-- @opindex malign-labels -->

<!-- @opindex mno-align-labels -->

### -malign-labels

Intenta alinear etiquetas a un límite de 8 bytes insertando NOP en el paquete anterior. Solo tiene efecto cuando se habilita el empaquetado VLIW. No crea nuevos paquetes; se limita a añadir NOP a los existentes.

<!-- @opindex mlibrary-pic -->

<!-- @opindex mno-library-pic -->

### -mlibrary-pic

Genera código EABI independiente de posición.

<!-- @opindex macc-4 -->

### -macc-4

Utiliza solo los primeros cuatro registros acumuladores multimedia.

<!-- @opindex macc-8 -->

### -macc-8

Utiliza los ocho registros acumuladores multimedia.

<!-- @opindex mpack -->

<!-- @opindex mno-pack -->

### -mpack

### -mno-pack

Habilita o deshabilita el empaquetado de instrucciones VLIW.

<!-- @opindex mno-eflags -->

### -mno-eflags

No marca los indicadores ABI en e_flags.

<!-- @opindex mcond-move -->

<!-- @opindex mno-cond-move -->

<!-- Bloque 0118, invoke.texi 26680–27025 -->

### -mcond-move

### -mno-cond-move

Habilita o deshabilita el uso de instrucciones de movimiento condicional; habilitada por defecto.

Este indicador está destinado principalmente a depurar el compilador y probablemente se eliminará en una versión futura.

<!-- @opindex mscc -->

<!-- @opindex mno-scc -->

### -mscc

### -mno-scc

Habilita o deshabilita el uso de instrucciones de establecimiento condicional; habilitada por defecto.

Este indicador está destinado principalmente a depurar el compilador y probablemente se eliminará en una versión futura.

<!-- @opindex mcond-exec -->

<!-- @opindex mno-cond-exec -->

### -mcond-exec

### -mno-cond-exec

Habilita o deshabilita el uso de ejecución condicional; habilitada por defecto.

Este indicador está destinado principalmente a depurar el compilador y probablemente se eliminará en una versión futura.

<!-- @opindex mvliw-branch -->

<!-- @opindex mno-vliw-branch -->

### -mvliw-branch

### -mno-vliw-branch

Habilita o deshabilita una pasada de optimización que empaqueta saltos en instrucciones VLIW; habilitada por defecto.

Este indicador está destinado principalmente a depurar el compilador y probablemente se eliminará en una versión futura.

<!-- @opindex mmulti-cond-exec -->

<!-- @opindex mno-multi-cond-exec -->

### -mmulti-cond-exec

### -mno-multi-cond-exec

Habilita o deshabilita la optimización de `&&` y `||` en ejecución condicional; habilitada por defecto.

Este indicador está destinado principalmente a depurar el compilador y probablemente se eliminará en una versión futura.

<!-- @opindex mnested-cond-exec -->

<!-- @opindex mno-nested-cond-exec -->

### -mnested-cond-exec

### -mno-nested-cond-exec

Habilita o deshabilita las optimizaciones de ejecución condicional anidada; habilitada por defecto.

Este indicador está destinado principalmente a depurar el compilador y probablemente se eliminará en una versión futura.

<!-- @opindex moptimize-membar -->

<!-- @opindex mno-optimize-membar -->

### -moptimize-membar

### -mno-optimize-membar

Elimina instrucciones `membar` redundantes del código generado por el compilador. Habilitada por defecto.

<!-- @opindex mtomcat-stats -->

<!-- @opindex mno-tomcat-stats -->

### -mtomcat-stats

Hace que gas imprima estadísticas de tomcat.

<!-- @opindex mcpu -->

### -mcpu=cpu

Selecciona el tipo de procesador para el que se genera código. Los valores posibles son: `frv`, `fr550`, `tomcat`, `fr500`, `fr450`, `fr405`, `fr400`, `fr300`, `simple`.

<!-- @end table -->

<!-- @node FT32 Options -->

## FT32 — Opciones

<!-- @cindex FT32 Options -->

Estas opciones se definen específicamente para el port FT32.

<!-- @table @gcctabopt -->

<!-- @opindex msim -->

<!-- @opindex mno-sim -->

### -msim

Especifica que el programa se ejecutará en el simulador. Hace que se enlacen un arranque de runtime y una biblioteca alternativos. No debe utilizarse al generar programas que se ejecutarán en hardware real; se debe proporcionar una biblioteca propia de runtime para las funciones de E/S necesarias.

<!-- @opindex mnodiv -->

<!-- @opindex mno-nodiv -->

### -mnodiv

No utiliza instrucciones div ni mod.

<!-- @opindex mft32b -->

<!-- @opindex mno-ft32b -->

### -mft32b

Habilita el uso de las instrucciones ampliadas del procesador FT32B.

<!-- @opindex mcompress -->

<!-- @opindex mno-compress -->

### -mcompress

Comprime todo el código mediante el esquema de compresión de código Ft32B.

<!-- @opindex mnopm -->

<!-- @opindex mno-nopm -->

### -mnopm

No genera código que lea memoria de programa.

<!-- @end table -->

<!-- @node GNU/Linux Options -->

## GNU/Linux — Opciones

Estas opciones `-m` se definen para objetivos GNU/Linux:

<!-- @table @gcctabopt -->

<!-- @opindex mglibc -->

### -mglibc

Utiliza la biblioteca C GNU. Es el valor predeterminado salvo en objetivos `*-*-linux-*uclibc*`, `*-*-linux-*musl*` y `*-*-linux-*android*`.

<!-- @opindex muclibc -->

### -muclibc

Utiliza la biblioteca C uClibc. Es el valor predeterminado en objetivos `*-*-linux-*uclibc*`.

<!-- @opindex mmusl -->

### -mmusl

Utiliza la biblioteca C musl. Es el valor predeterminado en objetivos `*-*-linux-*musl*`.

<!-- @opindex mbionic -->

### -mbionic

Utiliza la biblioteca C Bionic. Es el valor predeterminado en objetivos `*-*-linux-*android*`.

<!-- @opindex mandroid -->

<!-- @opindex mno-android -->

### -mandroid

### -mno-android

Compila código compatible con la plataforma Android. Es el valor predeterminado en objetivos `*-*-linux-*android*`.

Al compilar, habilita `-mbionic`, `-fPIC`, `-fno-exceptions` y `-fno-rtti` por defecto. Al enlazar, hace que el controlador GCC transmita opciones específicas de Android al enlazador. Por último, hace que se defina la macro de preprocesador `__ANDROID__`.

Puede deshabilitarse completamente con `-mno-android`.

<!-- @opindex tno-android-cc -->

### -tno-android-cc

Deshabilita los efectos de compilación de `-mandroid`, es decir, no habilita `-mbionic`, `-fPIC`, `-fno-exceptions` ni `-fno-rtti` por defecto.

<!-- @opindex tno-android-ld -->

### -tno-android-ld

Deshabilita los efectos de enlace de `-mandroid`, es decir, transmite al enlazador las opciones de enlace Linux estándar.

<!-- @end table -->

<!-- @node H8/300 Options -->

## H8/300 — Opciones

Estas opciones `-m` se definen para las implementaciones H8/300:

<!-- @table @gcctabopt -->

<!-- @opindex mrelax -->

### -mrelax

Acorta algunas referencias a direcciones en tiempo de enlace cuando es posible; utiliza la opción del enlazador `-relax`. Véase «ld y H8/300», en Using ld, para una descripción más completa.

<!-- @opindex mh -->

<!-- @opindex mno-h -->

### -mh

Genera código para H8/300H.

<!-- @opindex ms -->

<!-- @opindex mno-s -->

### -ms

Genera código para H8S.

<!-- @opindex mn -->

<!-- @opindex mno-n -->

### -mn

Genera código para H8S y H8/300H en modo normal. Debe utilizarse con `-mh` o `-ms`.

<!-- @opindex msx -->

<!-- @opindex mno-sx -->

### -msx

Genera código H8SX.

<!-- @opindex ms2600 -->

<!-- @opindex mno-s2600 -->

### -ms2600

Genera código para H8S/2600. Debe utilizarse con `-ms`.

<!-- @opindex mquickcall -->

<!-- @opindex mno-quickcall -->

### -mquickcall

Utiliza registros para pasar argumentos.

<!-- @opindex mslowbyte -->

### -mslowbyte

Considera lentos los accesos a memoria de tamaño de byte.

<!-- @opindex mexr -->

<!-- @opindex mno-exr -->

### -mexr

### -mno-exr

Almacena registros ampliados en la pila antes de ejecutar funciones con el atributo `monitor` (véase Atributos H8/300). El valor predeterminado es `-mexr`. Solo válida para objetivos H8S.

<!-- @opindex mint32 -->

### -mint32

Hace que los datos `int` tengan 32 bits por defecto.

<!-- @opindex malign-300 -->

### -malign-300

En H8/300H y H8S, utiliza las mismas reglas de alineación que para H8/300. El valor predeterminado en H8/300H y H8S es alinear long y float a límites de 4 bytes. `-malign-300` hace que se alineen a límites de 2 bytes. No tiene efecto en H8/300.

<!-- @end table -->

<!-- @node HPPA Options -->

## HPPA — Opciones

<!-- @cindex HPPA Options -->

Estas opciones `-m` se definen para la familia de ordenadores HPPA:

<!-- @table @gcctabopt -->

<!-- @opindex march -->

### -march=architecture-type

Genera código para la arquitectura especificada. Las opciones de architecture-type son `1.0` para PA 1.0, `1.1` para PA 1.1 y `2.0` para PA 2.0. Consúltese `/usr/lib/sched.models` en un sistema HP-UX para determinar la opción de arquitectura adecuada para su máquina. El código compilado para arquitecturas de número inferior se ejecuta en las de número superior, pero no al contrario.

<!-- @opindex mpa-risc-1-0 -->

<!-- @opindex mpa-risc-1-1 -->

<!-- @opindex mpa-risc-2-0 -->

### -mpa-risc-1-0

### -mpa-risc-1-1

### -mpa-risc-2-0

Sinónimos de `-march=1.0`, `-march=1.1` y `-march=2.0`, respectivamente.

<!-- @opindex matomic-libcalls -->

<!-- @opindex mno-atomic-libcalls -->

### -matomic-libcalls

### -mno-atomic-libcalls

Genera llamadas de biblioteca para cargas y almacenamientos atómicos cuando se deshabilitan las llamadas de biblioteca sync. Habilitada por defecto. Solo afecta a la generación de llamadas de biblioteca atómicas por el backend HPPA.

Las implementaciones de llamadas de biblioteca sync y `libatomic` utilizan bloqueos. Por tanto, los almacenamientos del procesador no son atómicos respecto a otras operaciones atómicas. Las cargas del procesador hasta DImode son atómicas respecto a otras operaciones atómicas siempre que se implementen como un único acceso.

La arquitectura PA-RISC no admite operaciones atómicas en hardware salvo la instrucción `ldcw`. Así, todo el soporte atómico se implementa mediante llamadas de biblioteca sync y atomic. El soporte de llamadas sync está en `libgcc.a`; el soporte de llamadas atomic está en `libatomic`.

Genera llamadas `__atomic_exchange` para almacenamientos atómicos. Proporciona también tratamiento especial de accesos atómicos DImode en objetivos de 32 bits.

<!-- @opindex mcaller-copies -->

<!-- @opindex mno-caller-copies -->

### -mcaller-copies

El llamador copia los argumentos de función que se pasan mediante referencia oculta. Debe utilizarse con precaución, pues no es compatible con el runtime predeterminado de 32 bits. Sin embargo, solo los agregados de más de ocho bytes se pasan por referencia oculta y la opción proporciona mejor compatibilidad con OpenMP.

<!-- @opindex mcoherent-ldcw -->

<!-- @opindex mno-coherent-ldcw -->

### -mcoherent-ldcw

Utiliza la indicación de control de caché coherente ldcw/ldcd.

<!-- @opindex mdisable-fpregs -->

<!-- @opindex mno-disable-fpregs -->

### -mdisable-fpregs

Deshabilita los registros de coma flotante. Equivale a `-msoft-float`.

<!-- @opindex mdisable-indexing -->

<!-- @opindex mno-disable-indexing -->

### -mdisable-indexing

Impide al compilador utilizar modos de direccionamiento indexado. Evita algunos problemas bastante oscuros al compilar código generado por MIG bajo MACH.

<!-- @opindex mfast-indirect-calls -->

<!-- @opindex mno-fast-indirect-calls -->

### -mfast-indirect-calls

Genera código que presupone que las llamadas nunca cruzan límites de espacio. Permite a GCC emitir código que realiza llamadas indirectas más rápidas.

No funciona en presencia de bibliotecas compartidas ni de funciones anidadas.

<!-- @opindex mfixed-range -->

### -mfixed-range=register-range

Genera código tratando el intervalo de registros dado como registros fijos. Un registro fijo es uno que el asignador de registros no puede utilizar. Resulta útil al compilar código de kernel. Un intervalo se especifica como dos registros separados por un guion. Pueden especificarse varios intervalos separados por comas.

<!-- @opindex mgas -->

<!-- @opindex mno-gas -->

### -mgas

Habilita el uso de directivas del ensamblador que solo entiende GAS.

<!-- @opindex mgnu-ld -->


<!-- Bloque 0119, invoke.texi 27026–27279 -->

### -mgnu-ld

Utiliza opciones específicas de GNU `ld`. Transmite `-shared` a `ld` al construir una biblioteca compartida. Es el valor predeterminado cuando GCC se configura, explícita o implícitamente, con el enlazador GNU. Esta opción no afecta a qué `ld` se invoca; solo cambia los parámetros que se le transmiten. El `ld` invocado se determina mediante la opción de configuración `--with-ld`, la ruta de búsqueda de programas de GCC y, finalmente, la variable `PATH` del usuario. El enlazador utilizado por GCC puede mostrarse con `` which `gcc -print-prog-name=ld` ``. Esta opción solo está disponible en GCC de 64 bits para HP-UX, es decir, configurado con `hppa*64*-*-hpux*`.

<!-- @opindex mhp-ld -->

### -mhp-ld

Utiliza opciones específicas de HP `ld`. Transmite `-b` a `ld` al construir una biblioteca compartida y `+Accept TypeMismatch` a `ld` en todos los enlaces. Es el valor predeterminado cuando GCC se configura, explícita o implícitamente, con el enlazador HP. No afecta a qué `ld` se invoca; solo cambia los parámetros que se le transmiten. El `ld` invocado se determina mediante la opción de configuración `--with-ld`, la ruta de búsqueda de programas de GCC y, finalmente, la variable `PATH` del usuario. El enlazador utilizado por GCC puede mostrarse con `` which `gcc -print-prog-name=ld` ``. Solo está disponible en GCC de 64 bits para HP-UX, es decir, configurado con `hppa*64*-*-hpux*`.

<!-- @opindex mlinker-opt -->

### -mlinker-opt

Habilita la pasada de optimización del enlazador HP-UX. Cabe señalar que esto imposibilita la depuración simbólica.

<!-- @opindex mno-long-calls -->

<!-- @opindex mlong-calls -->

### -mlong-calls

Genera código que utiliza secuencias de llamada larga. Garantiza que una llamada pueda alcanzar siempre los stubs generados por el enlazador. Por defecto solo genera llamadas largas cuando la distancia desde el lugar de llamada hasta el principio de la función o unidad de traducción, según corresponda, supera un límite predefinido por el tipo de salto utilizado. Los límites de llamadas normales son 7.600.000 y 240.000 bytes, respectivamente, para PA 2.0 y PA 1.X. Las llamadas hermanas se limitan siempre a 240.000 bytes.

Las distancias se miden desde el principio de las funciones cuando se utiliza `-ffunction-sections`, o cuando se utilizan conjuntamente `-mgas` y `-mno-portable-runtime` bajo HP-UX con el enlazador SOM.

Normalmente no conviene utilizar esta opción porque degrada el rendimiento. Sin embargo, puede ser útil en aplicaciones grandes, especialmente cuando se utiliza enlace parcial para construir la aplicación.

Los tipos de llamadas largas utilizados dependen de las capacidades del ensamblador y enlazador y del tipo de código generado. El impacto en sistemas que admiten llamadas absolutas largas y llamadas PIC largas por diferencia de símbolos o relativas al PC debería ser relativamente pequeño. Sin embargo, en sistemas ELF de 32 bits se utiliza una llamada indirecta en código PIC, y es bastante larga.

<!-- @opindex mlong-load-store -->

<!-- @opindex mno-long-load-store -->

### -mlong-load-store

Genera secuencias de carga y almacenamiento de tres instrucciones, como a veces requiere el enlazador HP-UX 10. Equivale a la opción `+k` de los compiladores HP.

<!-- @opindex mno-space-regs -->

<!-- @opindex mspace-regs -->

### -mno-space-regs

Genera código que presupone que el objetivo carece de registros de espacio. Permite generar llamadas indirectas más rápidas y utilizar modos de direccionamiento indexado sin escala.

Este código es adecuado para sistemas y kernels PA de nivel 0.

<!-- @opindex mordered -->

<!-- @opindex mno-ordered -->

### -mordered

Presupone que las referencias a memoria están ordenadas y no hacen falta barreras.

<!-- @opindex mportable-runtime -->

<!-- @opindex mno-portable-runtime -->

### -mportable-runtime

Utiliza las convenciones de llamada portables propuestas por HP para sistemas ELF.

<!-- @opindex mschedule -->

### -mschedule=cpu-type

Planifica el código según las restricciones del tipo de máquina cpu-type. Los valores son `700`, `7100`, `7100LC`, `7200`, `7300` y `8000`. Consúltese `/usr/lib/sched.models` en un sistema HP-UX para determinar la opción de planificación adecuada. El valor predeterminado es `8000`.

<!-- @opindex msio -->

<!-- @opindex mwsio -->

### -msio

### -mwsio

`-msio` genera la macro predefinida `_SIO` para E/S de servidor. El valor predeterminado es `-mwsio`, que genera `__hp9000s700`, `__hp9000s700__` y `_WSIO` para E/S de estación de trabajo. Estas opciones están disponibles bajo HP-UX y HI-UX.

<!-- @opindex msoft-float -->

<!-- @opindex mno-soft-float -->

### -msoft-float

Genera salida con llamadas a biblioteca para coma flotante. **Advertencia:** las bibliotecas necesarias no están disponibles para todos los objetivos HPPA. Normalmente se utilizan las facilidades del compilador C habitual de la máquina, pero no puede hacerse directamente en compilación cruzada. Se debe disponer de funciones de biblioteca adecuadas para la compilación cruzada.

`-msoft-float` cambia la convención de llamada del archivo de salida; por ello solo resulta útil si se compila *todo* el programa con ella. En particular, se debe compilar `libgcc.a`, la biblioteca suministrada con GCC, con `-msoft-float` para que funcione.

<!-- @opindex msoft-mult -->

<!-- @opindex mno-soft-mult -->

### -msoft-mult

Utiliza multiplicación de enteros por software.

Deshabilita el uso de la instrucción `xmpyu`.

<!-- @opindex march -->

### -munix=unix-std

Genera macros predefinidas del compilador y selecciona un archivo de arranque para el estándar UNIX indicado. Los valores de unix-std son `93`, `95` y `98`. `93` se admite en todas las versiones HP-UX; `95` en HP-UX 10.10 y posteriores; `98` en HP-UX 11.11 y posteriores. Los valores predeterminados son `93` para HP-UX 10.00, `95` de HP-UX 10.10 a 11.00 y `98` para HP-UX 11.11 y posteriores.

`-munix=93` proporciona las mismas macros predefinidas que GCC 3.3 y 3.4. `-munix=95` proporciona además `XOPEN_UNIX` y `_XOPEN_SOURCE_EXTENDED`, y el archivo de arranque `unix95.o`. `-munix=98` proporciona además `_XOPEN_UNIX`, `_XOPEN_SOURCE_EXTENDED`, `_INCLUDE__STDC_A1_SOURCE` y `_INCLUDE_XOPEN_SOURCE_500`, y el archivo de arranque `unix98.o`.

Es *importante* observar que esta opción cambia las interfaces de varias rutinas de biblioteca. También afecta al comportamiento operativo de la biblioteca C. Por tanto, debe utilizarse con *extrema* precaución.

El código de biblioteca destinado a funcionar con más de un estándar UNIX debe comprobar, establecer y restaurar la variable `__xpg4_extended_mask` según proceda. La mayoría del software GNU no ofrece esta capacidad.

<!-- @opindex nolibdld -->

### -nolibdld

Suprime la generación de opciones de enlace para buscar `libdld.sl` cuando se especifica `-static` en HP-UX 10 y posteriores.

<!-- @opindex static -->

### -static

La implementación de `setlocale` de la biblioteca C de HP-UX depende de `libdld.sl`. No existe una versión de archivo estático de `libdld.sl`. Por ello, al especificar `-static` se necesitan opciones de enlace especiales para resolver esta dependencia.

En HP-UX 10 y posteriores, el controlador GCC añade las opciones necesarias para enlazar con `libdld.sl` cuando se especifica `-static`. Esto hace que el binario resultante sea dinámico. En el port de 64 bits los enlazadores generan binarios dinámicos por defecto en cualquier caso. `-nolibdld` puede impedir que el controlador añada esas opciones.

<!-- @opindex threads -->

### -threads

Añade soporte para múltiples hilos mediante la biblioteca *dce thread* bajo HP-UX. Establece indicadores tanto para el preprocesador como para el enlazador.

<!-- @end table -->

<!-- @node IA-64 Options -->

<!-- @subsection IA-64 Options -->

## IA-64 — Opciones

<!-- @cindex IA-64 Options -->

Estas son las opciones `-m` definidas para la arquitectura Intel IA-64.

<!-- @table @gcctabopt -->

<!-- @opindex mbig-endian -->

### -mbig-endian

Genera código para un objetivo big-endian. Es el valor predeterminado para HP-UX.

<!-- @opindex mlittle-endian -->

### -mlittle-endian

Genera código para un objetivo little-endian. Es el valor predeterminado para AIX5 y GNU/Linux.

<!-- @opindex mgnu-as -->

<!-- @opindex mno-gnu-as -->

### -mgnu-as

### -mno-gnu-as

Genera (o no) código para el ensamblador GNU. Es el valor predeterminado.

<!-- @c Also, this is the default if the configure option @option{--with-gnu-as} -->

<!-- @c is used. -->

<!-- @opindex mgnu-ld -->

<!-- @opindex mno-gnu-ld -->

### -mgnu-ld

### -mno-gnu-ld

Genera (o no) código para el enlazador GNU. Es el valor predeterminado.

<!-- @c Also, this is the default if the configure option @option{--with-gnu-ld} -->

<!-- @c is used. -->

<!-- @opindex mno-pic -->

### -mno-pic

Genera código que no utiliza un registro de puntero global. El resultado no es independiente de posición e infringe la ABI IA-64.

<!-- @opindex mvolatile-asm-stop -->

<!-- @opindex mno-volatile-asm-stop -->

### -mvolatile-asm-stop

### -mno-volatile-asm-stop

Genera (o no) un bit de parada inmediatamente antes y después de las sentencias asm volátiles.

<!-- @opindex mregister-names -->

<!-- @opindex mno-register-names -->

### -mregister-names

### -mno-register-names

Genera (o no) los nombres de registro `in`, `loc` y `out` para los registros apilados. Puede hacer más legible la salida de ensamblador.

<!-- @opindex mno-sdata -->

<!-- @opindex msdata -->

### -mno-sdata

### -msdata

Deshabilita (o habilita) las optimizaciones que utilizan la sección de datos pequeños. Puede ser útil para sortear errores del optimizador.

<!-- @opindex mconstant-gp -->

### -mconstant-gp

Genera código que utiliza un único valor constante de puntero global. Es útil al compilar código de kernel.

<!-- @opindex mauto-pic -->

### -mauto-pic

Genera código autorreubicable. Implica `-mconstant-gp`. Es útil al compilar firmware.

<!-- @opindex minline-float-divide-min-latency -->

### -minline-float-divide-min-latency

Genera código para divisiones en línea de valores de coma flotante utilizando el algoritmo de latencia mínima.

<!-- @opindex minline-float-divide-max-throughput -->

<!-- Bloque 0120, invoke.texi 27280–27583 -->

### -minline-float-divide-max-throughput

Genera código para divisiones en línea de valores de coma flotante utilizando el algoritmo de máximo rendimiento.

<!-- @opindex mno-inline-float-divide -->

### -mno-inline-float-divide

No genera código en línea para divisiones de valores de coma flotante.

<!-- @opindex minline-int-divide-min-latency -->

### -minline-int-divide-min-latency

Genera código para divisiones en línea de enteros utilizando el algoritmo de latencia mínima.

<!-- @opindex minline-int-divide-max-throughput -->

### -minline-int-divide-max-throughput

Genera código para divisiones en línea de enteros utilizando el algoritmo de máximo rendimiento.

<!-- @opindex mno-inline-int-divide -->

<!-- @opindex minline-int-divide -->

### -mno-inline-int-divide

No genera código en línea para divisiones de enteros.

<!-- @opindex minline-sqrt-min-latency -->

### -minline-sqrt-min-latency

Genera código para raíces cuadradas en línea utilizando el algoritmo de latencia mínima.

<!-- @opindex minline-sqrt-max-throughput -->

### -minline-sqrt-max-throughput

Genera código para raíces cuadradas en línea utilizando el algoritmo de máximo rendimiento.

<!-- @opindex mno-inline-sqrt -->

### -mno-inline-sqrt

No genera código en línea para `sqrt`.

<!-- @opindex mno-dwarf2-asm -->

<!-- @opindex mdwarf2-asm -->

### -mno-dwarf2-asm

### -mdwarf2-asm

No genera (o genera) código ensamblador para la información de depuración DWARF de números de línea. Puede ser útil cuando no se utiliza el ensamblador GNU.

<!-- @opindex mearly-stop-bits -->

<!-- @opindex mno-early-stop-bits -->

### -mearly-stop-bits

### -mno-early-stop-bits

Permite colocar bits de parada antes de la posición inmediatamente anterior a la instrucción que los originó. Puede mejorar la planificación de instrucciones, pero no siempre lo hace.

<!-- @opindex mfixed-range -->

### -mfixed-range=register-range

Genera código tratando el intervalo indicado de registros como fijos. Un registro fijo es uno que el asignador no puede utilizar. Resulta útil al compilar código de kernel. Un intervalo se especifica como dos registros separados por un guion; pueden especificarse varios intervalos separados por comas.

<!-- @opindex mtls-size -->

### -mtls-size=tls-size

Especifica el tamaño en bits de los desplazamientos TLS inmediatos. Valores válidos: 14, 22 y 64.

<!-- @opindex mtune -->

### -mtune=cpu-type

Ajusta la planificación de instrucciones a una CPU concreta. Valores válidos: `itanium`, `itanium1`, `merced`, `itanium2` y `mckinley`.

<!-- @opindex milp32 -->

<!-- @opindex mlp64 -->

### -milp32

### -mlp64

Genera código para un entorno de 32 o 64 bits. El de 32 bits establece int, long y punteros en 32 bits. El de 64 bits establece int en 32 bits y long y punteros en 64 bits. Son indicadores específicos de HP-UX.

<!-- @opindex mno-sched-br-data-spec -->

<!-- @opindex msched-br-data-spec -->

### -mno-sched-br-data-spec

### -msched-br-data-spec

Deshabilita/habilita la planificación especulativa de datos antes de la recarga. Genera instrucciones `ld.a` y las correspondientes instrucciones de comprobación (`ld.c` / `chk.a`). Deshabilitada por defecto.

<!-- @opindex msched-ar-data-spec -->

<!-- @opindex mno-sched-ar-data-spec -->

### -msched-ar-data-spec

### -mno-sched-ar-data-spec

Habilita/deshabilita la planificación especulativa de datos después de la recarga. Genera instrucciones `ld.a` y las correspondientes instrucciones de comprobación (`ld.c` / `chk.a`). Habilitada por defecto.

<!-- @opindex mno-sched-control-spec -->

<!-- @opindex msched-control-spec -->

### -mno-sched-control-spec

### -msched-control-spec

Deshabilita/habilita la planificación especulativa de control. Solo está disponible durante la planificación por regiones (es decir, antes de la recarga). Genera instrucciones `ld.s` y las correspondientes comprobaciones `chk.s`. Deshabilitada por defecto.

<!-- @opindex msched-br-in-data-spec -->

<!-- @opindex mno-sched-br-in-data-spec -->

### -msched-br-in-data-spec

### -mno-sched-br-in-data-spec

Habilita/deshabilita la planificación especulativa de las instrucciones dependientes de cargas especulativas de datos antes de la recarga. Solo tiene efecto con `-msched-br-data-spec` habilitada. Habilitada por defecto.

<!-- @opindex msched-ar-in-data-spec -->

<!-- @opindex mno-sched-ar-in-data-spec -->

### -msched-ar-in-data-spec

### -mno-sched-ar-in-data-spec

Habilita/deshabilita la planificación especulativa de las instrucciones dependientes de cargas especulativas de datos después de la recarga. Solo tiene efecto con `-msched-ar-data-spec` habilitada. Habilitada por defecto.

<!-- @opindex msched-in-control-spec -->

<!-- @opindex mno-sched-in-control-spec -->

### -msched-in-control-spec

### -mno-sched-in-control-spec

Habilita/deshabilita la planificación especulativa de instrucciones dependientes de cargas especulativas de control. Solo tiene efecto con `-msched-control-spec` habilitada. Habilitada por defecto.

<!-- @opindex mno-sched-count-spec-in-critical-path -->

<!-- @opindex msched-count-spec-in-critical-path -->

### -mno-sched-count-spec-in-critical-path

### -msched-count-spec-in-critical-path

Si se habilita, se consideran las dependencias especulativas al calcular las prioridades de las instrucciones. Hace algo más conservador el uso de la especulación. Deshabilitada por defecto.

<!-- @opindex msched-spec-ldc -->

<!-- @opindex mno-sched-spec-ldc -->

### -msched-spec-ldc

### -mno-sched-spec-ldc

Utiliza una comprobación sencilla de especulación de datos. Activada por defecto.

<!-- @opindex msched-spec-control-ldc -->

<!-- @opindex mno-sched-spec-control-ldc -->

### -msched-control-spec-ldc

### -mno-sched-control-spec-ldc

Utiliza una comprobación sencilla de especulación de control. Activada por defecto.

<!-- @opindex msched-stop-bits-after-every-cycle -->

<!-- @opindex mno-sched-stop-bits-after-every-cycle -->

### -msched-stop-bits-after-every-cycle

### -mno-sched-stop-bits-after-every-cycle

Coloca un bit de parada después de cada ciclo durante la planificación. Activada por defecto.

<!-- @opindex msched-fp-mem-deps-zero-cost -->

<!-- @opindex mno-sched-fp-mem-deps-zero-cost -->

### -msched-fp-mem-deps-zero-cost

### -mno-sched-fp-mem-deps-zero-cost

Presupone que es poco probable que cargas y almacenamientos de coma flotante causen un conflicto si se colocan en el mismo grupo de instrucciones. Deshabilitada por defecto.

<!-- @opindex msel-sched-dont-check-control-spec -->

<!-- @opindex mno-sel-sched-dont-check-control-spec -->

### -msel-sched-dont-check-control-spec

### -mno-sel-sched-dont-check-control-spec

Genera comprobaciones para la especulación de control en la planificación selectiva. Este indicador está deshabilitado por defecto.

<!-- @opindex msched-max-memory-insns -->

### -msched-max-memory-insns=max-insns

Limita el número de instrucciones de memoria por grupo de instrucciones, dando menor prioridad a las instrucciones de memoria posteriores que intentan planificarse en el mismo grupo. Suele ser útil para evitar conflictos entre bancos de caché. El valor predeterminado es 1.

<!-- @opindex msched-max-memory-insns-hard-limit -->

<!-- @opindex mno-sched-max-memory-insns-hard-limit -->

### -msched-max-memory-insns-hard-limit

### -mno-sched-max-memory-insns-hard-limit

Convierte el límite especificado por `msched-max-memory-insns` en un límite estricto, sin permitir más de ese número en un grupo. De otro modo es un límite «blando»: se prefieren operaciones que no sean de memoria al alcanzarlo, pero aún pueden planificarse operaciones de memoria.

<!-- @end table -->

<!-- @node LM32 Options -->

<!-- @subsection LM32 Options -->

## LM32 — Opciones

<!-- @cindex LM32 options -->

Estas opciones `-m` se definen para la arquitectura LatticeMico32:

<!-- @table @gcctabopt -->

<!-- @opindex mbarrel-shift-enabled -->

<!-- @opindex mno-barrel-shift-enabled -->

### -mbarrel-shift-enabled

Habilita instrucciones de desplazamiento mediante barrel shifter.

<!-- @opindex mdivide-enabled -->

<!-- @opindex mno-divide-enabled -->

### -mdivide-enabled

Habilita instrucciones de división y módulo.

<!-- @opindex mmultiply-enabled -->

<!-- @opindex mno-multiply-enabled -->

### -mmultiply-enabled

Habilita instrucciones de multiplicación.

<!-- @opindex msign-extend-enabled -->

<!-- @opindex mno-sign-extend-enabled -->

### -msign-extend-enabled

Habilita instrucciones de extensión de signo.

<!-- @opindex muser-enabled -->

<!-- @opindex mno-user-enabled -->

### -muser-enabled

Habilita instrucciones definidas por el usuario.

<!-- @end table -->

<!-- @node LoongArch Options -->

<!-- @subsection LoongArch Options -->

## LoongArch — Opciones

<!-- @cindex LoongArch Options -->

Estas opciones de línea de órdenes se definen para objetivos LoongArch:

<!-- @table @gcctabopt -->

<!-- @opindex march -->

### -march=arch-type

Genera instrucciones para el tipo de máquina arch-type. `-march=arch-type` permite a GCC generar código que puede no ejecutarse en absoluto en procesadores distintos del indicado.

Los valores de arch-type son:

<!-- @table @samp -->

#### native

Tipo de procesador local detectado por el compilador nativo.

#### loongarch64

Procesador LoongArch genérico de 64 bits.

#### la464

Procesador basado en LoongArch LA464 con LSX y LASX.

#### la664

Procesador basado en LoongArch LA664 con LSX, LASX y todas las instrucciones LoongArch v1.1.

#### la64v1.0

ISA LoongArch64 versión 1.0.

#### la64v1.1

ISA LoongArch64 versión 1.1.

#### la32v1.0

ISA LoongArch32 versión 1.0.

#### la32rv1.0

ISA reducida LoongArch32 versión 1.0.

<!-- @end table -->

Puede encontrarse más información sobre versiones de ISA LoongArch en https://github.com/loongson/la-toolchain-conventions.

<!-- @opindex mtune -->

### -mtune=tune-type

Optimiza el código generado para el procesador objetivo indicado.

Los valores de tune-type son:

<!-- @table @samp -->

#### native

Tipo de procesador local detectado por el compilador nativo.

#### generic

Procesador LoongArch genérico.

#### loongarch64

Procesador LoongArch genérico de 64 bits.

#### la464

Núcleo LoongArch LA464.

#### la664

Núcleo LoongArch LA664.

#### loongarch32

Procesador LoongArch genérico de 32 bits.

<!-- @end table -->

<!-- @opindex mabi -->

### -mabi=base-abi-type

Genera código para la convención de llamada especificada. base-abi-type puede ser uno de:

<!-- @table @samp -->

#### lp64d

Utiliza registros de propósito general de 64 bits y registros de coma flotante de 32/64 bits para pasar parámetros. El modelo de datos es LP64, donde `int` tiene 32 bits y `long int` y los punteros tienen 64 bits.

#### lp64f

Utiliza registros de propósito general de 64 bits y registros de coma flotante de 32 bits para pasar parámetros. El modelo de datos es LP64, donde `int` tiene 32 bits y `long int` y los punteros tienen 64 bits.


<!-- Bloque 0121, invoke.texi 27584–27841 -->

#### lp64s

Utiliza registros de propósito general de 64 bits y ningún registro de coma flotante para pasar parámetros. El modelo de datos es LP64, donde `int` tiene 32 bits y `long int` y los punteros tienen 64 bits.

<!-- @end table -->

<!-- @opindex mfpu -->

### -mfpu=fpu-type

Genera código para el tipo de FPU indicado, que puede ser uno de:

<!-- @table @samp -->

#### 64

Permite utilizar instrucciones hardware de coma flotante para operaciones de 32 y 64 bits.

#### 32

Permite utilizar instrucciones hardware de coma flotante para operaciones de 32 bits.

#### none

#### 0

Impide utilizar instrucciones hardware de coma flotante.

<!-- @end table -->

<!-- @opindex msimd -->

### -msimd=simd-type

Habilita la generación de instrucciones SIMD LoongArch para vectorización y mediante funciones incorporadas. El valor puede ser uno de:

<!-- @table @samp -->

#### lasx

Habilita la generación de instrucciones de LoongArch Advanced SIMD Extension (LASX) de 256 bits y LoongArch SIMD Extension (LSX) de 128 bits.

#### lsx

Habilita la generación de instrucciones de LoongArch SIMD Extension (LSX) de 128 bits.

#### none

No puede generarse ninguna instrucción SIMD LoongArch.

<!-- @end table -->

<!-- @opindex msoft-float -->

### -msoft-float

Fuerza `-mfpu=none` e impide utilizar registros de coma flotante para pasar parámetros. Puede cambiar la ABI objetivo.

<!-- @opindex msingle-float -->

### -msingle-float

Fuerza `-mfpu=32` y permite utilizar registros de coma flotante de 32 bits para pasar parámetros. Puede cambiar la ABI objetivo.

<!-- @opindex mdouble-float -->

### -mdouble-float

Fuerza `-mfpu=64` y permite utilizar registros de coma flotante de 32/64 bits para pasar parámetros. Puede cambiar la ABI objetivo.

<!-- @opindex mlasx -->

<!-- @opindex mno-lasx -->

<!-- @opindex mlsx -->

<!-- @opindex mno-lsx -->

### -mlasx

### -mno-lasx

### -mlsx

### -mno-lsx

Ajusta incrementalmente el alcance de las extensiones SIMD (ninguna / LSX / LASX) que el compilador puede utilizar al generar código. Habilitar LASX mediante `-mlasx` habilita automáticamente LSX, y deshabilitar LSX mediante `-mno-lsx` deshabilita automáticamente LASX. Estas opciones exclusivas del controlador actúan sobre el estado final de configuración de `-msimd` y realizan cambios incrementales en el orden en que aparecen en la línea de órdenes del controlador GCC, derivando la opción `-msimd` final o canonizada que se transmite al compilador propiamente dicho.

<!-- @opindex mbranch-cost -->

### -mbranch-cost=n

Establece el coste de los saltos en aproximadamente n instrucciones.

<!-- @opindex maddr-reg-reg-cost -->

### -maddr-reg-reg-cost=n

Establece el coste de ADDRESS_REG_REG en el valor calculado mediante n.

<!-- @opindex mcheck-zero-division -->

<!-- @opindex mno-check-zero-division -->

### -mcheck-zero-division

### -mno-check-zero-divison

Genera (o no) una trampa en caso de división entera por cero. El valor predeterminado es `-mcheck-zero-division` para `-O0` u `-Og`, y `-mno-check-zero-division` en otros niveles de optimización.

<!-- @opindex mbreak-code -->

### -mbreak-code=code

Emite una instrucción `break` code para trampas irrecuperables procedentes de `__builtin_trap` o insertadas por el compilador (por ejemplo, una ruta errónea aislada con `-fisolate-erroneous-paths-dereference`), o una instrucción `amswap.w $r0, $r1, $r0` que hace que el hardware provoque una excepción de instrucción no definida si code es negativo o mayor que 32767. El valor predeterminado es -1, es decir, utilizar `amswap.w`.

<!-- @opindex mcond-move-int -->

<!-- @opindex mno-cond-move-int -->

### -mcond-move-int

### -mno-cond-move-int

Habilita (deshabilita) movimientos condicionales de datos enteros en registros de propósito general. El valor predeterminado es `-mcond-move-int`.

<!-- @opindex mcond-move-float -->

<!-- @opindex mno-cond-move-float -->

### -mcond-move-float

### -mno-cond-move-float

Habilita (deshabilita) movimientos condicionales para registros de coma flotante. El valor predeterminado es `-mcond-move-float`.

<!-- @opindex mmemcpy -->

<!-- @opindex mno-memcpy -->

### -mmemcpy

### -mno-memcpy

Fuerza (o no) el uso de `memcpy` para movimientos de bloques no triviales. El valor predeterminado es `-mno-memcpy`, que permite a GCC expandir en línea la mayoría de las copias de tamaño constante. Establecer `-Os` también fuerza el uso de `memcpy`, pero `-mno-memcpy` puede anularlo si se especifica explícitamente, con independencia del orden de las opciones en la línea de órdenes.

<!-- @opindex mstrict-align -->

<!-- @opindex mno-strict-align -->

### -mstrict-align

### -mno-strict-align

Evita o permite generar accesos a memoria que podrían no estar alineados en un límite natural del objeto según la especificación de arquitectura. El valor predeterminado es `-mno-strict-align`.

<!-- @opindex G -->

### -G num

Coloca datos globales y estáticos menores de num bytes en una sección de datos pequeños. El valor predeterminado es 0.

<!-- @opindex mmax-inline-memcpy-size -->

### -mmax-inline-memcpy-size=n

Expande en línea todos los movimientos de bloques (como llamadas a `memcpy` o copias de estructuras) menores o iguales a n bytes. El valor predeterminado es 1024.

<!-- @opindex mcmodel= -->

### -mcmodel=code-model

Establece el modelo de código en uno de:

<!-- @table @samp -->

#### tiny-static (Aún no implementado)

#### tiny (Aún no implementado)

#### normal

El segmento de texto debe estar dentro de un espacio de direccionamiento de 128 MB. El segmento de datos debe estar dentro de un espacio de direccionamiento de 2 GB.

#### medium

Los segmentos de texto y datos deben estar dentro de un espacio de direccionamiento de 2 GB. Es el modelo predeterminado salvo que GCC se haya configurado con `--with-cmodel=` especificando otro modelo predeterminado.

#### large (Aún no implementado)

#### extreme

Este modo no limita el tamaño de los segmentos de código y datos. `-mcmodel=extreme` es incompatible con `-fplt` y/o `-mexplicit-relocs=none`.

<!-- @end table -->

<!-- @opindex mexplicit-relocs -->

<!-- @opindex mno-explicit-relocs -->

### -mexplicit-relocs=style

### -mexplicit-relocs

### -mno-explicit-relocs

Establece cuándo utilizar operadores de reubicación del ensamblador al tratar direcciones simbólicas. La alternativa es utilizar macros del ensamblador, que pueden limitar la planificación de instrucciones pero permiten relajación de enlace. Con `-mexplicit-relocs=none` se utilizan siempre las macros; con `-mexplicit-relocs=always` se utilizan siempre los operadores; con `-mexplicit-relocs=auto` se utilizan los operadores donde la relajación de enlace es imposible para mejorar la calidad del código, y macros en los demás casos.

El valor predeterminado depende de la capacidad del ensamblador detectada al construir GCC y del ajuste de `-mrelax`: `-mexplicit-relocs=none` si el ensamblador no admite operadores de reubicación, `-mexplicit-relocs=always` si los admite pero `-mrelax` no está habilitada, y `-mexplicit-relocs=auto` si los admite y `-mrelax` está habilitada.

Por retrocompatibilidad, `-mexplicit-relocs` equivale a `-mexplicit-relocs=always`, y `-mno-explicit-relocs` equivale a `-mexplicit-relocs=none`.

<!-- @opindex mdirect-extern-access -->

### -mdirect-extern-access

### -mno-direct-extern-access

Controla el uso de GOT para acceder a símbolos externos. El valor predeterminado es `-mno-direct-extern-access`: se utiliza GOT para símbolos externos de visibilidad predeterminada, pero no para otros símbolos externos.

Con `-mdirect-extern-access` no se utiliza GOT y todos los símbolos externos se direccionan relativamente al PC. Es **solo** adecuada para entornos sin enlace dinámico, como firmware, kernels de SO y ejecutables enlazados con `-static` o `-static-pie`. Es incompatible con `-fPIC` o `-fpic`.

<!-- @opindex mrelax -->

<!-- @opindex mno-relax -->

### -mrelax

### -mno-relax

Aprovecha (o no) la relajación de enlace. Si `-mpass-mrelax-to-as` está habilitada, también se transmite al ensamblador. El valor predeterminado se determina al construir GCC detectando el soporte correspondiente del ensamblador: `-mrelax` si el ensamblador admite tanto `-mrelax` como la relajación de saltos condicionales (se necesita o el ensamblador podría rechazar directivas `.align` e instrucciones de salto condicional de la salida de GCC debido a desbordamiento de reubicación); `-mno-relax` en caso contrario.

<!-- @opindex mpass-mrelax-to-as -->

<!-- @opindex mno-pass-mrelax-to-as -->

### -mpass-mrelax-to-as

### -mno-pass-mrelax-to-as

Transmite (o no) `-mrelax` o `-mno-relax` al ensamblador. El valor predeterminado se determina al construir GCC detectando el soporte correspondiente: `-mpass-mrelax-to-as` si admite `-mrelax`, y `-mno-pass-mrelax-to-as` en caso contrario. Es útil principalmente para depuración o interoperación con ensambladores distintos del utilizado al construir GCC.

<!-- @opindex mrecip -->

### -mrecip

Habilita el uso de instrucciones de estimación del recíproco y de la raíz cuadrada recíproca, con pasos adicionales de Newton-Raphson para aumentar la precisión, en lugar de dividir o calcular raíz cuadrada y dividir para argumentos de coma flotante. Solo se generan si se habilita `-funsafe-math-optimizations` junto con `-ffinite-math-only` y `-fno-trapping-math`. Desactivada por defecto. Antes de utilizarla hay que asegurarse de que la CPU objetivo admite `frecipe` y `frsqrte`. Aunque el rendimiento de la secuencia es mayor que el de la instrucción no recíproca, su precisión puede disminuir hasta 2 ulp (es decir, el inverso de 1.0 es 0.99999994).

<!-- @opindex mrecip=opt -->

### -mrecip=opt

Controla qué instrucciones de estimación del recíproco pueden utilizarse. opt es una lista de opciones separadas por comas, que pueden ir precedidas de `!` para invertirlas:

<!-- @table @samp -->

#### all

Habilita todas las instrucciones de estimación.

<!-- Bloque 0122, invoke.texi 27842–28152 -->

#### default

Habilita las instrucciones predeterminadas; equivale a `-mrecip`.

#### none

Deshabilita todas las instrucciones de estimación; equivale a `-mno-recip`.

#### div

Habilita la aproximación para división escalar.

#### vec-div

Habilita la aproximación para división vectorizada.

#### sqrt

Habilita la aproximación para raíz cuadrada escalar.

#### vec-sqrt

Habilita la aproximación para raíz cuadrada vectorizada.

#### rsqrt

Habilita la aproximación para raíz cuadrada recíproca escalar.

#### vec-rsqrt

Habilita la aproximación para raíz cuadrada recíproca vectorizada.

<!-- @end table -->

Así, por ejemplo, `-mrecip=all,!sqrt` habilita todas las aproximaciones recíprocas excepto la raíz cuadrada escalar.

<!-- @opindex mfrecipe -->

<!-- @opindex mno-frecipe -->

### -mfrecipe

### -mno-frecipe

Utiliza (o no) las instrucciones `frecipe.{s/d}` y `frsqrte.{s/d}`. Se habilita por defecto al compilar con `-march=la664`. En otro caso el valor predeterminado es `-mno-frecipe`.

<!-- @opindex mdiv32 -->

<!-- @opindex mno-div32 -->

### -mdiv32

### -mno-div32

Utiliza (o no) `div.w[u]` y `mod.w[u]` con entrada sin extensión de signo. Se habilita por defecto con `-march=la664`; en otro caso el valor predeterminado es `-mno-div32`.

<!-- @opindex mlam-bh -->

<!-- @opindex mno-lam-bh -->

### -mlam-bh

### -mno-lam-bh

Utiliza (o no) `am{swap/add}[_db].{b/h}`. Se habilita por defecto con `-march=la664`; en otro caso el valor predeterminado es `-mno-lam-bh`.

<!-- @opindex mlamcas -->

<!-- @opindex mno-lamcas -->

### -mlamcas

### -mno-lamcas

Utiliza (o no) `amcas[_db].{b/h/w/d}`. Se habilita por defecto con `-march=la664`; en otro caso el valor predeterminado es `-mno-lamcas`.

<!-- @opindex mld-seq-sa -->

<!-- @opindex mno-ld-seq-sa -->

### -mld-seq-sa

### -mno-ld-seq-sa

Determina si se necesita una barrera carga-carga de la misma dirección (`dbar 0x700`). Se habilita por defecto con `-march=la664`. En otro caso el valor predeterminado es `-mno-ld-seq-sa`, y se necesita la barrera carga-carga.

<!-- @opindex mscq -->

<!-- @opindex mno-scq -->

### -mscq

### -mno-scq

Utiliza (o no) la instrucción de almacenamiento condicional de 16 bytes `sc.q`. El valor predeterminado es `-mscq` si el tipo de máquina indicado mediante `-march=` admite esta instrucción; `-mno-scq` en caso contrario.

<!-- @opindex mtls-dialect -->

### -mtls-dialect=opt

Controla qué dialecto TLS puede utilizarse para los modelos TLS dinámico general y dinámico local. El argumento opt puede ser:

<!-- @table @samp -->

#### trad

Utiliza TLS tradicional. Es el valor predeterminado.

#### desc

Utiliza descriptores TLS.

<!-- @end table -->

<!-- @opindex mannotate-tablejump -->

<!-- @opindex mno-annotate-tablejump -->

### -mannotate-tablejump

### -mno-annotate-tablejump

Crea una sección de anotación `.discard.tablejump_annotate` para correlacionar la instrucción `jirl` y la tabla de saltos cuando esta se utiliza para optimizar la sentencia `switch`. Algunas herramientas externas, por ejemplo `objtool` del sistema de construcción del kernel Linux, necesitan la anotación para analizar el flujo de control. El valor predeterminado es `-mno-annotate-tablejump`.

<!-- @end table -->

<!-- @node LynxOS Options -->

<!-- @subsection LynxOS Options -->

## LynxOS — Opciones

<!-- @cindex LynxOS Options -->

Estas opciones están disponibles para objetivos LynxOS.

<!-- @table @gcctabopt -->

<!-- @opindex mshared -->

### -mshared

Utiliza bibliotecas compartidas. Por defecto enlaza con bibliotecas estáticas.

<!-- @opindex mthreads -->

### -mthreads

Admite múltiples hilos.

<!-- @opindex mlegacy-threads -->

### -mlegacy-threads

Admite multihilo heredado. Es incompatible con `-mthreads`.

<!-- @end table -->

<!-- @node M32C Options -->

<!-- @subsection M32C Options -->

## M32C — Opciones

<!-- @cindex M32C options -->

<!-- @table @gcctabopt -->

<!-- @opindex mcpu= -->

### -mcpu=name

Selecciona la CPU para la que se genera código. name puede ser `r8c` para la serie R8C/Tiny, `m16c` para M16C (hasta /60), `m32cm` para M16C/80 o `m32c` para M32C/80.

<!-- @opindex msim -->

<!-- @opindex mno-sim -->

### -msim

Especifica que el programa se ejecutará en el simulador. Hace que se enlace una biblioteca de runtime alternativa que admite, por ejemplo, E/S de archivos. No debe utilizarse al generar programas que se ejecutarán en hardware real; se debe proporcionar una biblioteca propia de runtime para las funciones de E/S necesarias.

<!-- @opindex memregs= -->

### -memregs=number

Especifica el número de pseudorregistros basados en memoria que GCC utiliza al generar código. Se utilizan como registros reales, por lo que existe un compromiso entre la capacidad de GCC para ajustar el código a los registros disponibles y la penalización de rendimiento por utilizar memoria en su lugar. Todos los módulos deben compilarse con el mismo valor. Por ello no debe utilizarse con las bibliotecas de runtime predeterminadas de GCC.

<!-- @end table -->

<!-- @node M32R/D Options -->

<!-- @subsection M32R/D Options -->

## M32R/D — Opciones

<!-- @cindex M32R/D options -->

Estas opciones `-m` se definen para las arquitecturas Renesas M32R/D:

<!-- @table @gcctabopt -->

<!-- @opindex m32r2 -->

### -m32r2

Genera código para M32R/2.

<!-- @opindex m32rx -->

### -m32rx

Genera código para M32R/X.

<!-- @opindex m32r -->

### -m32r

Genera código para M32R. Es el valor predeterminado.

<!-- @opindex mmodel -->

<!-- @opindex mmodel=small -->

### -mmodel=small

Presupone que todos los objetos residen en los 16 MB inferiores de memoria (de modo que sus direcciones puedan cargarse con `ld24`) y que todas las subrutinas son alcanzables con `bl`. Es el valor predeterminado.

La direccionabilidad de un objeto concreto puede establecerse con el atributo `model`.

<!-- @opindex mmodel=medium -->

### -mmodel=medium

Presupone que los objetos pueden estar en cualquier lugar del espacio de direcciones de 32 bits (el compilador genera `seth/add3` para cargar sus direcciones) y que todas las subrutinas son alcanzables con `bl`.

<!-- @opindex mmodel=large -->

### -mmodel=large

Presupone que los objetos pueden estar en cualquier lugar del espacio de direcciones de 32 bits (el compilador genera `seth/add3` para cargar sus direcciones) y que las subrutinas pueden no ser alcanzables con `bl` (el compilador genera la secuencia mucho más lenta `seth/add3/jl`).

<!-- @opindex msdata -->

<!-- @opindex msdata=none -->

### -msdata=none

Deshabilita el uso de la zona de datos pequeños. Las variables se colocan en `.data`, `.bss` o `.rodata` (salvo que se haya especificado el atributo `section`). Es el valor predeterminado.

La zona de datos pequeños consta de las secciones `.sdata` y `.sbss`. Pueden colocarse objetos explícitamente en ella mediante el atributo `section` utilizando una de estas secciones.

<!-- @opindex msdata=sdata -->

### -msdata=sdata

Coloca datos globales y estáticos pequeños en la zona de datos pequeños, pero no genera código especial para referenciarlos.

<!-- @opindex msdata=use -->

### -msdata=use

Coloca datos globales y estáticos pequeños en la zona de datos pequeños y genera instrucciones especiales para referenciarlos.

<!-- @opindex G -->

<!-- @cindex smaller data references -->

### -G num

Coloca objetos globales y estáticos menores o iguales a num bytes en secciones de datos pequeños o BSS en lugar de las secciones normales de datos o BSS. El valor predeterminado de num es 8. `-msdata` debe establecerse en `sdata` o `use` para que tenga efecto.

Todos los módulos deberían compilarse con el mismo valor `-G num`. Compilar con valores diferentes puede funcionar o no; si no funciona, el enlazador emite un mensaje de error: no se genera código incorrecto.

<!-- @opindex mdebug -->

### -mdebug

Hace que el código específico de M32R del compilador muestre estadísticas que pueden ayudar a depurar programas.

<!-- @opindex malign-loops -->

<!-- @opindex mno-align-loops -->

### -malign-loops

### -mno-align-loops

Alinea todos los bucles a un límite de 32 bytes. Deshabilitada por defecto.

<!-- @opindex missue-rate -->

### -missue-rate=number

Emite number instrucciones por ciclo. number solo puede ser 1 o 2.

<!-- @opindex mbranch-cost -->

### -mbranch-cost=number

number solo puede ser 1 o 2. Si es 1, se prefieren los saltos al código condicional; si es 2, sucede lo contrario.

<!-- @opindex mflush-trap -->

### -mflush-trap=number

Especifica el número de trampa utilizado para vaciar la caché. El valor predeterminado es 12. Los valores válidos van de 0 a 15 inclusive.

<!-- @opindex mno-flush-trap -->

### -mno-flush-trap

Especifica que no puede vaciarse la caché mediante una trampa.

<!-- @opindex mflush-func -->

### -mflush-func=name

Especifica el nombre de la función del sistema operativo que debe llamarse para vaciar la caché. El valor predeterminado es `_flush_cache`, pero solo se llama a una función si no hay una trampa disponible.

<!-- @opindex mno-flush-func -->

### -mno-flush-func

Indica que no hay una función del SO para vaciar la caché.

<!-- @end table -->

<!-- @node M680x0 Options -->

<!-- @subsection M680x0 Options -->

## M680x0 — Opciones

<!-- @cindex M680x0 options -->

Estas son las opciones `-m` definidas para los procesadores M680x0 y ColdFire. Los valores predeterminados dependen de la arquitectura seleccionada al configurar el compilador; se indican a continuación los de las opciones más comunes.

<!-- @table @gcctabopt -->

<!-- @opindex march -->

### -march=arch

Genera código para una ISA M680x0 o ColdFire específica. Los valores permitidos de arch para M680x0 son `68000`, `68010`, `68020`, `68030`, `68040`, `68060` y `cpu32`. Las arquitecturas ColdFire se seleccionan según la clasificación ISA de Freescale; los valores permitidos son `isaa`, `isaaplus`, `isab` y `isac`.

GCC define una macro `__mcfarch__` siempre que genera código para un objetivo ColdFire. arch en la macro es uno de los argumentos de `-march` indicados arriba.

Utilizadas conjuntamente, `-march` y `-mtune` seleccionan código que se ejecuta en una familia de procesadores similares, pero optimizado para una microarquitectura particular.

<!-- @opindex mcpu -->


<!-- Bloque 0123, invoke.texi 28153–28408 -->

### -mcpu=cpu

Genera código para un procesador M680x0 o ColdFire específico. Las CPU M680x0 son: `68000`, `68010`, `68020`, `68030`, `68040`, `68060`, `68302`, `68332` y `cpu32`. Las CPU ColdFire se indican en la tabla siguiente, que también las clasifica por familias:

<!-- @multitable @columnfractions 0.20 0.80 -->

| Familia | Argumentos de `-mcpu` |
|---|---|
| `51` | `51` `51ac` `51ag` `51cn` `51em` `51je` `51jf` `51jg` `51jm` `51mm` `51qe` `51qm` |
| `5206` | `5202` `5204` `5206` |
| `5206e` | `5206e` |
| `5208` | `5207` `5208` |
| `5211a` | `5210a` `5211a` |
| `5213` | `5211` `5212` `5213` |
| `5216` | `5214` `5216` |
| `52235` | `52230` `52231` `52232` `52233` `52234` `52235` |
| `5225` | `5224` `5225` |
| `52259` | `52252` `52254` `52255` `52256` `52258` `52259` |
| `5235` | `5232` `5233` `5234` `5235` `523x` |
| `5249` | `5249` |
| `5250` | `5250` |
| `5271` | `5270` `5271` |
| `5272` | `5272` |
| `5275` | `5274` `5275` |
| `5282` | `5280` `5281` `5282` `528x` |
| `53017` | `53011` `53012` `53013` `53014` `53015` `53016` `53017` |
| `5307` | `5307` |
| `5329` | `5327` `5328` `5329` `532x` |
| `5373` | `5372` `5373` `537x` |
| `5407` | `5407` |
| `5475` | `5470` `5471` `5472` `5473` `5474` `5475` `547x` `5480` `5481` `5482` `5483` `5484` `5485` |

<!-- @end multitable -->

`-mcpu=cpu` prevalece sobre `-march=arch` si arch es compatible con cpu. Se rechazan otras combinaciones de `-mcpu` y `-march`.

GCC define la macro `__mcf_cpu_cpu` al seleccionar el objetivo ColdFire cpu. Define también `__mcf_family_family`, donde el valor de family se indica en la tabla anterior.

<!-- @opindex mtune -->

### -mtune=tune

Ajusta el código para una microarquitectura particular dentro de las restricciones establecidas por `-march` y `-mcpu`. Las microarquitecturas M680x0 son `68000`, `68010`, `68020`, `68030`, `68040`, `68060` y `cpu32`. Las microarquitecturas ColdFire son `cfv1`, `cfv2`, `cfv3`, `cfv4` y `cfv4e`.

También se puede utilizar `-mtune=68020-40` para código que necesita ejecutarse relativamente bien en objetivos 68020, 68030 y 68040. `-mtune=68020-60` es similar pero incluye también objetivos 68060. Estas dos opciones seleccionan las mismas decisiones de ajuste que `-m68020-40` y `-m68020-60`, respectivamente.

GCC define las macros `__mcarch` y `__mcarch__` al ajustar para la arquitectura 680x0 arch. Define también `mcarch` salvo que se utilice `-ansi` o una opción `-std` no GNU. Si GCC ajusta para un intervalo de arquitecturas seleccionado mediante `-mtune=68020-40` o `-mtune=68020-60`, define las macros para cada arquitectura del intervalo.

GCC también define la macro `__muarch__` al ajustar para la microarquitectura ColdFire uarch, donde uarch es uno de los argumentos anteriores.

<!-- @opindex m68000 -->

<!-- @opindex mc68000 -->

### -m68000

### -mc68000

Genera salida para un 68000. Es el valor predeterminado cuando el compilador se configura para sistemas basados en 68000. Equivale a `-march=68000`.

Utilícese esta opción para microcontroladores con núcleo 68000 o EC000, incluidos 68008, 68302, 68306, 68307, 68322, 68328 y 68356.

<!-- @opindex m68010 -->

### -m68010

Genera salida para un 68010. Es el valor predeterminado cuando el compilador se configura para sistemas basados en 68010. Equivale a `-march=68010`.

<!-- @opindex m68020 -->

<!-- @opindex mc68020 -->

### -m68020

### -mc68020

Genera salida para un 68020. Es el valor predeterminado cuando el compilador se configura para sistemas basados en 68020. Equivale a `-march=68020`.

<!-- @opindex m68030 -->

### -m68030

Genera salida para un 68030. Es el valor predeterminado cuando el compilador se configura para sistemas basados en 68030. Equivale a `-march=68030`.

<!-- @opindex m68040 -->

### -m68040

Genera salida para un 68040. Es el valor predeterminado cuando el compilador se configura para sistemas basados en 68040. Equivale a `-march=68040`.

Esta opción impide utilizar instrucciones 68881/68882 que deben emularse por software en el 68040. Utilícela si su 68040 no dispone de código que emule dichas instrucciones.

<!-- @opindex m68060 -->

### -m68060

Genera salida para un 68060. Es el valor predeterminado cuando el compilador se configura para sistemas basados en 68060. Equivale a `-march=68060`.

Esta opción impide utilizar instrucciones 68020 y 68881/68882 que deben emularse por software en el 68060. Utilícela si su 68060 no dispone de código que emule dichas instrucciones.

<!-- @opindex m68302 -->

### -m68302

Genera código para un 68302.

<!-- @opindex m68332 -->

### -m68332

Genera código para un 68332.

<!-- @opindex m68851 -->

### -m68851

El 68851 era una MMU externa para el procesador 68020. GCC acepta esta opción, pero no la utiliza.

<!-- @opindex mcpu32 -->

### -mcpu32

Genera salida para un CPU32. Es el valor predeterminado cuando el compilador se configura para sistemas basados en CPU32. Equivale a `-march=cpu32`.

Utilícese esta opción para microcontroladores con núcleo CPU32 o CPU32+, incluidos 68330, 68331, 68332, 68333, 68334, 68336, 68340, 68341, 68349 y 68360.

<!-- @opindex mfidoa -->

### -mfidoa

Genera código para un Fido A.

<!-- @opindex m5200 -->

### -m5200

Genera salida para una CPU ColdFire 520X. Es el valor predeterminado cuando el compilador se configura para sistemas basados en 520X. Equivale a `-mcpu=5206` y actualmente está obsoleta en favor de esta opción.

Utilícese esta opción para microcontroladores con núcleo 5200, incluidos MCF5202, MCF5203, MCF5204 y MCF5206.

<!-- @opindex m5206e -->

### -m5206e

Genera salida para una CPU ColdFire 5206e. La opción está obsoleta en favor de la equivalente `-mcpu=5206e`.

<!-- @opindex m528x -->

### -m528x

Genera salida para un miembro de la familia ColdFire 528X. La opción está obsoleta en favor de la equivalente `-mcpu=528x`.

<!-- @opindex m5307 -->

### -m5307

Genera salida para una CPU ColdFire 5307. La opción está obsoleta en favor de la equivalente `-mcpu=5307`.

<!-- @opindex m5407 -->

### -m5407

Genera salida para una CPU ColdFire 5407. La opción está obsoleta en favor de la equivalente `-mcpu=5407`.

<!-- @opindex mcfv4e -->

### -mcfv4e

Genera salida para una CPU de la familia ColdFire V4e (por ejemplo, 547x/548x). Incluye el uso de instrucciones hardware de coma flotante. Equivale a `-mcpu=547x` y está obsoleta en favor de esta opción.

<!-- @opindex m68020-40 -->

### -m68020-40

Genera salida para un 68040 sin utilizar ninguna instrucción nueva. Produce código que puede ejecutarse con relativa eficiencia tanto en un 68020/68881 como en un 68030 o un 68040. El código generado sí utiliza las instrucciones 68881 que se emulan en el 68040.

La opción equivale a `-march=68020` `-mtune=68020-40`.

<!-- @opindex m68020-60 -->

### -m68020-60

Genera salida para un 68060 sin utilizar ninguna instrucción nueva. Produce código que puede ejecutarse con relativa eficiencia tanto en un 68020/68881 como en un 68030 o un 68040. El código generado sí utiliza las instrucciones 68881 que se emulan en el 68060.

La opción equivale a `-march=68020` `-mtune=68020-60`.

<!-- @opindex mhard-float -->

<!-- @opindex m68881 -->

### -mhard-float

### -m68881

Genera instrucciones de coma flotante. Es el valor predeterminado para 68020 y superiores y para dispositivos ColdFire con FPU. Define la macro `__HAVE_68881__` en objetivos M680x0 y `__mcffpu__` en objetivos ColdFire.

<!-- @opindex msoft-float -->

### -msoft-float

No genera instrucciones de coma flotante; utiliza llamadas a biblioteca. Es el valor predeterminado para objetivos 68000, 68010 y 68832. También lo es para dispositivos ColdFire sin FPU.

<!-- @opindex mdiv -->

<!-- @opindex mno-div -->

### -mdiv

### -mno-div

Genera (o no) instrucciones hardware de división y resto ColdFire. Si se utiliza `-march` sin `-mcpu`, el valor predeterminado es «activado» para arquitecturas ColdFire y «desactivado» para M680x0. En otro caso, el valor predeterminado se obtiene de la CPU objetivo (la CPU predeterminada o la especificada por `-mcpu`). Por ejemplo, es «desactivado» para `-mcpu=5206` y «activado» para `-mcpu=5206e`.

GCC define la macro `__mcfhwdiv__` cuando esta opción está habilitada.

<!-- @opindex mshort -->

<!-- @opindex mno-short -->

<!-- @opindex mnoshort -->

### -mshort

### -mno-short

### -mnoshort

Considera que el tipo `int` tiene 16 bits de anchura, como `short int`. Además, los parámetros pasados por la pila también se alinean a un límite de 16 bits, incluso en objetivos cuya API exige promoción a 32 bits. Deshabilitada por defecto.

<!-- @opindex mbitfield -->

<!-- @opindex mno-bitfield -->

<!-- @opindex mnobitfield -->

### -mbitfield

### -mno-bitfield

### -mnobitfield

Controla el uso de instrucciones de campos de bits. Las opciones `-m68000`, `-mcpu32` y `-m5200` implican `-mnobitfield`; `-m68020` implica `-mbitfield`.

<!-- @opindex mrtd -->

<!-- @opindex mno-rtd -->

<!-- @opindex mnortd -->

<!-- Bloque 0124, invoke.texi 28409–28724 -->

### -mrtd

### -mno-rtd

### -mnortd

Controla el uso de una convención de llamada a funciones diferente, en la que las funciones que reciben un número fijo de argumentos retornan mediante la instrucción `rtd`, que retira sus argumentos de la pila al retornar. Ahorra una instrucción en el llamador, porque no necesita retirar allí los argumentos.

Esta convención de llamada es incompatible con la utilizada normalmente en Unix, por lo que no puede utilizarse si se necesita llamar a bibliotecas compiladas con el compilador Unix.

Además, debe proporcionar prototipos de función para todas las funciones que reciben un número variable de argumentos (incluida `printf`); de lo contrario, se genera código incorrecto para las llamadas a esas funciones.

Además, se obtiene código gravemente incorrecto si se llama a una función con demasiados argumentos. (Normalmente, los argumentos adicionales se ignoran sin consecuencias).

La instrucción `rtd` está admitida por los procesadores 68010, 68020, 68030, 68040, 68060 y CPU32, pero no por 68000 o 5200.

El valor predeterminado es `-mno-rtd`.

<!-- @opindex malign-int -->

<!-- @opindex mno-align-int -->

### -malign-int

### -mno-align-int

Controla si GCC alinea las variables `int`, `long`, `long long`, `float`, `double` y `long double` a un límite de 32 bits (`-malign-int`) o de 16 bits (`-mno-align-int`). Alinear a 32 bits produce código algo más rápido en procesadores con buses de 32 bits a costa de más memoria.

**Advertencia:** si se utiliza `-malign-int`, GCC alinea las estructuras que contienen los tipos anteriores de modo diferente al de la mayoría de las especificaciones de ABI publicadas para m68k.

<!-- @opindex mpcrel -->

### `-mpcrel`

Utiliza directamente el modo de direccionamiento relativo al PC del 68000 en lugar de una tabla global de desplazamientos. Actualmente implica `-fpic`, lo que permite un desplazamiento máximo de 16 bits para direccionamiento relativo al PC. Actualmente no se admite `-fPIC` con `-mpcrel`, aunque podría admitirse para 68020 y procesadores superiores.

<!-- @opindex mno-strict-align -->

<!-- @opindex mstrict-align -->

### -mno-strict-align

### -mstrict-align

No presupone (o presupone) que el sistema gestione las referencias a memoria no alineadas.

<!-- @opindex msep-data -->

<!-- @opindex mno-sep-data -->

### -msep-data

### -mno-sep-data

Con `-msep-data`, genera código que permite situar el segmento de datos en una zona de memoria distinta del segmento de texto. Permite ejecución in situ en un entorno sin gestión de memoria virtual. Implica `-fPIC`.

Deshabilitada por defecto; GCC genera código que presupone que el segmento de datos sigue al de texto.

<!-- @opindex mid-shared-library -->

<!-- @opindex mno-id-shared-libary -->

### -mid-shared-library

### -mno-id-shared-library

Si está habilitada, genera código que admite bibliotecas compartidas mediante el método de ID de biblioteca. Permite ejecución in situ y bibliotecas compartidas en un entorno sin gestión de memoria virtual. Implica `-fPIC`.

Deshabilitada por defecto.

<!-- @opindex mshared-library-id -->

### -mshared-library-id=n

Especifica el número de identificación de la biblioteca compartida basada en ID que se compila. Especificar 0 genera código más compacto; otros valores fuerzan la asignación de ese número a la biblioteca actual, pero no mejoran la eficiencia espacial ni temporal respecto a omitir la opción.

<!-- @opindex mxgot -->

<!-- @opindex mno-xgot -->

### -mxgot

### -mno-xgot

Al generar código independiente de posición para ColdFire, genera código que funciona si la GOT tiene más de 8192 entradas. Es mayor y más lento que el generado sin esta opción. En procesadores M680x0 no se necesita; basta `-fPIC`.

Normalmente GCC utiliza una sola instrucción para cargar valores de GOT. Aunque es relativamente eficiente, solo funciona si GOT es menor de unos 64k. Una tabla mayor hace que el enlazador informe de un error como:

<!-- @cindex relocation truncated to fit (ColdFire) -->

<!-- @smallexample -->

~~~text
relocation truncated to fit: R_68K_GOT16O foobar
~~~

<!-- @end smallexample -->

Si sucede, debe recompilar el código con `-mxgot`. Debería funcionar entonces con GOT muy grandes. Sin embargo, el código generado con `-mxgot` es menos eficiente, pues necesita cuatro instrucciones para obtener el valor de un símbolo global.

Cabe señalar que algunos enlazadores, incluidas versiones más recientes del enlazador GNU, pueden crear varias GOT y ordenar sus entradas. Con uno de ellos solo debería necesitar `-mxgot` al compilar un único archivo objeto que accede a más de 8192 entradas GOT. Muy pocos lo hacen.

Estas opciones no tienen efecto salvo que GCC genere código independiente de posición.

<!-- @opindex mxtls -->

<!-- @opindex mno-xtls -->

### -mxtls

Admite segmentos TLS mayores de 64K. Las consideraciones de uso son similares a las de `-mxgot` anteriores; el direccionamiento TLS predeterminado con desplazamiento de 16 bits es más eficiente, pero puede ser insuficiente para algunos programas.

<!-- @opindex mlong-jump-table-offsets -->

### -mlong-jump-table-offsets

Utiliza desplazamientos de 32 bits en tablas `switch`. El valor predeterminado es utilizar desplazamientos de 16 bits.

<!-- @end table -->

<!-- @node MCore Options -->

<!-- @subsection MCore Options -->

## MCore — Opciones

<!-- @cindex MCore options -->

Estas son las opciones `-m` definidas para los procesadores Motorola M*Core.

<!-- @table @gcctabopt -->

<!-- @opindex mhardlit -->

<!-- @opindex mno-hardlit -->

### -mhardlit

### -mno-hardlit

Incorpora constantes en línea en el flujo de código si puede hacerlo en dos instrucciones o menos.

<!-- @opindex mdiv -->

<!-- @opindex mno-div -->

### -mdiv

### -mno-div

Utiliza la instrucción de división. (Habilitada por defecto).

<!-- @opindex mrelax-immediates -->

<!-- @opindex mno-relax-immediates -->

### -mrelax-immediates

### -mno-relax-immediates

Permite inmediatos de tamaño arbitrario en operaciones de bits.

<!-- @opindex mwide-bitfields -->

<!-- @opindex mno-wide-bitfields -->

### -mwide-bitfields

### -mno-wide-bitfields

Trata siempre los campos de bits como de tamaño `int`.

<!-- @opindex m4byte-functions -->

<!-- @opindex mno-4byte-functions -->

### -m4byte-functions

### -mno-4byte-functions

Fuerza la alineación de todas las funciones a un límite de cuatro bytes.

<!-- @opindex mcallgraph-data -->

<!-- @opindex mno-callgraph-data -->

### -mcallgraph-data

### -mno-callgraph-data

Emite información del grafo de llamadas.

<!-- @opindex mslow-bytes -->

<!-- @opindex mno-slow-bytes -->

### -mslow-bytes

### -mno-slow-bytes

Prefiere accesos de palabra al leer cantidades de un byte.

<!-- @opindex mlittle-endian -->

<!-- @opindex mbig-endian -->

### -mlittle-endian

### -mbig-endian

Genera código para un objetivo little-endian o big-endian, respectivamente. El valor predeterminado es big-endian. El código little-endian solo se admite con `-m340`.

<!-- @opindex m210 -->

### -m210

Genera código para el procesador 210.

<!-- @opindex m340 -->

### -m340

Genera código para el procesador 340.

<!-- @opindex mno-lsim -->

### -mno-lsim

Presupone que se ha proporcionado el soporte de runtime y, por tanto, omite la biblioteca del simulador (`libsim.a)` de la línea de órdenes del enlazador.

<!-- @opindex mstack-increment -->

### -mstack-increment=size

Establece la cantidad máxima de una sola operación de incremento de pila. Valores grandes pueden aumentar la velocidad de programas que contienen funciones que necesitan mucho espacio de pila, pero también pueden provocar un fallo de segmentación si la pila se amplía demasiado. El valor predeterminado es 0x1000.

<!-- @end table -->

<!-- @node MicroBlaze Options -->

<!-- @subsection MicroBlaze Options -->

## MicroBlaze — Opciones

<!-- @cindex MicroBlaze Options -->

<!-- @table @gcctabopt -->

<!-- @opindex msoft-float -->

### -msoft-float

Utiliza emulación por software para coma flotante (valor predeterminado).

<!-- @opindex mhard-float -->

### -mhard-float

Utiliza instrucciones hardware de coma flotante.

<!-- @opindex mmemcpy -->

<!-- @opindex mno-memcpy -->

### -mmemcpy

No optimiza movimientos de bloques; utiliza `memcpy`.

<!-- @opindex mcpu= -->

### -mcpu=cpu-type

Utiliza características de la CPU indicada y planifica código para ella. Los valores admitidos tienen el formato `vX.YY.Z`, donde X es la versión mayor, YY la versión menor y Z el código de compatibilidad. Ejemplos: `v3.00.a`, `v4.00.b`, `v5.00.a`, `v5.00.b`, `v6.00.a`.

<!-- @opindex mxl-soft-mul -->

<!-- @opindex mno-xl-soft-mul -->

### -mxl-soft-mul

### -mno-xl-soft-mul

Utiliza emulación de multiplicación por software. Habilitada por defecto.

<!-- @opindex mxl-soft-div -->

<!-- @opindex mno-xl-soft-div -->

### -mxl-soft-div

### -mno-xl-soft-div

Utiliza emulación por software para divisiones. Habilitada por defecto.

<!-- @opindex mxl-barrel-shift -->

<!-- @opindex mno-xl-barrel-shift -->

### -mxl-barrel-shift

Utiliza el desplazador barrel hardware.

<!-- @opindex mxl-pattern-compare -->

<!-- @opindex mno-xl-pattern-compare -->

### -mxl-pattern-compare

Utiliza instrucciones de comparación de patrones.

<!-- @opindex msmall-divides -->

<!-- @opindex mno-small-divides -->

### -msmall-divides

Utiliza optimización por consulta de tablas para divisiones pequeñas de enteros con signo.

<!-- @opindex mxl-gp-opt -->

<!-- @opindex mno-xl-gp-opt -->

### -mxl-gp-opt

Utiliza secciones `.sdata`/`.sbss` relativas a GP.

<!-- @opindex mxl-multiply-high -->

<!-- @opindex mno-xl-multiply-high -->

### -mxl-multiply-high

Utiliza instrucciones de multiplicación de parte alta para la parte alta de multiplicaciones 32x32.

<!-- @opindex mxl-float-convert -->

<!-- @opindex mno-xl-float-convert -->

### -mxl-float-convert

Utiliza instrucciones hardware de conversión de coma flotante.

<!-- @opindex mxl-float-sqrt -->

<!-- @opindex mno-xl-float-sqrt -->

### -mxl-float-sqrt

Utiliza la instrucción hardware de raíz cuadrada de coma flotante.

<!-- @opindex mbig-endian -->

### -mbig-endian

Genera código para un objetivo big-endian.

<!-- @opindex mlittle-endian -->

### -mlittle-endian

Genera código para un objetivo little-endian.

<!-- @opindex mxl-reorder -->

### -mxl-reorder

Utiliza instrucciones de reordenamiento (intercambio y carga/almacenamiento con orden de bytes invertido).

<!-- @opindex mxl-mode-executable -->

<!-- @opindex mno-xl-mode-executable -->

<!-- @opindex mxl-mode-xmdstub -->

<!-- @opindex mno-xl-mode-xmdstub -->

<!-- @opindex mxl-mode-bootstrap -->

<!-- @opindex mno-xl-mode-bootstrap -->

<!-- @opindex mxl-mode-novectors -->

<!-- @opindex mno-xl-mode-novectors -->

### -mxl-mode-app-model

Selecciona el modelo de aplicación app-model. Los modelos válidos son:

<!-- @table @samp -->

#### executable

Ejecutable normal (valor predeterminado), utiliza código de arranque `crt0.o`.


<!-- Bloque 0125, invoke.texi 28725–28995 -->

#### xmdstub

Para utilizar con el agente intrusivo de depuración por software basado en Xilinx Microprocessor Debugger (XMD), denominado xmdstub. Utiliza el archivo de arranque `crt1.o` y establece la dirección de inicio del programa en 0x800.

#### bootstrap

Para aplicaciones cargadas mediante un cargador de arranque. Este modelo utiliza el archivo de arranque `crt2.o`, que no contiene un manejador de vector de reinicio del procesador. Es adecuado para transferir el control al cargador de arranque en lugar de a la aplicación cuando se reinicia el procesador.

#### novectors

Para aplicaciones que no requieren ninguno de los vectores MicroBlaze. Puede ser útil para aplicaciones que se ejecutan dentro de una aplicación de monitorización. Este modelo utiliza `crt3.o` como archivo de arranque.

<!-- @end table -->

<!-- @opindex mxl-prefetch -->

<!-- @opindex mno-xl-prefetch -->

### -mxl-prefetch

Habilita la inserción de instrucciones de precarga (`wic`) en los lugares de llamada.

<!-- @opindex mpic-data-is-text-relative -->

<!-- @opindex mno-pic-data-is-text-relative -->

### -mpic-data-is-text-relative

Presupone que el desplazamiento entre los segmentos de texto y datos es fijo en tiempo de enlace estático. Permite referenciar datos mediante un desplazamiento desde la dirección de comienzo del texto en lugar de GOT, ya que no se admite direccionamiento relativo al PC.

<!-- @end table -->

<!-- @node MIPS Options -->

<!-- @subsection MIPS Options -->

## MIPS — Opciones

<!-- @cindex MIPS options -->

<!-- @table @gcctabopt -->

<!-- @opindex EB -->

<!-- @opindex meb -->

<!-- @opindex mno-el -->

### -EB

### -meb

Genera código big-endian.

<!-- @opindex EL -->

<!-- @opindex mel -->

### -EL

### -mel

Genera código little-endian. Es el valor predeterminado para configuraciones `mips*el-*-*`.

<!-- @opindex march -->

### -march=arch

Genera código que se ejecuta en arch, que puede ser el nombre de una ISA MIPS genérica o de un procesador particular. Los nombres de ISA son: `mips1`, `mips2`, `mips3`, `mips4`, `mips32`, `mips32r2`, `mips32r3`, `mips32r5`, `mips32r6`, `mips64`, `mips64r2`, `mips64r3`, `mips64r5`, `mips64r6`. Los nombres de procesador son: `4kc`, `4km`, `4kp`, `4ksc`, `4kec`, `4kem`, `4kep`, `4ksd`, `5kc`, `5kf`, `20kc`, `24kc`, `24kf2_1`, `24kf1_1`, `24kec`, `24kef2_1`, `24kef1_1`, `34kc`, `34kf2_1`, `34kf1_1`, `34kn`, `74kc`, `74kf2_1`, `74kf1_1`, `74kf3_2`, `1004kc`, `1004kf2_1`, `1004kf1_1`, `i6400`, `i6500`, `interaptiv`, `loongson2e`, `loongson2f`, `loongson3a`, `gs464`, `gs464e`, `gs264e`, `m4k`, `m14k`, `m14kc`, `m14ke`, `m14kec`, `m5100`, `m5101`, `octeon`, `octeon+`, `octeon2`, `octeon3`, `orion`, `p5600`, `p6600`, `r2000`, `r3000`, `r3900`, `r4000`, `r4400`, `r4600`, `r4650`, `r4700`, `r5900`, `r6000`, `r8000`, `rm7000`, `rm9000`, `r10000`, `r12000`, `r14000`, `r16000`, `sb1`, `sr71000`, `vr4100`, `vr4111`, `vr4120`, `vr4130`, `vr4300`, `vr5000`, `vr5400`, `vr5500`, `xlr`, `xlp`. `allegrex`, el valor especial `from-abi` selecciona la arquitectura más compatible con la ABI seleccionada (es decir, `mips1` para ABI de 32 bits y `mips3` para ABI de 64 bits).

La cadena de herramientas nativa Linux/GNU admite también el valor `native`, que selecciona la mejor opción de arquitectura para el procesador anfitrión. `-march=native` no tiene efecto si GCC no reconoce el procesador.

En los nombres de procesador, un `000` final puede abreviarse como `k` (por ejemplo, `-march=r2k`). Los prefijos son opcionales y `vr` puede escribirse `r`.

Los nombres de la forma `nf2_1` se refieren a procesadores con FPU a la mitad de la frecuencia del núcleo, los de la forma `nf1_1` a procesadores con FPU a la misma frecuencia que el núcleo, y los de la forma `nf3_2` a procesadores con FPU a una frecuencia en proporción 3:2 respecto del núcleo. Por razones de compatibilidad, `nf` se acepta como sinónimo de `nf2_1`, mientras que `nx` y `bfx` se aceptan como sinónimos de `nf1_1`.

GCC define dos macros a partir del valor de esta opción. La primera es `_MIPS_ARCH`, que da el nombre de la arquitectura objetivo como cadena. La segunda tiene la forma `_MIPS_ARCH_foo`, donde foo es el valor de `_MIPS_ARCH` en mayúsculas. Por ejemplo, `-march=r2000` establece `_MIPS_ARCH` en `"r2000"` y define la macro `_MIPS_ARCH_R2000`.

Cabe señalar que la macro `_MIPS_ARCH` utiliza los nombres de procesador indicados anteriormente. Es decir, tiene el prefijo completo y no abrevia `000` como `k`. En el caso de `from-abi`, la macro nombra la arquitectura resuelta (`"mips1"` o `"mips3"`). Nombra la arquitectura predeterminada cuando no se proporciona `-march`.

<!-- @opindex mtune -->

### -mtune=arch

Optimiza para arch. Entre otras cosas, controla cómo se planifican las instrucciones y el coste percibido de las operaciones aritméticas. La lista de valores de arch es la misma que para `-march`.

Cuando no se utiliza esta opción, GCC optimiza para el procesador especificado mediante `-march`. Al utilizar conjuntamente `-march` y `-mtune`, puede generarse código que se ejecute en una familia de procesadores, pero optimizado para un miembro particular de dicha familia.

`-mtune` define las macros `_MIPS_TUNE` y `_MIPS_TUNE_foo`, que funcionan de la misma manera que las de `-march` descritas arriba.

<!-- @opindex mips1 -->

### -mips1

Equivale a `-march=mips1`.

<!-- @opindex mips2 -->

### -mips2

Equivale a `-march=mips2`.

<!-- @opindex mips3 -->

### -mips3

Equivale a `-march=mips3`.

<!-- @opindex mips4 -->

### -mips4

Equivale a `-march=mips4`.

<!-- @opindex mips32 -->

### -mips32

Equivale a `-march=mips32`.

<!-- @opindex mips32r3 -->

### -mips32r3

Equivale a `-march=mips32r3`.

<!-- @opindex mips32r5 -->

### -mips32r5

Equivale a `-march=mips32r5`.

<!-- @opindex mips32r6 -->

### -mips32r6

Equivale a `-march=mips32r6`.

<!-- @opindex mips64 -->

### -mips64

Equivale a `-march=mips64`.

<!-- @opindex mips64r2 -->

### -mips64r2

Equivale a `-march=mips64r2`.

<!-- @opindex mips64r3 -->

### -mips64r3

Equivale a `-march=mips64r3`.

<!-- @opindex mips64r5 -->

### -mips64r5

Equivale a `-march=mips64r5`.

<!-- @opindex mips64r6 -->

### -mips64r6

Equivale a `-march=mips64r6`.

<!-- @opindex mips16 -->

<!-- @opindex mno-mips16 -->

### -mips16

### -mno-mips16

Genera (o no) código MIPS16. Si el objetivo de GCC es una arquitectura MIPS32 o MIPS64, utiliza MIPS16e ASE.

La generación de código MIPS16 también puede controlarse por función mediante los atributos `mips16` y `nomips16`. Véase «Atributos MIPS» para más información.

<!-- @opindex mmips16e2 -->

<!-- @opindex mno-mips16e2 -->

### -mmips16e2

### -mno-mips16e2

Utiliza (o no) MIPS16e2 ASE. Esta opción modifica el comportamiento de `-mips16` para que se dirija a MIPS16e2 ASE.

<!-- @opindex mflip-mips16 -->

<!-- @opindex mno-flip-mips16 -->

### -mflip-mips16

### -mflip-mips16

Genera código MIPS16 en funciones alternas. Se proporciona para pruebas de regresión de generación de código mixto MIPS16/no MIPS16 y no está destinada al uso ordinario al compilar código de usuario.

<!-- @opindex minterlink-compressed -->

<!-- @opindex mno-interlink-compressed -->

### -minterlink-compressed

### -mno-interlink-compressed

Requiere (o no) que el código que utiliza la ISA MIPS estándar (sin comprimir) sea compatible en el enlace con código MIPS16 y microMIPS, y viceversa.

Por ejemplo, el código que utiliza la codificación ISA estándar no puede saltar directamente a código MIPS16 o microMIPS: debe utilizar una llamada o un salto indirecto. Por tanto, `-minterlink-compressed` deshabilita los saltos directos salvo que GCC sepa que el destino no está comprimido.

<!-- @opindex minterlink-mips16 -->

<!-- @opindex mno-interlink-mips16 -->

### -minterlink-mips16

### -mno-interlink-mips16

Alias de `-minterlink-compressed` y `-mno-interlink-compressed`. Estas opciones son anteriores a microMIPS ASE y se conservan por retrocompatibilidad.

<!-- @opindex mabi -->

### -mabi=32

### -mabi=o64

### -mabi=n32

### -mabi=64

### -mabi=eabi

Genera código para la ABI indicada.

Cabe señalar que EABI tiene una variante de 32 bits y otra de 64 bits. GCC genera normalmente código de 64 bits al seleccionar una arquitectura de 64 bits, pero puede utilizar `-mgp32` para obtener código de 32 bits.

Para información sobre la ABI O64, véase https://gcc.gnu.org/projects/mipso64-abi.html.

GCC admite una variante de la ABI o32 en la que los registros de coma flotante tienen 64 bits en lugar de 32. Se puede seleccionar esta combinación mediante `-mabi=32` `-mfp64`. Esta ABI depende de las instrucciones `mthc1` y `mfhc1` y, por ello, solo se admite para procesadores MIPS32R2, MIPS32R3 y MIPS32R5.

Las asignaciones de registros para argumentos y valores de retorno permanecen iguales, pero cada valor escalar se pasa en un único registro de 64 bits en lugar de un par de registros de 32 bits. Por ejemplo, los valores escalares de coma flotante se retornan solo en `$f0`, no en un par `$f0`/`$f1`. El conjunto de registros preservados por las llamadas también permanece igual, en el sentido de que se guardan los registros de doble precisión de número par.

<!-- Bloque 0126, invoke.texi 28996–29287 -->

Se admiten dos variantes adicionales de la ABI o32 para permitir la transición de registros de 32 a 64 bits: FPXX (`-mfpxx`) y FP64A (`-mfp64` `-mno-odd-spreg`). La extensión FPXX exige que todo el código se ejecute correctamente tanto con registros de 32 como de 64 bits. El código puede enlazarse con FP32 o FP64, pero no con ambos. FP64A es similar a FP64, pero prohíbe el uso de registros de precisión simple de número impar. Puede utilizarse conjuntamente con el modo `FRE` de las FPU de procesadores MIPS32R5 y permite que código FP32 y FP64A se enlace y ejecute en el mismo proceso sin cambiar los modos de FPU.

<!-- @opindex mabicalls -->

<!-- @opindex mno-abicalls -->

### -mabicalls

### -mno-abicalls

Genera (o no) código adecuado para objetos dinámicos al estilo SVR4. `-mabicalls` es el valor predeterminado para sistemas basados en SVR4.

<!-- @opindex mshared -->

<!-- @opindex mno-shared -->

### -mshared

### -mno-shared

Genera (o no) código totalmente independiente de posición que, por tanto, puede enlazarse en bibliotecas compartidas. Solo afecta a `-mabicalls`.

Tradicionalmente todo el código `-mabicalls` ha sido independiente de posición, con independencia de opciones como `-fPIC` y `-fpic`. Sin embargo, como extensión, la cadena de herramientas GNU permite a los ejecutables utilizar accesos absolutos para símbolos de enlace local. También puede utilizar secuencias de inicialización de GP más cortas y generar llamadas directas a funciones definidas localmente. Este modo se selecciona mediante `-mno-shared`.

`-mno-shared` depende de binutils 2.16 o superior y genera objetos que solo pueden enlazarse mediante el enlazador GNU. Sin embargo, la opción no afecta a la ABI del ejecutable final, solo a la ABI de los objetos reubicables. Utilizar `-mno-shared` generalmente hace que los ejecutables sean más pequeños y rápidos.

`-mshared` es el valor predeterminado.

<!-- @opindex mplt -->

<!-- @opindex mno-plt -->

### -mplt

### -mno-plt

Presupone (o no) que los enlazadores estático y dinámico admiten PLT y reubicaciones de copia. Solo afecta a `-mno-shared -mabicalls`. Para la ABI n64, no tiene efecto sin `-msym32`.

Se puede establecer `-mplt` como valor predeterminado configurando GCC con `--with-mips-plt`. En otro caso, el valor predeterminado es `-mno-plt`.

<!-- @opindex mxgot -->

<!-- @opindex mno-xgot -->

### -mxgot

### -mno-xgot

Levanta (o no) las restricciones habituales del tamaño de la tabla global de desplazamientos.

Normalmente GCC utiliza una sola instrucción para cargar valores de GOT. Aunque es relativamente eficiente, solo funciona si GOT es menor de unos 64k. Una tabla mayor hace que el enlazador informe de un error como:

<!-- @cindex relocation truncated to fit (MIPS) -->

<!-- @smallexample -->

~~~text
relocation truncated to fit: R_MIPS_GOT16 foobar
~~~

<!-- @end smallexample -->

Si sucede, conviene recompilar el código con `-mxgot`. Funciona con GOT muy grandes, aunque el código es menos eficiente, ya que necesita tres instrucciones para obtener el valor de un símbolo global.

Cabe señalar que algunos enlazadores pueden crear varias GOT. Con uno de ellos solo debería necesitar `-mxgot` cuando un único archivo objeto accede a más de 64k de entradas GOT. Muy pocos lo hacen.

Estas opciones no tienen efecto salvo que GCC genere código independiente de posición.

<!-- @opindex mgp32 -->

### -mgp32

Presupone que los registros de propósito general tienen 32 bits de anchura.

<!-- @opindex mgp64 -->

### -mgp64

Presupone que los registros de propósito general tienen 64 bits de anchura.

<!-- @opindex mfp32 -->

### -mfp32

Presupone que los registros de coma flotante tienen 32 bits de anchura.

<!-- @opindex mfp64 -->

### -mfp64

Presupone que los registros de coma flotante tienen 64 bits de anchura.

<!-- @opindex mfpxx -->

### -mfpxx

No presupone la anchura de los registros de coma flotante.

<!-- @opindex mhard-float -->

### -mhard-float

Utiliza instrucciones del coprocesador de coma flotante.

<!-- @opindex msoft-float -->

### -msoft-float

No utiliza instrucciones del coprocesador de coma flotante. En su lugar implementa los cálculos de coma flotante mediante llamadas a biblioteca.

<!-- @opindex mno-float -->

### -mno-float

Equivale a `-msoft-float`, pero afirma además que el programa compilado no realiza ninguna operación de coma flotante. Actualmente solo se admite en algunas configuraciones MIPS bare-metal, donde puede seleccionar un conjunto especial de bibliotecas que carecen de todo soporte de coma flotante (incluidos, por ejemplo, los formatos de coma flotante de `printf`). Si el código compilado con `-mno-float` contiene accidentalmente operaciones de coma flotante, es probable que sufra un fallo en tiempo de enlace o de ejecución.

<!-- @opindex msingle-float -->

### -msingle-float

Presupone que el coprocesador de coma flotante solo admite operaciones de precisión simple.

<!-- @opindex mdouble-float -->

### -mdouble-float

Presupone que el coprocesador de coma flotante admite operaciones de doble precisión. Es el valor predeterminado.

<!-- @opindex modd-spreg -->

<!-- @opindex mno-odd-spreg -->

### -modd-spreg

### -mno-odd-spreg

Habilita el uso de registros de coma flotante de precisión simple de número impar para la ABI o32. Es el valor predeterminado para procesadores que se sabe que admiten estos registros. Al utilizar la ABI o32 FPXX, se establece `-mno-odd-spreg` por defecto.

<!-- @opindex mabs=2008 -->

<!-- @opindex mabs=legacy -->

### -mabs=2008

### -mabs=legacy

Estas opciones controlan el tratamiento de los datos especiales de coma flotante IEEE 754 que no son números (NaN) mediante las instrucciones máquina `abs.fmt` y `neg.fmt`.

Por defecto, o cuando se utiliza `-mabs=legacy`, se selecciona el tratamiento heredado. En este caso estas instrucciones se consideran aritméticas y se evitan donde se requiere un funcionamiento correcto y el operando de entrada podría ser NaN. En su lugar se utiliza una secuencia más larga de instrucciones que manipulan manualmente el bit de signo del dato de coma flotante, salvo que también se haya especificado `-ffinite-math-only`.

`-mabs=2008` selecciona el tratamiento IEEE 754-2008. En este caso las instrucciones se consideran no aritméticas y, por tanto, funcionan correctamente en todos los casos, incluido en particular aquel en que el operando de entrada es NaN. Por ello se utilizan siempre para las operaciones respectivas.

<!-- @opindex mnan=2008 -->

<!-- @opindex mnan=legacy -->

### -mnan=2008

### -mnan=legacy

Estas opciones controlan la codificación de los datos especiales de coma flotante IEEE 754 que no son números (NaN).

`-mnan=legacy` selecciona la codificación heredada. En este caso los NaN silenciosos (qNaN) se indican mediante el primer bit del campo de significando final a 0, mientras que los NaN señalizadores (sNaN) se indican mediante ese bit a 1.

`-mnan=2008` selecciona la codificación IEEE 754-2008. En este caso los qNaN se indican mediante el primer bit del campo de significando final a 1, mientras que los sNaN se indican mediante ese bit a 0.

El valor predeterminado es `-mnan=legacy` salvo que GCC se haya configurado con `--with-nan=2008`.

<!-- @opindex mllsc -->

<!-- @opindex mno-llsc -->

### -mllsc

### -mno-llsc

Utiliza (o no) las instrucciones `ll`, `sc` y `sync` para implementar funciones incorporadas de memoria atómica. Cuando no se especifica ninguna de las dos opciones, GCC utiliza las instrucciones si la arquitectura objetivo las admite.

`-mllsc` es útil si el entorno de ejecución puede emular las instrucciones, y `-mno-llsc` puede ser útil al compilar para ISA no estándar. Se puede establecer cualquiera de las dos opciones como predeterminada configurando GCC con `--with-llsc` y `--without-llsc`, respectivamente. `--with-llsc` es el valor predeterminado de algunas configuraciones; véase la documentación de instalación.

<!-- @opindex mdsp -->

<!-- @opindex mno-dsp -->

### -mdsp

### -mno-dsp

Utiliza (o no) la revisión 1 de MIPS DSP ASE. Véase «Funciones incorporadas MIPS DSP». Define la macro de preprocesador `__mips_dsp`. También define `__mips_dsp_rev` como 1.

<!-- @opindex mdspr2 -->

<!-- @opindex mno-dspr2 -->

### -mdspr2

### -mno-dspr2

Utiliza (o no) la revisión 2 de MIPS DSP ASE. Véase «Funciones incorporadas MIPS DSP». Define las macros de preprocesador `__mips_dsp` y `__mips_dspr2`. También define `__mips_dsp_rev` como 2.

<!-- @opindex msmartmips -->

<!-- @opindex mno-smartmips -->

### -msmartmips

### -mno-smartmips

Utiliza (o no) MIPS SmartMIPS ASE.

<!-- @opindex mpaired-single -->

<!-- @opindex mno-paired-single -->

### -mpaired-single

### -mno-paired-single

Utiliza (o no) instrucciones de coma flotante de precisión simple emparejada. Véase «Soporte MIPS Paired-Single». Requiere que esté habilitado el soporte hardware de coma flotante.

<!-- @opindex mdmx -->

<!-- @opindex mno-mdmx -->

### -mdmx

### -mno-mdmx

Utiliza (o no) instrucciones MIPS Digital Media Extension. Solo puede utilizarse al generar código de 64 bits y requiere que esté habilitado el soporte hardware de coma flotante.

<!-- @opindex mips3d -->

<!-- @opindex mno-mips3d -->

### -mips3d

### -mno-mips3d

Utiliza (o no) MIPS-3D ASE. Véase «Funciones incorporadas MIPS-3D». La opción `-mips3d` implica `-mpaired-single`.

<!-- @opindex mmicromips -->

<!-- @opindex mno-mmicromips -->

### -mmicromips

### -mno-micromips

Genera (o no) código microMIPS.

La generación de código microMIPS también puede controlarse por función mediante los atributos `micromips` y `nomicromips`. Véase «Atributos MIPS» para más información.

<!-- @opindex mmt -->

<!-- @opindex mno-mt -->

### -mmt

### -mno-mt

Utiliza (o no) instrucciones MT Multithreading.

<!-- @opindex mmcu -->

<!-- @opindex mno-mcu -->

### -mmcu

### -mno-mcu

Utiliza (o no) instrucciones MIPS MCU ASE.

<!-- @opindex meva -->

<!-- @opindex mno-eva -->

### -meva

### -mno-eva

Utiliza (o no) instrucciones MIPS Enhanced Virtual Addressing.

<!-- @opindex mvirt -->

<!-- @opindex mno-virt -->

### -mvirt

### -mno-virt

Utiliza (o no) instrucciones MIPS Virtualization (VZ).

<!-- @opindex mxpa -->

<!-- @opindex mno-xpa -->

### -mxpa

### -mno-xpa

Utiliza (o no) instrucciones MIPS eXtended Physical Address (XPA).

<!-- @opindex mcrc -->

<!-- @opindex mno-crc -->


<!-- Bloque 0127, invoke.texi 29288–29540 -->

### -mcrc

### -mno-crc

Utiliza (o no) las instrucciones MIPS de comprobación de redundancia cíclica (CRC).


<!-- @opindex mginv -->

<!-- @opindex mno-ginv -->

### -mginv

### -mno-ginv

Utiliza (o no) las instrucciones MIPS de invalidación global (GINV).


<!-- @opindex mmsa -->

<!-- @opindex mno-msa -->

### -mmsa

### -mno-msa

Utiliza (o no) las instrucciones de la extensión MIPS MSA.


<!-- @opindex mloongson-mmi -->

<!-- @opindex mno-loongson-mmi -->

### -mloongson-mmi

### -mno-loongson-mmi

Utiliza (o no) las instrucciones de extensiones multimedia MIPS Loongson (MMI).


<!-- @opindex mloongson-ext -->

<!-- @opindex mno-loongson-ext -->

### -mloongson-ext

### -mno-loongson-ext

Utiliza (o no) las instrucciones MIPS Loongson EXTensions (EXT).


<!-- @opindex mloongson-ext2 -->

<!-- @opindex mno-loongson-ext2 -->

### -mloongson-ext2

### -mno-loongson-ext2

Utiliza (o no) las instrucciones MIPS Loongson EXTensions r2 (EXT2).


<!-- @opindex mlong64 -->

### -mlong64

Fuerza que los tipos `long` tengan 64 bits de anchura. Véase `-mlong32` para una explicación del valor predeterminado y de cómo se determina el tamaño de los punteros.


<!-- @opindex mlong32 -->

### -mlong32

Fuerza que los tipos `long`, `int` y los tipos de puntero tengan 32 bits de anchura.

El tamaño predeterminado de los `int`, `long` y punteros depende de la ABI. Todas las ABI admitidas utilizan `int` de 32 bits. La ABI n64 utiliza `long` de 64 bits, al igual que la EABI de 64 bits; las demás utilizan `long` de 32 bits. Los punteros tienen el mismo tamaño que los `long` o que los registros enteros, el que sea menor.


<!-- @opindex msym32 -->

<!-- @opindex mno-sym32 -->

### -msym32

### -mno-sym32

Supone (o no) que todos los símbolos tienen valores de 32 bits, independientemente de la ABI seleccionada. Esta opción es útil en combinación con `-mabi=64` y `-mno-abicalls` porque permite que GCC genere referencias más cortas y rápidas a direcciones simbólicas.


<!-- @opindex G -->

### -G num

Coloca las definiciones de datos visibles externamente en una sección de datos pequeños si dichos datos no superan *num* bytes. GCC puede entonces generar accesos más eficientes a los datos; véase `-mgpopt` para más detalles.

La opción `-G` predeterminada depende de la configuración.


<!-- @opindex mlocal-sdata -->

<!-- @opindex mno-local-sdata -->

### -mlocal-sdata

### -mno-local-sdata

Extiende (o no) el comportamiento de `-G` también a los datos locales, como las variables estáticas de C. `-mlocal-sdata` es el valor predeterminado para todas las configuraciones.

Si el enlazador informa de que una aplicación utiliza demasiados datos pequeños, puede intentar reconstruir las partes menos críticas para el rendimiento con `-mno-local-sdata`. También pueden compilarse bibliotecas grandes con `-mno-local-sdata`, de modo que dejen más espacio para el programa principal.


<!-- @opindex mextern-sdata -->

<!-- @opindex mno-extern-sdata -->

### -mextern-sdata

### -mno-extern-sdata

Supone (o no) que los datos definidos externamente se encuentran en una sección de datos pequeños si su tamaño está dentro del límite de `-G`. `-mextern-sdata` es el valor predeterminado para todas las configuraciones.

Si se compila un módulo *Mod* con `-mextern-sdata -G num -mgpopt` y *Mod* hace referencia a una variable *Var* que no supera *num* bytes, hay que asegurarse de que *Var* se coloque en una sección de datos pequeños. Si *Var* está definida en otro módulo, se debe compilar dicho módulo con un valor de `-G` suficientemente alto o adjuntar un atributo `section` a la definición de *Var*. Si *Var* es un símbolo común, debe enlazar la aplicación con un valor de `-G` suficientemente alto.

La forma más sencilla de satisfacer estas restricciones consiste en compilar y enlazar todos los módulos con la misma opción `-G`. Sin embargo, puede querer construir una biblioteca que admita distintos límites de datos pequeños. Para ello, compílese la biblioteca con el valor de `-G` más alto admitido y utilícese además `-mno-extern-sdata` para impedir que la biblioteca haga suposiciones sobre los datos definidos externamente.


<!-- @opindex mgpopt -->

<!-- @opindex mno-gpopt -->

### -mgpopt

### -mno-gpopt

Utiliza (o no) accesos relativos a GP para símbolos que se sabe que están en una sección de datos pequeños; véanse `-G`, `-mlocal-sdata` y `-mextern-sdata`. `-mgpopt` es el valor predeterminado para todas las configuraciones.

`-mno-gpopt` es útil cuando el registro `$gp` puede no contener el valor de `_gp`. Por ejemplo, si el código forma parte de una biblioteca que podría utilizarse en un monitor de arranque, los programas que llaman a rutinas del monitor de arranque pasan un valor desconocido en `$gp`. (En tales situaciones, el propio monitor de arranque se compila normalmente con `-G0`).

`-mno-gpopt` implica `-mno-local-sdata` y `-mno-extern-sdata`.


<!-- @opindex membedded-data -->

<!-- @opindex mno-embedded-data -->

### -membedded-data

### -mno-embedded-data

Asigna las variables primero a la sección de datos de solo lectura si es posible, después a la sección de datos pequeños si es posible y, en caso contrario, a la sección de datos. Esto produce código ligeramente más lento que el predeterminado, pero reduce la cantidad de RAM necesaria durante la ejecución, por lo que puede ser preferible para algunos sistemas empotrados.


<!-- @opindex muninit-const-in-rodata -->

<!-- @opindex mno-uninit-const-in-rodata -->

### -muninit-const-in-rodata

### -mno-uninit-const-in-rodata

Coloca las variables `const` no inicializadas en la sección de datos de solo lectura. Esta opción solo tiene sentido junto con `-membedded-data`.


<!-- @opindex mcode-readable -->

<!-- @opindex mno-data-in-code -->

<!-- @opindex mcode-xonly -->

### -mcode-readable=setting

Especifica si GCC puede generar código que lea de secciones ejecutables. Hay tres configuraciones posibles:

#### -mcode-readable=yes

Las instrucciones pueden acceder libremente a secciones ejecutables. Es la configuración predeterminada.

#### -mcode-readable=pcrel

Las instrucciones de carga MIPS16 relativas al PC pueden acceder a secciones ejecutables, pero las demás instrucciones no deben hacerlo. Esta opción es útil en procesadores 4KSc y 4KSd cuando los TLB de código tienen activado el bit Read Inhibit. También es útil en procesadores que pueden configurarse con una interfaz SRAM doble de instrucciones/datos y que, como el M4K, redirigen automáticamente las cargas relativas al PC a la RAM de instrucciones.

#### -mcode-readable=no

Las instrucciones no deben acceder a secciones ejecutables. Esta opción puede ser útil en objetivos configurados con una interfaz SRAM doble de instrucciones/datos pero que, a diferencia del M4K, no redirigen automáticamente las cargas relativas al PC a la RAM de instrucciones.

En objetivos SDE, `-mcode-data-in-code` está disponible como alias tradicional de `-mcode-readable=no`, y `-mcode-xonly` de `-mcode-readable=pcrel`.


<!-- @opindex msplit-addresses -->

<!-- @opindex mno-split-addresses -->

### -msplit-addresses

### -mno-split-addresses

Habilita (o deshabilita) el uso de los operadores de reubicación del ensamblador `%hi()` y `%lo()`. Esta opción ha sido sustituida por `-mexplicit-relocs`, pero se conserva por compatibilidad hacia atrás.


<!-- @opindex mexplicit-relocs -->

<!-- @opindex mno-explicit-relocs -->

### -mexplicit-relocs=none

### -mexplicit-relocs=base

### -mexplicit-relocs=pcrel

### -mexplicit-relocs

### -mno-explicit-relocs

Estas opciones controlan si se utilizan reubicaciones explícitas (como `%gp_rel`). El valor predeterminado depende de la versión de GAS utilizada cuando se construyó el propio GCC.

El soporte de reubicaciones explícitas `base` se introdujo en GAS en 2001. El soporte de reubicaciones explícitas `pcrel` se introdujo en GAS en 2014, y admite `%pcrel_hi` y `%pcrel_lo`.


<!-- @opindex mcheck-zero-division -->

<!-- @opindex mno-check-zero-division -->

### -mcheck-zero-division

### -mno-check-zero-division

Genera (o no) una trampa en las divisiones enteras por cero.

El valor predeterminado es `-mcheck-zero-division`.


<!-- @opindex mdivide-traps -->

<!-- @opindex mdivide-breaks -->

### -mdivide-traps

### -mdivide-breaks

Los sistemas MIPS comprueban la división por cero generando una trampa condicional o una instrucción break. El uso de trampas produce código más pequeño, pero solo se admite en MIPS II y posteriores. Además, algunas versiones del kernel Linux tienen un error que impide que la trampa genere la señal correcta (`SIGFPE`). Utilícese `-mdivide-traps` para permitir trampas condicionales en arquitecturas que las admiten y `-mdivide-breaks` para forzar el uso de instrucciones break.

El valor predeterminado suele ser `-mdivide-traps`, pero puede modificarse al configurar GCC mediante `--with-divide=breaks`. Las comprobaciones de división por cero pueden deshabilitarse completamente con `-mno-check-zero-division`.


<!-- @opindex mload-store-pairs -->

<!-- @opindex mno-load-store-pairs -->

### -mload-store-pairs

### -mno-load-store-pairs

Habilita (o deshabilita) una optimización que empareja instrucciones consecutivas de carga o almacenamiento para permitir la agrupación de cargas/almacenamientos (load/store bonding). Esta opción está habilitada de forma predeterminada, pero solo surte efecto cuando se sabe que la arquitectura seleccionada admite dicha agrupación.


<!-- @opindex mstrict-align -->

<!-- @opindex mno-strict-align -->

<!-- @opindex munaligned-access -->

<!-- @opindex mno-unaligned-access -->

### -mstrict-align

### -mno-strict-align

### -munaligned-access

### -mno-unaligned-access

Deshabilita (o habilita) el acceso directo no alineado para MIPS Release 6. MIPSr6 requiere soporte para cargas/almacenamientos no alineados, mediante hardware o mediante trampas y emulación. En el segundo caso, el kernel del sistema operativo puede necesitar `-mstrict-align`. Las opciones `-munaligned-access` y `-mno-unaligned-access` están obsoletas y solo se proporcionan por compatibilidad hacia atrás.


<!-- @opindex mmemcpy -->

<!-- @opindex mno-memcpy -->

### -mmemcpy

### -mno-memcpy

Fuerza (o no) el uso de `memcpy` para movimientos de bloques no triviales. El valor predeterminado es `-mno-memcpy`, que permite a GCC expandir en línea la mayoría de las copias de tamaño constante.

<!-- @opindex mlong-calls -->

<!-- @opindex mno-long-calls -->

<!-- Bloque 0128, invoke.texi 29541–29799 -->

### -mlong-calls

### -mno-long-calls

Deshabilita (o no) el uso de la instrucción `jal`. Llamar a funciones utilizando `jal` es más eficiente, pero requiere que la función llamante y la llamada estén en el mismo segmento de 256 megabytes.

Esta opción no tiene efecto sobre el código abicalls. El valor predeterminado es `-mno-long-calls`.


<!-- @opindex mmad -->

<!-- @opindex mno-mad -->

### -mmad

### -mno-mad

Habilita (o deshabilita) el uso de las instrucciones `mad`, `madu` y `mul`, tal como las proporciona la ISA R4650.


<!-- @opindex mimadd -->

<!-- @opindex mno-imadd -->

### -mimadd

### -mno-imadd

Habilita (o deshabilita) el uso de las instrucciones enteras `madd` y `msub`. El valor predeterminado es `-mimadd` en arquitecturas que admiten `madd` y `msub`, excepto en la arquitectura 74k, donde se observó que generaba código más lento.


<!-- @opindex mfused-madd -->

<!-- @opindex mno-fused-madd -->

### -mfused-madd

### -mno-fused-madd

Habilita (o deshabilita) el uso de las instrucciones de multiplicación y acumulación en coma flotante, cuando están disponibles. El valor predeterminado es `-mfused-madd`.

En la CPU R8000, cuando se utilizan instrucciones de multiplicación y acumulación, el producto intermedio se calcula con precisión infinita y no está sujeto al bit Flush to Zero de FCSR. Esto puede ser indeseable en determinadas circunstancias. En otros procesadores, el resultado es numéricamente idéntico al del cálculo equivalente mediante instrucciones separadas de multiplicación, suma, resta y negación.


<!-- @opindex nocpp -->

### -nocpp

Indica al ensamblador MIPS que no ejecute su preprocesador sobre los archivos de ensamblador del usuario (con sufijo `.s`) al ensamblarlos.


<!-- @opindex mfix-24k -->

<!-- @opindex mno-fix-24k -->

### -mfix-24k

### -mno-fix-24k

Aplica una solución alternativa para la errata 24K E48 (pérdida de datos en almacenamientos durante la recarga). Las soluciones alternativas las implementa el ensamblador, no GCC.


<!-- @opindex mfix-r4000 -->

<!-- @opindex mno-fix-r4000 -->

### -mfix-r4000

### -mno-fix-r4000

Aplica soluciones alternativas para ciertas erratas de la CPU R4000:

- Un desplazamiento de palabra doble o variable puede dar un resultado incorrecto si se ejecuta inmediatamente después de iniciar una división entera.
- Un desplazamiento de palabra doble o variable puede dar un resultado incorrecto si se ejecuta mientras está en curso una multiplicación entera.
- Una división entera puede dar un resultado incorrecto si se inicia en una ranura de retardo de una bifurcación tomada o un salto.


<!-- @opindex mfix-r4400 -->

<!-- @opindex mno-fix-r4400 -->

### -mfix-r4400

### -mno-fix-r4400

Aplica soluciones alternativas para ciertas erratas de la CPU R4400:

- Un desplazamiento de palabra doble o variable puede dar un resultado incorrecto si se ejecuta inmediatamente después de iniciar una división entera.


<!-- @opindex mfix-r10000 -->

<!-- @opindex mno-fix-r10000 -->

### -mfix-r10000

### -mno-fix-r10000

Aplica soluciones alternativas para ciertas erratas del R10000:

- Las secuencias `ll`/`sc` pueden no comportarse atómicamente en revisiones anteriores a 3.0. Pueden producir un interbloqueo en revisiones 2.6 y anteriores.

Esta opción solo puede utilizarse si la arquitectura objetivo admite instrucciones branch-likely. `-mfix-r10000` es el valor predeterminado cuando se utiliza `-march=r10000`; en caso contrario, el valor predeterminado es `-mno-fix-r10000`.


<!-- @opindex mfix-r5900 -->

<!-- @opindex mno-fix-r5900 -->

### -mfix-r5900

### -mno-fix-r5900

No intenta planificar la instrucción precedente en la ranura de retardo de una instrucción de bifurcación situada al final de un bucle corto de seis instrucciones o menos; en su lugar, planifica siempre una instrucción `nop` en dicha ranura. En determinadas condiciones, el error de bucles cortos hace que estos se ejecuten solo una o dos veces, debido a un error de hardware del chip R5900. La solución alternativa la implementa el ensamblador, no GCC.


<!-- @opindex mfix-rm7000 -->

<!-- @opindex mno-fix-rm7000 -->

### -mfix-rm7000

### -mno-fix-rm7000

Aplica soluciones alternativas para las erratas `dmult`/`dmultu` del RM7000. Las soluciones alternativas las implementa el ensamblador, no GCC.


<!-- @opindex mfix-vr4120 -->

<!-- @opindex mno-fix-vr4120 -->

### -mfix-vr4120

### -mno-fix-vr4120

Aplica soluciones alternativas para ciertas erratas del VR4120:

- `dmultu` no siempre produce el resultado correcto.
- `div` y `ddiv` no siempre producen el resultado correcto si uno de los operandos es negativo.

Las soluciones alternativas para las erratas de división dependen de funciones especiales en `libgcc.a`. Actualmente, solo las proporcionan las configuraciones `mips64vr*-elf`.

Otras erratas del VR4120 requieren insertar un NOP entre determinados pares de instrucciones. Estas erratas las trata el ensamblador, no el propio GCC.


<!-- @opindex mfix-vr4130 -->

<!-- @opindex mno-fix-vr4130 -->

### -mfix-vr4130

### -mno-fix-vr4130

Aplica soluciones alternativas para las erratas `mflo`/`mfhi` del VR4130. Las soluciones alternativas las implementa el ensamblador, no GCC, aunque GCC evita utilizar `mflo` y `mfhi` si están disponibles en su lugar las instrucciones `macc`, `macchi`, `dmacc` y `dmacchi` del VR4130.


<!-- @opindex mfix-sb1 -->

<!-- @opindex mno-fix-sb1 -->

### -mfix-sb1

### -mno-fix-sb1

Aplica soluciones alternativas para ciertas erratas del núcleo de CPU SB-1. (Esta opción actualmente aplica soluciones alternativas para las erratas de coma flotante «F1» y «F2» de la revisión 2 del SB-1).


<!-- @opindex mfix4300 -->

<!-- @opindex mno-fix4300 -->

### -mfix4300

### -mno-fix4300

Aplica una solución alternativa para un error de las primeras versiones del silicio VR4300 que hace que las multiplicaciones con ciertos operandos corrompan las multiplicaciones inmediatamente posteriores.


<!-- @opindex mr10k-cache-barrier -->

### -mr10k-cache-barrier=setting

Especifica si GCC debe insertar barreras de caché para evitar los efectos secundarios de la especulación en procesadores R10K.

Al igual que muchos procesadores, el R10K intenta predecir el resultado de una bifurcación condicional y ejecuta especulativamente instrucciones de la bifurcación «tomada». Posteriormente aborta estas instrucciones si el resultado predicho es incorrecto. Sin embargo, en el R10K incluso las instrucciones abortadas pueden tener efectos secundarios.

Este problema solo afecta a los almacenamientos del kernel y, según el sistema, a las cargas del kernel. Por ejemplo, un almacenamiento ejecutado especulativamente puede cargar la memoria objetivo en la caché y marcar la línea de caché como sucia, incluso si el propio almacenamiento se aborta posteriormente. Si una operación DMA escribe en la misma zona de memoria antes de que se vacíe la línea «sucia», los datos de la caché sobrescriben los datos escritos por DMA. Véase el manual del procesador R10K para una descripción completa, incluidos otros problemas potenciales.

Una solución alternativa consiste en insertar instrucciones de barrera de caché antes de cada acceso a memoria que pueda ejecutarse especulativamente y que pueda tener efectos secundarios incluso si se aborta. `-mr10k-cache-barrier=setting` controla la implementación de esta solución alternativa en GCC. Supone que los accesos abortados a cualquier byte de las siguientes regiones no tienen efectos secundarios:

1. La memoria ocupada por el marco de pila de la función actual.
2. La memoria ocupada por un argumento entrante en la pila.
3. La memoria ocupada por un objeto con dirección constante en tiempo de enlace.

Es responsabilidad del kernel garantizar que los accesos especulativos a estas regiones sean efectivamente seguros.

Si el programa de entrada contiene una declaración de función como:

```c
void foo (void);
```

entonces la implementación de `foo` debe permitir que `j foo` y `jal foo` se ejecuten especulativamente. GCC respeta esta restricción para las funciones que compila él mismo. Espera que las funciones no compiladas por GCC (como el código ensamblador escrito a mano) hagan lo mismo.

La opción tiene tres formas:

#### -mr10k-cache-barrier=load-store

Inserta una barrera de caché antes de una carga o almacenamiento que pueda ejecutarse especulativamente y que pueda tener efectos secundarios incluso si se aborta.

#### -mr10k-cache-barrier=store

Inserta una barrera de caché antes de un almacenamiento que pueda ejecutarse especulativamente y que pueda tener efectos secundarios incluso si se aborta.

#### -mr10k-cache-barrier=none

Deshabilita la inserción de barreras de caché. Es la configuración predeterminada.


<!-- @opindex mflush-func -->

<!-- @opindex mno-flush-func -->

### -mflush-func=func

### -mno-flush-func

Especifica la función que debe llamarse para vaciar las cachés I y D, o que no debe llamarse ninguna función de este tipo. Si se llama, la función debe recibir los mismos argumentos que la habitual `_flush_func`: la dirección del intervalo de memoria para el que se vacía la caché, el tamaño del intervalo de memoria y el número 3 (para vaciar ambas cachés). El valor predeterminado depende del objetivo para el que se configuró GCC, pero normalmente es `_flush_func` o `__cpu_flush`.


<!-- @opindex mbranch-cost -->

### -mbranch-cost=num

Establece el coste de las bifurcaciones en aproximadamente *num* instrucciones «simples». Este coste es solo una heurística y no se garantiza que produzca resultados coherentes entre versiones. Un coste cero selecciona redundantemente el valor predeterminado, basado en la configuración de `-mtune`.


<!-- @opindex mbranch-likely -->

<!-- @opindex mno-branch-likely -->

### -mbranch-likely

### -mno-branch-likely

Habilita o deshabilita el uso de instrucciones Branch Likely, independientemente del valor predeterminado de la arquitectura seleccionada. De forma predeterminada, pueden generarse instrucciones Branch Likely si la arquitectura seleccionada las admite. Una excepción son las arquitecturas MIPS32 y MIPS64 y los procesadores que las implementan; en ellas no se generan de forma predeterminada instrucciones Branch Likely porque las arquitecturas MIPS32 y MIPS64 desaconsejan expresamente su uso.

<!-- @opindex mcompact-branches=never -->

<!-- @opindex mcompact-branches=optimal -->

<!-- @opindex mcompact-branches=always -->



<!-- Bloque 0129, invoke.texi 29800–30082 -->

### -mcompact-branches=never


### -mcompact-branches=optimal


### -mcompact-branches=always

Estas opciones controlan qué forma de bifurcación se genera. El valor predeterminado es `-mcompact-branches=optimal`.

`-mcompact-branches=never` garantiza que nunca se generen instrucciones de bifurcación compactas.

`-mcompact-branches=always` garantiza que se genere una instrucción de bifurcación compacta si está disponible a partir de MIPS Release 6. Si no está disponible (o antes de R6), se utiliza en su lugar una forma de bifurcación con ranura de retardo.

Si se utiliza para objetivos MIPS16/microMIPS, actualmente se ignora. El comportamiento para MIPS16/microMIPS puede cambiar en el futuro, puesto que disponen de algunas instrucciones de bifurcación compactas.

`-mcompact-branches=optimal` hace que se utilice una bifurcación con ranura de retardo si está disponible en la ISA actual y se consigue rellenar dicha ranura. Si no se rellena, se elige una bifurcación compacta si está disponible.


<!-- @opindex mfp-exceptions -->

<!-- @opindex mno-fp-exceptions -->

### -mfp-exceptions


### -mno-fp-exceptions

Especifica si están habilitadas las excepciones de coma flotante (FP). Esto afecta a cómo se planifican las instrucciones FP en algunos procesadores. De forma predeterminada están habilitadas.

Por ejemplo, en el SB-1, si las excepciones FP están deshabilitadas y se emite código de 64 bits, pueden utilizarse ambas canalizaciones FP. De lo contrario, solo puede utilizarse una.


<!-- @opindex mvr4130-align -->

### -mvr4130-align


### -mno-vr4130-align

La canalización del VR4130 es superescalar de dos vías, pero solo puede emitir dos instrucciones juntas si la primera está alineada a 8 bytes. Cuando se habilita esta opción, GCC alinea los pares de instrucciones que considera que deben ejecutarse en paralelo.

Esta opción solo tiene efecto al optimizar para el VR4130. Normalmente acelera el código, a costa de aumentar su tamaño. Está habilitada de forma predeterminada en el nivel de optimización `-O3`.


<!-- @opindex msynci -->

<!-- @opindex mno-synci -->

### -msynci


### -mno-synci

Habilita (o deshabilita) la generación de instrucciones `synci` en las arquitecturas que las admiten. Las instrucciones `synci` (si están habilitadas) se generan al compilar `__builtin___clear_cache`.

El valor predeterminado es `-mno-synci`, pero puede modificarse configurando GCC con `--with-synci`.

Al compilar para sistemas monoprocesador, generalmente es seguro utilizar `synci`. Sin embargo, en muchos sistemas multinúcleo (SMP), no invalida las cachés de instrucciones de todos los núcleos y puede dar lugar a comportamiento indefinido.


<!-- @opindex mrelax-pic-calls -->

<!-- @opindex mno-relax-pic-calls -->

### -mrelax-pic-calls


### -mno-relax-pic-calls

Intenta convertir llamadas PIC, normalmente despachadas mediante el registro `$25`, en llamadas directas. Esto solo es posible si el enlazador puede resolver el destino en tiempo de enlace y si este se encuentra dentro del alcance de una llamada directa.

`-mrelax-pic-calls` es el valor predeterminado si GCC se configuró para utilizar un ensamblador y un enlazador que admiten la directiva de ensamblador `.reloc` y está activa `-mexplicit-relocs`. Con `-mno-explicit-relocs`, el ensamblador y el enlazador pueden efectuar esta optimización por sí solos, sin ayuda del compilador.


<!-- @opindex mmcount-ra-address -->

<!-- @opindex mno-mcount-ra-address -->

### -mmcount-ra-address


### -mno-mcount-ra-address

Emite (o no) código que permite a `_mcount` modificar la dirección de retorno de la función llamante. Cuando está habilitada, esta opción amplía la interfaz habitual de `_mcount` con un nuevo parámetro *ra-address*, de tipo `intptr_t *`, que se pasa en el registro `$12`. `_mcount` puede entonces modificar la dirección de retorno realizando ambas operaciones:

- Devolver la nueva dirección en el registro `$31`.
- Almacenar la nueva dirección en `*ra-address`, si *ra-address* no es nulo.

El valor predeterminado es `-mno-mcount-ra-address`.


<!-- @opindex mframe-header-opt -->

<!-- @opindex mno-frame-header-opt -->

### -mframe-header-opt


### -mno-frame-header-opt

Habilita (o deshabilita) la optimización de cabecera de marco en la ABI o32. Al utilizar la ABI o32, las funciones llamantes reservan 16 bytes en la pila para que la función llamada escriba los argumentos de registro. Cuando se habilita, esta optimización suprime la reserva de la cabecera del marco si puede determinarse que no se utiliza.

Esta optimización está desactivada de forma predeterminada en todos los niveles de optimización.


<!-- @opindex mlxc1-sxc1 -->

<!-- @opindex mno-lxc1-sxc1 -->

### -mlxc1-sxc1


### -mno-lxc1-sxc1

Cuando sea aplicable, habilita (o deshabilita) la generación de instrucciones `lwxc1`, `swxc1`, `ldxc1` y `sdxc1`. Habilitada de forma predeterminada.


<!-- @opindex mmadd4 -->

<!-- @opindex mno-madd4 -->

### -mmadd4


### -mno-madd4

Cuando sea aplicable, habilita (o deshabilita) la generación de instrucciones de cuatro operandos `madd.s`, `madd.d` y relacionadas. Habilitada de forma predeterminada.


<!-- @node MMIX Options -->

## Opciones de MMIX

Estas opciones están definidas para MMIX:


<!-- @cindex MMIX Options -->

<!-- @opindex mlibfuncs -->

<!-- @opindex mno-libfuncs -->

### -mlibfuncs


### -mno-libfuncs

Especifica que se están compilando funciones intrínsecas de biblioteca, pasando todos los valores en registros, independientemente de su tamaño.


<!-- @opindex mepsilon -->

<!-- @opindex mno-epsilon -->

### -mepsilon


### -mno-epsilon

Genera instrucciones de comparación en coma flotante que comparan con respecto al registro épsilon `rE`.


<!-- @opindex mabi=mmixware -->

<!-- @opindex mabi=gnu -->

### -mabi=mmixware


### -mabi=gnu

Genera código que pasa parámetros de función y valores de retorno que (en la función llamada) se ven como registros `$0` y siguientes, a diferencia de la ABI GNU, que utiliza registros globales `$231` y siguientes.


<!-- @opindex mzero-extend -->

<!-- @opindex mno-zero-extend -->

### -mzero-extend


### -mno-zero-extend

Al leer datos de memoria de tamaño inferior a 64 bits, utiliza (o no) de forma predeterminada instrucciones de carga con extensión por cero, en vez de extensión de signo.


<!-- @opindex mknuthdiv -->

<!-- @opindex mno-knuthdiv -->

### -mknuthdiv


### -mno-knuthdiv

Hace que el resto de una división tenga el mismo signo que el divisor. Con el valor predeterminado, `-mno-knuthdiv`, el signo del resto sigue el signo del dividendo. Ambos métodos son aritméticamente válidos; el segundo se utiliza casi exclusivamente.


<!-- @opindex mtoplevel-symbols -->

<!-- @opindex mno-toplevel-symbols -->

### -mtoplevel-symbols


### -mno-toplevel-symbols

Antepone (o no) `:` a todos los símbolos globales, de modo que el código ensamblador pueda utilizarse con la directiva de ensamblador `PREFIX`.


<!-- @opindex melf -->

### -melf

Genera un ejecutable en formato ELF, en lugar del formato predeterminado `mmo` utilizado por el simulador `mmix`.


<!-- @opindex mbranch-predict -->

<!-- @opindex mno-branch-predict -->

### -mbranch-predict


### -mno-branch-predict

Utiliza (o no) las instrucciones de bifurcación probable cuando la predicción estática de bifurcación indica una bifurcación probable.


<!-- @opindex mbase-addresses -->

<!-- @opindex mno-base-addresses -->

### -mbase-addresses


### -mno-base-addresses

Genera (o no) código que utiliza *direcciones base*. Utilizar una dirección base genera automáticamente una solicitud (gestionada por el ensamblador y el enlazador) para establecer una constante en un registro global. El registro se utiliza para una o más solicitudes de direcciones base en el intervalo de 0 a 255 respecto del valor contenido en el registro. Esto generalmente produce código corto y rápido, pero el número de elementos de datos diferentes que pueden direccionarse es limitado. Por ello, un programa que utilice muchos datos estáticos puede requerir `-mno-base-addresses`.


<!-- @opindex msingle-exit -->

<!-- @opindex mno-single-exit -->

### -msingle-exit


### -mno-single-exit

Fuerza (o no) que el código generado tenga un único punto de salida en cada función.


<!-- @opindex mset-data-start -->

### -mset-data-start=address

Al enlazar, establece el comienzo de la sección de datos en *address*.


<!-- @opindex mset-program-start -->

<!-- @opindex mno-set-program-start -->

### -mset-program-start=address


### -mno-set-program-start

Al enlazar, establece la dirección de inicio del programa en *address*. El valor predeterminado es 0x100, salvo que se utilice `-mno-set-program-start` para suprimir por completo esta opción.


<!-- @node MN10300 Options -->

## Opciones de MN10300

Estas opciones `-m` están definidas para las arquitecturas Matsushita MN10300:


<!-- @cindex MN10300 options -->

<!-- @opindex mmult-bug -->

<!-- @opindex mno-mult-bug -->

### -mmult-bug


### -mno-mult-bug

Cuando está habilitada, genera código para evitar errores de las instrucciones de multiplicación de los procesadores MN10300. Es el valor predeterminado.


<!-- @opindex mam33 -->

<!-- @opindex mno-am33 -->

### -mam33


### -mno-am33

Genera código utilizando características específicas del procesador AM33. El valor predeterminado es `-mno-am33`.


<!-- @opindex mam33-2 -->

<!-- @opindex mno-am33-2 -->

### -mam33-2


### -mno-am33-2

Genera código utilizando características específicas del procesador AM33/2.0. El valor predeterminado es `-mno-am33-2`.


<!-- @opindex mam34 -->

<!-- @opindex mno-am34 -->

### -mam34


### -mno-am34

Genera código utilizando características específicas del procesador AM34. El valor predeterminado es `-mno-am34`.


<!-- @opindex mtune -->

### -mtune=cpu-type

Utiliza las características temporales del tipo de CPU indicado al planificar instrucciones. Esto no cambia el tipo de procesador objetivo. El tipo de CPU debe ser uno de `mn10300`, `am33`, `am33-2` o `am34`.


<!-- @opindex mreturn-pointer-on-d0 -->

<!-- @opindex mno-return-pointer-on-d0 -->

### -mreturn-pointer-on-d0


### -mno-return-pointer-on-d0

Al generar una función que devuelve un puntero, devuelve el puntero tanto en `a0` como en `d0`. De lo contrario, el puntero solo se devuelve en `a0`, y los intentos de llamar a tales funciones sin un prototipo producen errores. Cabe señalar que esta opción está activada de forma predeterminada; utilícese `-mno-return-pointer-on-d0` para desactivarla.


<!-- @opindex mno-crt0 -->

### -mno-crt0

No enlaza el archivo objeto de inicialización del entorno de ejecución de C.

<!-- @opindex mrelax -->

<!-- Bloque 0130, invoke.texi 30083–30335 -->

### -mrelax

Indica al enlazador que debe efectuar una pasada de optimización de relajación para acortar bifurcaciones, llamadas y direcciones absolutas de memoria. Esta opción solo tiene efecto cuando se utiliza en la línea de órdenes del paso de enlace final.

Esta opción hace imposible la depuración simbólica.


<!-- @opindex mliw -->

<!-- @opindex mno-liw -->

### -mliw


### -mno-liw

Permite al compilador generar instrucciones de *palabra de instrucción larga* (Long Instruction Word) si el objetivo es `AM33` o posterior. Esta opción está habilitada de forma predeterminada. `-mliw` define la macro del preprocesador `__LIW__`; `-mno-liw` define la macro del preprocesador `__NO_LIW__`.


<!-- @opindex msetlb -->

<!-- @opindex mno-setlb -->

### -msetlb


### -mno-setlb

Permite al compilador generar las instrucciones *SETLB* y *Lcc* si el objetivo es `AM33` o posterior. Esta opción está habilitada de forma predeterminada. `-msetlb` define la macro del preprocesador `__SETLB__`; `-mno-setlb` define la macro del preprocesador `__NO_SETLB__`.


<!-- @node Moxie Options -->

## Opciones de Moxie



<!-- @cindex Moxie Options -->

<!-- @opindex meb -->

### -meb

Genera código big-endian. Es el valor predeterminado para las configuraciones `moxie-*-*`.


<!-- @opindex mel -->

### -mel

Genera código little-endian.


<!-- @opindex mmul.x -->

<!-- @opindex mno-mul.x -->

### -mmul.x


### -mno-mul.x

Genera instrucciones mul.x y umul.x. Esta opción está habilitada de forma predeterminada para las configuraciones `moxiebox-*-*`.


<!-- @opindex mno-crt0 -->

### -mno-crt0

No enlaza el archivo objeto de inicialización del entorno de ejecución de C.


<!-- @node MSP430 Options -->

## Opciones de MSP430

Estas opciones están definidas para MSP430:


<!-- @cindex MSP430 Options -->

<!-- @opindex masm-hex -->

<!-- @opindex mno-asm-hex -->

### -masm-hex

Fuerza que la salida de ensamblador utilice siempre constantes hexadecimales. Normalmente dichas constantes son decimales con signo, pero esta opción está disponible para fines de la batería de pruebas o estéticos, o ambos.


<!-- @opindex mmcu= -->

### -mmcu=name

Selecciona el MCU objetivo. Se utiliza para crear un símbolo del preprocesador de C basado en el nombre del MCU, convertido a mayúsculas y con `__` antepuesto y pospuesto. A su vez, el archivo de cabecera `msp430.h` utiliza este símbolo para seleccionar un archivo de cabecera suplementario específico del MCU.

La opción también establece la ISA que se utilizará. Si se sabe que el nombre del MCU solo admite la ISA 430, se selecciona esta; de lo contrario, se selecciona la ISA 430X. También puede utilizarse el nombre de MCU genérico `msp430` para seleccionar la ISA 430. De forma análoga, el nombre de MCU genérico `msp430x` selecciona la ISA 430X.

Además, se añade un script de enlazador específico del MCU a la línea de órdenes del enlazador. El nombre del script es el nombre del MCU con `.ld` añadido. Así, especificar `-mmcu=xxx` en la línea de órdenes de `gcc` define el símbolo del preprocesador de C `__XXX__` y hace que el enlazador busque un script llamado `xxx.ld`.

La ISA y la multiplicación por hardware admitidas por los distintos MCU están codificadas en GCC. Sin embargo, puede utilizarse un archivo externo `devices.csv` para ampliar el soporte de dispositivos más allá de los que están codificados.

GCC busca el archivo `devices.csv` utilizando los métodos siguientes en el orden de precedencia indicado, donde el primero prevalece sobre el segundo y este sobre el tercero.


#### Ruta de inclusión especificada con -I y -L

Se busca `devices.csv` en cada uno de los directorios especificados mediante rutas de inclusión y rutas de búsqueda de bibliotecas del enlazador.


#### Ruta especificada por la variable de entorno MSP430_GCC_INCLUDE_DIR

Defina el valor de la variable de entorno global `MSP430_GCC_INCLUDE_DIR` como la ruta completa al directorio que contiene `devices.csv`, y GCC buscará `devices.csv` en este directorio. Si encuentra `devices.csv`, también registra este directorio como ruta de inclusión y ruta de bibliotecas del enlazador. Por ello pueden utilizarse los archivos de cabecera y scripts de enlazador de este directorio sin especificar manualmente `-I` y `-L` en la línea de órdenes.


#### El directorio msp430-elf{,bare}/include/devices

Finalmente, GCC examina `msp430-elf{,bare}/include/devices` desde el directorio raíz de la cadena de herramientas. Este directorio no existe en una instalación predeterminada, pero si lo ha creado y ha copiado allí `devices.csv`, se leen los datos del MCU. Como antes, este directorio también se registra como ruta de inclusión y ruta de bibliotecas del enlazador.

Si ninguno de los métodos anteriores encuentra `devices.csv`, se utilizan los datos del MCU codificados en GCC.


<!-- @opindex mwarn-mcu -->

<!-- @opindex mno-warn-mcu -->

### -mwarn-mcu


### -mno-warn-mcu

Esta opción habilita o deshabilita las advertencias sobre conflictos entre el nombre del MCU especificado mediante `-mmcu` y la ISA establecida mediante `-mcpu` o el soporte de multiplicación por hardware establecido mediante `-mhwmult`, o ambos. También activa o desactiva las advertencias sobre nombres de MCU no reconocidos. Está activada de forma predeterminada.


<!-- @opindex msim -->

<!-- @opindex mno-sim -->

### -msim

Enlaza con las bibliotecas de ejecución y el script del enlazador del simulador. Sustituye cualquier script que seleccionaría la opción `-mmcu=`.


<!-- @opindex mlarge -->

### -mlarge

Utiliza direccionamiento de modelo grande (punteros de 20 bits, `size_t` de 20 bits).


<!-- @opindex msmall -->

### -msmall

Utiliza direccionamiento de modelo pequeño (punteros de 16 bits, `size_t` de 16 bits).


<!-- @opindex mrelax -->

<!-- @opindex mno-relax -->

### -mrelax

Esta opción se pasa al ensamblador y al enlazador y permite que el enlazador efectúe ciertas optimizaciones que no pueden realizarse hasta el enlace final.


<!-- @opindex mhwmult -->

### mhwmult=type

Describe el tipo de multiplicación por hardware admitida por el objetivo. Los valores aceptados para *type* son `none` para ausencia de multiplicación por hardware, `16bit` para la multiplicación original de solo 16 bits admitida por los primeros MCU, `32bit` para la multiplicación de 16/32 bits admitida por los MCU posteriores y `f5series` para la multiplicación de 16/32 bits admitida por los MCU de la serie F5. También puede darse un valor de `auto`. Esto indica a GCC que deduzca el soporte de multiplicación por hardware a partir del nombre del MCU proporcionado mediante `-mmcu`. Si no se especifica `-mmcu` o no se reconoce el nombre del MCU, se supone que no hay soporte de multiplicación por hardware. `auto` es la configuración predeterminada.

Las multiplicaciones por hardware normalmente se realizan llamando a una rutina de biblioteca. Esto ahorra espacio en el código generado. Sin embargo, al compilar con `-O3` o superior, el multiplicador por hardware se invoca en línea. Esto produce código más grande, pero más rápido.

Las rutinas de multiplicación por hardware deshabilitan las interrupciones mientras se ejecutan y restauran el estado anterior de interrupciones al finalizar. Esto permite utilizarlas de forma segura tanto dentro de manejadores de interrupciones como en código normal.


<!-- @opindex minrt -->

### -minrt

Habilita el uso de un entorno de ejecución mínimo sin soporte para inicializadores estáticos ni constructores. Está destinado a dispositivos con restricciones de memoria. El compilador incluye símbolos especiales en algunos objetos que indican al enlazador y al entorno de ejecución qué fragmentos de código son necesarios.


<!-- @opindex mtiny-printf -->

<!-- @opindex mno-tiny-printf -->

### -mtiny-printf

Habilita funciones de biblioteca `printf` y `puts` de tamaño de código reducido. Las implementaciones `tiny` de estas funciones no son reentrantes, por lo que deben utilizarse con cautela en aplicaciones multihilo.

Se ha eliminado el soporte de flujos y la cadena que se imprimirá siempre se envía a stdout mediante la llamada al sistema `write`. La cadena no se almacena en un búfer antes de enviarla a write.

Esta opción requiere Newlib Nano IO, por lo que GCC debe configurarse con `--enable-newlib-nano-formatted-io`.


<!-- @opindex mmax-inline-shift= -->

### -mmax-inline-shift=n

Esta opción toma un entero *n* entre 0 y 64 inclusive y establece el número máximo de instrucciones de desplazamiento en línea que deben emitirse para efectuar una operación de desplazamiento en una cantidad constante. Cuando es necesario superar este valor, se utiliza en su lugar una función auxiliar mspabi. El valor predeterminado es 4.

Esto solo afecta a los casos en que un desplazamiento de varias posiciones no puede completarse con una sola instrucción (por ejemplo, todos los desplazamientos >1 en la ISA 430).

Los desplazamientos de un valor de 32 bits son al menos dos veces más costosos, por lo que el valor pasado a esta opción se divide entre 2 y se utiliza el valor resultante.


<!-- @opindex mcode-region -->

<!-- @opindex mdata-region -->

### -mcode-region=where


### -mdata-region=where

Estas opciones indican al compilador dónde colocar funciones y datos que no tengan uno de los atributos `lower`, `upper`, `either` o `section`. Los valores posibles para *where* son `lower`, `upper`, `either` o `any`. Los tres primeros se comportan como el atributo correspondiente. El cuarto valor posible, `any`, es el predeterminado. Deja la colocación por completo en manos del script del enlazador y de cómo este asigna las secciones estándar (`.text`, `.data`, etc.) a las regiones de memoria.


<!-- @opindex muse-lower-region-prefix -->

<!-- @opindex mno-use-lower-region-prefix -->

### -muse-lower-region-prefix

Añade el prefijo `.lower` a los nombres de sección al compilar con `-mcode-region=lower` o `-mdata-region=lower`. Deshabilitada de forma predeterminada.


<!-- @opindex msilicon-errata -->

### -msilicon-errata=name[,name…]

Esta opción pasa una solicitud al ensamblador para habilitar las correcciones de las erratas del silicio indicadas. Consúltese la documentación del ensamblador para más detalles.


<!-- @opindex msilicon-errata-warn -->

### -msilicon-errata-warn=name[,name…]

Esta opción pasa una solicitud al ensamblador para habilitar mensajes de advertencia cuando pueda ser necesario aplicar una errata de silicio indicada. Consúltese la documentación del ensamblador para más detalles.


<!-- @opindex mwarn-devices-csv -->

<!-- @opindex mno-warn-devices-csv -->

### -mwarn-devices-csv


### -mno-warn-devices-csv

Advierte si no se encuentra `devices.csv` o hay problemas al analizarlo (valor predeterminado: activado).





<!-- Bloque 0131, invoke.texi 30336–30670 -->

<!-- @node NDS32 Options -->

## Opciones de NDS32

Estas opciones están definidas para las implementaciones NDS32:


<!-- @cindex NDS32 Options -->

<!-- @opindex mbig-endian -->

<!-- @opindex EB -->

### -mbig-endian


### -EB

Genera código en modo big-endian.


<!-- @opindex mlittle-endian -->

<!-- @opindex EL -->

### -mlittle-endian


### -EL

Genera código en modo little-endian.


<!-- @opindex mabi -->

<!-- @opindex mfloat-abi -->

### -mabi=2


### -mfloat-abi=soft

Utiliza la ABI de coma flotante por software.


### -mabi=2fp+


### -mfloat-abi=hard

Utiliza la ABI de coma flotante por hardware.


<!-- @opindex mreduced-regs -->

### -mreduced-regs

Utiliza el conjunto reducido de registros para la asignación de registros.


<!-- @opindex mfull-regs -->

### -mfull-regs

Utiliza el conjunto completo de registros para la asignación de registros.


<!-- @opindex malways-align -->

<!-- @opindex mno-always-align -->

### -malways-align

Alinea siempre la entrada de las funciones, los destinos de salto y la dirección de retorno.


<!-- @opindex malign-functions -->

<!-- @opindex mno-align-functions -->

### -malign-functions

Alinea la entrada de las funciones a 4 bytes.


<!-- @opindex mfp-as-gp -->

<!-- @opindex mno-fp-as-gp -->

### -mfp-as-gp


### -mno-fp-as-gp

Habilita o deshabilita la optimización fp-as-gp.


<!-- @opindex mcmov -->

<!-- @opindex mno-cmov -->

### -mcmov


### -mno-cmov

Habilita o deshabilita la generación de instrucciones de movimiento condicional.


<!-- @opindex mhw-abs -->

<!-- @opindex mno-hw-abs -->

### -mhw-abs


### -mno-hw-abs

Habilita o deshabilita la generación de instrucciones de valor absoluto por hardware.


<!-- @opindex mext-perf -->

<!-- @opindex mno-ext-perf -->

### -mext-perf


### -mno-ext-perf

Habilita o deshabilita la generación de instrucciones de la extensión de rendimiento.


<!-- @opindex mext-perf2 -->

<!-- @opindex mno-ext-perf2 -->

### -mext-perf2


### -mno-ext-perf2

Habilita o deshabilita la generación de instrucciones de la extensión de rendimiento 2.


<!-- @opindex mext-string -->

<!-- @opindex mno-ext-string -->

### -mext-string


### -mno-ext-string

Habilita o deshabilita la generación de instrucciones de la extensión de cadenas.


<!-- @opindex mext-dsp -->

<!-- @opindex mno-ext-dsp -->

### -mext-dsp


### -mno-ext-dsp

Habilita o deshabilita la generación de instrucciones de la extensión DSP.


<!-- @opindex mext-fpu-fma -->

<!-- @opindex mno-ext-fpu-fma -->

### -mext-fpu-fma


### -mno-ext-fpu-fma

Habilita o deshabilita la generación de instrucciones de multiplicación y acumulación en coma flotante.


<!-- @opindex mext-fpu-sp -->

<!-- @opindex mno-ext-fpu-sp -->

### -mext-fpu-sp


### -mno-ext-fpu-sp

Habilita o deshabilita la generación de instrucciones de coma flotante de precisión simple.


<!-- @opindex mext-fpu-dp -->

<!-- @opindex mno-ext-fpu-dp -->

### -mext-fpu-dp


### -mno-ext-fpu-dp

Habilita o deshabilita la generación de instrucciones de coma flotante de precisión doble.


<!-- @opindex mv3push -->

<!-- @opindex mno-v3push -->

### -mv3push


### -mno-v3push

Habilita o deshabilita la generación de instrucciones v3 push25/pop25.


<!-- @opindex m16-bit -->

<!-- @opindex mno-16-bit -->

### -m16-bit


### -mno-16-bit

Habilita o deshabilita la generación de instrucciones de 16 bits.


<!-- @opindex mvh -->

<!-- @opindex mno-vh -->

### -mvh


### -mno-vh

Habilita o deshabilita el soporte de Virtual Hosting.


<!-- @opindex misr-vector-size -->

### -misr-vector-size=num

Especifica el tamaño de cada vector de interrupción, que debe ser 4 o 16.


<!-- @opindex misr-secure -->

### -misr-secure=num

Especifica el nivel de seguridad de c-isr para todo el archivo.


<!-- @opindex mcache-block-size -->

### -mcache-block-size=num

Especifica el tamaño de cada bloque de caché, que debe ser una potencia de 2 entre 4 y 512.


<!-- @opindex march= -->

### -march=arch

Especifica la arquitectura objetivo. *arch* puede ser uno de `v2`, `v3`, `v3j`, `v3m`, `v3f` o `v3s`.


<!-- @opindex mcpu= -->

### -mcpu=cpu

Especifica la CPU para la que se compila. *cpu* puede ser uno de `n6`, `n650`, `n7`, `n705`, `n8`, `n801`, `sn8`, `sn801`, `s8`, `s801`, `e8`, `e801`, `n820`, `s830`, `e830`, `n9`, `n903`, `n903a`, `n968`, `n968a`, `n10`, `n1033`, `n1033a`, `n1033-fpu`, `n1033-spu`, `n1068`, `n1068a`, `n1068-fpu`, `n1068a-fpu`, `d10`, `d1088`, `d1088-fpu`, `d1088-spu`, `n15`, `d15`, `n15s`, `d15s`, `n15f`, `d15f`, `n12`, `n1213`, `n1233`, `n1233-fpu`, `n1233-spu`, `n13`, `n1337`, `n1337-fpu`, `n1337-spu` o `simple`.


<!-- @opindex mconfig-fpu= -->

### -mconfig-fpu=num

Especifica un valor de configuración de FPU de 0 a 7; 0–3 se ajustan a lo que indica la especificación de la FPU y 4–7 corresponden a 0–3.


<!-- @opindex mconfig-mul= -->

### -mconfig-mul=type

Especifica la configuración de la instrucción de multiplicación. *type* puede ser uno de `fast`, `fast1` (equivalente a `fast`), `fast2` o `slow`. El valor predeterminado es `fast1`.


<!-- @opindex mconfig-register-ports= -->

### -mconfig-register-ports=kind

Especifica el número de puertos de lectura/escritura para los núcleos n9/n10. El valor debe ser `3r2w` o `2r1w`.


<!-- @opindex mcmodel= -->

### -mcmodel=code-model

Establece el modelo de código en uno de los siguientes:


#### small

Todos los segmentos de datos y de datos de solo lectura deben estar dentro de un espacio de direccionamiento de 512 KB. El segmento de texto debe estar dentro de un espacio de direccionamiento de 16 MB.


#### medium

El segmento de datos debe estar dentro de 512 KB, mientras que el segmento de datos de solo lectura puede estar dentro de un espacio de direccionamiento de 4 GB. El segmento de texto debe seguir estando dentro de un espacio de direccionamiento de 16 MB.


#### large

Todos los segmentos de texto y datos pueden estar dentro de un espacio de direccionamiento de 4 GB.

El valor predeterminado es `large` en objetivos GNU/Linux y `medium` en otros objetivos ELF.


<!-- @opindex mctor-dtor -->

<!-- @opindex mno-ctor-dtor -->

### -mctor-dtor


### -mno-ctor-dtor

Habilita o deshabilita la funcionalidad de constructores/destructores.


<!-- @opindex mrelax -->

<!-- @opindex mno-relax -->

### -mrelax


### -mno-relax

Habilita o deshabilita la opción del enlazador para relajar instrucciones.


<!-- @opindex mrelax-hint -->

<!-- @opindex mno-relax-hint -->

### -mrelax-hint


### -mno-relax-hint

Habilita o deshabilita la inserción de indicaciones para que el enlazador efectúe la relajación.


<!-- @opindex msched-prolog-epilog -->

<!-- @opindex mno-sched-prolog-epilog -->

### -msched-prolog-epilog


### -mno-sched-prolog-epilog

Habilita o deshabilita la planificación de la secuencia de prólogo y epílogo de una función.


<!-- @opindex mret-in-naked-func -->

<!-- @opindex mno-ret-in-naked-func -->

### -mret-in-naked-func


### -mno-ret-in-naked-func

Habilita o deshabilita la generación de instrucciones de retorno en funciones naked. Esta opción está habilitada de forma predeterminada.


<!-- @opindex malways-save-lp -->

<!-- @opindex mno-always-save-lp -->

### -malways-save-lp


### -mno-always-save-lp

Habilita o deshabilita el guardado permanente de `$lp` en la pila (guardarlo siempre).


<!-- @opindex munaligned-access -->

<!-- @opindex mno-unaligned-access -->

### -munaligned-access


### -mno-unaligned-access

Habilita o deshabilita los accesos no alineados de palabra y media palabra a datos empaquetados.


<!-- @opindex minline-asm-r15 -->

<!-- @opindex mno-inline-asm-r15 -->

### -minline-asm-r15


### -mno-inline-asm-r15

Permite o impide utilizar r15 en ensamblador en línea.


<!-- @node Nvidia PTX Options -->

## Opciones de Nvidia PTX

Estas opciones están definidas para Nvidia PTX:


<!-- @cindex Nvidia PTX options -->

<!-- @cindex nvptx options -->

<!-- @opindex m64 -->

### -m64

Se ignora, pero se conserva por compatibilidad hacia atrás. Solo se admite la ABI de 64 bits.


<!-- @opindex march -->

### -march=architecture-string

Genera código para la arquitectura objetivo de ISA PTX especificada. Las cadenas de arquitectura válidas son `sm_30`, `sm_35`, `sm_37`, `sm_50`, `sm_52`, `sm_53`, `sm_61`, `sm_70`, `sm_75`, `sm_80` y `sm_89`. El valor predeterminado depende de cómo se haya configurado el compilador; véase `--with-arch`.

Esta opción establece el valor de la macro de preprocesador `__PTX_SM__`; por ejemplo, para `sm_35` tiene el valor `350`.


<!-- @opindex misa -->

### -misa=architecture-string

Alias de `-march=`.


<!-- @opindex march-map -->

### -march-map=architecture-string

Selecciona el valor disponible de `-march=` más próximo que no tenga mayores capacidades. Por ejemplo, para `-march-map=sm_50` selecciona `-march=sm_37` y para `-march-map=sm_53` selecciona `-march=sm_53`.


<!-- @opindex mptx -->

### -mptx=version-string

Genera código para la versión de ISA PTX especificada. Las cadenas de versión válidas son `3.1`, `4.0`, `4.1`, `4.2`, `5.0`, `6.0`, `6.3`, `7.0`, `7.3` y `7.8`. La versión predeterminada de ISA PTX es aquella que añadió soporte para la arquitectura objetivo de ISA PTX seleccionada; véase `-march=`, pero como mínimo `6.3`, o `7.3` para `-march=sm_52` y superiores.

Esta opción establece los valores de las macros de preprocesador `__PTX_ISA_VERSION_MAJOR__` y `__PTX_ISA_VERSION_MINOR__`; por ejemplo, para `3.1` las macros tienen los valores `3` y `1`, respectivamente.


<!-- @opindex mmainkernel -->

### -mmainkernel

Enlaza código para un kernel __main. Está destinado a la ejecución autónoma, en lugar de la ejecución por descarga de trabajo (offloading).


<!-- @opindex moptimize -->

<!-- @opindex mno-optimize -->

### -moptimize


### -mno-optimize

Habilita o deshabilita las optimizaciones de ejecución particionada. Esta opción está habilitada de forma predeterminada cuando se selecciona cualquier nivel de optimización.


<!-- @opindex msoft-stack -->

<!-- @opindex mno-soft-stack -->

### -msoft-stack


### -mno-soft-stack

Para `-mno-soft-stack` (el valor predeterminado, salvo que se haya especificado `-mgomp`), utiliza pilas «nativas» PTX, es decir, genera código que utiliza directamente memoria `.local` o `alloca` de PTX para el almacenamiento de pila. A menos que estén activas `-mptx=7.3` o superior y `-march=sm_52` o superior, no se admiten las matrices de longitud variable ni la asignación dinámica de memoria en la pila con `alloca`.

Para `-msoft-stack` (implicada por `-mgomp`), genera código que no utiliza directamente memoria `.local` ni `alloca` de PTX para el almacenamiento de pila. En su lugar, se mantiene explícitamente un puntero de pila por warp. Esto permite la asignación de pila de longitud variable (con matrices de longitud variable o `alloca`) y, cuando se utiliza memoria global como almacenamiento subyacente, permite acceder a las variables automáticas desde otros hilos o mediante instrucciones atómicas. Esta variante de generación de código se utiliza para la descarga de trabajo de OpenMP, pero la opción se expone por separado para probar el compilador; para generar código adecuado para enlazarlo con programas que utilizan descarga de trabajo de OpenMP, utilícese `-mgomp`.



<!-- Bloque 0132, invoke.texi 30671–30943 -->

<!-- @opindex msoft-stack-reserve-local -->

### -msoft-stack-reserve-local=size

Especifica el tamaño de la memoria `.local` utilizada para la pila cuando no se conoce la cantidad exacta. El valor predeterminado es 128.


<!-- @opindex muniform-simt -->

<!-- @opindex mno-uniform-simt -->

### -muniform-simt


### -mno-uniform-simt

Habilita o deshabilita la variante de generación de código que permite ejecutar todos los hilos de cada warp, manteniendo el estado de memoria y los efectos secundarios como si solo estuviera activo un hilo de cada warp fuera de las regiones SIMD de OpenMP. Todas las operaciones atómicas y llamadas al entorno de ejecución (`malloc`, `free`, `vprintf`) se ejecutan condicionalmente (si y solo si el índice del carril actual es igual al índice del carril maestro), y el registro que se está asignando se copia desde el carril maestro mediante una instrucción shuffle. Fuera de las regiones SIMD, el carril 0 es el maestro; dentro, cada hilo se considera a sí mismo maestro. La matriz de memoria compartida `int __nvptx_uni[]` almacena máscaras de bits de todo ceros o todo unos para cada warp, indicando el modo actual (0 fuera de regiones SIMD). Cada hilo puede realizar una operación AND bit a bit entre la máscara en la posición `tid.y` y el índice del carril actual para calcular el índice del carril maestro.


<!-- @opindex mgomp -->

<!-- @opindex mno-gomp -->

### -mgomp


### -mno-gomp

Habilita o deshabilita la generación de código para su uso en la descarga de trabajo de OpenMP. `-mgomp` habilita las opciones `-msoft-stack` y `-muniform-simt` y selecciona una variante multilib correspondiente.


<!-- @node OpenRISC Options -->

## Opciones de OpenRISC

Estas opciones están definidas para OpenRISC:


<!-- @cindex OpenRISC Options -->

<!-- @opindex mboard -->

### -mboard=name

Configura un entorno de ejecución específico de la placa. Se pasa al enlazador para enlazar la biblioteca de placa de newlib. El valor predeterminado es `or1ksim`.


<!-- @opindex msoft-div -->

<!-- @opindex mhard-div -->

### -msoft-div


### -mhard-div

Selecciona división por software o instrucciones de división por hardware (`l.div`, `l.divu`). El valor predeterminado es la división por hardware.


<!-- @opindex msoft-mul -->

<!-- @opindex mhard-mul -->

### -msoft-mul


### -mhard-mul

Selecciona multiplicación por software o instrucciones de multiplicación por hardware (`l.mul`, `l.muli`). El valor predeterminado es la multiplicación por hardware.


<!-- @opindex msoft-float -->

<!-- @opindex mhard-float -->

### -msoft-float


### -mhard-float

Selecciona software o hardware para las operaciones de coma flotante. El valor predeterminado es software.


<!-- @opindex mdouble-float -->

<!-- @opindex mno-double-float -->

### -mdouble-float

Cuando se selecciona `-mhard-float`, habilita la generación de instrucciones de coma flotante de precisión doble. De forma predeterminada se utilizan funciones de `libgcc` para realizar operaciones de coma flotante de precisión doble.


<!-- @opindex munordered-float -->

### -munordered-float

Cuando se selecciona `-mhard-float`, habilita la generación de instrucciones de comparación no ordenada de coma flotante y establecimiento de indicador (`lf.sfun*`). De forma predeterminada se utilizan funciones de `libgcc` para realizar estas operaciones de comparación y establecimiento de indicador.


<!-- @opindex mcmov -->

### -mcmov

Habilita la generación de instrucciones de movimiento condicional (`l.cmov`). De forma predeterminada se generan los equivalentes utilizando establecimiento de indicador y bifurcación.


<!-- @opindex mror -->

### -mror

Habilita la generación de instrucciones de rotación a la derecha (`l.ror`). De forma predeterminada se utilizan funciones de `libgcc` para realizar operaciones de rotación a la derecha.


<!-- @opindex mrori -->

### -mrori

Habilita la generación de instrucciones de rotación a la derecha con inmediato (`l.rori`). De forma predeterminada se utilizan funciones de `libgcc` para realizar operaciones de rotación a la derecha con inmediato.


<!-- @opindex msext -->

### -msext

Habilita la generación de instrucciones de extensión de signo (`l.ext*`). De forma predeterminada se utilizan cargas de memoria para realizar la extensión de signo.


<!-- @opindex msfimm -->

### -msfimm

Habilita la generación de instrucciones de comparación y establecimiento de indicador con inmediato (`l.sf*i`). De forma predeterminada se generan instrucciones adicionales para almacenar primero el inmediato en un registro.


<!-- @opindex mshftimm -->

### -mshftimm

Habilita la generación de instrucciones de desplazamiento con inmediato (`l.srai`, `l.srli`, `l.slli`). De forma predeterminada se generan instrucciones adicionales para almacenar primero el inmediato en un registro.


<!-- @opindex mcmodel= -->

<!-- @opindex mcmodel=small -->

### -mcmodel=small

Genera código OpenRISC para el modelo pequeño: la GOT está limitada a 64k y los saltos de llamada a función están limitados a desplazamientos de 64M. Es el modelo predeterminado.


<!-- @opindex mcmodel=large -->

### -mcmodel=large

Genera código OpenRISC para el modelo grande: la GOT puede crecer hasta 4G de tamaño y los saltos de llamada a función pueden tener como destino todo el espacio de direcciones de 4G.


<!-- @node PDP-11 Options -->

## Opciones de PDP-11

Estas opciones están definidas para PDP-11:


<!-- @cindex PDP-11 Options -->

<!-- @opindex mfpu -->

### -mfpu

Utiliza coma flotante FPP por hardware. Es el valor predeterminado. (No se admite la coma flotante FIS del PDP-11/40). Implica `-m45`.


<!-- @opindex msoft-float -->

### -msoft-float

No utiliza coma flotante por hardware.


<!-- @opindex mac0 -->

<!-- @opindex mno-ac0 -->

### -mac0


### -mno-ac0

Con `-mac0`, devuelve resultados de coma flotante en ac0 (fr0 en la sintaxis de ensamblador Unix). El valor predeterminado, `-mno-ac0`, devuelve los resultados de coma flotante en memoria.


<!-- @opindex m40 -->

### -m40

Genera código para un PDP-11/40. Implica `-msoft-float -mno-split`.


<!-- @opindex m45 -->

### -m45

Genera código para un PDP-11/45. Es el valor predeterminado.


<!-- @opindex m10 -->

### -m10

Genera código para un PDP-11/10. Implica `-msoft-float -mno-split`.


<!-- @opindex mint16 -->

<!-- @opindex mno-int32 -->

### -mint16


### -mno-int32

Utiliza `int` de 16 bits. Es el valor predeterminado.


<!-- @opindex mint32 -->

<!-- @opindex mno-int16 -->

### -mint32


### -mno-int16

Utiliza `int` de 32 bits.


<!-- @opindex msplit -->

<!-- @opindex mno-split -->

### -msplit

El objetivo tiene espacios separados de instrucciones y datos. Implica `-m45`.


<!-- @opindex munix-asm -->

### -munix-asm

Utiliza la sintaxis de ensamblador Unix.


<!-- @opindex mdec-asm -->

### -mdec-asm

Utiliza la sintaxis de ensamblador DEC.


<!-- @opindex mgnu-asm -->

### -mgnu-asm

Utiliza la sintaxis de ensamblador GNU. Es el valor predeterminado.


<!-- @opindex mlra -->

<!-- @opindex mno-lra -->

### -mlra

Utiliza el nuevo asignador de registros LRA. De forma predeterminada se utiliza el antiguo asignador «reload».


<!-- @node Picolibc Options -->

## Opciones de Picolibc

Estas opciones controlan la compilación y el enlace cuando se utiliza Picolibc:


<!-- @cindex Picolibc options -->

<!-- @cindex options, Picolibc -->

<!-- @opindex oslib -->

### --oslib=library

Busca la biblioteca denominada *library* después de la biblioteca de C, permitiendo que esta biblioteca defina símbolos no definidos por la biblioteca de C. La biblioteca de C, libgcc y esta biblioteca se sitúan entre las opciones `--start-group` y `--end-group` para que cada una pueda hacer referencia a símbolos de las demás. Para muchos objetivos, Picolibc proporciona una variante `semihost` (especificada con `--oslib=semihost`) que proporciona suficiente funcionalidad básica de sistema operativo para admitir E/S de consola y de archivos cuando se ejecuta en un emulador o se utiliza un depurador en circuito.


<!-- @opindex crt0 -->

### --crt0=[none|minimal|hosted|semihost]

Sustituye el nombre predeterminado `crt0.o` por `crt0-variant.o`. La variante `none` no proporciona ningún código de inicio, permitiendo proporcionar el propio. `minimal` realiza la preparación básica de memoria pero no invoca ningún constructor. Cuando no se proporciona la opción `-crt0`, el código de inicialización predeterminado añade llamadas a todos los constructores. `hosted` añade una llamada a `exit` cuando retorna `main`. `semihost` accede a un parámetro de línea de órdenes suministrado a través de la interfaz de semihosting y lo divide en argumentos en los límites de espacios en blanco, pasando la matriz de cadenas resultante a `main` en `argc` y `argv`. En algunos objetivos, entre ellos AArch64, ARC, ARM, LoongArch, M680x0, RISC-V, SH y x86, `semihost` también captura excepciones de hardware e imprime información en la consola. Cabe señalar que `--crt0=semihost` depende de las API proporcionadas por `--oslib=semihost`.


<!-- @opindex printf -->

### --printf=[d|f|l|i|m]

Selecciona la variante de `printf`. Picolibc proporciona cinco variantes distintas de `printf` que ofrecen niveles decrecientes de funcionalidad junto con un tamaño de código decreciente. `d` es el nivel predeterminado, que ofrece conformidad plena con C17 y POSIX.1-2024. `f` proporciona el mismo conjunto de funciones, pero admite valores `float` en lugar de `double`, que se pasan mediante la macro `printf_float`. `l` omite todo soporte de coma flotante y de parámetros posicionales POSIX. `i` limita los enteros a los que no sean mayores que `long`. `m` elimina el soporte para la mayoría de las opciones de formato, incluidas anchura y precisión. Los formatos y argumentos siguen analizándose correctamente, pero la salida no respeta dichos parámetros.


<!-- @opindex scanf -->

### --scanf=[d|f|l|i|m]

Selecciona la variante de `scanf`. Picolibc proporciona cinco variantes distintas de `scanf` que ofrecen niveles decrecientes de funcionalidad junto con un tamaño de código decreciente. `d` es el nivel predeterminado, que ofrece conformidad plena con C17 y POSIX.1-2024. `f` elimina el soporte de valores `double`. `l` omite todo soporte de coma flotante. `i` limita los enteros a los que no sean mayores que `long`. `m` elimina el soporte de los especificadores de conversión `%[`.


<!-- @node PowerPC Options -->

## Opciones de PowerPC

Se enumeran en «Opciones de RS/6000 y PowerPC» (véase dicha sección).

<!-- @cindex PowerPC options -->



<!-- Bloque 0133, invoke.texi 30944–31173 -->

<!-- @node PRU Options -->

## Opciones de PRU

Estas opciones de línea de órdenes están definidas para el objetivo PRU:


<!-- @cindex PRU Options -->

<!-- @opindex minrt -->

### -minrt

Enlaza con un entorno de ejecución mínimo. Esto puede reducir significativamente el tamaño del binario ELF final, pero se eliminan algunas características del entorno de ejecución estándar de C.

Esta opción deshabilita el soporte de inicializadores estáticos y constructores. Debe tenerse en cuenta que el compilador aún podría generar código con inicializadores estáticos y constructores. Corresponde al programador asegurarse de que el programa fuente no utilice esas características.

El código de inicio mínimo no pasa los argumentos `argc` y `argv` a `main`, por lo que esta última debe declararse como `int main (void)`. Esto ya es la norma en la mayoría de los proyectos de firmware.


<!-- @opindex mmcu -->

### -mmcu=mcu

Especifica la variante de hardware PRU que se utilizará. Se carga un archivo de especificaciones con el nombre correspondiente, que pasa los tamaños de las regiones de memoria al enlazador y define macros de C específicas del hardware.

Newlib proporciona únicamente la especificación `sim`, destinada a ejecutar pruebas de regresión mediante un simulador. Las especificaciones para hardware real pueden obtenerse instalando el paquete [GnuPruMcu](https://github.com/dinuxbg/gnuprumcu/).


<!-- @opindex mno-relax -->

### -mno-relax

Hace que GCC pase al enlazador la opción de línea de órdenes `--no-relax` en lugar de `--relax`.


<!-- @opindex mloop -->

<!-- @opindex mno-loop -->

### -mloop


### -mno-loop

Permite (o no) que GCC utilice la instrucción LOOP.


<!-- @opindex mmul -->

<!-- @opindex mno-mul -->

### -mmul


### -mno-mul

Permite (o no) que GCC utilice la unidad de multiplicación de PRU.


<!-- @opindex mfillzero -->

<!-- @opindex mno-fillzero -->

### -mfillzero


### -mno-fillzero

Permite (o no) que GCC utilice las instrucciones FILL y ZERO.


<!-- @opindex mabi -->

### -mabi=variant

Especifica la variante de ABI para la que se generará código. `-mabi=ti` selecciona la ABI TI sin modificaciones, mientras que `-mabi=gnu` selecciona una variante GNU que se ajusta de forma más natural a ciertas suposiciones de GCC. Estas son las diferencias:


#### Tamaño de los punteros a funciones

La ABI TI especifica que los punteros a funciones (código) son de 16 bits, mientras que GNU solo admite punteros a datos y código de 32 bits.


#### Puntero opcional al valor de retorno

Los valores de retorno de función de más de 64 bits se pasan utilizando un puntero oculto como primer argumento de la función. Sin embargo, la ABI TI exige que el puntero pueda ser NULL cuando el llamante no utiliza el valor devuelto. GNU siempre pasa y espera un puntero válido al valor de retorno.


#### Tamaño de las estructuras que contienen campos de bits

La ABI TI exige que el tamaño de la estructura se determine por el tipo del campo de bits, si contiene alguno. Por otro lado, GNU reserva la menor cantidad de bytes en la que quepa el campo de bits.

Por ejemplo, la ABI TI reserva 4 bytes para esta estructura, mientras que GNU reserva un solo byte:

```c
struct S { int i:1; };
```


#### Tamaño de acceso a campos de bits volátiles

La ABI TI exige que se acceda a los campos de bits volátiles utilizando su tipo. En cambio, la ABI GNU utiliza el tipo entero más pequeño en el que quepa el campo de bits.

Por ejemplo, la ABI TI requiere una sola carga de 4 bytes para el siguiente campo de bits. GNU genera una carga de 1 byte:

```c
struct S { volatile int i:1; };
```

La implementación actual de `-mabi=ti` simplemente genera un error de compilación cuando detecta cualquiera de las construcciones de código anteriores. Como consecuencia, la biblioteca estándar de C no puede construirse y se omite al enlazar con `-mabi=ti`.

La relajación es una característica de GNU y, por motivos de seguridad, está deshabilitada al utilizar `-mabi=ti`. La cadena de herramientas TI no emite reubicaciones para las instrucciones QBBx, por lo que el enlazador GNU no puede ajustarlas al acortar pseudoinstrucciones LDI32 adyacentes.


<!-- @node RISC-V Options -->

## Opciones de RISC-V

Estas opciones de línea de órdenes están definidas para los objetivos RISC-V:


<!-- @cindex RISC-V Options -->

<!-- @opindex mbranch-cost -->

### -mbranch-cost=n

Establece el coste de las bifurcaciones en aproximadamente *n* instrucciones.


<!-- @opindex mabi -->

### -mabi=ABI-string

Especifica la convención de llamadas para enteros y coma flotante. *ABI-string* contiene dos partes: el tamaño de los tipos enteros y los registros utilizados para los tipos de coma flotante. Por ejemplo, `-march=rv64ifd -mabi=lp64d` significa que `long` y los punteros son de 64 bits (lo que define implícitamente `int` como de 32 bits) y que los valores de coma flotante de hasta 64 bits de anchura se pasan en registros F. Compárese con `-march=rv64ifd -mabi=lp64f`, que sigue permitiendo al compilador generar código que utilice las extensiones F y D, pero solo permite pasar en registros valores de coma flotante de hasta 32 bits; o con `-march=rv64ifd -mabi=lp64`, con la que no se pasan argumentos de coma flotante en registros.

El valor predeterminado de este argumento depende del sistema; si se desea una convención de llamadas específica, debe indicarse explícitamente. Las convenciones válidas son `ilp32`, `ilp32f`, `ilp32d`, `lp64`, `lp64f` y `lp64d`. Algunas convenciones de llamadas son imposibles de implementar en algunas ISA: por ejemplo, `-march=rv32if -mabi=ilp32d` no es válida porque la ABI requiere que se pasen valores de 64 bits en registros F, pero estos solo tienen 32 bits de anchura. También existe la ABI `ilp32e`, que solo puede utilizarse con la arquitectura `rv32e`, y la ABI `lp64e`, que solo puede utilizarse con `rv64e`. Estas ABI actualmente no están bien especificadas y están sujetas a cambios.


<!-- @opindex mfdiv -->

<!-- @opindex mno-fdiv -->

### -mfdiv


### -mno-fdiv

Utiliza (o no) instrucciones de división y raíz cuadrada de coma flotante por hardware. Esto requiere las extensiones F o D para los registros de coma flotante. El valor predeterminado es utilizarlas si la arquitectura especificada dispone de estas instrucciones.


<!-- @opindex mfence-tso -->

<!-- @opindex mno-fence-tso -->

### -mfence-tso


### -mno-fence-tso

Utiliza (o no) la instrucción `fence.tso`, que no está implementada en algunos procesadores (incluidos los de T-Head). Si la instrucción `fence.tso` no está disponible, se utiliza en su lugar una barrera más fuerte.


<!-- @opindex mdiv -->

<!-- @opindex mno-div -->

### -mdiv


### -mno-div

Utiliza (o no) instrucciones por hardware para la división entera. Esto requiere la extensión M. El valor predeterminado es utilizarlas si la arquitectura especificada dispone de estas instrucciones.


<!-- @opindex misa-spec -->

### -misa-spec=ISA-spec-string

Especifica la versión de la especificación ISA RISC-V no privilegiada (anteriormente denominada de nivel de usuario) a la que debe ajustarse el código generado. Las posibilidades para *ISA-spec-string* son:


#### 2.2

Produce código conforme a la versión 2.2.


#### 20190608

Produce código conforme a la versión 20190608.


#### 20191213

Produce código conforme a la versión 20191213.

El valor predeterminado es `-misa-spec=20191213`, salvo que GCC se haya configurado con `--with-isa-spec=` especificando otra versión predeterminada.


<!-- @opindex march -->

### -march=[ISA|Profile|Profile_ISA|processor-string]

Genera código para una ISA o perfil RISC-V determinados, o una combinación de ellos (por ejemplo, `rv64im`, `rvi20u64`, `rvi20u64_zbb`). Los nombres de las ISA y los perfiles deben estar en minúsculas. Entre los ejemplos se incluyen `rv64i`, `rv32g`, `rv32e`, `rv32imaf`, `rva22u64` y `rva23u64`. Para combinar un perfil con nombre con extensiones ISA RISC-V opcionales, indíquese primero el perfil y añádase después el nombre o los nombres de las extensiones utilizando un guion bajo como delimitador (por ejemplo, `rvi20u64_zca_zcb`, `rva23u64_zacas`). Además, se acepta un valor especial `help` (`-march=help`) para enumerar todas las extensiones admitidas.

`-march=unset` hace que el compilador ignore todas las opciones `-march=…` que aparezcan anteriormente en la línea de órdenes, comportándose como si nunca se hubiera pasado la opción. Esto es útil para garantizar que la arquitectura se tome de la opción `-mcpu`; se produce un error si no se proporciona ninguna opción `-mcpu` al utilizar `-march=unset`.

La sintaxis de la cadena ISA se define como sigue:

- La cadena debe comenzar por `rv32` o `rv64`, seguido de `i`, `e` o `g`, denominado ISA base.
- La parte posterior de la cadena es una lista de nombres de extensiones. Estos nombres pueden clasificarse como de varias letras (por ejemplo, `zba`) y de una sola letra (por ejemplo, `v`). Las extensiones de una sola letra pueden aparecer consecutivamente, pero las de varias letras deben separarse mediante guiones bajos.
- Puede aparecer un guion bajo en cualquier lugar después de la ISA base. No tiene ningún efecto específico, pero se utiliza para mejorar la legibilidad y puede actuar como separador.
- Los nombres de extensiones pueden incluir un número de versión opcional, siguiendo la sintaxis `<major>p<minor>` o `<major>` (por ejemplo, `m2p1` o `m2`).

Las extensiones admitidas se enumeran a continuación:

<!-- @include riscv-ext.texi -->



<!-- Bloque 0134, riscv-ext.texi 1–508 -->

<!-- @c Copyright (C) 2025-2026 Free Software Foundation, Inc. -->
<!-- @c This is part of the GCC manual. -->
<!-- @c For copying conditions, see the file gcc/doc/include/fdl.texi. -->
<!-- @c This file is generated automatically using -->
<!-- @c  gcc/config/riscv/gen-riscv-ext-texi.cc from: -->
<!-- @c       gcc/config/riscv/riscv-ext.def -->
<!-- @c       gcc/config/riscv/riscv-opts.h -->
<!-- @c Please *DO NOT* edit manually. -->

<!-- @multitable @columnfractions .25 .15 .6 -->

| Nombre de extensión | Versión admitida | Descripción |
|---|---|---|
| `g` | - | Extensión base de computación de propósito general; `g` se expande a `i`, `m`, `a`, `f`, `d`, `zicsr` y `zifencei`. |
| `e` | 2.0 | Extensión base entera reducida |
| `i` | 2.0 2.1 | Extensión base entera |
| `m` | 2.0 | Extensión de multiplicación y división enteras |
| `a` | 2.0 2.1 | Extensión de operaciones atómicas |
| `f` | 2.0 2.2 | Extensión de coma flotante de precisión simple |
| `d` | 2.0 2.2 | Extensión de coma flotante de precisión doble |
| `c` | 2.0 | Extensión comprimida |
| `b` | 1.0 | Extensión estándar para funciones de manipulación de bits |
| `v` | 1.0 | Extensión vectorial |
| `h` | 1.0 | Extensión de hipervisor |
| `zic64b` | 1.0 | El tamaño del bloque de caché es de 64 bytes |
| `zicbom` | 1.0 | Extensión de gestión de bloques de caché |
| `zicbop` | 1.0 | Extensión de precarga de bloques de caché |
| `zicboz` | 1.0 | Extensión de puesta a cero de bloques de caché |
| `ziccamoa` | 1.0 | La memoria principal admite todas las operaciones atómicas de A |
| `ziccif` | 1.0 | La memoria principal admite la obtención de instrucciones con requisito de atomicidad |
| `zicclsm` | 1.0 | La memoria principal admite cargas y almacenamientos no alineados |
| `ziccrse` | 1.0 | La memoria principal admite el progreso de las secuencias LR/SC |
| `zicfilp` | 1.0 | Extensión de puntos de aterrizaje para la integridad del flujo de control |
| `zicfiss` | 1.0 | Extensión de pila sombra para la integridad del flujo de control |
| `zicntr` | 2.0 | Extensión estándar para contadores y temporizadores básicos |
| `zicond` | 1.0 | Extensión de operaciones condicionales enteras |
| `zicsr` | 2.0 | Extensión de acceso a registros de control y estado |
| `zifencei` | 2.0 | Extensión de barrera para la obtención de instrucciones |
| `zihintntl` | 1.0 | Extensión de indicaciones de localidad no temporal |
| `zihintpause` | 2.0 | Extensión de indicación de pausa |
| `zihpm` | 2.0 | Extensión estándar para contadores de rendimiento de hardware |
| `zimop` | 1.0 | Extensión de operaciones posibles (may-be-operations) |
| `zilsd` | 1.0 | Extensión de instrucciones de pares de carga/almacenamiento |
| `zmmul` | 1.0 | Extensión de multiplicación entera |
| `za128rs` | 1.0 | Tamaño del conjunto de reserva de 128 bytes |
| `za64rs` | 1.0 | Tamaño del conjunto de reserva de 64 bytes |
| `zaamo` | 1.0 | Extensión de operaciones atómicas de memoria |
| `zabha` | 1.0 | Extensión de operaciones atómicas de memoria de byte y media palabra |
| `zacas` | 1.0 | Extensión de instrucciones atómicas de comparación e intercambio |
| `zalrsc` | 1.0 | Subconjunto de carga con reserva y almacenamiento condicional de la extensión A |
| `zawrs` | 1.0 | Extensión de espera sobre un conjunto de reserva |
| `zama16b` | 1.0 | Las cargas, almacenamientos y AMO no alineados que están totalmente contenidos dentro de un límite de 16 bytes naturalmente alineado son atómicos |
| `zfa` | 1.0 | Extensión adicional de coma flotante |
| `zfbfmin` | 1.0 | Extensión de soporte mínimo BF16 |
| `zfh` | 1.0 | Extensión de coma flotante de media precisión |
| `zfhmin` | 1.0 | Extensión mínima de coma flotante de media precisión |
| `zfinx` | 1.0 | Extensión de coma flotante de precisión simple en registros enteros |
| `zdinx` | 1.0 | Extensión de coma flotante de precisión doble en registros enteros |
| `zca` | 1.0 | Extensión de instrucciones enteras comprimidas |
| `zcb` | 1.0 | Extensión de instrucciones comprimidas sencillas |
| `zcd` | 1.0 | Extensión de cargas y almacenamientos comprimidos de coma flotante de precisión doble |
| `zce` | 1.0 | Extensiones de instrucciones comprimidas para procesadores empotrados |
| `zcf` | 1.0 | Extensión de cargas y almacenamientos comprimidos de coma flotante de precisión simple |
| `zcmop` | 1.0 | Extensión de operaciones posibles comprimidas |
| `zcmp` | 1.0 | Extensión comprimida de push y pop |
| `zcmt` | 1.0 | Extensión de instrucciones de salto mediante tabla |
| `zclsd` | 1.0 | Extensión comprimida de instrucciones de pares de carga/almacenamiento |
| `zba` | 1.0 | Extensión de cálculo de direcciones |
| `zbb` | 1.0 | Extensión básica de manipulación de bits |
| `zbc` | 1.0 | Extensión de multiplicación sin acarreo |
| `zbkb` | 1.0 | Extensión de manipulación de bits para criptografía |
| `zbkc` | 1.0 | Extensión de multiplicación sin acarreo para criptografía |
| `zbkx` | 1.0 | Extensión de permutación crossbar para criptografía |
| `zbs` | 1.0 | Extensión de operaciones sobre un solo bit |
| `zk` | 1.0 | Extensión estándar de criptografía escalar |
| `zkn` | 1.0 | Extensión del conjunto de algoritmos NIST |
| `zknd` | 1.0 | Extensión de descifrado AES |
| `zkne` | 1.0 | Extensión de cifrado AES |
| `zknh` | 1.0 | Extensión de funciones hash |
| `zkr` | 1.0 | Extensión de fuente de entropía |
| `zks` | 1.0 | Extensión del conjunto de algoritmos ShangMi |
| `zksed` | 1.0 | Extensión de cifrado de bloques SM4 |
| `zksh` | 1.0 | Extensión de funciones hash SM3 |
| `zkt` | 1.0 | Extensión de latencia de ejecución independiente de los datos |
| `ztso` | 1.0 | Extensión de ordenación total de almacenamientos |
| `zvbb` | 1.0 | Extensión vectorial básica de manipulación de bits |
| `zvbc` | 1.0 | Extensión vectorial de multiplicación sin acarreo |
| `zve32f` | 1.0 | Extensiones vectoriales para procesadores empotrados |
| `zve32x` | 1.0 | Extensiones vectoriales para procesadores empotrados |
| `zve64d` | 1.0 | Extensiones vectoriales para procesadores empotrados |
| `zve64f` | 1.0 | Extensiones vectoriales para procesadores empotrados |
| `zve64x` | 1.0 | Extensiones vectoriales para procesadores empotrados |
| `zvfbfmin` | 1.0 | Extensión vectorial de conversiones BF16 |
| `zvfbfwma` | 1.0 | Extensión vectorial de multiplicación/suma BF16 con ampliación de precisión |
| `zvfh` | 1.0 | Extensión vectorial de coma flotante de media precisión |
| `zvfhmin` | 1.0 | Extensión vectorial mínima de coma flotante de media precisión |
| `zvkb` | 1.0 | Extensión vectorial de manipulación de bits para criptografía |
| `zvkg` | 1.0 | Extensión vectorial GCM/GMAC |
| `zvkn` | 1.0 | Extensión vectorial del conjunto de algoritmos NIST, `zvkn` se expandirá a |
| `zvknc` | 1.0 | Extensión vectorial del conjunto de algoritmos NIST con multiplicación sin acarreo, `zvknc` |
| `zvkned` | 1.0 | Extensión vectorial de cifrado de bloques AES |
| `zvkng` | 1.0 | Extensión vectorial del conjunto de algoritmos NIST con GCM, `zvkng` se expandirá |
| `zvknha` | 1.0 | Extensión vectorial de hash seguro SHA-2 |
| `zvknhb` | 1.0 | Extensión vectorial de hash seguro SHA-2 |
| `zvks` | 1.0 | Extensión vectorial del conjunto de algoritmos ShangMi, `zvks` se expandirá |
| `zvksc` | 1.0 | Extensión vectorial del conjunto de algoritmos ShangMi con multiplicación sin acarreo, |
| `zvksed` | 1.0 | Extensión vectorial de cifrado de bloques SM4 |
| `zvksg` | 1.0 | Extensión vectorial del conjunto de algoritmos ShangMi con GCM |
| `zvksh` | 1.0 | Extensión vectorial de hash seguro SM3 |
| `zvkt` | 1.0 | Extensión vectorial de latencia de ejecución independiente de los datos |
| `zvl1024b` | 1.0 | Extensiones estándar de longitud vectorial mínima |
| `zvl128b` | 1.0 | Extensiones estándar de longitud vectorial mínima |
| `zvl16384b` | 1.0 | Extensión estándar de longitud vectorial mínima |
| `zvl2048b` | 1.0 | Extensiones estándar de longitud vectorial mínima |
| `zvl256b` | 1.0 | Extensiones estándar de longitud vectorial mínima |
| `zvl32768b` | 1.0 | Extensión estándar de longitud vectorial mínima |
| `zvl32b` | 1.0 | Extensiones estándar de longitud vectorial mínima |
| `zvl4096b` | 1.0 | Extensión estándar de longitud vectorial mínima |
| `zvl512b` | 1.0 | Extensiones estándar de longitud vectorial mínima |
| `zvl64b` | 1.0 | Extensiones estándar de longitud vectorial mínima |
| `zvl65536b` | 1.0 | Extensión estándar de longitud vectorial mínima |
| `zvl8192b` | 1.0 | Extensión estándar de longitud vectorial mínima |
| `zhinx` | 1.0 | Extensión de coma flotante de media precisión en registros enteros |
| `zhinxmin` | 1.0 | Extensión mínima de coma flotante de media precisión en registros enteros |
| `sdtrig` | 1.0 | Extensión de disparadores de depuración |
| `sha` | 1.0 | Extensión de hipervisor ampliada |
| `shcounterenw` | 1.0 | Soporte de habilitaciones escribibles para cualquier contador admitido |
| `shgatpa` | 1.0 | Modo SvNNx4 admitido para todos los modos admitidos por satp |
| `shlcofideleg` | 1.0 | Delegación de interrupciones LCOFI al modo VS |
| `shtvala` | 1.0 | El registro htval proporciona todos los valores necesarios |
| `shvstvala` | 1.0 | El registro vstval proporciona todos los valores necesarios |
| `shvstvecd` | 1.0 | El registro vstvec admite el modo directo |
| `shvsatpa` | 1.0 | El registro vsatp admite todos los modos admitidos por satp |
| `smaia` | 1.0 | Extensión de arquitectura avanzada de interrupciones |
| `smcntrpmf` | 1.0 | Filtrado de modo de privilegio de cycle e instret |
| `smcsrind` | 1.0 | Acceso indirecto a CSR de nivel de máquina |

<!-- Fin de la primera parte de la tabla; continuación a continuación en bloque 0135 -->



<!-- Bloque 0135, riscv-ext.texi 509–753 -->

**Continuación de la tabla de extensiones RISC-V**

| Nombre de extensión | Versión admitida | Descripción |
|---|---|---|
| `smepmp` | 1.0 | Mejoras de PMP para impedir el acceso a memoria y la ejecución en modo máquina |
| `smmpm` | 1.0 | Extensión de enmascaramiento de punteros en modo supervisor |
| `smnpm` | 1.0 | Extensión de enmascaramiento de punteros en modo supervisor |
| `smrnmi` | 1.0 | Interrupciones no enmascarables reanudables |
| `smstateen` | 1.0 | Extensión de habilitación de estado |
| `smdbltrp` | 1.0 | Extensiones de doble trampa |
| `ssaia` | 1.0 | Extensión de arquitectura avanzada de interrupciones para el modo supervisor |
| `ssccptr` | 1.0 | La memoria principal admite lecturas de tablas de páginas |
| `sscofpmf` | 1.0 | Extensión de desbordamiento y filtrado de contadores |
| `sscounterenw` | 1.0 | Soporte de habilitaciones escribibles para cualquier contador admitido |
| `sscsrind` | 1.0 | Acceso indirecto a CSR en modo supervisor |
| `ssnpm` | 1.0 | Extensión de enmascaramiento de punteros en modo supervisor |
| `sspm` | 1.0 | Extensión de enmascaramiento de punteros en modo supervisor |
| `ssstateen` | 1.0 | Extensión de habilitación de estado en modo supervisor |
| `sstc` | 1.0 | Extensión de interrupciones de temporizador en modo supervisor |
| `sstvala` | 1.0 | Stval proporciona todos los valores necesarios |
| `sstvecd` | 1.0 | Stvec admite el modo directo |
| `ssstrict` | 1.0 | Las codificaciones reservadas no implementadas provocan excepciones de instrucción ilegal y no hay extensiones que incumplan la especificación |
| `ssdbltrp` | 1.0 | Extensiones de doble trampa |
| `ssu64xl` | 1.0 | Debe admitirse UXLEN=64 |
| `supm` | 1.0 | Extensión de enmascaramiento de punteros en modo usuario |
| `svinval` | 1.0 | Extensión de invalidación de granularidad fina de la caché de traducción de direcciones |
| `svnapot` | 1.0 | Extensión de contigüidad de traducción NAPOT |
| `svpbmt` | 1.0 | Extensión de tipos de memoria basados en páginas |
| `svvptc` | 1.0 | Extensión para prescindir de instrucciones de gestión de memoria después de marcar las PTE como válidas |
| `svadu` | 1.0 | Extensión de actualización por hardware de los bits A/D |
| `svade` | 1.0 | Provoca una excepción cuando está deshabilitada la actualización por hardware de los bits A/D |
| `svbare` | 1.0 | Se admite el modo bare de Satp |
| `xcvalu` | 1.0 | Extensión de operaciones diversas de ALU de Core-V |
| `xcvbi` | 1.0 | Extensión de bifurcación con inmediato de Core-V |
| `xcvelw` | 1.0 | Extensión de carga de palabra de evento de Core-V |
| `xcvmac` | 1.0 | Extensión de multiplicación y acumulación de Core-V |
| `xcvsimd` | 1.0 | Extensión SIMD de Core-V |
| `xsfcease` | 1.0 | Extensión de la instrucción CEASE de SiFive |
| `xsfvcp` | 1.0 | Extensión de coprocesador vectorial VCIX de SiFive |
| `xsfvfnrclipxfqf` | 1.0 | Instrucciones de recorte a intervalo de FP32 a int8 de SiFive |
| `xsfvqmaccdod` | 1.0 | Extensión de multiplicación de matrices int8 de SiFive |
| `xsfvqmaccqoq` | 1.0 | Extensión de multiplicación de matrices int8 de SiFive |
| `xtheadba` | 1.0 | Extensión de cálculo de direcciones de T-head |
| `xtheadbb` | 1.0 | Extensión básica de manipulación de bits de T-head |
| `xtheadbs` | 1.0 | Extensión de instrucciones sobre un solo bit de T-head |
| `xtheadcmo` | 1.0 | Extensión de operaciones de gestión de caché de T-head |
| `xtheadcondmov` | 1.0 | Extensión de movimiento condicional de T-head |
| `xtheadfmemidx` | 1.0 | Extensión de operaciones de memoria indexadas para registros de coma flotante de T-head |
| `xtheadfmv` | 1.0 | Extensión de transmisión de datos de bits altos de coma flotante de precisión doble de T-head |
| `xtheadint` | 1.0 | Extensión de aceleración de interrupciones de T-head |
| `xtheadmac` | 1.0 | Extensión de multiplicación y acumulación de T-head |
| `xtheadmemidx` | 1.0 | Extensión de operaciones de memoria indexadas de T-head |
| `xtheadmempair` | 1.0 | Extensión de operaciones de memoria con dos GPR de T-head |
| `xtheadsync` | 1.0 | Extensión de sincronización multinúcleo de T-head |
| `xtheadvector` | 1.0 | Extensión vectorial de T-head |
| `xventanacondops` | 1.0 | Extensión de operaciones condicionales enteras de Ventana |
| `xmipscmov` | 1.0 | Extensión de movimiento condicional de Mips |
| `xmipscbop` | 1.0 | Extensión de precarga de Mips |
| `xandesperf` | 5.0 | Extensión de rendimiento de Andes |
| `xandesbfhcvt` | 5.0 | Extensión de conversión bfloat16 de Andes |
| `xandesvbfhcvt` | 5.0 | Extensión vectorial de conversión bfloat16 de Andes |
| `xandesvsintload` | 5.0 | Extensión vectorial de carga INT4 de Andes |
| `xandesvpackfph` | 5.0 | Extensión vectorial de FP16 empaquetado de Andes |
| `xandesvdot` | 5.0 | Extensión vectorial de producto escalar de Andes |
| `xsmtvdot` | 1.0 | Extensión vectorial de producto escalar de SpacemiT |

<!-- @end multitable -->

<!-- Bloque 0136, invoke.texi 31174–31186 -->

Cuando no se especifica `-march=`, GCC utiliza la configuración de `-mcpu`.

Si no se especifica ni `-march` ni `-mcpu=`, el valor predeterminado de este argumento depende del sistema; si se desea una extensión de arquitectura concreta, debe especificarse explícitamente.

Cuando las especificaciones de RISC-V definen que una extensión depende de otras extensiones, GCC añade implícitamente las extensiones de las que depende al conjunto de extensiones habilitadas si no se añadieron explícitamente.

<!-- @include riscv-mcpu.texi -->

<!-- Bloque 0137, riscv-mcpu.texi 1–97 -->

<!-- @c Copyright (C) 2025-2026 Free Software Foundation, Inc. -->
<!-- @c This is part of the GCC manual. -->
<!-- @c For copying conditions, see the file gcc/doc/include/fdl.texi. -->
<!-- @c This file is generated automatically using -->
<!-- @c  gcc/config/riscv/gen-riscv-mcpu-texi.cc from: -->
<!-- @c       gcc/config/riscv/riscv-cores.def -->
<!-- @c Please *DO NOT* edit manually. -->

**Nombre del núcleo**

<!-- @opindex mcpu -->

### -mcpu=processor-string

Utiliza la arquitectura del procesador indicado y optimiza la salida para dicho procesador, especificado mediante un nombre de CPU concreto. Los valores permitidos para esta opción son:

- `sifive-e20`
- `sifive-e21`
- `sifive-e24`
- `sifive-e31`
- `sifive-e34`
- `sifive-e76`
- `sifive-s21`
- `sifive-s51`
- `sifive-s54`
- `sifive-s76`
- `sifive-u54`
- `sifive-u74`
- `sifive-x280`
- `sifive-p450`
- `sifive-p670`
- `thead-c906`
- `xt-c908`
- `xt-c908v`
- `xt-c910`
- `xt-c910v2`
- `xt-c920`
- `xt-c920v2`
- `tt-ascalon-d8`
- `xiangshan-nanhu`
- `xiangshan-kunminghu`
- `mips-p8700`
- `andes-n22`
- `andes-n25`
- `andes-a25`
- `andes-nx25`
- `andes-ax25`
- `andes-a27`
- `andes-ax27`
- `andes-n225`
- `andes-d23`
- `andes-n45`
- `andes-nx45`
- `andes-a45`
- `andes-ax45`
- `spacemit-x60`

<!-- Bloque 0138, invoke.texi 31187–31190 -->

Cabe señalar que `-mcpu` no prevalece sobre `-march` ni sobre `-mtune`.

<!-- @include riscv-mtune.texi -->

<!-- Bloque 0139, riscv-mtune.texi 1–67 -->

<!-- @c Copyright (C) 2025-2026 Free Software Foundation, Inc. -->
<!-- @c This is part of the GCC manual. -->
<!-- @c For copying conditions, see the file gcc/doc/include/fdl.texi. -->
<!-- @c This file is generated automatically using -->
<!-- @c  gcc/config/riscv/gen-riscv-mtune-texi.cc from: -->
<!-- @c       gcc/config/riscv/riscv-cores.def -->
<!-- @c Please *DO NOT* edit manually. -->

**Nombre de ajuste**

<!-- @opindex mtune -->

### -mtune=processor-string

Optimiza la salida para el procesador indicado, especificado mediante la microarquitectura o un nombre de CPU concreto. Los valores permitidos para esta opción son:

- `generic`
- `rocket`
- `sifive-3-series`
- `sifive-5-series`
- `sifive-7-series`
- `sifive-p400-series`
- `sifive-p600-series`
- `tt-ascalon-d8`
- `thead-c906`
- `xt-c908`
- `xt-c908v`
- `xt-c910`
- `xt-c910v2`
- `xt-c920`
- `xt-c920v2`
- `xiangshan-nanhu`
- `xiangshan-kunminghu`
- `spacemit-x60`
- `generic-ooo`
- `size`
- `mips-p8700`
- `andes-25-series`
- `andes-23-series`
- `andes-45-series`

Y todas las opciones válidas para `-mcpu=`.



<!-- Bloque 0140, invoke.texi 31191–31444 -->

Cuando no se especifica `-mtune=`, GCC utiliza la configuración de `-mcpu`. El valor predeterminado es `generic` si no se especifica ninguna de las dos.

La elección `size` no está destinada a los usuarios finales. Se utiliza cuando se especifica `-Os`. Sustituye la información de costes de instrucciones proporcionada por `-mtune=`, pero no la información de la canalización. Esto ayuda a reducir el tamaño del código manteniendo un buen rendimiento.

<!-- @opindex mpreferred-stack-boundary -->

### -mpreferred-stack-boundary=num

Intenta mantener el límite de la pila alineado a un límite de 2 elevado a *num* bytes. Si no se especifica `-mpreferred-stack-boundary`, el valor predeterminado es 4 (16 bytes o 128 bits).

**Advertencia:** si se utiliza esta opción, se deben construir todos los módulos con el mismo valor, incluidas todas las bibliotecas. Esto incluye las bibliotecas del sistema y los módulos de inicio.

<!-- @opindex msmall-data-limit -->

### -msmall-data-limit=n

Coloca los datos globales y estáticos menores de *n* bytes en una sección especial (en algunos objetivos).

<!-- @opindex msave-restore -->

<!-- @opindex mno-save-restore -->

### -msave-restore
### -mno-save-restore

Utiliza (o no) código de prólogo y epílogo más pequeño, pero más lento, que emplea llamadas a funciones de biblioteca. El valor predeterminado es utilizar prólogos y epílogos rápidos en línea.

<!-- @opindex mmovcc -->

<!-- @opindex mno-movcc -->

### -mmovcc
### -mno-movcc

Genera (o no) secuencias de código de movimiento condicional sin bifurcaciones, incluso para objetivos que no disponen de instrucciones específicas para operaciones condicionales. Si está habilitada, se producen secuencias de operaciones de ALU utilizando instrucciones de la ISA entera base cuando resulta rentable.

<!-- @opindex minline-atomics -->

<!-- @opindex mno-inline-atomics -->

### -minline-atomics
### -mno-inline-atomics

Utiliza (o no) código de emulación de operaciones atómicas sobre unidades inferiores a una palabra, más pequeño pero más lento, que emplea llamadas a funciones de libatomic. El valor predeterminado es utilizar operaciones atómicas rápidas en línea sobre unidades inferiores a una palabra que no requieren libatomic.

<!-- @opindex minline-strlen -->

<!-- @opindex mno-inline-strlen -->

### -minline-strlen
### -mno-inline-strlen

Intenta (o no) expandir en línea las llamadas a `strlen` cuando sea posible. La expansión en línea solo puede realizarse si la cadena está correctamente alineada y se dispone de instrucciones para el procesamiento acelerado. El valor predeterminado es expandir en línea las llamadas a `strlen`.

<!-- @opindex minline-strcmp -->

<!-- @opindex mno-inline-strcmp -->

### -minline-strcmp
### -mno-inline-strcmp

Intenta (o no) expandir en línea las llamadas a `strcmp` cuando sea posible. La expansión en línea solo puede realizarse si las cadenas están correctamente alineadas y se dispone de instrucciones para el procesamiento acelerado. El valor predeterminado es expandir en línea las llamadas a `strcmp`.

<!-- @opindex minline-strncmp -->

<!-- @opindex mno-inline-strncmp -->

### -minline-strncmp
### -mno-inline-strncmp

Intenta (o no) expandir en línea las llamadas a `strncmp` cuando sea posible. La expansión en línea solo puede realizarse si las cadenas están correctamente alineadas y se dispone de instrucciones para el procesamiento acelerado. El valor predeterminado es expandir en línea las llamadas a `strncmp`.

<!-- @opindex mstringop-strategy -->

### -mstringop-strategy=strategy

Especifica una estrategia concreta para expandir en línea las operaciones de cadenas y memoria. *strategy* puede ser `auto`, `libcall`, `scalar` o `vector`.

<!-- @opindex mshorten-memrefs -->

<!-- @opindex mno-shorten-memrefs -->

### -mshorten-memrefs
### -mno-shorten-memrefs

Intenta (o no) aprovechar más las instrucciones comprimidas de carga/almacenamiento sustituyendo una carga/almacenamiento de «registro base + desplazamiento grande» por una nueva carga/almacenamiento de «nueva base + desplazamiento pequeño». Si la nueva base se almacena en un registro que admite la codificación comprimida, la nueva carga/almacenamiento puede comprimirse. Actualmente se dirige únicamente a las cargas y almacenamientos de enteros de 32 bits.

<!-- @opindex mstrict-align -->

<!-- @opindex mno-strict-align -->

### -mstrict-align
### -mno-strict-align

No genera (o genera) accesos no alineados a memoria. El valor predeterminado se establece en función de si el procesador para el que se optimiza admite accesos no alineados rápidos.

<!-- @opindex mscalar-strict-align -->

<!-- @opindex mno-scalar-strict-align -->

### -mscalar-strict-align
### -mno-scalar-strict-align

No genera (o genera) accesos no alineados a memoria. El valor predeterminado se establece en función de si el procesador para el que se optimiza admite accesos no alineados rápidos. Es un alias de `-mstrict-align`.

<!-- @opindex mvector-strict-align -->

<!-- @opindex mno-vector-strict-align -->

### -mvector-strict-align
### -mno-vector-strict-align

No genera (o genera) accesos vectoriales no alineados a memoria. El valor predeterminado está desactivado, salvo que el procesador para el que se optimiza admita explícitamente accesos vectoriales a memoria con elementos no alineados.

<!-- @opindex mmax-vectorization -->

<!-- @opindex mno-max-vectorization -->

### -mmax-vectorization
### -mno-max-vectorization

Habilita o deshabilita una modificación del modelo de costes del vectorizador que hace que la vectorización siempre parezca rentable. A diferencia de `-fno-vect-cost-model` o `-fvect-cost-model=unlimited`, esta opción no desactiva la comparación de costes entre distintos modos vectoriales.

<!-- @opindex mcmodel= -->

<!-- @opindex mcmodel=medlow -->

### -mcmodel=medlow

Genera código para el modelo de código medio-bajo. El programa y sus símbolos definidos estáticamente deben encontrarse dentro de un único intervalo de direcciones de 2 GiB y deben situarse entre las direcciones absolutas −2 GiB y +2 GiB. Los programas pueden enlazarse estática o dinámicamente. Es el modelo de código predeterminado, salvo que GCC se haya configurado con `--with-cmodel=` especificando otro modelo predeterminado.

<!-- @opindex mcmodel=medany -->

### -mcmodel=medany

Genera código para el modelo de código medio-cualquiera. El programa y sus símbolos definidos estáticamente deben encontrarse dentro de cualquier intervalo único de direcciones de 2 GiB. Los programas pueden enlazarse estática o dinámicamente.

El código generado por el modelo medio-cualquiera es independiente de la posición, pero no se garantiza que funcione correctamente al enlazarlo en ejecutables o bibliotecas independientes de la posición.

<!-- @opindex mcmodel=large -->

### -mcmodel=large

Genera código para un modelo de código grande, sin restricciones sobre el tamaño o la ubicación de los símbolos.

<!-- @opindex mexplicit-relocs -->

<!-- @opindex mno-explicit-relocs -->

### -mexplicit-relocs
### -mno-explicit-relocs

Utiliza (o no) operadores de reubicación del ensamblador al tratar direcciones simbólicas. La alternativa es utilizar macros del ensamblador, lo que puede limitar la optimización.

<!-- @opindex mrelax -->

<!-- @opindex mno-relax -->

### -mrelax
### -mno-relax

Aprovecha las relajaciones del enlazador para reducir el número de instrucciones necesarias para materializar las direcciones de los símbolos. El valor predeterminado es aprovechar las relajaciones del enlazador.

<!-- @opindex mriscv-attribute -->

<!-- @opindex mno-riscv-attribute -->

### -mriscv-attribute
### -mno-riscv-attribute

Emite (o no) el atributo RISC-V para registrar información adicional en los objetos ELF. Esta característica requiere al menos binutils 2.32.

<!-- @opindex mcsr-check -->

<!-- @opindex mno-csr-check -->

### -mcsr-check
### -mno-csr-check

Habilita o deshabilita la comprobación de CSR.

<!-- @opindex momit-leaf-frame-pointer -->

<!-- @opindex mno-omit-leaf-frame-pointer -->

### -momit-leaf-frame-pointer

No mantiene el puntero al marco de pila en un registro para las funciones hoja. Esto evita las instrucciones para guardar, establecer y restaurar los punteros al marco y deja disponible un registro adicional en las funciones hoja.

<!-- @opindex malign-data -->

### -malign-data=type

Controla cómo alinea GCC las variables y constantes de tipos matriz, estructura o unión. Los valores admitidos para *type* son `xlen`, que utiliza la anchura del registro x como valor de alineación, y `natural`, que utiliza la alineación natural. `xlen` es el valor predeterminado.

<!-- @opindex mbig-endian -->

### -mbig-endian

Genera código big-endian. Es el valor predeterminado cuando GCC está configurado para un objetivo `riscv64be-*-*` o `riscv32be-*-*`. El soporte de RISC-V big-endian es experimental. La ABI aún no es estable y podría cambiar de forma incompatible en versiones futuras.

<!-- @opindex mlittle-endian -->

### -mlittle-endian

Genera código little-endian. Es el valor predeterminado cuando GCC está configurado para un objetivo `riscv64-*-*` o `riscv32-*-*`, pero no para un objetivo `riscv64be-*-*` o `riscv32be-*-*`.

<!-- @opindex mstack-protector-guard -->

<!-- @opindex mstack-protector-guard-reg -->

<!-- @opindex mstack-protector-guard-offset -->

### -mstack-protector-guard=guard
### -mstack-protector-guard-reg=reg
### -mstack-protector-guard-offset=offset

Genera código de protección de la pila utilizando un canario en *guard*. Las ubicaciones admitidas son `global` para un canario global o `tls` para un canario por hilo en el bloque TLS.

Con esta última elección, las opciones `-mstack-protector-guard-reg=reg` y `-mstack-protector-guard-offset=offset` especifican además qué registro se utiliza como registro base para leer el canario y desde qué desplazamiento respecto de ese registro base. No hay un registro ni un desplazamiento predeterminados, ya que esto está destinado exclusivamente al uso dentro del kernel Linux.

<!-- @opindex mtls-dialect=desc -->

### -mtls-dialect=desc

Utiliza descriptores TLS como mecanismo de almacenamiento local al hilo para los accesos dinámicos a variables TLS.

<!-- @opindex mtls-dialect=trad -->

### -mtls-dialect=trad

Utiliza TLS tradicional como mecanismo de almacenamiento local al hilo para los accesos dinámicos a variables TLS. Es el valor predeterminado.

<!-- @opindex mrvv-vector-bits -->

### -mrvv-vector-bits=value

Especifica cómo se interpreta el número de bits de un registro vectorial RVV, tomado de la opción `-march=`. El parámetro *value* se especifica como una palabra clave de cadena y puede ser `scalable` o `zvl`. El valor predeterminado es `scalable`, que indica a GCC que interprete el número como un mínimo, mientras que `zvl` indica a GCC que utilice exactamente el número de bits especificado.

<!-- @opindex mrvv-max-lmul -->

### -mrvv-max-lmul=value

Esta opción permite controlar explícitamente el multiplicador máximo de longitud (LMUL) utilizado al generar código para las extensiones vectoriales RISC-V (RVV). El parámetro *value* se especifica como una palabra clave de cadena y puede ser `m1`, `m2`, `m4`, `m8` o `dynamic`. El valor predeterminado es `m1` por compatibilidad con el hardware existente que no admite las otras opciones.

<!-- @opindex madjust-lmul-cost -->

<!-- @opindex mno-adjust-lmul-cost -->

<!-- Bloque 0141, invoke.texi 31445–31701 -->

### -madjust-lmul-cost
### -mno-adjust-lmul-cost

Esta opción ajusta el modelo de costes utilizado para planificar las instrucciones vectoriales, de modo que multiplica la latencia de las instrucciones por el multiplicador de longitud RVV, LMUL. Está deshabilitada de forma predeterminada.

<!-- @opindex mautovec-segment -->

<!-- @opindex mno-autovec-segment -->

### -mautovec-segment
### -mno-autovec-segment

Habilita o deshabilita la generación de instrucciones vectoriales de carga/almacenamiento de segmentos. Esta opción está habilitada de forma predeterminada.

<!-- @end table -->

<!-- @node RL78 Options -->

## Opciones de RL78

<!-- @table @gcctabopt -->

<!-- @cindex RL78 Options -->

<!-- @opindex msim -->

<!-- @opindex mno-sim -->

### -msim

Enlaza bibliotecas adicionales del objetivo para admitir el funcionamiento dentro de un simulador.

<!-- @opindex mmul -->

### -mmul=none
### -mmul=g10
### -mmul=g13
### -mmul=g14
### -mmul=rl78

Especifica el tipo de soporte de multiplicación y división por hardware que se utilizará. El más simple es `none`, que utiliza software tanto para la multiplicación como para la división. Es el valor predeterminado. El valor `g13` corresponde al periférico de multiplicación/división por hardware presente en los objetivos RL78/G13 (núcleo S2). El valor `g14` selecciona el uso de las instrucciones de multiplicación y división admitidas por los componentes RL78/G14 (núcleo S3). El valor `rl78` es un alias de `g14` y el valor `mg10` es un alias de `none`.

Además, se define una macro del preprocesador de C en función de la configuración de esta opción. Los valores posibles son: `__RL78_MUL_NONE__`, `__RL78_MUL_G13__` o `__RL78_MUL_G14__`.

<!-- @opindex mcpu -->

### -mcpu=g10
### -mcpu=g13
### -mcpu=g14
### -mcpu=rl78

Especifica el núcleo RL78 objetivo. El valor predeterminado es el núcleo G14, también conocido como núcleo S3 o simplemente RL78. El núcleo G13 o S2 no dispone de instrucciones de multiplicación o división; en su lugar utiliza un periférico de hardware para estas operaciones. El núcleo G10 o S1 no dispone de bancos de registros, por lo que utiliza una convención de llamadas diferente.

Si se establece esta opción, también selecciona el tipo de soporte de multiplicación por hardware que se utilizará, salvo que se sustituya mediante una opción `-mmul=none` explícita en la línea de órdenes. Así, especificar `-mcpu=g13` habilita el uso del periférico de multiplicación por hardware G13 y especificar `-mcpu=g10` deshabilita por completo el uso de multiplicaciones por hardware.

Cabe señalar que, aunque el núcleo RL78/G14 es el objetivo predeterminado, especificar `-mcpu=g14` o `-mcpu=rl78` en la línea de órdenes sí cambia el comportamiento de la cadena de herramientas, ya que también habilita el soporte de multiplicación por hardware G14. Si estas opciones no se especifican en la línea de órdenes, se utilizan rutinas de multiplicación por software, aunque el código tenga como objetivo el núcleo RL78. Esto se hace por compatibilidad hacia atrás con cadenas de herramientas anteriores que no disponían de soporte de multiplicación y división por hardware.

Además, se define una macro del preprocesador de C en función de la configuración de esta opción. Los valores posibles son: `__RL78_G10__`, `__RL78_G13__` o `__RL78_G14__`.

<!-- @opindex mg10 -->

<!-- @opindex mg13 -->

<!-- @opindex mg14 -->

<!-- @opindex mrl78 -->

### -mg10
### -mg13
### -mg14
### -mrl78

Son alias de la opción `-mcpu=` correspondiente. Se proporcionan por compatibilidad hacia atrás.

<!-- @opindex mallregs -->

<!-- @opindex mno-allregs -->

### -mallregs

Permite al compilador utilizar todos los registros disponibles. De forma predeterminada, los registros `r24..r31` están reservados para su uso en manejadores de interrupciones. Con esta opción habilitada, estos registros también pueden utilizarse en funciones ordinarias.

<!-- @opindex mrelax -->

<!-- @opindex mno-relax -->

### -mrelax
### -mno-relax

Habilita o deshabilita la relajación del ensamblador y del enlazador. Está habilitada de forma predeterminada con `-Os`.

<!-- @opindex mes0 -->

<!-- @opindex mno-es0 -->

### -mes0

Supone que `ES` es cero durante toda la ejecución del programa y lo utiliza para direccionar datos de solo lectura.

<!-- @opindex msave-mduc-in-interrupts -->

<!-- @opindex mno-save-mduc-in-interrupts -->

### -msave-mduc-in-interrupts
### -mno-save-mduc-in-interrupts

Especifica que las funciones manejadoras de interrupciones deben preservar los registros MDUC. Esto solo es necesario si el código normal pudiera utilizar los registros MDUC, por ejemplo, porque realiza operaciones de multiplicación y división. El valor predeterminado es ignorar los registros MDUC, ya que esto hace que los manejadores de interrupciones sean más rápidos. Es necesario pasar la opción de objetivo `-mg13` para que esto funcione, puesto que esta característica solo está disponible en el objetivo G13 (núcleo S2). Los registros MDUC solo se guardan si el manejador de interrupciones realiza una operación de multiplicación o división o si llama a otra función.

<!-- @end table -->

<!-- @node RS/6000 and PowerPC Options -->

## Opciones de IBM RS/6000 y PowerPC

Estas opciones `-m` están definidas para IBM RS/6000 y PowerPC:

<!-- @table @gcctabopt -->

<!-- @cindex RS/6000 and PowerPC Options -->

<!-- @cindex IBM RS/6000 and PowerPC Options -->

<!-- @opindex mcpu -->

### -mcpu=cpu_type

Establece el tipo de arquitectura, el uso de registros y los parámetros de planificación de instrucciones para el tipo de máquina *cpu_type*. Los valores admitidos para *cpu_type* son: `401`, `403`, `405`, `405fp`, `440`, `440fp`, `464`, `464fp`, `476`, `476fp`, `505`, `601`, `602`, `603`, `603e`, `604`, `604e`, `620`, `630`, `740`, `7400`, `7450`, `750`, `801`, `821`, `823`, `860`, `970`, `8540`, `a2`, `e300c2`, `e300c3`, `e500mc`, `e500mc64`, `e5500`, `e6500`, `ec603e`, `G3`, `G4`, `G5`, `titan`, `power3`, `power4`, `power5`, `power5+`, `power6`, `power6x`, `power7`, `power8`, `power9`, `power10`, `power11`, `powerpc`, `powerpc64`, `powerpc64le`, `rs64` y `native`.

`-mcpu=powerpc`, `-mcpu=powerpc64` y `-mcpu=powerpc64le` especifican tipos de máquina de arquitectura PowerPC pura de 32 bits (cualquiera de los órdenes de bytes), PowerPC de 64 bits big-endian y PowerPC de 64 bits little-endian, respectivamente, suponiendo un modelo de procesador genérico apropiado a efectos de planificación.

Especificar `native` como tipo de CPU detecta y selecciona la opción de arquitectura correspondiente al procesador anfitrión del sistema que realiza la compilación. `-mcpu=native` no tiene efecto si GCC no reconoce el procesador.

Las demás opciones especifican un procesador concreto. El código generado con esas opciones funciona mejor en dicho procesador y puede no funcionar en absoluto en otros.

Las opciones `-mcpu` habilitan o deshabilitan automáticamente las siguientes opciones:

```text
-maltivec  -mfprnd  -mhard-float  -mmfcrf  -mmultiple
-mpopcntb  -mpopcntd  -mpowerpc64
-mpowerpc-gpopt  -mpowerpc-gfxopt
-mmulhw  -mdlmzb  -mmfpgpr  -mvsx
-mcrypto  -mhtm  -mpower8-fusion
-mquad-memory  -mquad-memory-atomic  -mfloat128
-mfloat128-hardware  -mprefixed  -mpcrel  -mmma
-mrop-protect
```

Las opciones concretas establecidas para una CPU determinada varían entre versiones del compilador, en función de qué configuración parezca producir código óptimo para esa CPU; no reflejan necesariamente las capacidades reales del hardware. Si se desea establecer una opción individual en un valor concreto, puede especificarla después de la opción `-mcpu`, como en `-mcpu=970 -mno-altivec`.

En AIX, las opciones `-maltivec` y `-mpowerpc64` no se habilitan ni deshabilitan actualmente mediante la opción `-mcpu`, porque AIX no admite por completo estas opciones. Pueden habilitarse o deshabilitarse individualmente si se tiene la certeza de que funcionarán en el entorno de ejecución.

En los demás casos, recomendamos utilizar la opción `-mcpu=cpu_type` en lugar de las opciones que controlan la generación de instrucciones específicas.

<!-- @opindex mtune -->

### -mtune=cpu_type

Establece los parámetros de planificación de instrucciones para el tipo de máquina *cpu_type*, pero no establece el tipo de arquitectura ni el uso de registros, como hace `-mcpu=cpu_type`. Se utilizan los mismos valores de *cpu_type* para `-mtune` que para `-mcpu`. Si se especifican ambas, el código generado utiliza la arquitectura y los registros establecidos por `-mcpu`, pero los parámetros de planificación establecidos por `-mtune`.

<!-- @opindex mpowerpc64 -->

<!-- @opindex mno-powerpc64 -->

### -mpowerpc64
### -mno-powerpc64

La opción `-mpowerpc64` permite a GCC generar las instrucciones adicionales de 64 bits presentes en la arquitectura PowerPC64 completa y tratar los GPR como cantidades de doble palabra de 64 bits. El valor predeterminado de GCC es `-mno-powerpc64`.

<!-- @opindex mcmodel= -->

<!-- @opindex mcmodel=small -->

### -mcmodel=small

Genera código PowerPC64 para el modelo pequeño: la TOC está limitada a 64k.

<!-- @opindex mcmodel=medium -->

### -mcmodel=medium

Genera código PowerPC64 para el modelo medio: la TOC y otros datos estáticos pueden alcanzar un tamaño total de 4G. Es el valor predeterminado para Linux de 64 bits.

<!-- @opindex mcmodel=large -->

### -mcmodel=large

Genera código PowerPC64 para el modelo grande: la TOC puede tener un tamaño de hasta 4G. Los demás datos y el código están limitados únicamente por el espacio de direcciones de 64 bits.

<!-- @opindex mprofile-kernel -->

<!-- @opindex mno-profile-kernel -->

### -mprofile-kernel

Esta opción está disponible en objetivos PowerPC64 GNU/Linux. Cuando se utiliza con `-pg`, hace que las llamadas a `mcount` se inserten antes del prólogo de la función en lugar de después.

<!-- @opindex maltivec -->

<!-- @opindex mno-altivec -->

### -maltivec
### -mno-altivec

Genera código que utiliza (o no utiliza) instrucciones AltiVec y también habilita el uso de funciones incorporadas que permiten acceder más directamente al conjunto de instrucciones AltiVec. Es posible que también deba establecer `-mabi=altivec` para ajustar la ABI actual con las ampliaciones de ABI de AltiVec.

Cuando se utiliza `-maltivec`, el orden de los elementos para los intrínsecos AltiVec, como `vec_splat`, `vec_extract` y `vec_insert`, coincide con el orden de los elementos de una matriz correspondiente al orden de bytes del objetivo. Es decir, el elemento cero identifica el elemento situado más a la izquierda en un registro vectorial cuando el objetivo es una plataforma big-endian, e identifica el situado más a la derecha cuando el objetivo es una plataforma little-endian.

<!-- @opindex mpowerpc-gpopt -->

<!-- @opindex mno-powerpc-gpopt -->

<!-- Bloque 0142, invoke.texi 31702–31965 -->

### -mpowerpc-gpopt
### -mno-powerpc-gpopt

Especificar `-mpowerpc-gpopt` permite a GCC utilizar las instrucciones opcionales de la arquitectura PowerPC del grupo de propósito general (General Purpose), incluida la raíz cuadrada de coma flotante. Especificar

<!-- Nota editorial: la palabra final «Specifying» queda sin continuación en el fragmento original; se conserva sin completar la frase. -->

<!-- @opindex mpowerpc-gfxopt -->

<!-- @opindex mno-powerpc-gfxopt -->

### -mpowerpc-gfxopt
### -mno-powerpc-gfxopt

`-mpowerpc-gfxopt` permite a GCC utilizar las instrucciones opcionales de la arquitectura PowerPC del grupo de gráficos (Graphics), incluida la selección de coma flotante.

<!-- @opindex mmfcrf -->

<!-- @opindex mno-mfcrf -->

### -mmfcrf
### -mno-mfcrf

La opción `-mmfcrf` permite a GCC generar la instrucción de movimiento desde un campo del registro de condición, implementada en el procesador POWER4 y otros procesadores que admiten la arquitectura PowerPC V2.01.

<!-- @opindex mpopcntb -->

<!-- @opindex mno-popcntb -->

### -mpopcntb
### -mno-popcntb

La opción `-mpopcntb` permite a GCC generar la instrucción de recuento de bits a uno y la de estimación del recíproco de coma flotante de precisión doble, implementadas en el procesador POWER5 y otros procesadores que admiten la arquitectura PowerPC V2.02.

<!-- @opindex mpopcntd -->

<!-- @opindex mno-popcntd -->

### -mpopcntd
### -mno-popcntd

La opción `-mpopcntd` permite a GCC generar la instrucción de recuento de bits a uno implementada en el procesador POWER7 y otros procesadores que admiten la arquitectura PowerPC V2.06.

<!-- @opindex mfprnd -->

<!-- @opindex mno-fprnd -->

### -mfprnd
### -mno-fprnd

La opción `-mfprnd` permite a GCC generar las instrucciones de redondeo de coma flotante a entero implementadas en el procesador POWER5+ y otros procesadores que admiten la arquitectura PowerPC V2.03.

<!-- @opindex mcmpb -->

<!-- @opindex mno-cmpb -->

### -mcmpb
### -mno-cmpb

La opción `-mcmpb` permite a GCC generar la instrucción de comparación de bytes implementada en el procesador POWER6 y otros procesadores que admiten la arquitectura PowerPC V2.05.

<!-- @opindex mhard-dfp -->

<!-- @opindex mno-hard-dfp -->

### -mhard-dfp
### -mno-hard-dfp

La opción `-mhard-dfp` permite a GCC generar las instrucciones de coma flotante decimal implementadas en algunos procesadores POWER.

<!-- @opindex mvrsave -->

<!-- @opindex mno-vrsave -->

### -mvrsave
### -mno-vrsave

Genera instrucciones VRSAVE al generar código AltiVec.

<!-- @opindex msecure-plt -->

### -msecure-plt

Genera código que permite a `ld` y `ld.so` construir ejecutables y bibliotecas compartidas con secciones `.plt` y `.got` no ejecutables. Es una opción de la ABI SYSV de PowerPC de 32 bits.

<!-- @opindex mbss-plt -->

### -mbss-plt

Genera código que utiliza una sección `.plt` en BSS que `ld.so` rellena, y requiere secciones `.plt` y `.got` que sean tanto escribibles como ejecutables. Es una opción de la ABI SYSV de PowerPC de 32 bits.

<!-- @opindex msplit-patch-nops -->

<!-- @opindex mno-split-patch-nops -->

### -msplit-patch-nops

Al añadir NOP para una zona parcheable mediante la opción `-fpatchable-function-entry`, emite los NOP «anteriores» delante del punto de entrada global y los NOP «posteriores» después del punto de entrada local. Esto hace que la secuencia de NOP no sea consecutiva cuando se genera un punto de entrada global. Sin esta opción, los NOP se emiten directamente antes y después del punto de entrada local, por lo que son consecutivos, pero los puntos de entrada global y local quedan más separados. Si solo se genera un punto de entrada, esta opción no tiene efecto.

<!-- @opindex misel -->

<!-- @opindex mno-isel -->

### -misel
### -mno-isel

Esta opción habilita o deshabilita la generación de instrucciones ISEL.

<!-- @opindex mvsx -->

<!-- @opindex mno-vsx -->

### -mvsx
### -mno-vsx

Genera código que utiliza (o no utiliza) instrucciones vectoriales/escalares (VSX) y también habilita el uso de funciones incorporadas que permiten acceder más directamente al conjunto de instrucciones VSX.

<!-- @opindex mcrypto -->

<!-- @opindex mno-crypto -->

### -mcrypto
### -mno-crypto

Habilita (o deshabilita) el uso de las funciones incorporadas que permiten acceder directamente a las instrucciones criptográficas añadidas en la versión 2.07 de la ISA PowerPC.

<!-- @opindex mhtm -->

<!-- @opindex mno-htm -->

### -mhtm
### -mno-htm

Habilita (o deshabilita) el uso de las funciones incorporadas que permiten acceder directamente a las instrucciones de memoria transaccional por hardware (HTM) añadidas en la versión 2.07 de la ISA PowerPC.

<!-- @opindex mpower8-fusion -->

<!-- @opindex mno-power8-fusion -->

### -mpower8-fusion
### -mno-power8-fusion

Genera código que mantiene (o no mantiene) adyacentes algunas operaciones enteras, de modo que las instrucciones puedan fusionarse en procesadores power8 y posteriores.

<!-- @opindex mquad-memory -->

<!-- @opindex mno-quad-memory -->

### -mquad-memory
### -mno-quad-memory

Genera código que utiliza (o no utiliza) las instrucciones de memoria de palabra cuádruple no atómicas. La opción `-mquad-memory` requiere utilizar el modo de 64 bits.

<!-- @opindex mquad-memory-atomic -->

<!-- @opindex mno-quad-memory-atomic -->

### -mquad-memory-atomic
### -mno-quad-memory-atomic

Genera código que utiliza (o no utiliza) las instrucciones de memoria de palabra cuádruple atómicas. La opción `-mquad-memory-atomic` requiere utilizar el modo de 64 bits.

<!-- @opindex mfloat128 -->

<!-- @opindex mno-float128 -->

### -mfloat128
### -mno-float128

Habilita o deshabilita la palabra clave `__float128` para coma flotante IEEE de 128 bits y utiliza bien emulación por software para coma flotante IEEE de 128 bits, bien instrucciones de hardware.

El conjunto de instrucciones VSX (`-mvsx`) debe estar habilitado para utilizar el soporte de coma flotante IEEE de 128 bits. La coma flotante IEEE de 128 bits solo se admite en Linux.

El valor predeterminado de `-mfloat128` está habilitado en sistemas PowerPC Linux que utilizan el conjunto de instrucciones VSX y deshabilitado en otros sistemas.

Si se utiliza el conjunto de instrucciones ISA 3.0 (`-mcpu=power9`) en un sistema de 64 bits, el soporte de coma flotante IEEE de 128 bits también habilita la generación de instrucciones de coma flotante IEEE de 128 bits de la ISA 3.0. En caso contrario, si no especifica la generación de instrucciones de la ISA 3.0 o si el objetivo es un sistema big-endian de 32 bits, la coma flotante IEEE de 128 bits se gestiona mediante emulación por software.

<!-- @opindex mfloat128-hardware -->

<!-- @opindex mno-float128-hardware -->

### -mfloat128-hardware
### -mno-float128-hardware

Habilita o deshabilita el uso de instrucciones de hardware de la ISA 3.0 para admitir el tipo de datos `__float128`.

El valor predeterminado de `-mfloat128-hardware` está habilitado en sistemas PowerPC Linux que utilizan el conjunto de instrucciones ISA 3.0 y deshabilitado en otros sistemas.

<!-- @opindex m32 -->

<!-- @opindex m64 -->

### -m32
### -m64

Genera código para entornos de 32 o 64 bits de objetivos Darwin y SVR4 (incluido GNU/Linux). El entorno de 32 bits establece `int`, `long` y los punteros en 32 bits y genera código que funciona en cualquier variante de PowerPC. El entorno de 64 bits establece `int` en 32 bits y `long` y los punteros en 64 bits, y genera código para PowerPC64, al igual que `-mpowerpc64`.

<!-- @opindex mfull-toc -->

<!-- @opindex mno-full-toc -->

<!-- @opindex mfp-in-toc -->

<!-- @opindex mno-fp-in-toc -->

<!-- @opindex msum-in-toc -->

<!-- @opindex mno-sum-in-toc -->

<!-- @opindex mminimal-toc -->

<!-- @opindex mno-minimal-toc -->

### -mfull-toc
### -mno-fp-in-toc
### -mno-sum-in-toc
### -mminimal-toc

Modifica la generación de la TOC (tabla de contenidos, Table Of Contents), que se crea para cada archivo ejecutable. La opción `-mfull-toc` se selecciona de forma predeterminada. En ese caso, GCC asigna al menos una entrada de la TOC para cada referencia única a una variable no automática en el programa. GCC también coloca constantes de coma flotante en la TOC. Sin embargo, solo hay 16.384 entradas disponibles en la TOC.

Si recibe un mensaje de error del enlazador que indica que ha desbordado el espacio disponible en la TOC, puede reducir la cantidad de espacio de la TOC utilizado mediante las opciones `-mno-fp-in-toc` y `-mno-sum-in-toc`. `-mno-fp-in-toc` impide que GCC coloque constantes de coma flotante en la TOC y `-mno-sum-in-toc` obliga a GCC a generar código para calcular la suma de una dirección y una constante en tiempo de ejecución, en lugar de colocar dicha suma en la TOC. Se puede especificar una o ambas opciones. Cada una hace que GCC produzca código muy ligeramente más lento y más grande, a cambio de ahorrar espacio en la TOC.

Si sigue quedándose sin espacio en la TOC aun cuando se especifican ambas opciones, especifíquese en su lugar `-mminimal-toc`. Esta opción hace que GCC cree una sola entrada de la TOC por cada archivo. Cuando se especifica esta opción, GCC produce código más lento y más grande, pero que utiliza muy poco espacio de la TOC. Quizá desee utilizar esta opción únicamente en archivos que contengan código que se ejecuta con menor frecuencia.

<!-- @opindex maix64 -->

<!-- @opindex maix32 -->

### -maix64
### -maix32

Habilita la ABI y la convención de llamadas AIX de 64 bits: punteros de 64 bits, tipo `long` de 64 bits y la infraestructura necesaria para admitirlos. Especificar `-maix64` implica `-mpowerpc64`, mientras que `-maix32` deshabilita la ABI de 64 bits e implica `-mno-powerpc64`. El valor predeterminado de GCC es `-maix32`.

<!-- @opindex mxl-compat -->

<!-- @opindex mno-xl-compat -->

### -mxl-compat
### -mno-xl-compat

Produce código que se ajusta más estrechamente a la semántica de los compiladores IBM XL al utilizar una ABI compatible con AIX. Pasa los argumentos de coma flotante de las funciones con prototipo en la pila más allá del área de guardado de registros (RSA), además de en los FPR de argumentos. No supone que el double más significativo de un valor long double de 128 bits esté redondeado correctamente al comparar valores y convertir a double. Utiliza nombres de símbolos XL para las rutinas de soporte de long double.

La convención de llamadas AIX se amplió, pero no se documentó inicialmente, para tratar un caso poco común de C de K&R en el que se llama con menos argumentos de los declarados a una función que toma la dirección de sus argumentos. Los compiladores IBM XL acceden desde la pila a los argumentos de coma flotante que no caben en la RSA cuando se compila una subrutina sin optimización. Dado que almacenar siempre los argumentos de coma flotante en la pila es ineficiente y rara vez necesario, esta opción no está habilitada de forma predeterminada y solo es necesaria al llamar a subrutinas compiladas por compiladores IBM XL sin optimización.

<!-- @opindex mpe -->



<!-- Bloque 0143, invoke.texi 31966–32239 -->

### -mpe
Admite IBM RS/6000 SP Parallel Environment (PE). Enlaza una aplicación escrita para utilizar paso de mensajes con código especial de inicio que permite ejecutarla. El sistema debe tener PE instalado en la ubicación estándar (`/usr/lpp/ppe.poe/`), o debe sustituirse el archivo `specs` mediante la opción `-specs=` para especificar el directorio correspondiente. Parallel Environment no admite hilos, por lo que las opciones `-mpe` y `-pthread` son incompatibles.

<!-- @opindex malign-natural -->

<!-- @opindex malign-power -->

### -malign-natural
### -malign-power
En AIX, Darwin de 32 bits y PowerPC GNU/Linux de 64 bits, `-malign-natural` sustituye la alineación definida por la ABI de los tipos de mayor tamaño, como los double de coma flotante, por su alineación natural basada en el tamaño. `-malign-power` indica a GCC que siga las reglas de alineación especificadas por la ABI. GCC utiliza por defecto la alineación estándar definida en la ABI.

En Darwin de 64 bits, la alineación natural es la predeterminada y `-malign-power` no está admitida.

<!-- @opindex msoft-float -->

<!-- @opindex mhard-float -->

### -msoft-float
### -mhard-float
Genera código que no utiliza (utiliza) el conjunto de registros de coma flotante. Se proporciona emulación de coma flotante por software si se utiliza `-msoft-float` y pasa esta opción a GCC al enlazar.

<!-- @opindex mmultiple -->

<!-- @opindex mno-multiple -->

### -mmultiple
### -mno-multiple
Genera código que utiliza (no utiliza) las instrucciones de carga múltiple de palabras y almacenamiento múltiple de palabras. Estas instrucciones se generan de forma predeterminada en sistemas POWER y no se generan en sistemas PowerPC. No se utilice `-mmultiple` en sistemas PowerPC little-endian, pues estas instrucciones no funcionan cuando el procesador está en modo little-endian. Las excepciones son PPC740 y PPC750, que permiten estas instrucciones en modo little-endian.

<!-- @opindex mupdate -->

<!-- @opindex mno-update -->

### -mupdate
### -mno-update
Genera código que utiliza (no utiliza) instrucciones de carga o almacenamiento que actualizan el registro base con la dirección de la posición de memoria calculada. Estas instrucciones se generan de forma predeterminada. Si se utiliza `-mno-update`, hay un pequeño intervalo entre la actualización del puntero de pila y el almacenamiento de la dirección del marco anterior, lo que significa que el código que recorre los marcos de pila durante interrupciones o señales puede obtener datos corruptos.

<!-- @opindex mavoid-indexed-addresses -->

<!-- @opindex mno-avoid-indexed-addresses -->

### -mavoid-indexed-addresses
### -mno-avoid-indexed-addresses
Genera código que intenta evitar (no evitar) el uso de instrucciones de carga o almacenamiento indexados. Estas instrucciones pueden penalizar el rendimiento en procesadores Power6 en ciertas situaciones, como al recorrer grandes matrices que cruzan un límite de 16M. Esta opción está habilitada por defecto cuando el objetivo es Power6 y deshabilitada en los demás casos.

<!-- @opindex mfused-madd -->

<!-- @opindex mno-fused-madd -->

### -mfused-madd
### -mno-fused-madd
Genera código que utiliza (no utiliza) instrucciones de multiplicación y acumulación de coma flotante. Estas instrucciones se generan de forma predeterminada si se utiliza coma flotante por hardware. La opción dependiente de la máquina `-mfused-madd` se corresponde ahora con la opción independiente de la máquina `-ffp-contract=fast`, y `-mno-fused-madd` con `-ffp-contract=off`.

<!-- @opindex mmulhw -->

<!-- @opindex mno-mulhw -->

### -mmulhw
### -mno-mulhw
Genera código que utiliza (no utiliza) instrucciones de multiplicación y multiplicación-acumulación de media palabra en los procesadores IBM 405, 440, 464 y 476. Estas instrucciones se generan por defecto al seleccionar dichos procesadores.

<!-- @opindex mdlmzb -->

<!-- @opindex mno-dlmzb -->

### -mdlmzb
### -mno-dlmzb
Genera código que utiliza (no utiliza) la instrucción de búsqueda de cadenas `dlmzb` en los procesadores IBM 405, 440, 464 y 476. Esta instrucción se genera por defecto al seleccionar dichos procesadores.

<!-- @opindex mno-bit-align -->

<!-- @opindex mbit-align -->

### -mno-bit-align
### -mbit-align
En System V.4 y sistemas PowerPC empotrados, no fuerza (fuerza) que las estructuras y uniones que contienen campos de bits se alineen según el tipo base del campo de bits.

Por ejemplo, de forma predeterminada, una estructura que contiene únicamente 8 campos de bits `unsigned` de longitud 1 se alinea a un límite de 4 bytes y tiene un tamaño de 4 bytes. Al utilizar `-mno-bit-align`, la estructura se alinea a un límite de 1 byte y tiene un tamaño de 1 byte.

<!-- @opindex mbit-word -->

<!-- @opindex mno-bit-word -->

### -mbit-word
### -mno-bit-word
Permite que los campos de bits atraviesen límites de palabra.

<!-- @opindex mno-strict-align -->

<!-- @opindex mstrict-align -->

### -mno-strict-align
### -mstrict-align
En System V.4 y sistemas PowerPC empotrados, no supone (supone) que el sistema gestione las referencias no alineadas a memoria.

<!-- @opindex mrelocatable -->

<!-- @opindex mno-relocatable -->

### -mrelocatable
### -mno-relocatable
Genera código que permite (no permite) reubicar un ejecutable estático en una dirección distinta en tiempo de ejecución. Un cargador sencillo de un sistema PowerPC empotrado debe reubicar todo el contenido de `.got2` y las posiciones de 4 bytes enumeradas en la sección `.fixup`, una tabla de direcciones de 32 bits generada por esta opción. Para que esto funcione, todos los objetos enlazados entre sí deben compilarse con `-mrelocatable` o `-mrelocatable-lib`. El código `-mrelocatable` alinea la pila a un límite de 8 bytes.

<!-- @opindex mrelocatable-lib -->

<!-- @opindex mno-relocatable-lib -->

### -mrelocatable-lib
### -mno-relocatable-lib
Al igual que `-mrelocatable`, `-mrelocatable-lib` genera una sección `.fixup` que permite reubicar ejecutables estáticos en tiempo de ejecución, pero `-mrelocatable-lib` no utiliza la alineación de pila menor de `-mrelocatable`. Los objetos compilados con `-mrelocatable-lib` pueden enlazarse con objetos compilados con cualquier combinación de las opciones `-mrelocatable`.

<!-- @opindex mlittle -->

<!-- @opindex mlittle-endian -->

### -mlittle
### -mlittle-endian
En System V.4 y sistemas PowerPC empotrados, compila código para el procesador en modo little-endian. `-mlittle-endian` es equivalente a `-mlittle`.

<!-- @opindex mbig -->

<!-- @opindex mbig-endian -->

### -mbig
### -mbig-endian
En System V.4 y sistemas PowerPC empotrados, compila código para el procesador en modo big-endian. `-mbig-endian` es equivalente a `-mbig`.

<!-- @opindex mdynamic-no-pic -->

### -mdynamic-no-pic
En sistemas Darwin/macOS, compila código de modo que no sea reubicable, pero que sus referencias externas sí lo sean. El código resultante es adecuado para aplicaciones, pero no para bibliotecas compartidas.

<!-- @opindex msingle-pic-base -->

### -msingle-pic-base
Trata el registro utilizado para direccionamiento PIC como de solo lectura, en vez de cargarlo en el prólogo de cada función. El sistema de ejecución se encarga de inicializar este registro con un valor apropiado antes de que comience la ejecución.

<!-- @opindex mprioritize-restricted-insns -->

### -mprioritize-restricted-insns=priority
Esta opción controla la prioridad asignada a las instrucciones restringidas por ranura de despacho durante la segunda pasada de planificación. El argumento *priority* toma el valor `0`, `1` o `2` para asignar ninguna prioridad, la prioridad más alta o la segunda más alta (respectivamente) a las instrucciones restringidas por ranura de despacho.

<!-- @opindex msched-costly-dep -->

### -msched-costly-dep=dependence_type
Esta opción controla qué dependencias considera costosas el objetivo durante la planificación de instrucciones. El argumento *dependence_type* toma uno de los valores siguientes:

#### no
Ninguna dependencia es costosa.

#### all
Todas las dependencias son costosas.

#### true_store_to_load
Una dependencia verdadera de un almacenamiento a una carga es costosa.

#### store_to_load
Cualquier dependencia de un almacenamiento a una carga es costosa.

#### number
Cualquier dependencia cuya latencia sea mayor o igual que *number* es costosa.

<!-- @opindex minsert-sched-nops -->

### -minsert-sched-nops=scheme
Esta opción controla qué esquema de inserción de NOP se utiliza durante la segunda pasada de planificación. El argumento *scheme* toma uno de los valores siguientes:

#### no
No inserta NOP.

#### pad
Rellena con NOP cualquier grupo de despacho que tenga ranuras de emisión vacantes, según la agrupación del planificador.

#### regroup_exact
Inserta NOP para forzar que las instrucciones con dependencias costosas queden en grupos distintos. Inserta exactamente tantos NOP como sean necesarios para forzar una instrucción a un nuevo grupo, según la agrupación estimada del procesador.

#### number
Inserta NOP para forzar que las instrucciones con dependencias costosas queden en grupos distintos. Inserta *number* NOP para forzar una instrucción a un nuevo grupo.

<!-- @opindex mcall-sysv -->

### -mcall-sysv
En System V.4 y sistemas PowerPC empotrados, compila código utilizando convenciones de llamada que se ajustan al borrador de marzo de 1995 de la interfaz binaria de aplicaciones System V, suplemento para el procesador PowerPC. Es el valor predeterminado salvo que haya configurado GCC utilizando `powerpc-*-eabiaix`.

<!-- @opindex mcall-sysv-eabi -->

<!-- @opindex mcall-eabi -->

### -mcall-sysv-eabi
### -mcall-eabi
Especifica tanto `-mcall-sysv` como `-meabi`.

<!-- @opindex mcall-sysv-noeabi -->

### -mcall-sysv-noeabi
Especifica tanto `-mcall-sysv` como `-mno-eabi`.

<!-- @opindex mcall-aixdesc -->

### -mcall-aixdesc
En System V.4 y sistemas PowerPC empotrados, compila código para el sistema operativo AIX.

<!-- @opindex mcall-linux -->

### -mcall-linux
En System V.4 y sistemas PowerPC empotrados, compila código para el sistema GNU basado en Linux.

<!-- @opindex mcall-freebsd -->

### -mcall-freebsd
En System V.4 y sistemas PowerPC empotrados, compila código para el sistema operativo FreeBSD.

<!-- @opindex mcall-netbsd -->

### -mcall-netbsd
En System V.4 y sistemas PowerPC empotrados, compila código para el sistema operativo NetBSD.

<!-- @opindex mcall-openbsd -->

### -mcall-openbsd
En System V.4 y sistemas PowerPC empotrados, compila código para el sistema operativo OpenBSD.

<!-- @opindex mtraceback -->

<!-- Bloque 0144, invoke.texi 32240–32465 -->

### -mtraceback=traceback_type
Selecciona el tipo de tabla de trazas. Los valores válidos de *traceback_type* son `full`, `part` y `no`.

<!-- @opindex maix-struct-return -->

### -maix-struct-return
Devuelve todas las estructuras en memoria (según lo especificado por la ABI de AIX).

<!-- @opindex msvr4-struct-return -->

### -msvr4-struct-return
Devuelve las estructuras de menos de 8 bytes en registros (según lo especificado por la ABI SVR4).

<!-- @opindex mabi -->

### -mabi=abi-type
Amplía la ABI actual con una extensión determinada o elimina dicha extensión. Los valores válidos son `altivec`, `no-altivec`, `ibmlongdouble`, `ieeelongdouble`, `elfv1`, `elfv2` y, para AIX, `vec-extabi` y `vec-default`.

<!-- @opindex mabi=ibmlongdouble -->

### -mabi=ibmlongdouble
Cambia la ABI actual para utilizar long double de precisión extendida de IBM. Es poco probable que funcione si el sistema utiliza por defecto long double de precisión extendida IEEE. Si cambia el tipo long double desde la precisión extendida IEEE, el compilador emite una advertencia salvo que utilice `-Wno-psabi` (véase «Opciones de advertencia»). Requiere que esté habilitada `-mlong-double-128`.

<!-- @opindex mabi=ieeelongdouble -->

### -mabi=ieeelongdouble
Cambia la ABI actual para utilizar long double de precisión extendida IEEE. Es poco probable que funcione si el sistema utiliza por defecto long double de precisión extendida IBM. Si cambia el tipo long double desde la precisión extendida IBM, el compilador emite una advertencia salvo que utilice `-Wno-psabi` (véase «Opciones de advertencia»). Requiere que esté habilitada `-mlong-double-128`.

<!-- @opindex mabi=elfv1 -->

### -mabi=elfv1
Cambia la ABI actual para utilizar ELFv1. Es la ABI predeterminada para Linux PowerPC de 64 bits big-endian. Sustituir la ABI predeterminada requiere soporte especial del sistema y es probable que falle de forma espectacular.

<!-- @opindex mabi=elfv2 -->

### -mabi=elfv2
Cambia la ABI actual para utilizar ELFv2. Es la ABI predeterminada para Linux PowerPC de 64 bits little-endian. Sustituir la ABI predeterminada requiere soporte especial del sistema y es probable que falle de forma espectacular.

<!-- @opindex mgnu-attribute -->

<!-- @opindex mno-gnu-attribute -->

### -mgnu-attribute
### -mno-gnu-attribute
Emite directivas de ensamblador `.gnu_attribute` para establecer pares etiqueta/valor en una sección `.gnu.attributes` que especifican variaciones de ABI en parámetros de función o valores de retorno.

<!-- @opindex mprototype -->

<!-- @opindex mno-prototype -->

### -mprototype
### -mno-prototype
En System V.4 y sistemas PowerPC empotrados, supone que todas las llamadas a funciones de argumentos variables tienen el prototipo adecuado. De otro modo, el compilador debe insertar una instrucción antes de cada llamada sin prototipo para establecer o borrar el bit 6 del registro de códigos de condición (`CR`), indicando si los valores de coma flotante se pasan en los registros de coma flotante, por si la función acepta argumentos variables. Con `-mprototype`, solo las llamadas a funciones de argumentos variables con prototipo establecen o borran el bit.

<!-- @opindex msim -->

### -msim
En sistemas PowerPC empotrados, supone que el módulo de inicio se llama `sim-crt0.o` y que las bibliotecas estándar de C son `libsim.a` y `libc.a`. Es el valor predeterminado de las configuraciones `powerpc-*-eabisim`.

<!-- @opindex mmvme -->

### -mmvme
En sistemas PowerPC empotrados, supone que el módulo de inicio se llama `crt0.o` y las bibliotecas estándar de C son `libmvme.a` y `libc.a`.

<!-- @opindex mads -->

### -mads
En sistemas PowerPC empotrados, supone que el módulo de inicio se llama `crt0.o` y las bibliotecas estándar de C son `libads.a` y `libc.a`.

<!-- @opindex myellowknife -->

### -myellowknife
En sistemas PowerPC empotrados, supone que el módulo de inicio se llama `crt0.o` y las bibliotecas estándar de C son `libyk.a` y `libc.a`.

<!-- @opindex mvxworks -->

### -mvxworks
En System V.4 y sistemas PowerPC empotrados, especifica que se compila para un sistema VxWorks.

<!-- @opindex memb -->

### -memb
En sistemas PowerPC empotrados, establece el bit `PPC_EMB` en la cabecera de indicadores ELF para señalar que se utilizan reubicaciones extendidas `eabi`.

<!-- @opindex meabi -->

<!-- @opindex mno-eabi -->

### -meabi
### -mno-eabi
En System V.4 y sistemas PowerPC empotrados, se ajusta (no se ajusta) a la interfaz binaria de aplicaciones empotradas (EABI), un conjunto de modificaciones de las especificaciones System V.4. Seleccionar `-meabi` significa que la pila se alinea a un límite de 8 bytes, se llama a una función `__eabi` desde `main` para preparar el entorno EABI, y `-msdata` puede utilizar tanto `r2` como `r13` para apuntar a dos áreas separadas de datos pequeños. Seleccionar `-mno-eabi` significa que la pila se alinea a un límite de 16 bytes, no se llama a ninguna función de inicialización EABI desde `main` y `-msdata` solo utiliza `r13` para apuntar a una única área de datos pequeños. `-meabi` está habilitada por defecto si configuró GCC utilizando una de las opciones `powerpc*-*-eabi*`.

<!-- @opindex msdata=eabi -->

### -msdata=eabi
En System V.4 y sistemas PowerPC empotrados, coloca datos globales y estáticos pequeños inicializados `const` en la sección `.sdata2`, a la que apunta `r2`. Coloca datos globales y estáticos pequeños inicializados no `const` en la sección `.sdata`, a la que apunta `r13`. Coloca datos globales y estáticos pequeños no inicializados en la sección `.sbss`, adyacente a `.sdata`. `-msdata=eabi` es incompatible con `-mrelocatable`. `-msdata=eabi` también establece `-memb`.

<!-- @opindex msdata=sysv -->

### -msdata=sysv
En System V.4 y sistemas PowerPC empotrados, coloca datos globales y estáticos pequeños en la sección `.sdata`, a la que apunta `r13`. Coloca datos globales y estáticos pequeños no inicializados en `.sbss`, adyacente a `.sdata`. `-msdata=sysv` es incompatible con `-mrelocatable`.

<!-- @opindex msdata=default -->

<!-- @opindex msdata -->

### -msdata=default
### -msdata
En System V.4 y sistemas PowerPC empotrados, si se utiliza `-meabi`, compila código del mismo modo que `-msdata=eabi`; de otro modo, como `-msdata=sysv`.

<!-- @opindex msdata=data -->

### -msdata=data
En System V.4 y sistemas PowerPC empotrados, coloca datos globales pequeños en `.sdata`. Coloca datos globales pequeños no inicializados en `.sbss`. Sin embargo, no utiliza `r13` para direccionar datos pequeños. Es el comportamiento predeterminado salvo que se utilicen otras opciones `-msdata`.

<!-- @opindex msdata=none -->

<!-- @opindex mno-sdata -->

### -msdata=none
### -mno-sdata
En sistemas PowerPC empotrados, coloca todos los datos globales y estáticos inicializados en `.data` y todos los datos no inicializados en `.bss`.

<!-- @opindex mreadonly-in-sdata -->

<!-- @opindex mno-readonly-in-sdata -->

### -mreadonly-in-sdata
Coloca también los objetos de solo lectura en `.sdata`. Es el valor predeterminado.

<!-- @opindex mblock-move-inline-limit -->

### -mblock-move-inline-limit=num
Expande en línea todos los movimientos de bloques (como llamadas a `memcpy` o copias de estructuras) menores o iguales a *num* bytes. El valor mínimo de *num* es 32 bytes en objetivos de 32 bits y 64 bytes en objetivos de 64 bits. El valor predeterminado depende del objetivo.

<!-- @opindex mblock-compare-inline-limit -->

### -mblock-compare-inline-limit=num
Genera código en línea sin bucles para todas las comparaciones de bloques (como llamadas a `memcmp` o comparaciones de estructuras) menores o iguales a *num* bytes. Si *num* es 0, se deshabilita toda expansión en línea de comparaciones de bloques (con y sin bucle). El valor predeterminado depende del objetivo.

<!-- @opindex mblock-compare-inline-loop-limit -->

### -mblock-compare-inline-loop-limit=num
Genera una expansión en línea mediante código con bucles para todas las comparaciones de bloques menores o iguales a *num* bytes, pero mayores que el límite de expansión en línea sin bucles de comparaciones de bloques. Si la longitud del bloque no es constante, se comparan como máximo *num* bytes antes de llamar a `memcmp` para comparar el resto del bloque. El valor predeterminado depende del objetivo.

<!-- @opindex mstring-compare-inline-limit -->

### -mstring-compare-inline-limit=num
Compara como máximo *num* bytes de cadena con código en línea. Si al finalizar la comparación en línea no se encuentra la diferencia o el final de la cadena, una llamada a `strcmp` o `strncmp` se ocupa del resto de la comparación. El valor predeterminado es 64 bytes.

<!-- @opindex G -->

<!-- @cindex smaller data references (PowerPC) -->

<!-- @cindex .sdata/.sdata2 references (PowerPC) -->

### -G num
En sistemas PowerPC empotrados, coloca elementos globales y estáticos menores o iguales a *num* bytes en las secciones de datos pequeños o BSS, en lugar de la sección de datos o BSS normal. Por defecto, *num* es 8. La opción `-G num` también se pasa al enlazador. Todos los módulos deben compilarse con el mismo valor de `-G num`.

<!-- @opindex mregnames -->

<!-- @opindex mno-regnames -->

### -mregnames
### -mno-regnames
En System V.4 y sistemas PowerPC empotrados, emite (no emite) nombres de registros en la salida de lenguaje ensamblador utilizando formas simbólicas.

<!-- @opindex mlongcall -->

<!-- @opindex mno-longcall -->



<!-- Bloque 0145, invoke.texi 32466–32694 -->

### -mlongcall
### -mno-longcall
Supone por defecto que todas las llamadas están alejadas, de modo que se requiere una secuencia de llamada más larga y costosa. Esto es necesario para llamadas a más de 32 megabytes (33.554.432 bytes) de la ubicación actual. Se genera una llamada corta si el compilador sabe que la llamada no puede estar tan lejos. Esta configuración puede sustituirse mediante el atributo de función `shortcall` o mediante `#pragma longcall(0)`.

Algunos enlazadores pueden detectar llamadas fuera de alcance y generar código de enlace auxiliar (glue code) sobre la marcha. En estos sistemas, las llamadas largas son innecesarias y generan código más lento. En el momento de redactar este texto, el enlazador AIX puede hacerlo, al igual que el enlazador GNU para PowerPC/64. Está previsto añadir esta característica también al enlazador GNU para sistemas PowerPC de 32 bits.

En sistemas PowerPC64 ELFv2 y PowerPC de 32 bits con enlazadores GNU más recientes, GCC puede generar llamadas largas utilizando una secuencia de llamada PLT en línea (véase `-mpltseq`). PowerPC con `-mbss-plt` y PowerPC64 ELFv1 (big-endian) no admiten llamadas PLT en línea.

En sistemas Darwin/PPC, `#pragma longcall` genera `jbsr callee, L42`, más una isla de bifurcación (código auxiliar). Las dos direcciones de destino representan la función llamada y la isla de bifurcación. El enlazador Darwin/PPC prefiere la primera dirección y genera `bl callee` si la instrucción PPC `bl` alcanza directamente la función llamada; en caso contrario, genera `bl L42` para llamar a la isla de bifurcación. La isla se añade al cuerpo de la función llamante; calcula la dirección completa de 32 bits de la función llamada y salta a ella.

En sistemas Mach-O (Darwin), esta opción indica al compilador que emita el código auxiliar para cada llamada directa, y el enlazador Darwin decide si lo utiliza o lo descarta.

En el futuro, GCC podría ignorar todas las especificaciones longcall cuando se sepa que el enlazador genera código auxiliar.

<!-- @opindex mpltseq -->

<!-- @opindex mno-pltseq -->

### -mpltseq
### -mno-pltseq
Implementa (no implementa) `-fno-plt` y llamadas largas utilizando una secuencia de llamada PLT en línea que admite enlace diferido y llamadas largas a funciones de bibliotecas compartidas abiertas mediante dlopen. Las llamadas PLT en línea solo se admiten en PowerPC64 ELFv2 y PowerPC de 32 bits con enlazadores GNU más recientes, y están habilitadas por defecto si se detecta el soporte al configurar GCC y, en el caso de PowerPC de 32 bits, si GCC se configura con `--enable-secureplt`. El código `-mpltseq` y los objetos reubicables PowerPC de 32 bits `-mbss-plt` no pueden enlazarse entre sí.

<!-- @opindex mtls-markers -->

<!-- @opindex mno-tls-markers -->

### -mtls-markers
### -mno-tls-markers
Marca (no marca) las llamadas a `__tls_get_addr` con una reubicación que especifica el argumento de la función. La reubicación permite al enlazador asociar de forma fiable la llamada de función con las instrucciones de preparación del argumento para optimizar TLS, lo que a su vez permite a GCC planificar mejor la secuencia.

<!-- @opindex mrecip -->

<!-- @opindex mno-recip -->

### -mrecip
### -mno-recip
Esta opción habilita el uso de instrucciones de estimación del recíproco y de la raíz cuadrada recíproca con pasos adicionales de Newton-Raphson para aumentar la precisión, en lugar de efectuar una división o una raíz cuadrada y una división para argumentos de coma flotante. Se debe utilizar `-ffast-math` al utilizar `-mrecip` (o al menos `-funsafe-math-optimizations`, `-ffinite-math-only`, `-freciprocal-math` y `-fno-trapping-math`). Cabe señalar que, aunque el rendimiento por unidad de tiempo de la secuencia suele ser mayor que el de la instrucción no recíproca, la precisión puede disminuir hasta 2 ulp (es decir, el inverso de 1.0 es igual a 0.99999994) para raíces cuadradas recíprocas.

<!-- @opindex mrecip=opt -->

### -mrecip=opt
Esta opción controla qué instrucciones de estimación del recíproco pueden utilizarse. *opt* es una lista de opciones separadas por comas, a las que puede anteponerse `!` para invertir la opción:

#### all
Habilita todas las instrucciones de estimación.
#### default
Habilita las instrucciones predeterminadas, equivalente a `-mrecip`.
#### none
Deshabilita todas las instrucciones de estimación, equivalente a `-mno-recip`.
#### div
Habilita las instrucciones de aproximación del recíproco tanto de precisión simple como doble.
#### divf
Habilita las instrucciones de aproximación del recíproco de precisión simple.
#### divd
Habilita las instrucciones de aproximación del recíproco de precisión doble.
#### rsqrt
Habilita las instrucciones de aproximación de la raíz cuadrada recíproca tanto de precisión simple como doble.
#### rsqrtf
Habilita las instrucciones de aproximación de la raíz cuadrada recíproca de precisión simple.
#### rsqrtd
Habilita las instrucciones de aproximación de la raíz cuadrada recíproca de precisión doble.

Así, por ejemplo, `-mrecip=all,!rsqrtd` habilita todas las instrucciones de estimación del recíproco excepto `FRSQRTE`, `XSRSQRTEDP` y `XVRSQRTEDP`, que realizan los cálculos de raíz cuadrada recíproca de precisión doble.

<!-- @opindex mrecip-precision -->

<!-- @opindex mno-recip-precision -->

### -mrecip-precision
### -mno-recip-precision
Supone (no supone) que las instrucciones de estimación del recíproco proporcionan estimaciones de mayor precisión que la exigida por la ABI PowerPC. Seleccionar `-mcpu=power6`, `-mcpu=power7` o `-mcpu=power8` selecciona automáticamente `-mrecip-precision`. Las instrucciones de estimación de raíz cuadrada de precisión doble no se generan de forma predeterminada en máquinas de baja precisión, ya que no proporcionan una estimación que converja después de tres pasos.

<!-- @opindex mveclibabi -->

### -mveclibabi=type
Especifica el tipo de ABI que se utilizará para vectorizar intrínsecos mediante una biblioteca externa. El único tipo admitido actualmente es `mass`, que especifica el uso de las bibliotecas Mathematical Acceleration Subsystem (MASS) de IBM para vectorizar intrínsecos utilizando bibliotecas externas. GCC emite actualmente llamadas a `acosd2`, `acosf4`, `acoshd2`, `acoshf4`, `asind2`, `asinf4`, `asinhd2`, `asinhf4`, `atan2d2`, `atan2f4`, `atand2`, `atanf4`, `atanhd2`, `atanhf4`, `cbrtd2`, `cbrtf4`, `cosd2`, `cosf4`, `coshd2`, `coshf4`, `erfcd2`, `erfcf4`, `erfd2`, `erff4`, `exp2d2`, `exp2f4`, `expd2`, `expf4`, `expm1d2`, `expm1f4`, `hypotd2`, `hypotf4`, `lgammad2`, `lgammaf4`, `log10d2`, `log10f4`, `log1pd2`, `log1pf4`, `log2d2`, `log2f4`, `logd2`, `logf4`, `powd2`, `powf4`, `sind2`, `sinf4`, `sinhd2`, `sinhf4`, `sqrtd2`, `sqrtf4`, `tand2`, `tanf4`, `tanhd2` y `tanhf4` al generar código para power7. Deben estar habilitadas tanto `-ftree-vectorize` como `-funsafe-math-optimizations`. Las bibliotecas MASS deben especificarse en tiempo de enlace.

<!-- @opindex mfriz -->

<!-- @opindex mno-friz -->

### -mfriz
### -mno-friz
Genera (no genera) la instrucción `friz` cuando se utiliza `-funsafe-math-optimizations` para optimizar el redondeo de valores de coma flotante a enteros de 64 bits y de vuelta a coma flotante. La instrucción `friz` no devuelve el mismo valor si el número de coma flotante es demasiado grande para caber en un entero.

<!-- @opindex mpointers-to-nested-functions -->

<!-- @opindex mno-pointers-to-nested-functions -->

### -mpointers-to-nested-functions
### -mno-pointers-to-nested-functions
Genera (no genera) código para cargar el registro de cadena estática (`r11`) al llamar mediante un puntero en sistemas AIX y Linux de 64 bits donde un puntero a función apunta a un descriptor de 3 palabras que contiene la dirección de la función, el valor TOC que se cargará en `r2` y el valor de cadena estática que se cargará en `r11`. `-mpointers-to-nested-functions` está habilitada por defecto. No se puede llamar mediante punteros a funciones anidadas ni punteros a funciones compiladas en otros lenguajes que utilicen la cadena estática si se utiliza `-mno-pointers-to-nested-functions`.

<!-- @opindex msave-toc-indirect -->

<!-- @opindex mno-save-toc-indirect -->

### -msave-toc-indirect
### -mno-save-toc-indirect
Genera (no genera) código para guardar el valor TOC en la ubicación de pila reservada en el prólogo de la función si esta llama mediante un puntero en sistemas AIX y Linux de 64 bits. Si el valor TOC no se guarda en el prólogo, se guarda inmediatamente antes de la llamada mediante el puntero. `-mno-save-toc-indirect` es el valor predeterminado.

<!-- @opindex mcompat-align-parm -->

<!-- @opindex mno-compat-align-parm -->

### -mcompat-align-parm
### -mno-compat-align-parm
Genera (no genera) código para pasar parámetros de tipo estructura con una alineación máxima de 64 bits, por compatibilidad con versiones anteriores de GCC.

Las versiones anteriores de GCC (anteriores a 4.9.0) no alineaban correctamente un parámetro de tipo estructura a un límite de 128 bits cuando dicha estructura contenía un miembro que requería alineación de 128 bits. Esto se corrige en versiones más recientes de GCC. Esta opción puede utilizarse para generar código compatible con funciones compiladas con versiones anteriores de GCC.

`-mno-compat-align-parm` es el valor predeterminado.

<!-- @opindex mstack-protector-guard -->

<!-- @opindex mstack-protector-guard-reg -->

<!-- @opindex mstack-protector-guard-offset -->

### -mstack-protector-guard=guard
### -mstack-protector-guard-reg=reg
### -mstack-protector-guard-offset=offset
Genera código de protección de pila utilizando un canario en *guard*. Las ubicaciones admitidas son `global` para un canario global o `tls` para un canario por hilo en el bloque TLS (el valor predeterminado con GNU libc versión 2.4 o posterior).

Con esta última elección, las opciones `-mstack-protector-guard-reg=reg` y `-mstack-protector-guard-offset=offset` especifican además qué registro se utiliza como registro base para leer el canario y desde qué desplazamiento respecto de ese registro base. Sus valores predeterminados son los especificados en la ABI correspondiente.

<!-- @opindex mpcrel -->

<!-- @opindex mno-pcrel -->

<!-- Bloque 0146, invoke.texi 32695–32937 -->

### -mpcrel
### -mno-pcrel
Genera (no genera) direccionamiento relativo al PC. `-mpcrel` requiere que estén habilitados el modelo de código medio (`-mcmodel=medium`) y el direccionamiento con prefijo (`-mprefixed`).

<!-- @opindex mprefixed -->

<!-- @opindex mno-prefixed -->

### -mprefixed
### -mno-prefixed
Genera (no genera) modos de direccionamiento utilizando instrucciones de carga y almacenamiento con prefijo. `-mprefixed` requiere que esté habilitada la opción `-mcpu=power10` (o posterior).

<!-- @opindex mmma -->

<!-- @opindex mno-mma -->

### -mmma
### -mno-mma
Genera (no genera) las instrucciones MMA. La opción `-mma` requiere que esté habilitada `-mcpu=power10` (o posterior).

<!-- @opindex mrop-protect -->

<!-- @opindex mno-rop-protect -->

### -mrop-protect
### -mno-rop-protect
Genera (no genera) instrucciones de protección ROP cuando el procesador objetivo las admite. Actualmente esta opción deshabilita la optimización shrink-wrap (`-fshrink-wrap`).

<!-- @opindex mprivileged -->

<!-- @opindex mno-privileged -->

### -mprivileged
### -mno-privileged
Genera (no genera) código que se ejecuta en estado privilegiado.

<!-- @opindex mblock-ops-unaligned-vsx -->

<!-- @opindex mno-block-ops-unaligned-vsx -->

### -mblock-ops-unaligned-vsx
### -mno-block-ops-unaligned-vsx
Genera (no genera) cargas y almacenamientos VSX no alineados para la expansión en línea de `memcpy` y `memmove`.

<!-- @opindex msplat-word-constant -->

<!-- @opindex mno-splat-word-constant -->

### -msplat-word-constant
### -mno-splat-word-constant
Genera (no genera) código que utiliza la instrucción `XXSPLTIW`. Esta opción está habilitada por defecto.

<!-- @opindex msplat-float-constant -->

<!-- @opindex mno-splat-float-constant -->

### -msplat-float-constant
### -mno-splat-float-constant
Genera (no genera) código que utiliza la instrucción `XXSPLTIDP`. Esta opción está habilitada por defecto.

<!-- @opindex mieee128-constant -->

<!-- @opindex mno-ieee128-constant -->

### -mieee128-constant
### -mno-ieee128-constant
Genera (no genera) código que utiliza la instrucción `LXVKQ`. Esta opción está habilitada por defecto.

<!-- @opindex mwarn-altivec-long -->

<!-- @opindex mno-warn-altivec-long -->

### -mwarn-altivec-long
### -mno-warn-altivec-long
Habilita o deshabilita las advertencias sobre el uso obsoleto del tipo AltiVec `vector long ...`. Esta opción está habilitada por defecto.

<!-- @end table -->

<!-- @node RX Options -->

## Opciones de RX

Estas opciones de línea de órdenes están definidas para los objetivos RX:

<!-- @table @gcctabopt -->

<!-- @cindex RX Options -->

<!-- @opindex m64bit-doubles -->

<!-- @opindex m32bit-doubles -->

### -m64bit-doubles
### -m32bit-doubles
Hace que el tipo de datos `double` tenga un tamaño de 64 bits (`-m64bit-doubles`) o 32 bits (`-m32bit-doubles`). El valor predeterminado es `-m32bit-doubles`. *Nota:* el hardware de coma flotante de RX solo funciona con valores de 32 bits, razón por la que el valor predeterminado es `-m32bit-doubles`.

<!-- @opindex fpu -->

<!-- @opindex nofpu -->

### -fpu
### -nofpu
Habilita (`-fpu`) o deshabilita (`-nofpu`) el uso del hardware de coma flotante de RX. Por defecto está habilitado para la serie RX600 y deshabilitado para la serie RX200.

Sin embargo, las instrucciones de coma flotante solo se generan para valores de coma flotante de 32 bits, por lo que el hardware FPU no se utiliza para los double si se emplea `-m64bit-doubles`.

*Nota:* si se habilita `-fpu`, también se habilita automáticamente `-funsafe-math-optimizations`. Esto se debe a que las propias instrucciones FPU de RX no son seguras.

<!-- @opindex mcpu -->

### -mcpu=name
Selecciona el tipo de CPU RX que será el objetivo. Actualmente se admiten tres tipos: el hardware de las series genéricas `RX600` y `RX200` y la CPU específica `RX610`. El valor predeterminado es `RX600`.

La única diferencia entre `RX600` y `RX610` es que `RX610` no admite la instrucción `MVTIPL`.

La serie `RX200` no dispone de unidad de coma flotante por hardware, por lo que `-nofpu` está habilitada por defecto al seleccionar este tipo.

<!-- @opindex mbig-endian-data -->

<!-- @opindex mlittle-endian-data -->

### -mbig-endian-data
### -mlittle-endian-data
Almacena los datos (pero no el código) en formato big-endian. El valor predeterminado es `-mlittle-endian-data`, es decir, almacenar los datos en formato little-endian.

<!-- @opindex msmall-data-limit -->

### -msmall-data-limit=N
Especifica el tamaño máximo en bytes de las variables globales y estáticas que pueden colocarse en el área de datos pequeños. Utilizar esta área puede producir código más pequeño y rápido, pero su tamaño es limitado y corresponde al programador asegurarse de que no se desborde. Además, cuando se utiliza el área de datos pequeños, uno de los registros RX (normalmente `r13`) se reserva para apuntar a esta área, de modo que deja de estar disponible para el compilador. Esto podría producir código más lento o más grande, o ambas cosas, si las variables se colocan en la pila en vez de mantenerse en este registro.

Cabe señalar que las variables comunes (variables que no se han inicializado) y las constantes no se colocan en el área de datos pequeños, ya que se asignan a otras secciones del ejecutable de salida.

El valor predeterminado es cero, que deshabilita esta característica. Cabe señalar que no se habilita por defecto con niveles de optimización más altos (`-O2`, etc.) debido a los efectos potencialmente perjudiciales de reservar un registro. Corresponde al programador experimentar y descubrir si esta característica beneficia al programa. Véase la descripción de `-mpid` para saber cómo se selecciona el registro que contendrá el puntero al área de datos pequeños.

<!-- @opindex msim -->

<!-- @opindex mno-sim -->

### -msim
### -mno-sim
Utiliza el entorno de ejecución del simulador. Por defecto se utiliza el entorno de ejecución específico de la placa de libgloss.

<!-- @opindex mas100-syntax -->

<!-- @opindex mno-as100-syntax -->

### -mas100-syntax
### -mno-as100-syntax
Al generar salida de ensamblador, utiliza una sintaxis compatible con el ensamblador AS100 de Renesas. El ensamblador GAS también puede manejar esta sintaxis, pero tiene ciertas restricciones, por lo que no se genera por defecto.

<!-- @opindex mmax-constant-size -->

### -mmax-constant-size=N
Especifica el tamaño máximo, en bytes, de una constante que puede utilizarse como operando de una instrucción RX. Aunque el conjunto de instrucciones RX permite utilizar constantes de hasta 4 bytes de longitud en instrucciones, un valor más largo equivale a una instrucción más larga. Por tanto, en ciertas circunstancias puede ser beneficioso restringir el tamaño de las constantes utilizadas en instrucciones. Las constantes demasiado grandes se colocan en su lugar en un conjunto de constantes y se referencian mediante indirección de registros.

El valor *N* puede estar entre 0 y 4. Un valor de 0 (el predeterminado) o 4 significa que se permiten constantes de cualquier tamaño.

<!-- @opindex mrelax -->

### -mrelax
Habilita la relajación del enlazador. Es un proceso mediante el cual el enlazador intenta reducir el tamaño de un programa encontrando versiones más cortas de diversas instrucciones. Deshabilitada por defecto.

<!-- @opindex mint-register -->

### -mint-register=N
Especifica el número de registros que se reservarán para funciones manejadoras de interrupciones rápidas. El valor *N* puede estar entre 0 y 4. Un valor de 1 significa que `r13` se reserva para el uso exclusivo de los manejadores de interrupciones rápidas. Un valor de 2 reserva `r13` y `r12`. Un valor de 3 reserva `r13`, `r12` y `r11`, y un valor de 4 reserva desde `r13` hasta `r10`. Un valor de 0, el predeterminado, no reserva ningún registro.

<!-- @opindex msave-acc-in-interrupts -->

### -msave-acc-in-interrupts
Especifica que las funciones manejadoras de interrupciones deben preservar el registro acumulador. Esto solo es necesario si el código normal pudiera utilizar el acumulador, por ejemplo porque realiza multiplicaciones de 64 bits. Por defecto se ignora el acumulador, pues esto hace que los manejadores de interrupciones sean más rápidos.

<!-- @opindex mpid -->

<!-- @opindex mno-pid -->

### -mpid
### -mno-pid
Habilita la generación de datos independientes de la posición. Cuando está habilitada, cualquier acceso a datos constantes se efectúa mediante un desplazamiento respecto de una dirección base contenida en un registro. Esto permite determinar en tiempo de ejecución la ubicación de los datos constantes sin requerir que se reubique el ejecutable, lo que beneficia a las aplicaciones empotradas con fuertes restricciones de memoria. Los datos modificables no se ven afectados por esta opción.

Cabe señalar que utilizar esta característica reserva un registro, normalmente `r13`, para la dirección base de los datos constantes. Esto puede producir código más lento o más grande, o ambas cosas, especialmente en funciones complicadas.

El registro concreto seleccionado para contener la dirección base de los datos constantes depende de si están habilitadas las opciones de línea de órdenes `-msmall-data-limit` o `-mint-register`, o ambas. Empezando por `r13` y descendiendo, los registros se asignan primero para satisfacer los requisitos de `-mint-register`, después de `-mpid` y finalmente de `-msmall-data-limit`. Así, es posible que el registro del área de datos pequeños sea `r8` si en la línea de órdenes se especifican tanto `-mint-register=4` como `-mpid`.

Por defecto esta característica no está habilitada. El valor predeterminado puede restaurarse mediante `-mno-pid`.

<!-- @opindex mno-warn-multiple-fast-interrupts -->

<!-- @opindex mwarn-multiple-fast-interrupts -->

### -mno-warn-multiple-fast-interrupts
### -mwarn-multiple-fast-interrupts
Impide que GCC emita un mensaje de advertencia si encuentra más de un manejador de interrupciones rápidas al compilar un archivo. Por defecto se emite una advertencia por cada manejador adicional de interrupciones rápidas encontrado, ya que RX solo admite una interrupción de ese tipo.

<!-- @opindex mallow-string-insns -->

<!-- @opindex mno-allow-string-insns -->



<!-- Bloque 0147, invoke.texi 32938–33159 -->

### -mallow-string-insns
### -mno-allow-string-insns
Habilita o deshabilita el uso de las instrucciones de manipulación de cadenas `SMOVF`, `SCMPU`, `SMOVB`, `SMOVU`, `SUNTIL`, `SWHILE` y también la instrucción `RMPA`. Estas instrucciones pueden realizar precargas de datos, lo que no es seguro si se accede a un registro de E/S. (Véase la sección 12.2.7 del manual del usuario del grupo RX62N para más información).

Por defecto se permiten estas instrucciones, pero GCC no puede detectar de manera fiable todas las circunstancias en las que una instrucción de cadena podría utilizarse para acceder a un registro de E/S, por lo que su uso no puede deshabilitarse automáticamente. En su lugar, depende del programador utilizar `-mno-allow-string-insns` si el programa accede al espacio de E/S.

Cuando las instrucciones están habilitadas, GCC define el símbolo del preprocesador de C `__RX_ALLOW_STRING_INSNS__`; de lo contrario, define `__RX_DISALLOW_STRING_INSNS__`.

<!-- @opindex mjsr -->

<!-- @opindex mno-jsr -->

### -mjsr
### -mno-jsr
Utiliza únicamente (o no únicamente) instrucciones `JSR` para acceder a funciones. Esta opción puede utilizarse cuando el tamaño del código excede el alcance de las instrucciones `BSR`. Cabe señalar que `-mno-jsr` no significa que no se utilice `JSR`, sino que puede utilizarse cualquier tipo de bifurcación.

<!-- @opindex mlra -->

<!-- @opindex mno-lra -->

### -mlra
Utiliza el nuevo asignador de registros LRA. Por defecto se utiliza el antiguo asignador «reload».

<!-- @end table -->

*Nota:* la opción genérica de línea de órdenes de GCC `-ffixed-reg` tiene especial importancia para el port de RX cuando se utiliza con el atributo de función `interrupt`. Este atributo indica una función destinada a procesar interrupciones rápidas. GCC garantiza que solo utilice los registros `r10`, `r11`, `r12` o `r13`, y únicamente si el uso normal de los registros correspondientes se ha restringido mediante las opciones de línea de órdenes `-ffixed-reg` o `-mint-register`.

<!-- @node S/390 and zSeries Options -->

## Opciones de S/390 y zSeries

Estas son las opciones `-m` definidas para la arquitectura S/390 y zSeries.

<!-- @table @gcctabopt -->

<!-- @cindex S/390 and zSeries Options -->

<!-- @opindex mhard-float -->

<!-- @opindex msoft-float -->

### -mhard-float
### -msoft-float
Utiliza (no utiliza) las instrucciones y registros de coma flotante por hardware para operaciones de coma flotante. Cuando se especifica `-msoft-float`, se utilizan funciones de `libgcc.a` para efectuar operaciones de coma flotante. Cuando se especifica `-mhard-float`, el compilador genera instrucciones IEEE de coma flotante. Es el valor predeterminado.

<!-- @opindex mhard-dfp -->

<!-- @opindex mno-hard-dfp -->

### -mhard-dfp
### -mno-hard-dfp
Utiliza (no utiliza) las instrucciones de coma flotante decimal por hardware para operaciones de coma flotante decimal. Cuando se especifica `-mno-hard-dfp`, se utilizan funciones de `libgcc.a` para efectuar operaciones de coma flotante decimal. Cuando se especifica `-mhard-dfp`, el compilador genera instrucciones de coma flotante decimal por hardware. Es el valor predeterminado para `-march=z9-ec` o superior.

<!-- @opindex mlong-double-64 -->

<!-- @opindex mlong-double-128 -->

### -mlong-double-64
### -mlong-double-128
Estas opciones controlan el tamaño del tipo `long double`. Un tamaño de 64 bits hace que el tipo `long double` sea equivalente al tipo `double`. Es el valor predeterminado.

<!-- @opindex mbackchain -->

<!-- @opindex mno-backchain -->

### -mbackchain
### -mno-backchain
Almacena (no almacena) la dirección del marco de la función llamante como puntero a la cadena de marcos anteriores (backchain) en el marco de pila de la función llamada. Puede ser necesaria una cadena de marcos anteriores para permitir la depuración mediante herramientas que no comprenden la información de marcos de llamada DWARF. Cuando está activa `-mno-packed-stack`, el puntero se almacena en la parte inferior del marco de pila; cuando está activa `-mpacked-stack`, se coloca en la palabra superior del área de guardado de registros de 96/160 bytes.

En general, el código compilado con `-mbackchain` es compatible en las llamadas con el código compilado con `-mno-backchain`; sin embargo, utilizar la cadena de marcos anteriores para depuración normalmente requiere que todo el binario se construya con `-mbackchain`. Cabe señalar que no se admite la combinación de `-mbackchain`, `-mpacked-stack` y `-mhard-float`. Para construir un kernel Linux, utilice `-msoft-float`.

Por defecto no se mantiene la cadena de marcos anteriores.

<!-- @opindex mpacked-stack -->

<!-- @opindex mno-packed-stack -->

### -mpacked-stack
### -mno-packed-stack
Utiliza (no utiliza) la disposición compacta de la pila. Cuando se especifica `-mno-packed-stack`, el compilador utiliza todos los campos del área de guardado de registros de 96/160 bytes únicamente para su finalidad predeterminada; los campos sin utilizar siguen ocupando espacio en la pila. Cuando se especifica `-mpacked-stack`, las posiciones de guardado de registros se empaquetan densamente en la parte superior del área de guardado de registros; el espacio sin utilizar se reutiliza para otras finalidades, permitiendo un uso más eficiente del espacio disponible en la pila. Sin embargo, cuando también está activa `-mbackchain`, la palabra superior del área de guardado se utiliza siempre para almacenar la cadena de marcos anteriores y el registro de dirección de retorno se guarda siempre dos palabras por debajo de dicha cadena.

Mientras no se utilice la cadena de marcos de pila anteriores, el código generado con `-mpacked-stack` es compatible en las llamadas con el código generado con `-mno-packed-stack`. Cabe señalar que algunas versiones de GCC 2.95 para S/390 o zSeries ajenas a la FSF generaban código que utiliza la cadena de marcos de pila anteriores en tiempo de ejecución, no solo para depuración. Dicho código no es compatible en las llamadas con código compilado con `-mpacked-stack`. Obsérvese también que no se admite la combinación de `-mbackchain`, `-mpacked-stack` y `-mhard-float`. Para construir un kernel Linux, utilícese `-msoft-float`.

Por defecto no se utiliza la disposición compacta de la pila.

<!-- @opindex msmall-exec -->

<!-- @opindex mno-small-exec -->

### -msmall-exec
### -mno-small-exec
Genera (o no genera) código que utiliza la instrucción `bras` para efectuar llamadas a subrutinas. Esto solo funciona de forma fiable si el tamaño total del ejecutable no supera 64k. Por defecto se utiliza en su lugar la instrucción `basr`, que no tiene esta limitación.

<!-- @opindex m64 -->

<!-- @opindex m31 -->

### -m64
### -m31
Cuando se especifica `-m31`, genera código conforme a la ABI de GNU/Linux para S/390. Cuando se especifica `-m64`, genera código conforme a la ABI de GNU/Linux para zSeries. Esto permite a GCC, en particular, generar instrucciones de 64 bits. Para los objetivos `s390`, el valor predeterminado es `-m31`, mientras que para `s390x` es `-m64`. Cabe señalar que `-m31` está obsoleta y se eliminará su soporte.

<!-- @opindex mzarch -->

<!-- @opindex mesa -->

### -mzarch
### -mesa
Cuando se especifica `-mzarch`, genera código utilizando las instrucciones disponibles en z/Architecture. Cuando se especifica `-mesa`, genera código utilizando las instrucciones disponibles en ESA/390. Cabe señalar que `-mesa` no es posible con `-m64`. Al generar código conforme a la ABI de GNU/Linux para S/390, el valor predeterminado es `-mesa`. Al generar código conforme a la ABI de GNU/Linux para zSeries, el valor predeterminado es `-mzarch`.

<!-- @opindex mhtm -->

<!-- @opindex mno-htm -->

### -mhtm
### -mno-htm
`-mhtm` habilita un conjunto de funciones incorporadas que utilizan instrucciones disponibles con la facilidad de ejecución transaccional introducida con la generación de máquinas IBM zEnterprise EC12 (véase «Funciones incorporadas S/390 System z»). `-mhtm` está habilitada por defecto al utilizar `-march=zEC12`.

<!-- @opindex mvx -->

<!-- @opindex mno-vx -->

### -mvx
### -mno-vx
Cuando se especifica `-mvx`, genera código utilizando las instrucciones disponibles con la facilidad de extensión vectorial introducida con la generación de máquinas IBM z13. Esta opción cambia la ABI para algunos valores de tipo vector con respecto a la alineación y las convenciones de llamada. Si se utilizan valores de tipo vector en un contexto pertinente para la ABI, se añade una orden GAS `.gnu_attribute` para marcar el binario resultante con la ABI utilizada. `-mvx` está habilitada por defecto al utilizar `-march=z13`.

<!-- @opindex mzvector -->

<!-- @opindex mno-zvector -->

### -mzvector
### -mno-zvector
`-mzvector` habilita extensiones vectoriales del lenguaje y funciones incorporadas que utilizan instrucciones disponibles con la facilidad de extensión vectorial introducida con la generación de máquinas IBM z13. Esta opción añade soporte para utilizar `vector` como palabra clave para definir variables y argumentos de tipo vector. `vector` solo está disponible cuando están habilitadas las extensiones GNU. No se expande cuando se solicita conformidad estricta con el estándar, por ejemplo, con `-std=c99`. Además de las funciones incorporadas de bajo nivel de GCC, `-mzvector` habilita un conjunto de funciones incorporadas añadidas por compatibilidad con implementaciones al estilo de AltiVec, como Power y Cell. Para utilizar estas funciones incorporadas, debe incluir el archivo de cabecera `vecintrin.h`. `-mzvector` está deshabilitada por defecto.

<!-- @opindex mmvcle -->

<!-- @opindex mno-mvcle -->

### -mmvcle
### -mno-mvcle
Genera (o no genera) código que utiliza la instrucción `mvcle` para efectuar movimientos de bloques. Cuando se especifica `-mno-mvcle`, utiliza en su lugar un bucle `mvc`. Es el valor predeterminado salvo cuando se optimiza para tamaño.

<!-- @opindex mdebug -->

<!-- @opindex mno-debug -->

### -mdebug
### -mno-debug
Imprime (o no imprime) información adicional de depuración al compilar. Por defecto no se imprime información de depuración.

<!-- @opindex march -->

<!-- Bloque 0148, invoke.texi 33160–33395 -->

### -march=cpu-type
Genera código que se ejecuta en *cpu-type*, el nombre de un sistema que representa un determinado tipo de procesador. Los valores posibles de *cpu-type* son `z900`/`arch5`, `z990`/`arch6`, `z9-109`, `z9-ec`/`arch7`, `z10`/`arch8`, `z196`/`arch9`, `zEC12`, `z13`/`arch11`, `z14`/`arch12`, `z15`/`arch13`, `z16`/`arch14`, `z17`/`arch15` y `native`.

El valor predeterminado es `-march=z900`.

Especificar `native` como tipo de CPU puede utilizarse para seleccionar la mejor opción de arquitectura para el procesador anfitrión. `-march=native` no tiene efecto si GCC no reconoce el procesador.

<!-- @opindex mtune -->

### -mtune=cpu-type
Ajusta a *cpu-type* todo lo aplicable del código generado, excepto la ABI y el conjunto de instrucciones disponibles. La lista de valores de *cpu-type* es la misma que para `-march`. El valor predeterminado es el utilizado para `-march`.

<!-- @opindex mtpf-trace -->

<!-- @opindex mno-tpf-trace -->

### -mtpf-trace
### -mno-tpf-trace
Genera código que añade (no añade) bifurcaciones específicas del SO TPF a rutinas de trazado del sistema operativo. Esta opción está deshabilitada por defecto, incluso cuando se compila para el SO TPF.

<!-- @opindex mtpf-trace-skip -->

<!-- @opindex mno-tpf-trace-skip -->

### -mtpf-trace-skip
### -mno-tpf-trace-skip
Genera código que cambia (no cambia) los destinos predeterminados de las bifurcaciones habilitadas por `-mtpf-trace` para que apunten a rutinas de trazado especializadas que proporcionan la posibilidad de omitir selectivamente entradas de trazado de funciones para el SO TPF. Esta opción está deshabilitada por defecto, incluso cuando se compila para el SO TPF y se especifica `-mtpf-trace`.

<!-- @opindex mmain -->

<!-- @opindex mno-main -->

### -mmain
Para el objetivo SO TPF, utilícese esta opción al enlazar para añadir el código de inicio y otras opciones del enlazador a fin de producir un objeto principal.

<!-- @opindex mfused-madd -->

<!-- @opindex mno-fused-madd -->

### -mfused-madd
### -mno-fused-madd
Genera código que utiliza (no utiliza) instrucciones de multiplicación y acumulación de coma flotante. Estas instrucciones se generan de forma predeterminada si se utiliza coma flotante por hardware.

<!-- @opindex mwarn-framesize -->

### -mwarn-framesize=framesize
Emite una advertencia si la función actual supera el tamaño de marco indicado. Puesto que es una comprobación en tiempo de compilación, no tiene por qué constituir un problema real cuando se ejecuta el programa. Está destinada a identificar funciones que muy probablemente provocan un desbordamiento de pila. Es útil para entornos con tamaño de pila limitado, por ejemplo, el kernel Linux.

Un valor de cero deshabilita esta advertencia; es el valor predeterminado.

<!-- @opindex mwarn-dynamicstack -->

<!-- @opindex mno-warn-dynamicstack -->

### -mwarn-dynamicstack
### -mno-warn-dynamicstack
Emite una advertencia si la función llama a `alloca` o utiliza matrices de tamaño dinámico. Generalmente es una mala idea con un tamaño de pila limitado.

<!-- @opindex mstack-guard -->

<!-- @opindex mstack-size -->

<!-- @opindex mno-stack-guard -->

<!-- @opindex mno-stack-size -->

### -mstack-guard=stack-guard
### -mstack-size=stack-size
### -mno-stack-guard
### -mno-stack-size
Si se habilitan estas opciones, el backend de S/390 emite instrucciones adicionales en el prólogo de la función que provocan una trampa si el tamaño de la pila está *stack-guard* bytes por encima de *stack-size* (recuérdese que la pila en S/390 crece hacia abajo). Si se omite la opción *stack-guard*, se elige la menor potencia de 2 mayor que el tamaño del marco de la función compilada.

Estas opciones están destinadas a ayudar a depurar problemas de desbordamiento de pila. El código emitido adicionalmente causa poca sobrecarga y, por tanto, también puede utilizarse en sistemas similares a los de producción sin una degradación importante del rendimiento.

Los valores dados deben ser potencias exactas de 2 y *stack-size* debe ser mayor que *stack-guard* sin superar 64k. Para ser eficiente, el código adicional supone que la pila comienza en una dirección alineada al valor dado por *stack-size*.

`-mstack-guard=` solo puede utilizarse junto con `-mstack-size=`. Se pueden sustituirse estas opciones en la línea de órdenes mediante `-mno-stack-guard` y `-mno-stack-size`, respectivamente.

<!-- @opindex mhotpatch -->

### -mhotpatch=pre-halfwords,post-halfwords
Si está habilitada la opción de parcheado en caliente, se genera un prólogo de función para parcheado en caliente para todas las funciones de la unidad de compilación. Se antepone a la etiqueta de función el número indicado de instrucciones NOP de dos bytes (*pre-halfwords*, máximo 1000000). Después de la etiqueta, se añaden 2 * *post-halfwords* bytes, utilizando las instrucciones similares a NOP más grandes que permita la arquitectura (máximo 1000000).

Si ambos argumentos son cero, se deshabilita el parcheado en caliente.

Esta opción puede sustituirse para funciones individuales mediante el atributo `hotpatch`.

<!-- @opindex mpic-data-is-text-relative -->

<!-- @opindex mno-pic-data-is-text-relative -->

### -mpic-data-is-text-relative
### -mno-pic-data-is-text-relative
Al compilar para S/390 con `-fpic` o `-fPIC`, GCC normalmente emite código utilizando direccionamiento relativo entre código y datos. Sin embargo, para el parcheado en caliente puede ser necesario introducir nuevas partes `.text` utilizando las secciones `.data` y `.bss` existentes. En este caso, utilícese `-mno-pic-data-is-text-relative` para forzar en su lugar el direccionamiento mediante la GOT.

<!-- @opindex mstack-protector-guard -->

<!-- @opindex mstack-protector-guard-record -->

<!-- @opindex mno-stack-protector-guard-record -->

### -mstack-protector-guard=guard
### -mstack-protector-guard-record
Genera código de protección de pila utilizando un canario en *guard*. Las ubicaciones admitidas son `global` para un canario global o `tls` para un canario por hilo en el bloque TLS (el valor predeterminado).

`-mstack-protector-guard-record` da lugar a la generación de la sección `__stack_protector_loc` que contiene punteros a todas las instrucciones que cargan la dirección de la guarda global. Así, esta opción solo tiene efecto junto con `-mstack-protector-guard=global`. El uso previsto es para el kernel Linux.

<!-- @opindex mindirect-branch -->

<!-- @opindex mindirect-branch-jump -->

<!-- @opindex mindirect-branch-call -->

<!-- @opindex mfunction-return -->

<!-- @opindex mfunction-return-mem -->

<!-- @opindex mfunction-return-reg -->

### -mindirect-branch=choice
### -mindirect-branch-jump=choice
### -mindirect-branch-call=choice
### -mfunction-return=choice
### -mfunction-return-mem=choice
### -mfunction-return-reg=choice
Este grupo de opciones aborda vulnerabilidades de seguridad relacionadas con la ejecución especulativa y la predicción de bifurcaciones indirectas, permitiendo sustituir las bifurcaciones indirectas y los retornos de función por bifurcaciones directas a una rutina intermedia (thunk).

Especificar un valor de *choice* de `keep` provoca la generación del código predeterminado. `thunk` provoca la generación de rutinas intermedias fuera de línea y sustituye la bifurcación anteriormente indirecta por una bifurcación directa a la rutina intermedia. `thunk-extern` realiza la sustitución de bifurcaciones como `thunk`, pero no emite las rutinas intermedias. `thunk-inline` solo está disponible con `-mindirect-branch-jump`; debe utilizarse con preferencia a `thunk` en aplicaciones de espacio de usuario para admitir un desenrollado correcto de la pila y el manejo de excepciones.

`-mindirect-branch` establece el valor de `-mindirect-branch-jump` y `-mindirect-branch-call`. `-mfunction-return` establece el valor de `-mfunction-return-reg` y `-mfunction-return-mem.`

Todas estas opciones también pueden establecerse por función mediante atributos de función.

<!-- @opindex mindirect-branch-table -->

<!-- @opindex mno-indirect-branch-table -->

### -mindirect-branch-table
### -mno-indirect-branch-table
Esta opción es útil junto con `-mindirect-branch` y `-mfunction-return`. Cuando está habilitada, provoca la generación de tablas que apuntan a las ubicaciones de las bifurcaciones que han sido parcheadas por dichas opciones. Las tablas se emiten en secciones denominadas `.s390_indirect_jump`, `.s390_indirect_call`, `.s390_return_reg` y `.s390_return_mem`. Cada sección consiste en una matriz de elementos de 32 bits; cada entrada contiene el desplazamiento desde la entrada hasta la ubicación parcheada.

<!-- @opindex mfentry -->

<!-- @opindex mno-fentry -->

### -mfentry
### -mno-fentry
Cuando se utiliza junto con `-pg`, emite código de perfilado utilizando el punto de enganche `__fentry__` proporcionado por GLIBC 2.29 o posterior. Solo está disponible para código de 64 bits. Si esta opción no está habilitada, el perfilado utiliza en su lugar el punto de enganche menos eficiente `_mcount`.

<!-- @opindex mrecord-mcount -->

<!-- @opindex mno-record-mcount -->

### -mrecord-mcount
### -mno-record-mcount
Cuando está habilitada, genera una sección `__mcount_loc` con las ubicaciones de todas las llamadas de perfilado generadas a `_mcount` o `__fentry__`.

<!-- @opindex mnop-mcount -->

<!-- @opindex mno-nop-mcount -->

### mnop-mcount
### mno-nop-mcount
En lugar de generar llamadas a `_mcount` o `__fentry__` con `-pg`, inserta una secuencia de instrucciones de operación nula de la misma longitud en las ubicaciones donde se habrían insertado las llamadas. Esto puede utilizarse junto con `-mrecord-mcount` para parchear las secuencias de llamada en el archivo objeto sin recompilarlo.

<!-- @opindex mpreserve-args -->

<!-- @opindex mno-preserve-args -->

### -mpreserve-args
### -mno-preserve-args
Cuando está habilitada, guarda todos los registros de argumentos en la pila y genera la información CFI correspondiente. Es útil para aplicaciones que quieren implementar su propio desenrollado de pila y necesitan acceder a los argumentos de las funciones.

<!-- @opindex munaligned-symbols -->

<!-- @opindex mno-unaligned-symbols -->

### -munaligned-symbols
### -mno-unaligned-symbols
Supone que los símbolos externos con alineación natural de 1 están potencialmente desalineados. Por defecto se supone que todos los símbolos sin alineación explícita están alineados a un límite de 2 bytes, tal como exige la ABI IBM Z.

<!-- @end table -->





<!-- Bloque 0149, invoke.texi 33396–33705 -->

<!-- @node SH Options -->

## Opciones de SH

Estas opciones `-m` están definidas para las implementaciones SH:

<!-- @table @gcctabopt -->

<!-- @opindex m1 -->

### -m1
Genera código para SH1.

<!-- @opindex m2 -->

### -m2
Genera código para SH2.

<!-- @opindex m2e -->

### -m2e
Genera código para SH2e.

<!-- @opindex m2a-nofpu -->

### -m2a-nofpu
Genera código para SH2a sin FPU, o para SH2a-FPU de modo que no se utilice la unidad de coma flotante.

<!-- @opindex m2a-single-only -->

### -m2a-single-only
Genera código para SH2a-FPU de modo que no se utilicen operaciones de coma flotante de precisión doble.

<!-- @opindex m2a-single -->

### -m2a-single
Genera código para SH2a-FPU suponiendo que la unidad de coma flotante está en modo de precisión simple por defecto.

<!-- @opindex m2a -->

### -m2a
Genera código para SH2a-FPU suponiendo que la unidad de coma flotante está en modo de precisión doble por defecto.

<!-- @opindex m3 -->

### -m3
Genera código para SH3.

<!-- @opindex m3e -->

### -m3e
Genera código para SH3e.

<!-- @opindex m4-nofpu -->

### -m4-nofpu
Genera código para SH4 sin unidad de coma flotante.

<!-- @opindex m4-single-only -->

### -m4-single-only
Genera código para SH4 con una unidad de coma flotante que solo admite aritmética de precisión simple.

<!-- @opindex m4-single -->

### -m4-single
Genera código para SH4 suponiendo que la unidad de coma flotante está en modo de precisión simple por defecto.

<!-- @opindex m4 -->

### -m4
Genera código para SH4.

<!-- @opindex m4-100 -->

### -m4-100
Genera código para SH4-100.

<!-- @opindex m4-100-nofpu -->

### -m4-100-nofpu
Genera código para SH4-100 de modo que no se utilice la unidad de coma flotante.

<!-- @opindex m4-100-single -->

### -m4-100-single
Genera código para SH4-100 suponiendo que la unidad de coma flotante está en modo de precisión simple por defecto.

<!-- @opindex m4-100-single-only -->

### -m4-100-single-only
Genera código para SH4-100 de modo que no se utilicen operaciones de coma flotante de precisión doble.

<!-- @opindex m4-200 -->

### -m4-200
Genera código para SH4-200.

<!-- @opindex m4-200-nofpu -->

### -m4-200-nofpu
Genera código para SH4-200 de modo que no se utilice la unidad de coma flotante.

<!-- @opindex m4-200-single -->

### -m4-200-single
Genera código para SH4-200 suponiendo que la unidad de coma flotante está en modo de precisión simple por defecto.

<!-- @opindex m4-200-single-only -->

### -m4-200-single-only
Genera código para SH4-200 de modo que no se utilicen operaciones de coma flotante de precisión doble.

<!-- @opindex m4-300 -->

### -m4-300
Genera código para SH4-300.

<!-- @opindex m4-300-nofpu -->

### -m4-300-nofpu
Genera código para SH4-300 de modo que no se utilice la unidad de coma flotante.

<!-- @opindex m4-300-single -->

### -m4-300-single
Genera código para SH4-300 de modo que no se utilicen operaciones de coma flotante de precisión doble.

<!-- @opindex m4-300-single-only -->

### -m4-300-single-only
Genera código para SH4-300 de modo que no se utilicen operaciones de coma flotante de precisión doble.

<!-- @opindex m4-340 -->

### -m4-340
Genera código para SH4-340 (sin MMU, sin FPU).

<!-- @opindex m4-400 -->

### -m4-400
Genera código para SH4-400 (sin MMU, sin FPU).

<!-- @opindex m4-500 -->

### -m4-500
Genera código para SH4-500 (sin FPU). Pasa `-isa=sh4-nofpu` al ensamblador.

<!-- @opindex m4a-nofpu -->

### -m4a-nofpu
Genera código para SH4al-dsp, o para SH4a de modo que no se utilice la unidad de coma flotante.

<!-- @opindex m4a-single-only -->

### -m4a-single-only
Genera código para SH4a de modo que no se utilicen operaciones de coma flotante de precisión doble.

<!-- @opindex m4a-single -->

### -m4a-single
Genera código para SH4a suponiendo que la unidad de coma flotante está en modo de precisión simple por defecto.

<!-- @opindex m4a -->

### -m4a
Genera código para SH4a.

<!-- @opindex m4al -->

### -m4al
Igual que `-m4a-nofpu`, excepto que pasa implícitamente `-dsp` al ensamblador. En este momento GCC no genera ninguna instrucción DSP.

<!-- @opindex mb -->

### -mb
Compila código para el procesador en modo big-endian.

<!-- @opindex ml -->

### -ml
Compila código para el procesador en modo little-endian.

<!-- @opindex mdalign -->

### -mdalign
Alinea los double a límites de 64 bits. Cabe señalar que esto cambia las convenciones de llamada, por lo que algunas funciones de la biblioteca estándar de C no funcionan a menos que primero la recompile con `-mdalign`.

<!-- @opindex mrelax -->

### -mrelax
Acorta algunas referencias a direcciones en tiempo de enlace, cuando es posible; utiliza la opción del enlazador `-relax`.

<!-- @opindex mbigtable -->

### -mbigtable
Utiliza desplazamientos de 32 bits en las tablas `switch`. Por defecto utiliza desplazamientos de 16 bits.

<!-- @opindex mbitops -->

### -mbitops
Habilita el uso de instrucciones de manipulación de bits en SH2A.

<!-- @opindex mfmovd -->

### -mfmovd
Habilita el uso de la instrucción `fmovd`. Consúltese `-mdalign` para las restricciones de alineación.

<!-- @opindex mrenesas -->

<!-- @opindex mno-renesas -->

### -mrenesas
### -mno-renesas
Se ajusta a las convenciones de llamada definidas por Renesas. El valor predeterminado para todos los objetivos de la cadena de herramientas SH es `-mno-renesas`, que utiliza las convenciones de llamada definidas para GCC antes de que estuvieran disponibles las de Renesas.

<!-- @opindex mnomacsave -->

### -mnomacsave
Marca el registro `MAC` como susceptible de modificación por las llamadas, incluso si se proporciona `-mrenesas`.

<!-- @opindex mieee -->

<!-- @opindex mno-ieee -->

### -mieee
### -mno-ieee
Controla la conformidad con IEEE de las comparaciones de coma flotante, que afecta al tratamiento de los casos en que el resultado de una comparación es no ordenado. Por defecto, `-mieee` está habilitada implícitamente. Si se habilita `-ffinite-math-only`, se establece implícitamente `-mno-ieee`, lo que produce comparaciones de coma flotante de mayor o igual y menor o igual más rápidas. Las configuraciones implícitas pueden sustituirse especificando `-mieee` o `-mno-ieee`.

<!-- @opindex minline-ic_invalidate -->

<!-- @opindex mno-inline-ic_invalidate -->

### -minline-ic_invalidate
### -mno-inline-ic_invalidate
Expande en línea código para invalidar entradas de la caché de instrucciones después de preparar los trampolines de funciones anidadas.

Esta opción no tiene efecto si está activa `-musermode` y la opción de generación de código seleccionada (por ejemplo, `-m4`) no permite utilizar la instrucción `icbi`.

Si la opción de generación de código seleccionada no permite utilizar la instrucción `icbi` y `-musermode` no está activa, el código expandido en línea manipula directamente la matriz de direcciones de la caché de instrucciones con una escritura asociativa. Esto no solo requiere modo privilegiado en tiempo de ejecución, sino que también falla si la línea de caché se había mapeado mediante la TLB y ha dejado de estar mapeada.

<!-- @opindex misize -->

### -misize
Vuelca el tamaño y la ubicación de las instrucciones en el código ensamblador.

<!-- @opindex matomic-model=@var{model} -->

### -matomic-model=model
Establece el modelo de operaciones atómicas y los parámetros adicionales como una lista separada por comas. Para detalles sobre las funciones incorporadas atómicas, véase «Funciones incorporadas __atomic». Se admiten los siguientes modelos y parámetros:

#### none
Deshabilita las secuencias atómicas generadas por el compilador y emite llamadas a biblioteca para las operaciones atómicas. Es el valor predeterminado si el objetivo no es `sh*-*-linux*`.

#### soft-gusa
Genera secuencias atómicas por software gUSA compatibles con GNU/Linux para las funciones incorporadas atómicas. Las secuencias atómicas generadas requieren soporte adicional del código de manejo de interrupciones/excepciones del sistema y solo son adecuadas para sistemas SH3* y SH4* de un solo núcleo. Esta opción está habilitada por defecto cuando el objetivo es `sh*-*-linux*` y SH3* o SH4*. Cuando el objetivo es SH4A, esta opción también utiliza parcialmente las instrucciones atómicas por hardware `movli.l` y `movco.l` para crear código más eficiente, salvo que se especifique `strict`.

#### soft-tcb
Genera secuencias atómicas por software que utilizan una variable en el bloque de control de hilo. Es una variante de las secuencias gUSA que también puede utilizarse en objetivos SH1* y SH2*. Las secuencias atómicas generadas requieren soporte adicional del código de manejo de interrupciones/excepciones del sistema y solo son adecuadas para sistemas de un solo núcleo. Al utilizar este modelo, también debe especificarse el parámetro `gbr-offset=`.

#### soft-imask
Genera secuencias atómicas por software que deshabilitan temporalmente las interrupciones estableciendo `SR.IMASK = 1111`. Este modelo solo funciona cuando el programa se ejecuta en modo privilegiado y solo es adecuado para sistemas de un solo núcleo. No requiere soporte adicional del código de manejo de interrupciones/excepciones del sistema. Este modelo está habilitado por defecto cuando el objetivo es `sh*-*-linux*` y SH1* o SH2*.

#### hard-llcs
Genera secuencias atómicas por hardware utilizando únicamente las instrucciones `movli.l` y `movco.l`. Solo está disponible en SH4A y es adecuado para sistemas multinúcleo.

Dado que las instrucciones por hardware solo admiten variables atómicas de 32 bits, el acceso a variables de 8 o 16 bits se emula con accesos de 32 bits. El código compilado con esta opción también es compatible con otros sistemas de manejo de interrupciones/excepciones de modelos atómicos por software si se ejecuta en un sistema SH4A. Este modelo no requiere soporte adicional del código de manejo de interrupciones/excepciones del sistema.

#### gbr-offset=
Este parámetro especifica el desplazamiento en bytes de la variable en la estructura del bloque de control de hilo que deben utilizar las secuencias atómicas generadas cuando se haya seleccionado el modelo `soft-tcb`. Para otros modelos se ignora este parámetro. El valor especificado debe ser un múltiplo entero de cuatro y estar en el intervalo 0–1020.

#### strict
Este parámetro impide el uso mixto de múltiples modelos atómicos, incluso si son compatibles, y hace que el compilador genere únicamente secuencias atómicas del modelo especificado.

<!-- @opindex mtas -->

### -mtas
Genera el código de operación `tas.b` para `__atomic_test_and_set`. Cabe señalar que, dependiendo de la configuración concreta de hardware y software, esto puede degradar el rendimiento general debido a los vaciados de línea de caché del operando que implica la instrucción `tas.b`. En procesadores SH4A multinúcleo, la instrucción `tas.b` debe utilizarse con precaución, pues puede provocar corrupción de datos para determinadas configuraciones de caché.

<!-- @opindex mprefergot -->

<!-- Bloque 0150, invoke.texi 33706–33959 -->

### -mprefergot
Al generar código independiente de la posición, emite llamadas a funciones utilizando la tabla global de desplazamientos (GOT) en lugar de la tabla de enlace de procedimientos (PLT).

<!-- @opindex musermode -->

<!-- @opindex mno-usermode -->

### -musermode
### -mno-usermode
No permite (permite) que el compilador genere código de modo privilegiado. Especificar `-musermode` también implica `-mno-inline-ic_invalidate` si el código expandido en línea no funcionaría en modo usuario. `-musermode` es el valor predeterminado cuando el objetivo es `sh*-*-linux*`. Si el objetivo es SH1* o SH2*, `-musermode` no tiene efecto, ya que no existe modo usuario.

<!-- @opindex multcost=@var{number} -->

### -multcost=number
Establece el coste que se debe suponer para una instrucción de multiplicación.

<!-- @opindex mdiv=@var{strategy} -->

### -mdiv=strategy
Establece la estrategia de división que se utilizará para las operaciones de división entera. *strategy* puede ser una de las siguientes:

#### call-div1
Llama a una función de biblioteca que utiliza la instrucción de división de un solo paso `div1` para realizar la operación. La división por cero calcula un resultado no especificado y no provoca una trampa. Es el valor predeterminado excepto para SH4, SH2A y SHcompact.

#### call-fp
Llama a una función de biblioteca que realiza la operación en coma flotante de precisión doble. La división por cero provoca una excepción de coma flotante. Es el valor predeterminado para SHcompact con FPU. Especificar esto para objetivos que no disponen de una FPU de precisión doble selecciona por defecto `call-div1`.

#### call-table
Llama a una función de biblioteca que utiliza una tabla de consulta para divisores pequeños y la instrucción `div1` con distinción de casos para divisores mayores. La división por cero calcula un resultado no especificado y no provoca una trampa. Es el valor predeterminado para SH4. Especificar esto para objetivos que no disponen de instrucciones de desplazamiento dinámico selecciona por defecto `call-div1`.

Cuando no se ha especificado una estrategia de división, se selecciona la estrategia predeterminada en función del objetivo actual. Para SH2A, la estrategia predeterminada consiste en utilizar las instrucciones `divs` y `divu` en lugar de llamadas a funciones de biblioteca.

<!-- @opindex maccumulate-outgoing-args -->

<!-- @opindex mno-accumulate-outgoing-args -->

### -maccumulate-outgoing-args
### -mno-accumulate-outgoing-args
Reserva espacio una sola vez para los argumentos salientes en el prólogo de la función en lugar de hacerlo alrededor de cada llamada. Esto suele ser beneficioso para el rendimiento y el tamaño, y también es necesario para el desenrollado a fin de evitar cambiar el marco de pila alrededor de código condicional. `-maccumulate-outgoing-args` está habilitada por defecto.

<!-- @opindex mdivsi3_libfunc=@var{name} -->

### -mdivsi3_libfunc=name
Establece en *name* el nombre de la función de biblioteca utilizada para la división con signo de 32 bits. Esto solo afecta al nombre utilizado en las estrategias de división `call`, y el compilador sigue esperando los mismos conjuntos de registros de entrada, salida y susceptibles de modificación que si esta opción no estuviera presente.

<!-- @opindex mfixed-range -->

### -mfixed-range=register-range
Genera código tratando el intervalo de registros indicado como registros fijos. Un registro fijo es aquel que el asignador de registros no puede utilizar. Esto es útil al compilar código del kernel. Un intervalo de registros se especifica como dos registros separados por un guion. Pueden especificarse múltiples intervalos de registros separados por comas.

<!-- @opindex mbranch-cost=@var{num} -->

### -mbranch-cost=num
Supone que *num* es el coste de una instrucción de bifurcación. Los números mayores hacen que el compilador intente generar más código sin bifurcaciones si es posible. Si no se especifica, el valor se selecciona en función del tipo de procesador para el que se compila.

<!-- @opindex mzdcbranch -->

<!-- @opindex mno-zdcbranch -->

### -mzdcbranch
### -mno-zdcbranch
Supone (no supone) que las instrucciones de bifurcación condicional con desplazamiento cero `bt` y `bf` son rápidas. Si se especifica `-mzdcbranch`, el compilador prefiere las secuencias de código de bifurcación con desplazamiento cero. Está habilitada por defecto al generar código para SH4 y SH4A. Puede deshabilitarse explícitamente especificando `-mno-zdcbranch`.

<!-- @opindex mcbranch-force-delay-slot -->

### -mcbranch-force-delay-slot
Fuerza el uso de ranuras de retardo para bifurcaciones condicionales, rellenando la ranura de retardo con un `nop` si no se encuentra una instrucción adecuada. Por defecto esta opción está deshabilitada. Puede habilitarse para sortear errores de hardware como los encontrados en el SH7055 original.

<!-- @opindex mfsca -->

<!-- @opindex mno-fsca -->

### -mfsca
### -mno-fsca
Permite o impide que el compilador emita la instrucción `fsca` para aproximaciones de seno y coseno. `-mfsca` debe utilizarse en combinación con `-funsafe-math-optimizations`. Está habilitada por defecto al generar código para SH4A. Utilizar `-mno-fsca` deshabilita las aproximaciones de seno y coseno incluso si está activa `-funsafe-math-optimizations`.

<!-- @opindex mfsrra -->

<!-- @opindex mno-fsrra -->

### -mfsrra
### -mno-fsrra
Permite o impide que el compilador emita la instrucción `fsrra` para aproximaciones de raíz cuadrada recíproca. `-mfsrra` debe utilizarse en combinación con `-funsafe-math-optimizations` y `-ffinite-math-only`. Está habilitada por defecto al generar código para SH4A. Utilizar `-mno-fsrra` deshabilita las aproximaciones de raíz cuadrada recíproca incluso si están activas `-funsafe-math-optimizations` y `-ffinite-math-only`.

<!-- @opindex mpretend-cmove -->

<!-- @opindex mno-pretend-cmove -->

### -mpretend-cmove
### -mno-pretend-cmove
Prefiere o no prefiere bifurcaciones condicionales con desplazamiento cero para patrones de instrucciones de movimiento condicional. Esto puede producir código más rápido en el procesador SH4.

<!-- @opindex mfdpic -->

<!-- @opindex mnofdpic -->

### -mfdpic
### -mno-fdpic
Genera código utilizando la ABI FDPIC.

<!-- @opindex mlra -->

<!-- @opindex mno-lra -->

### -mlra
### -mno-lra
Utiliza el nuevo asignador de registros LRA. Por defecto se utiliza el antiguo asignador «reload».

<!-- @end table -->

<!-- @node Solaris 2 Options -->

## Opciones de Solaris 2

Estas opciones están admitidas en Solaris 2:

<!-- @table @gcctabopt -->

<!-- @cindex Solaris 2 options -->

<!-- @opindex mclear-hwcap -->

<!-- @opindex mno-clear-hwcap -->

### -mclear-hwcap
### -mno-clear-hwcap
`-mclear-hwcap` indica al compilador que elimine las capacidades de hardware generadas por el ensamblador de Solaris. Esto solo es necesario cuando los archivos objeto utilizan extensiones de ISA no admitidas por la máquina actual, pero comprueban en tiempo de ejecución si deben utilizarlas o no.

<!-- @opindex mimpure-text -->

<!-- @opindex mno-impure-text -->

### -mimpure-text
### -mno-impure-text
`-mimpure-text`, utilizada además de `-shared`, indica al compilador que no pase `-z text` al enlazador al enlazar un objeto compartido. Con esta opción puede enlazar código dependiente de la posición en un objeto compartido.

`-mimpure-text` suprime el mensaje de error del enlazador «relocations remain against allocatable but non-writable sections» (quedan reubicaciones contra secciones asignables pero no escribibles). Sin embargo, las reubicaciones necesarias provocan copia en escritura, y el objeto compartido no se comparte realmente entre procesos. En lugar de utilizar `-mimpure-text`, se debe compilar todo el código fuente con `-fpic` o `-fPIC`.

<!-- @opindex gsctf -->

### -gsctf
Genera CTF de Solaris. Debe utilizarse tanto para la compilación como para el enlace. Véase `ctf(7)` para más información. Solo se admite desde Solaris 11.4 SRU 84, donde se añadió el soporte necesario de la cadena de herramientas.

<!-- @end table -->

<!-- @node SPARC Options -->

## Opciones de SPARC

Estas opciones `-m` están admitidas en SPARC:

<!-- @table @gcctabopt -->

<!-- @cindex SPARC options -->

<!-- @opindex mno-app-regs -->

<!-- @opindex mapp-regs -->

### -mno-app-regs
### -mapp-regs
Especifíquese `-mapp-regs` para generar salida utilizando los registros globales 2 a 4, que la ABI SPARC SVR4 reserva para aplicaciones. Al igual que el registro global 1, cada registro global del 2 al 4 se trata entonces como un registro asignable cuyo contenido puede ser modificado por las llamadas a funciones. Es el valor predeterminado.

Para ajustarse plenamente a la ABI SVR4 a costa de cierta pérdida de rendimiento, especifíquese `-mno-app-regs`. Se debe compilar las bibliotecas y el software del sistema con esta opción.

<!-- @opindex mflat -->

<!-- @opindex mno-flat -->

### -mflat
### -mno-flat
Con `-mflat`, el compilador no genera instrucciones de guardado/restauración y utiliza un modelo de ventana de registros «plana» o única. Este modelo es compatible con el modelo regular de ventanas de registros. Los registros locales y los registros de entrada (0–5) siguen tratándose como registros preservados por las llamadas y se guardan en la pila según sea necesario.

Con `-mno-flat` (el valor predeterminado), el compilador genera instrucciones de guardado/restauración (excepto para funciones hoja). Es el modo normal de funcionamiento.

<!-- @opindex mfpu -->

<!-- @opindex mhard-float -->

### -mfpu
### -mhard-float
Genera salida que contiene instrucciones de coma flotante. Es el valor predeterminado.

<!-- @opindex mno-fpu -->

<!-- @opindex msoft-float -->

### -mno-fpu
### -msoft-float
Genera salida que contiene llamadas a biblioteca para coma flotante. **Advertencia:** las bibliotecas necesarias no están disponibles para todos los objetivos SPARC. Normalmente se utilizan las facilidades del compilador de C habitual de la máquina, pero esto no puede hacerse directamente en compilación cruzada. Se debe tomar las medidas necesarias para proporcionar funciones de biblioteca adecuadas para compilación cruzada. Los objetivos empotrados `sparc-*-aout` y `sparclite-*-*` sí proporcionan soporte de coma flotante por software.

`-msoft-float` cambia la convención de llamada en el archivo de salida; por tanto, solo es útil si se compila *todo* un programa con esta opción. En particular, es necesario compilar `libgcc.a`, la biblioteca que se distribuye con GCC, con `-msoft-float` para que esto funcione.

<!-- @opindex mhard-quad-float -->

### -mhard-quad-float
Genera salida que contiene instrucciones de coma flotante de palabra cuádruple (long double).

<!-- @opindex msoft-quad-float -->



<!-- Bloque 0151, invoke.texi 33960–34178 -->

### -msoft-quad-float
Genera salida que contiene llamadas a biblioteca para las instrucciones de coma flotante de palabra cuádruple (long double). Las funciones llamadas son las especificadas por la ABI SPARC. Es el valor predeterminado.

En el momento de redactar este texto no hay implementaciones SPARC que admitan por hardware las instrucciones de coma flotante de palabra cuádruple. Todas invocan un manejador de trampas ante una de estas instrucciones, y este emula su efecto. Debido a la sobrecarga del manejador de trampas, esto es mucho más lento que llamar a las rutinas de biblioteca de la ABI. Por tanto, `-msoft-quad-float` es la opción predeterminada.

<!-- @opindex mno-unaligned-doubles -->

<!-- @opindex munaligned-doubles -->

### -mno-unaligned-doubles
### -munaligned-doubles
Supone que los double tienen alineación de 8 bytes. Es el valor predeterminado.

Con `-munaligned-doubles`, GCC supone que los double tienen alineación de 8 bytes solo si están contenidos en otro tipo o si tienen una dirección absoluta. De lo contrario, supone una alineación de 4 bytes. Especificar esta opción evita algunos problemas poco frecuentes de compatibilidad con código generado por otros compiladores. No es el valor predeterminado porque ocasiona una pérdida de rendimiento, especialmente en código de coma flotante.

<!-- @opindex muser-mode -->

<!-- @opindex mno-user-mode -->

### -muser-mode
### -mno-user-mode
No genera código que solo pueda ejecutarse en modo supervisor. Esto solo es pertinente para la instrucción `casa` emitida para el procesador LEON3. Es el valor predeterminado.

<!-- @opindex mfaster-structs -->

<!-- @opindex mno-faster-structs -->

### -mfaster-structs
### -mno-faster-structs
Con `-mfaster-structs`, el compilador supone que las estructuras deben tener alineación de 8 bytes. Esto permite utilizar pares de instrucciones `ldd` y `std` para las copias en asignaciones de estructuras, en lugar del doble de pares `ld` y `st`. Sin embargo, utilizar esta alineación modificada viola directamente la ABI SPARC. Por tanto, está destinada únicamente a objetivos en los que el desarrollador reconoce que el código resultante no se ajusta directamente a las reglas de la ABI.

<!-- @opindex mstd-struct-return -->

<!-- @opindex mno-std-struct-return -->

### -mstd-struct-return
### -mno-std-struct-return
Con `-mstd-struct-return`, el compilador genera código de comprobación en funciones que devuelven estructuras o uniones para detectar discrepancias de tamaño entre ambos lados de las llamadas a funciones, conforme a la ABI de 32 bits.

El valor predeterminado es `-mno-std-struct-return`. Esta opción no tiene efecto en modo de 64 bits.

<!-- @opindex mcpu -->

### -mcpu=cpu_type
Establece el conjunto de instrucciones, el conjunto de registros y los parámetros de planificación de instrucciones para el tipo de máquina *cpu_type*. Los valores admitidos son `v7`, `cypress`, `v8`, `supersparc`, `hypersparc`, `leon`, `leon3`, `leon3v7`, `leon5`, `sparclite`, `f930`, `f934`, `sparclite86x`, `sparclet`, `tsc701`, `v9`, `ultrasparc`, `ultrasparc3`, `niagara`, `niagara2`, `niagara3`, `niagara4`, `niagara7` y `m8`.

Las cadenas de herramientas nativas de Solaris y GNU/Linux también admiten `native`, que selecciona la mejor opción de arquitectura para el procesador anfitrión. `-mcpu=native` no tiene efecto si GCC no reconoce el procesador.

Se utilizan parámetros predeterminados de planificación para los valores que seleccionan una arquitectura y no una implementación: `v7`, `v8`, `sparclite`, `sparclet` y `v9`.

A continuación se enumeran las arquitecturas admitidas y sus implementaciones:

| Arquitectura | Implementaciones |
|---|---|
| v7 | cypress, leon3v7 |
| v8 | supersparc, hypersparc, leon, leon3, leon5 |
| sparclite | f930, f934, sparclite86x |
| sparclet | tsc701 |
| v9 | ultrasparc, ultrasparc3, niagara, niagara2, niagara3, niagara4, niagara7, m8 |

Por defecto (salvo configuración distinta), GCC genera código para la variante V7 de SPARC. Con `-mcpu=cypress`, el compilador lo optimiza además para el chip Cypress CY7C602, utilizado en la serie SPARCStation/SPARCServer 3xx. También es apropiado para los antiguos SPARCStation 1, 2, IPX, etc.

Con `-mcpu=v8`, GCC genera código para la variante V8 de SPARC. La única diferencia respecto del código V7 es que emite las instrucciones de multiplicación y división enteras que existen en SPARC-V8 pero no en SPARC-V7. Con `-mcpu=supersparc`, lo optimiza además para el chip SuperSPARC, utilizado en las series SPARCStation 10, 1000 y 2000.

Con `-mcpu=sparclite`, GCC genera código para la variante SPARClite de SPARC. Añade las instrucciones de multiplicación entera, paso de división entera y búsqueda (`ffs`) que existen en SPARClite pero no en SPARC-V7. Con `-mcpu=f930`, lo optimiza además para Fujitsu MB86930, el SPARClite original sin FPU. Con `-mcpu=f934`, lo optimiza además para Fujitsu MB86934, el SPARClite más reciente con FPU.

Con `-mcpu=sparclet`, GCC genera código para la variante SPARClet de SPARC. Añade las instrucciones de multiplicación entera, multiplicación/acumulación, paso de división entera y búsqueda (`ffs`) que existen en SPARClet pero no en SPARC-V7. Con `-mcpu=tsc701`, lo optimiza además para el chip TEMIC SPARClet.

Con `-mcpu=v9`, GCC genera código para la variante V9 de SPARC. Añade instrucciones enteras de 64 bits y de movimiento de coma flotante, tres registros adicionales de códigos de condición de coma flotante e instrucciones de movimiento condicional. Con `-mcpu=ultrasparc`, lo optimiza además para los chips Sun UltraSPARC I/II/IIi; con `-mcpu=ultrasparc3`, para Sun UltraSPARC III/III+/IIIi/IIIi+/IV/IV+; con `-mcpu=niagara`, para Sun UltraSPARC T1; con `-mcpu=niagara2`, para T2; con `-mcpu=niagara3`, para T3; con `-mcpu=niagara4`, para T4; con `-mcpu=niagara7`, para Oracle SPARC M7; y con `-mcpu=m8`, para Oracle M8.

<!-- @opindex mtune -->

### -mtune=cpu_type
Establece los parámetros de planificación de instrucciones para el tipo de máquina *cpu_type*, pero no el conjunto de instrucciones ni de registros que establece `-mcpu=cpu_type`.

Pueden utilizarse los mismos valores que para `-mcpu=cpu_type`, pero solo son útiles los que seleccionan una implementación concreta: `cypress`, `supersparc`, `hypersparc`, `leon`, `leon3`, `leon3v7`, `leon5`, `f930`, `f934`, `sparclite86x`, `tsc701`, `ultrasparc`, `ultrasparc3`, `niagara`, `niagara2`, `niagara3`, `niagara4`, `niagara7` y `m8`. Con cadenas de herramientas nativas de Solaris y GNU/Linux también puede utilizarse `native`.

<!-- @opindex mv8plus -->

<!-- @opindex mno-v8plus -->

### -mv8plus
### -mno-v8plus
Con `-mv8plus`, GCC genera código para la ABI SPARC-V8+. La diferencia respecto de V8 es que los registros globales y de salida se consideran de 64 bits de anchura. Está habilitada de forma predeterminada en Solaris en modo de 32 bits para todos los procesadores SPARC-V9.

<!-- @opindex mvis -->

<!-- @opindex mno-vis -->

### -mvis
### -mno-vis
Con `-mvis`, GCC genera código que aprovecha las extensiones del conjunto de instrucciones visuales (VIS) UltraSPARC. El valor predeterminado es `-mno-vis`.

<!-- @opindex mvis2 -->

<!-- @opindex mno-vis2 -->

### -mvis2
### -mno-vis2
Con `-mvis2`, GCC genera código que aprovecha la versión 2.0 de las extensiones VIS UltraSPARC. Es el valor predeterminado al seleccionar una CPU que admite dichas instrucciones, como UltraSPARC-III y posteriores. Establecer `-mvis2` establece también `-mvis`.

<!-- @opindex mvis3 -->

<!-- @opindex mno-vis3 -->

### -mvis3
### -mno-vis3
Con `-mvis3`, GCC genera código que aprovecha la versión 3.0 de las extensiones VIS UltraSPARC. Es el valor predeterminado al seleccionar una CPU que admite dichas instrucciones, como niagara-3 y posteriores. Establecer `-mvis3` establece también `-mvis2` y `-mvis`.

<!-- @opindex mvis3b -->

<!-- @opindex mno-vis3b -->

### -mvis3b
### -mno-vis3b
Con `-mvis3b`, GCC genera código que aprovecha la versión 3.0 de las extensiones VIS UltraSPARC, más las instrucciones VIS adicionales introducidas en Oracle SPARC Architecture 2011. Es el valor predeterminado al seleccionar una CPU que admite dichas instrucciones, como niagara-7 y posteriores. Establecer `-mvis3b` establece también `-mvis3`, `-mvis2` y `-mvis`.

<!-- @opindex mvis4 -->

<!-- @opindex mno-vis4 -->

### -mvis4
### -mno-vis4
Con `-mvis4`, GCC genera código que aprovecha la versión 4.0 de las extensiones VIS UltraSPARC. Es el valor predeterminado al seleccionar una CPU que admite dichas instrucciones, como niagara-7 y posteriores. Establecer `-mvis4` establece también `-mvis3b`, `-mvis3`, `-mvis2` y `-mvis`.

<!-- @opindex mvis4b -->

<!-- @opindex mno-vis4b -->

<!-- Bloque 0152, invoke.texi 34179–34482 -->

### -mvis4b
### -mno-vis4b
Con `-mvis4b`, GCC genera código que aprovecha la versión 4.0 de las extensiones VIS UltraSPARC, más las instrucciones VIS adicionales introducidas en Oracle SPARC Architecture 2017. Es el valor predeterminado al seleccionar una CPU que admite dichas instrucciones, como m8 y posteriores. Establecer `-mvis4b` establece también `-mvis4`, `-mvis3b`, `-mvis3`, `-mvis2` y `-mvis`.

<!-- @opindex mcbcond -->

<!-- @opindex mno-cbcond -->

### -mcbcond
### -mno-cbcond
Con `-mcbcond`, GCC genera código que aprovecha las instrucciones UltraSPARC de comparación y bifurcación condicional. Es el valor predeterminado al seleccionar una CPU que las admite, como Niagara-4 y posteriores.

<!-- @opindex mfmaf -->

<!-- @opindex mno-fmaf -->

### -mfmaf
### -mno-fmaf
Con `-mfmaf`, GCC genera código que aprovecha las instrucciones UltraSPARC de multiplicación y suma fusionadas de coma flotante. Es el valor predeterminado al seleccionar una CPU que las admite, como Niagara-3 y posteriores.

<!-- @opindex mfsmuld -->

<!-- @opindex mno-fsmuld -->

### -mfsmuld
### -mno-fsmuld
Con `-mfsmuld`, GCC genera código que aprovecha la instrucción de multiplicación de coma flotante de precisión simple a doble (FsMULd). Es el valor predeterminado al seleccionar una CPU que admite las versiones V8 o V9 con FPU, excepto `-mcpu=leon`.

<!-- @opindex mpopc -->

<!-- @opindex mno-popc -->

### -mpopc
### -mno-popc
Con `-mpopc`, GCC genera código que aprovecha la instrucción UltraSPARC de recuento de bits a uno. Es el valor predeterminado al seleccionar una CPU que la admite, como Niagara-2 y posteriores.

<!-- @opindex msubxc -->

<!-- @opindex mno-subxc -->

### -msubxc
### -mno-subxc
Con `-msubxc`, GCC genera código que aprovecha la instrucción UltraSPARC de resta extendida con acarreo. Es el valor predeterminado al seleccionar una CPU que la admite, como Niagara-7 y posteriores.

<!-- @opindex mfix-at697f -->

### -mfix-at697f
Habilita la solución documentada para la única errata del procesador Atmel AT697F (que corresponde a la errata n.º 13 de AT697E).

<!-- @opindex mfix-ut699 -->

### -mfix-ut699
Habilita las soluciones documentadas para las erratas de coma flotante y de anulación de la caché de datos del procesador UT699.

<!-- @opindex mfix-ut700 -->

### -mfix-ut700
Habilita la solución documentada para las erratas de almacenamientos consecutivos del procesador UT699E/UT700.

<!-- @opindex mfix-gr712rc -->

### -mfix-gr712rc
Habilita la solución documentada para las erratas de almacenamientos consecutivos del procesador GR712RC.

<!-- @end table -->

Estas opciones `-m` se admiten, además de las anteriores, en procesadores SPARC-V9 en entornos de 64 bits:

<!-- @table @gcctabopt -->

<!-- @opindex m32 -->

<!-- @opindex m64 -->

### -m32
### -m64
Genera código para un entorno de 32 o 64 bits. El entorno de 32 bits establece int, long y punteros en 32 bits. El entorno de 64 bits establece int en 32 bits y long y punteros en 64 bits.

<!-- @opindex mptr32 -->

<!-- @opindex mptr64 -->

### -mptr32
### -mptr64
Utiliza punteros de 32 o 64 bits, respectivamente. A diferencia de `-m32` y `-m64`, esto solo afecta al tamaño del puntero, no a la ABI.

<!-- @opindex mcmodel= -->

### -mcmodel=which
Establece el modelo de código en uno de los siguientes:

#### medlow
Modelo medio/bajo: direcciones de 64 bits; los programas deben enlazarse en los 32 bits inferiores de memoria. Pueden enlazarse estática o dinámicamente.

#### medmid
Modelo medio/intermedio: direcciones de 64 bits; los programas deben enlazarse en los 44 bits inferiores de memoria, los segmentos de texto y datos deben tener menos de 2 GB y el segmento de datos debe estar a menos de 2 GB del segmento de texto.

#### medany
Modelo medio/cualquier lugar: direcciones de 64 bits; los programas pueden enlazarse en cualquier lugar de memoria, los segmentos de texto y datos deben tener menos de 2 GB y el segmento de datos debe estar a menos de 2 GB del segmento de texto.

#### embmedany
Modelo medio/cualquier lugar para sistemas empotrados: direcciones de 64 bits; los segmentos de texto y datos deben tener menos de 2 GB y ambos pueden comenzar en cualquier lugar de memoria (determinado en tiempo de enlace). El registro global %g4 apunta a la base del segmento de datos. Los programas se enlazan estáticamente y no se admite PIC.

<!-- @opindex mmemory-model -->

### -mmemory-model=mem-model
Establece el modelo de memoria vigente en el procesador en uno de los siguientes:

- `default`: modelo de memoria predeterminado del procesador y del sistema operativo.
- `rmo`: orden de memoria relajado (Relaxed Memory Order).
- `pso`: orden parcial de almacenamientos (Partial Store Order).
- `tso`: orden total de almacenamientos (Total Store Order).
- `sc`: consistencia secuencial (Sequential Consistency).

Estos modelos de memoria se definen formalmente en el apéndice D del manual de arquitectura SPARC-V9, según lo establecido en el campo `PSTATE.MM` del procesador.

<!-- @opindex mstack-bias -->

<!-- @opindex mno-stack-bias -->

### -mstack-bias
### -mno-stack-bias
Con `-mstack-bias`, GCC supone que el puntero de pila, y el puntero de marco si existe, están desplazados en −2047, que debe volver a sumarse al realizar referencias al marco de pila. Es el valor predeterminado en modo de 64 bits. De otro modo, supone que no existe tal desplazamiento.

<!-- @end table -->

<!-- @node System V Options -->

## Opciones para System V

Estas opciones adicionales están disponibles en System V Release 4 por compatibilidad con otros compiladores de dichos sistemas:

<!-- @table @gcctabopt -->

<!-- @opindex G -->

### -G
Crea un objeto compartido. Se recomienda utilizar en su lugar `-symbolic` o `-shared`.

<!-- @opindex YP -->

### -YP,dirs
Busca en los directorios *dirs*, y en ningún otro, las bibliotecas especificadas con `-l`.

<!-- @opindex Ym -->

### -Ym,dir
Busca en el directorio *dir* el preprocesador M4. El ensamblador utiliza esta opción.

<!-- @c Se supone que debe acompañar a -Yd para archivos de macros M4 predefinidos, pero el ensamblador genérico de Solaris acepta solo -Ym. -->
<!-- @end table -->

<!-- @node V850 Options -->

## Opciones de V850

Estas opciones `-m` están definidas para las implementaciones V850:

<!-- @table @gcctabopt -->

<!-- @cindex V850 Options -->

<!-- @opindex mlong-calls -->

<!-- @opindex mno-long-calls -->

### -mlong-calls
### -mno-long-calls
Trata todas las llamadas como lejanas (cercanas). Si se suponen lejanas, el compilador siempre carga la dirección de la función en un registro y realiza una llamada indirecta mediante el puntero.

<!-- @opindex mno-ep -->

<!-- @opindex mep -->

### -mno-ep
### -mep
No optimiza (optimiza) los bloques básicos que utilizan el mismo puntero índice cuatro o más veces para copiar el puntero al registro `ep` y utilizar las instrucciones más cortas `sld` y `sst`. `-mep` está habilitada por defecto si se optimiza.

<!-- @opindex mno-prolog-function -->

<!-- @opindex mprolog-function -->

### -mno-prolog-function
### -mprolog-function
No utiliza (utiliza) funciones externas para guardar y restaurar registros en el prólogo y epílogo de una función. Las funciones externas son más lentas, pero ocupan menos espacio de código si más de una función guarda el mismo número de registros. `-mprolog-function` está habilitada por defecto si se optimiza.

<!-- @opindex mspace -->

### -mspace
Intenta reducir al máximo el tamaño del código. Actualmente solo activa `-mep` y `-mprolog-function`.

<!-- @opindex mtda -->

### -mtda=n
Coloca las variables estáticas o globales de tamaño igual o inferior a *n* bytes en el área de datos diminutos a la que apunta `ep`. Puede contener hasta 256 bytes en total (128 bytes para referencias de byte).

<!-- @opindex msda -->

### -msda=n
Coloca las variables estáticas o globales de tamaño igual o inferior a *n* bytes en el área de datos pequeños a la que apunta `gp`. Puede contener hasta 64 kilobytes.

<!-- @opindex mzda -->

### -mzda=n
Coloca las variables estáticas o globales de tamaño igual o inferior a *n* bytes en los primeros 32 kilobytes de memoria.

<!-- @opindex mv850 -->

### -mv850
Especifica que el procesador objetivo es V850.

<!-- @opindex mv850e3v5 -->

### -mv850e3v5
Especifica V850E3V5. Si se utiliza esta opción, se define la constante de preprocesador `__v850e3v5__`.

<!-- @opindex mv850e2v4 -->

### -mv850e2v4
Especifica V850E3V5. Es un alias de `-mv850e3v5`.

<!-- @opindex mv850e2v3 -->

### -mv850e2v3
Especifica V850E2V3. Si se utiliza, se define `__v850e2v3__`.

<!-- @opindex mv850e2 -->

### -mv850e2
Especifica V850E2. Si se utiliza, se define `__v850e2__`.

<!-- @opindex mv850e1 -->

### -mv850e1
Especifica V850E1. Si se utiliza, se definen `__v850e1__` y `__v850e__`.

<!-- @opindex mv850es -->

### -mv850es
Especifica V850ES. Es un alias de `-mv850e1`.

<!-- @opindex mv850e -->

### -mv850e
Especifica V850E. Si se utiliza, se define `__v850e__`.

Si no se define ninguna de `-mv850`, `-mv850e`, `-mv850e1`, `-mv850e2`, `-mv850e2v3` o `-mv850e3v5`, se elige un procesador objetivo predeterminado y se define la constante de preprocesador `__v850*__` correspondiente.

Las constantes de preprocesador `__v850` y `__v851__` se definen siempre, independientemente de la variante objetivo.

<!-- @opindex mdisable-callt -->

<!-- @opindex mno-disable-callt -->

### -mdisable-callt
### -mno-disable-callt
Suprime la generación de la instrucción `CALLT` para las variantes v850e, v850e1, v850e2, v850e2v3 y v850e3v5 de V850.

Está habilitada por defecto cuando se utiliza la ABI RH850 (véase `-mrh850-abi`) y deshabilitada por defecto con la ABI GCC. Si se generan instrucciones `CALLT`, se define el símbolo de preprocesador C `__V850_CALLT__`.

<!-- @opindex mrelax -->

<!-- @opindex mno-relax -->



<!-- Bloque 0153, invoke.texi 34483–34815 -->

### -mrelax
### -mno-relax
Transmite (o no) la opción de línea de órdenes `-mrelax` al ensamblador.

<!-- @opindex mlong-jumps -->

<!-- @opindex mno-long-jumps -->

### -mlong-jumps
### -mno-long-jumps
Deshabilita (o vuelve a habilitar) la generación de instrucciones de salto relativas al PC.

<!-- @opindex msoft-float -->

<!-- @opindex mhard-float -->

### -msoft-float
### -mhard-float
Deshabilita (o vuelve a habilitar) la generación de instrucciones de coma flotante por hardware. Esta opción solo es significativa cuando la arquitectura objetivo es `V850E2V3` o superior. Si se generan instrucciones de coma flotante por hardware, se define el símbolo de preprocesador C `__FPU_OK__`; de lo contrario, se define `__NO_FPU__`.

<!-- @opindex mloop -->

### -mloop
Habilita el uso de la instrucción LOOP de e3v5. Su uso no está habilitado por defecto al seleccionar la arquitectura e3v5 porque todavía es experimental.

<!-- @opindex mrh850-abi -->

<!-- @opindex mghs -->

### -mrh850-abi
### -mghs
Habilita el soporte de la versión RH850 de la ABI V850. Es el valor predeterminado. Con esta versión se aplican las siguientes reglas:

- Las estructuras y uniones del tamaño de un entero se devuelven mediante un puntero a memoria, en lugar de un registro.
- Las estructuras y uniones grandes (más de 8 bytes) se pasan por valor.
- Las funciones se alinean a límites de 16 bits.
- Se admite la opción de línea de órdenes `-m8byte-align`.
- `-mdisable-callt` está habilitada por defecto. No se admite `-mno-disable-callt`.

Cuando esta versión de la ABI está habilitada, se define el símbolo de preprocesador C `__V850_RH850_ABI__`.

<!-- @opindex mgcc-abi -->

### -mgcc-abi
Habilita el soporte de la antigua versión GCC de la ABI V850. Con esta versión se aplican las siguientes reglas:

- Las estructuras y uniones del tamaño de un entero se devuelven en el registro `r10`.
- Las estructuras y uniones grandes (más de 8 bytes) se pasan por referencia.
- Las funciones se alinean a límites de 32 bits, salvo al optimizar para tamaño.
- No se admite `-m8byte-align`.
- Se admite `-mdisable-callt`, pero no está habilitada por defecto.

Cuando esta versión de la ABI está habilitada, se define el símbolo de preprocesador C `__V850_GCC_ABI__`.

<!-- @opindex m8byte-align -->

<!-- @opindex mno-8byte-align -->

### -m8byte-align
### -mno-8byte-align
Habilita el soporte para alinear los tipos `double` y `long long` a límites de 8 bytes. Por defecto, la alineación de todos los objetos se limita a un máximo de 4 bytes. Cuando está activa `-m8byte-align`, se define el símbolo de preprocesador C `__V850_8BYTE_ALIGN__`.

<!-- @opindex mbig-switch -->

<!-- @opindex mno-big-switch -->

### -mbig-switch
### -mno-big-switch
Genera código adecuado para tablas switch grandes. Utilícese esta opción solo si el ensamblador o enlazador informa de bifurcaciones fuera de alcance dentro de una tabla switch.

<!-- @opindex mapp-regs -->

<!-- @opindex mno-app-regs -->

### -mapp-regs
### -mno-app-regs
`-mapp-regs` hace que se utilicen r2 y r5 en el código generado por el compilador. Es la configuración predeterminada. `-mno-app-regs` hace que r2 y r5 se traten como registros fijos.

<!-- @opindex msmall-sld -->

<!-- @opindex mno-small-sld -->

### -msmall-sld
### -mno-small-sld
Habilita o deshabilita el uso de las instrucciones de carga cortas.

<!-- @opindex mno-strict-align -->

### -mno-strict-align
No impone alineación estricta de datos.

<!-- @opindex mjump-tables-in-data-section -->

<!-- @opindex mno-jump-tables-in-data-section -->

### -mjump-tables-in-data-section
### -mno-jump-tables-in-data-section
Habilita o deshabilita la colocación de las tablas de salto de las sentencias switch en la sección `.data` en lugar de `.code`. El valor predeterminado es `-mno-jump-tables-in-data-section`.

<!-- @end table -->

<!-- @node VAX Options -->

## Opciones de VAX
Estas opciones `-m` están definidas para VAX:

<!-- @table @gcctabopt -->

<!-- @cindex VAX options -->

<!-- @opindex munix -->

### -munix
No emite determinadas instrucciones de salto (`aobleq`, etc.) que el ensamblador Unix para VAX no puede manejar a largas distancias.

<!-- @opindex mgnu -->

### -mgnu
Emite dichas instrucciones de salto, suponiendo que se utiliza el ensamblador GNU.

<!-- @opindex md -->

<!-- @opindex md-float -->

### -md
### -md-float
Utiliza el formato de datos D_floating para números de coma flotante de precisión doble, en lugar de G_floating.

<!-- @opindex mg -->

<!-- @opindex mg-float -->

### -mg
### -mg-float
Utiliza el formato de datos G_floating para números de coma flotante de precisión doble, en lugar de D_floating.

<!-- @opindex mlra -->

<!-- @opindex mno-lra -->

### -mlra
### -mno-lra
Habilita la asignación local de registros. Todavía es experimental para VAX, por lo que el compilador utiliza por defecto el asignador reload estándar.

<!-- @opindex mvaxc-alignment -->

### -mvaxc-alignment
Utiliza las convenciones VAXC para la alineación de miembros de estructuras.

<!-- @opindex mqmath -->

<!-- @opindex mno-qmath -->

### -mqmath
### -mno-qmath
Habilita o deshabilita nuevos patrones de instrucciones para suma y resta de enteros de 64 bits.

<!-- @end table -->

<!-- @node Visium Options -->

## Opciones de Visium

<!-- @table @gcctabopt -->

<!-- @cindex Visium options -->

<!-- @opindex mdebug -->

### -mdebug
Utilícese esta opción al enlazar programas que realizan E/S de archivos y están destinados a ejecutarse en un objetivo MCM. Hace que se enlacen las bibliotecas `libc.a` y `libdebug.a`. Se debe ejecutar el programa en el objetivo bajo el control del stub de depuración remota de GDB.

<!-- @opindex msim -->

### -msim
Utilícese esta opción al enlazar programas que realizan E/S de archivos y están destinados a ejecutarse en el simulador. Hace que se enlacen `libc.a` y `libsim.a`.

<!-- @opindex mfpu -->

<!-- @opindex mhard-float -->

### -mfpu
### -mhard-float
Genera código que contiene instrucciones de coma flotante. Es el valor predeterminado.

<!-- @opindex mno-fpu -->

<!-- @opindex msoft-float -->

### -mno-fpu
### -msoft-float
Genera código que contiene llamadas a biblioteca para coma flotante.

`-msoft-float` cambia la convención de llamada en el archivo de salida; por tanto, solo es útil si se compila *todo* un programa con esta opción. En particular, es necesario compilar `libgcc.a`, la biblioteca distribuida con GCC, con `-msoft-float` para que funcione.

<!-- @opindex mcpu -->

### -mcpu=cpu_type
Establece el conjunto de instrucciones, el conjunto de registros y los parámetros de planificación de instrucciones para el tipo de máquina *cpu_type*. Los valores admitidos son `mcm`, `gr5` y `gr6`.

`mcm` es un sinónimo de `gr5` presente por compatibilidad hacia atrás.

Por defecto (salvo configuración distinta), GCC genera código para la variante GR5 de Visium.

Con `-mcpu=gr6`, GCC genera código para la variante GR6. La única diferencia respecto de GR5 es que el compilador genera instrucciones de movimiento de bloques.

<!-- @opindex mtune -->

### -mtune=cpu_type
Establece los parámetros de planificación de instrucciones para el tipo de máquina *cpu_type*, pero no el conjunto de instrucciones ni de registros que establecería `-mcpu=cpu_type`.

<!-- @opindex msv-mode -->

### -msv-mode
Genera código para el modo supervisor, en el que no hay restricciones de acceso a los registros generales. Es el valor predeterminado.

<!-- @opindex muser-mode -->

### -muser-mode
Genera código para el modo usuario, en el que se prohíbe el acceso a algunos registros generales: en GR5, no puede accederse a r24–r31; en GR6 solo están afectados r29–r31.

<!-- @end table -->

<!-- @node VMS Options -->

## Opciones de VMS

Estas opciones `-m` están definidas para las implementaciones VMS:

<!-- @table @gcctabopt -->

<!-- @opindex mvms-return-codes -->

### -mvms-return-codes
Devuelve códigos de condición VMS desde `main`. Por defecto devuelve códigos de condición (p. ej., error) al estilo POSIX.

<!-- @opindex mdebug-main=@var{prefix} -->

### -mdebug-main=prefix
Marca la primera rutina cuyo nombre comienza por *prefix* como rutina principal para el depurador.

<!-- @opindex mmalloc64 -->

### -mmalloc64
Utiliza por defecto rutinas de asignación de memoria de 64 bits.

<!-- @opindex mpointer-size=@var{size} -->

### -mpointer-size=size
Establece el tamaño predeterminado de los punteros. Los valores posibles para *size* son `32` o `short` para punteros de 32 bits, `64` o `long` para punteros de 64 bits, y `no` para admitir únicamente punteros de 32 bits. Esta última opción deshabilita `pragma pointer_size`.

<!-- @end table -->

<!-- @node VxWorks Options -->

## Opciones de VxWorks

Las opciones de esta sección están definidas para todos los objetivos VxWorks. Las específicas del hardware objetivo se enumeran junto a las demás opciones de dicho objetivo.

<!-- @table @gcctabopt -->

<!-- @cindex VxWorks Options -->

<!-- @opindex mrtp -->

### -mrtp
GCC puede generar código tanto para kernels VxWorks como para procesos de tiempo real (RTP). Esta opción cambia de los primeros a los segundos. También define la macro de preprocesador `__RTP__`.

<!-- @opindex msmp -->

### -msmp
Selecciona entornos de ejecución SMP para el enlace. No está disponible en arquitecturas distintas de PowerPC ni en VxWorks versión 7 o posterior, en la que la selección forma parte de la configuración de construcción de VxWorks y las rutas de biblioteca son las mismas para ambas elecciones.

<!-- @opindex mvthreads -->

### -mvthreads
Enlaza con el entorno de ejecución vThread de VxWorks AE.

<!-- @opindex non-static -->

### -non-static
Enlaza un ejecutable RTP con bibliotecas compartidas en lugar de estáticas. También pueden utilizarse las opciones `-static` y `-shared` para RTP (véase «Opciones de enlace»); `-static` es el valor predeterminado.

<!-- @opindex Bstatic -->

<!-- @opindex Bdynamic -->

### -Bstatic
### -Bdynamic
Estas opciones se transmiten al enlazador. Se definen por compatibilidad con Diab.

<!-- @opindex Xbind-lazy -->

### -Xbind-lazy
Habilita el enlace diferido de llamadas a funciones. Esta opción equivale a `-Wl,-z,now` y se define por compatibilidad con Diab.

<!-- @opindex Xbind-now -->

### -Xbind-now
Deshabilita el enlace diferido de llamadas a funciones. Es el valor predeterminado y se define por compatibilidad con Diab.

<!-- @end table -->



<!-- Bloque 0154, invoke.texi 34816–35052 -->

<!-- @node x86 Options -->

## Opciones de x86

<!-- @cindex x86 Options -->

Esta sección documenta las opciones `-m` disponibles para la familia de ordenadores x86.

El siguiente grupo de opciones permite orientar la compilación a un procesador específico.

<!-- @table @gcctabopt -->
<!-- @opindex march -->

### -march=cpu-type

Genera instrucciones para el tipo de máquina *cpu-type*. A diferencia de `-mtune=cpu-type`, que únicamente ajusta el código generado para el *cpu-type* especificado, `-march=cpu-type` permite a GCC generar código que puede no ejecutarse en absoluto en procesadores distintos del indicado. Especificar `-march=cpu-type` implica `-mtune=cpu-type`, salvo donde se indique lo contrario.

Las elecciones para *cpu-type* son:

<!-- @table @samp -->

#### native

Selecciona la CPU para la que se generará código en tiempo de compilación determinando el tipo de procesador de la máquina que compila. Utilizar `-march=native` habilita todos los subconjuntos de instrucciones admitidos por la máquina local (por tanto, el resultado podría no ejecutarse en otras máquinas). Utilizar `-mtune=native` produce código optimizado para la máquina local dentro de las restricciones del conjunto de instrucciones seleccionado.

#### x86-64

CPU genérica con soporte de extensiones de 64 bits y conjuntos de instrucciones MMX, SSE, SSE2 y FXSR.

#### x86-64-v2

#### x86-64-v3

#### x86-64-v4

Estas elecciones de *cpu-type* seleccionan el nivel de microarquitectura correspondiente de la psABI x86-64. En ABI distintas de la psABI x86-64 seleccionan las mismas características de CPU que esta documenta para el nivel de microarquitectura concreto.

Dado que estos valores de *cpu-type* no tienen un ajuste `-mtune` correspondiente, utilizar `-march` con ellos habilita el ajuste genérico. Puede habilitarse un ajuste específico utilizando `-mtune=other-cpu-type` con un valor apropiado de *other-cpu-type*.

#### i386

CPU Intel i386 original.

#### i486

CPU Intel i486. (No se ha implementado planificación para este chip.)

#### i586

#### pentium

CPU Intel Pentium sin soporte MMX.

#### lakemont

MCU Intel Lakemont, basado en la CPU Intel Pentium.

#### pentium-mmx

CPU Intel Pentium MMX, basada en el núcleo Pentium con soporte del conjunto de instrucciones MMX.

#### pentiumpro

CPU Intel Pentium Pro sin soporte MMX.

#### i686

Cuando se utiliza con `-march`, se utiliza el conjunto de instrucciones Pentium Pro, de modo que el código se ejecuta en todos los chips de la familia i686. Cuando se utiliza con `-mtune`, tiene el mismo significado que `generic`.

#### pentium2

CPU Intel Pentium II, basada en el núcleo Pentium Pro con soporte de los conjuntos de instrucciones MMX y FXSR.

#### pentium3

#### pentium3m

CPU Intel Pentium III, basada en el núcleo Pentium Pro con soporte de los conjuntos de instrucciones MMX, FXSR y SSE.

#### pentium-m

Intel Pentium M; versión de bajo consumo de la CPU Intel Pentium III con soporte de los conjuntos de instrucciones MMX, SSE, SSE2 y FXSR. Utilizada por portátiles Centrino.

#### pentium4

#### pentium4m

CPU Intel Pentium 4 con soporte de MMX, SSE, SSE2 y FXSR del conjunto de instrucciones.

#### prescott

Versión mejorada de la CPU Intel Pentium 4 con soporte de los conjuntos de instrucciones MMX, SSE, SSE2, SSE3 y FXSR.

#### nocona

Versión mejorada de la CPU Intel Pentium 4 con soporte de extensiones de 64 bits y conjuntos de instrucciones MMX, SSE, SSE2, SSE3, CX16 y FXSR.

#### core2

CPU Intel Core 2 con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, CX16, SAHF y FXSR del conjunto de instrucciones.

#### nehalem

#### corei7

CPU Intel Nehalem con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF y FXSR del conjunto de instrucciones.

#### westmere

CPU Intel Westmere con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR y PCLMUL del conjunto de instrucciones.

#### sandybridge

#### corei7-avx

CPU Intel Sandy Bridge con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE y PCLMUL del conjunto de instrucciones.

#### ivybridge

#### core-avx-i

CPU Intel Ivy Bridge con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND y F16C del conjunto de instrucciones.

#### haswell

#### core-avx2

CPU Intel Haswell con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE y HLE del conjunto de instrucciones.

#### broadwell

CPU Intel Broadwell con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE, HLE, RDSEED, ADCX y PREFETCHW del conjunto de instrucciones.

#### skylake

CPU Intel Skylake con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE, HLE, RDSEED, ADCX, PREFETCHW, AES, CLFLUSHOPT, XSAVEC, XSAVES y SGX del conjunto de instrucciones.

#### skylake-avx512

CPU Intel Skylake Server con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE, HLE, RDSEED, ADCX, PREFETCHW, AES, CLFLUSHOPT, XSAVEC, XSAVES, SGX, AVX512F, CLWB, AVX512VL, AVX512BW, AVX512DQ y AVX512CD del conjunto de instrucciones.

#### cascadelake

CPU Intel Cascade Lake con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE, HLE, RDSEED, ADCX, PREFETCHW, AES, CLFLUSHOPT, XSAVEC, XSAVES, SGX, AVX512F, CLWB, AVX512VL, AVX512BW, AVX512DQ, AVX512CD y AVX512VNNI del conjunto de instrucciones.

#### cannonlake

CPU Intel Cannon Lake Server con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE, HLE, RDSEED, ADCX, PREFETCHW, AES, CLFLUSHOPT, XSAVEC, XSAVES, SGX, AVX512F, AVX512VL, AVX512BW, AVX512DQ, AVX512CD, PKU, AVX512VBMI, AVX512IFMA y SHA del conjunto de instrucciones.

#### cooperlake

CPU Intel Cooper Lake con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE, HLE, RDSEED, ADCX, PREFETCHW, AES, CLFLUSHOPT, XSAVEC, XSAVES, SGX, AVX512F, CLWB, AVX512VL, AVX512BW, AVX512DQ, AVX512CD, AVX512VNNI y AVX512BF16 del conjunto de instrucciones.

#### icelake-client

CPU Intel Ice Lake Client con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE, HLE, RDSEED, ADCX, PREFETCHW, AES, CLFLUSHOPT, XSAVEC, XSAVES, SGX, AVX512F, AVX512VL, AVX512BW, AVX512DQ, AVX512CD, PKU, AVX512VBMI, AVX512IFMA, SHA, AVX512VNNI, GFNI, VAES, AVX512VBMI2 , VPCLMULQDQ, AVX512BITALG, RDPID y AVX512VPOPCNTDQ del conjunto de instrucciones.

#### icelake-server

CPU Intel Ice Lake Server con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE, HLE, RDSEED, ADCX, PREFETCHW, AES, CLFLUSHOPT, XSAVEC, XSAVES, SGX, AVX512F, AVX512VL, AVX512BW, AVX512DQ, AVX512CD, PKU, AVX512VBMI, AVX512IFMA, SHA, AVX512VNNI, GFNI, VAES, AVX512VBMI2 , VPCLMULQDQ, AVX512BITALG, RDPID, AVX512VPOPCNTDQ, PCONFIG, WBNOINVD y CLWB del conjunto de instrucciones.

#### tigerlake

CPU Intel Tiger Lake con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE, HLE, RDSEED, ADCX, PREFETCHW, AES, CLFLUSHOPT, XSAVEC, XSAVES, SGX, AVX512F, AVX512VL, AVX512BW, AVX512DQ, AVX512CD PKU, AVX512VBMI, AVX512IFMA, SHA, AVX512VNNI, GFNI, VAES, AVX512VBMI2, VPCLMULQDQ, AVX512BITALG, RDPID, AVX512VPOPCNTDQ, MOVDIRI, MOVDIR64B, CLWB, AVX512VP2INTERSECT y KEYLOCKER del conjunto de instrucciones.

#### rocketlake

CPU Intel Rocket Lake con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE, HLE, RDSEED, ADCX, PREFETCHW, AES, CLFLUSHOPT, XSAVEC, XSAVES, AVX512F, AVX512VL, AVX512BW, AVX512DQ, AVX512CD PKU, AVX512VBMI, AVX512IFMA, SHA, AVX512VNNI, GFNI, VAES, AVX512VBMI2, VPCLMULQDQ, AVX512BITALG, RDPID y AVX512VPOPCNTDQ del conjunto de instrucciones.

#### alderlake

#### raptorlake

#### meteorlake

#### gracemont

CPU Intel Alder Lake/Raptor Lake/Meteor Lake/Gracemont con soporte de extensiones de 64 bits, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, AES, PREFETCHW, PCLMUL, RDRND, XSAVE, XSAVEC, XSAVES, XSAVEOPT, FSGSBASE, PTWRITE, RDPID, SGX, GFNI-SSE, CLWB, MOVDIRI, MOVDIR64B, WAITPKG, ADCX, AVX, AVX2, BMI, BMI2, F16C, FMA, LZCNT, PCONFIG, PKU, VAES, VPCLMULQDQ, SERIALIZE, HRESET, KL, WIDEKL y AVX-VNNI del conjunto de instrucciones.

#### arrowlake

CPU Intel Arrow Lake con soporte de extensiones de 64 bits, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, AES, PREFETCHW, PCLMUL, RDRND, XSAVE, XSAVEC, XSAVES, XSAVEOPT, FSGSBASE, PTWRITE, RDPID, SGX, GFNI-SSE, CLWB, MOVDIRI, MOVDIR64B, WAITPKG, ADCX, AVX, AVX2, BMI, BMI2, F16C, FMA, LZCNT, PCONFIG, PKU, VAES, VPCLMULQDQ, SERIALIZE, HRESET, KL, WIDEKL, AVX-VNNI, UINTR, AVXIFMA, AVXVNNIINT8, AVXNECONVERT y CMPCCXADD del conjunto de instrucciones.

#### arrowlake-s

#### lunarlake

CPU Intel Arrow Lake S/Lunar Lake con soporte de extensiones de 64 bits, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, AES, PREFETCHW, PCLMUL, RDRND, XSAVE, XSAVEC, XSAVES, XSAVEOPT, FSGSBASE, PTWRITE, RDPID, SGX, GFNI-SSE, CLWB, MOVDIRI, MOVDIR64B, WAITPKG, ADCX, AVX, AVX2, BMI, BMI2, F16C, FMA, LZCNT, PCONFIG, PKU, VAES, VPCLMULQDQ, SERIALIZE, HRESET, KL, WIDEKL, AVX-VNNI, UINTR, AVXIFMA, AVXVNNIINT8, AVXNECONVERT, CMPCCXADD, AVXVNNIINT16, SHA512, SM3 y SM4 del conjunto de instrucciones.

<!-- Bloque 0155, invoke.texi 35053–35261 -->

#### pantherlake

#### wildcatlake

CPU Intel Panther Lake/Wildcat Lake con soporte de extensiones de 64 bits, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, AES, PREFETCHW, PCLMUL, RDRND, XSAVE, XSAVEC, XSAVES, XSAVEOPT, FSGSBASE, PTWRITE, RDPID, SGX, GFNI-SSE, CLWB, MOVDIRI, MOVDIR64B, WAITPKG, ADCX, AVX, AVX2, BMI, BMI2, F16C, FMA, LZCNT, PCONFIG, PKU, VAES, VPCLMULQDQ, SERIALIZE, HRESET, AVX-VNNI, UINTR, AVXIFMA, AVXVNNIINT8, AVXNECONVERT, CMPCCXADD, AVXVNNIINT16, SHA512, SM3 y SM4 del conjunto de instrucciones.

#### novalake

CPU Intel Nova Lake con soporte de extensiones de 64 bits, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, AES, PREFETCHW, PCLMUL, RDRND, XSAVE, XSAVEC, XSAVES, XSAVEOPT, FSGSBASE, PTWRITE, RDPID, SGX, GFNI-SSE, CLWB, MOVDIRI, MOVDIR64B, WAITPKG, ADCX, AVX, AVX2, BMI, BMI2, F16C, FMA, LZCNT, PCONFIG, PKU, VAES, VPCLMULQDQ, SERIALIZE, HRESET, AVX-VNNI, UINTR, AVXIFMA, AVXVNNIINT8, AVXNECONVERT, CMPCCXADD, AVXVNNIINT16, SHA512, SM3, SM4, PREFETCHI, APX_F, AVX10.1, AVX10.2 y MOVRS del conjunto de instrucciones.

#### sapphirerapids

#### emeraldrapids

CPU Intel Sapphire Rapids/Emerald Rapids con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE, HLE, RDSEED, ADCX, PREFETCHW, AES, CLFLUSHOPT, XSAVEC, XSAVES, SGX, AVX512F, AVX512VL, AVX512BW, AVX512DQ, AVX512CD, PKU, AVX512VBMI, AVX512IFMA, SHA, AVX512VNNI, GFNI, VAES, AVX512VBMI2, VPCLMULQDQ, AVX512BITALG, RDPID, AVX512VPOPCNTDQ, PCONFIG, WBNOINVD, CLWB, MOVDIRI, MOVDIR64B, ENQCMD, CLDEMOTE, PTWRITE, WAITPKG, SERIALIZE, TSXLDTRK, UINTR, AMX-BF16, AMX-TILE, AMX-INT8, AVX-VNNI, AVX512-FP16 y AVX512BF16 del conjunto de instrucciones.

#### graniterapids

CPU Intel Granite Rapids con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE, HLE, RDSEED, ADCX, PREFETCHW, AES, CLFLUSHOPT, XSAVEC, XSAVES, SGX, AVX512F, AVX512VL, AVX512BW, AVX512DQ, AVX512CD, PKU, AVX512VBMI, AVX512IFMA, SHA, AVX512VNNI, GFNI, VAES, AVX512VBMI2, VPCLMULQDQ, AVX512BITALG, RDPID, AVX512VPOPCNTDQ, PCONFIG, WBNOINVD, CLWB, MOVDIRI, MOVDIR64B, ENQCMD, CLDEMOTE, PTWRITE, WAITPKG, SERIALIZE, TSXLDTRK, UINTR, AMX-BF16, AMX-TILE, AMX-INT8, AVX-VNNI, AVX512-FP16, AVX512BF16, AMX-FP16 y PREFETCHI del conjunto de instrucciones.

#### graniterapids-d

CPU Intel Granite Rapids D con soporte de extensiones de 64 bits, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE, HLE, RDSEED, ADCX, PREFETCHW, AES, CLFLUSHOPT, XSAVEC, XSAVES, SGX, AVX512F, AVX512VL, AVX512BW, AVX512DQ, AVX512CD, PKU, AVX512VBMI, AVX512IFMA, SHA, AVX512VNNI, GFNI, VAES, AVX512VBMI2, VPCLMULQDQ, AVX512BITALG, RDPID, AVX512VPOPCNTDQ, PCONFIG, WBNOINVD, CLWB, MOVDIRI, MOVDIR64B, ENQCMD, CLDEMOTE, PTWRITE, WAITPKG, SERIALIZE, TSXLDTRK, UINTR, AMX-BF16, AMX-TILE, AMX-INT8, AVX-VNNI, AVX512FP16, AVX512BF16, AMX-FP16, PREFETCHI y AMX-COMPLEX del conjunto de instrucciones.

#### diamondrapids

CPU Intel Diamond Rapids con soporte de extensiones de 64 bits, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, AVX, XSAVE, PCLMUL, FSGSBASE, RDRND, F16C, AVX2, BMI, BMI2, LZCNT, FMA, MOVBE, HLE, RDSEED, ADCX, PREFETCHW, AES, CLFLUSHOPT, XSAVEC, XSAVES, SGX, AVX512F, AVX512VL, AVX512BW, AVX512DQ, AVX512CD, PKU, AVX512VBMI, AVX512IFMA, SHA, AVX512VNNI, GFNI, VAES, AVX512VBMI2, VPCLMULQDQ, AVX512BITALG, RDPID, AVX512VPOPCNTDQ, PCONFIG, WBNOINVD, CLWB, MOVDIRI, MOVDIR64B, ENQCMD, CLDEMOTE, PTWRITE, WAITPKG, SERIALIZE, TSXLDTRK, UINTR, AMX-BF16, AMX-TILE, AMX-INT8, AVX-VNNI, AVX512FP16, AVX512BF16, AMX-FP16, PREFETCHI, AMX-COMPLEX, AVX10.1-512, AVX-IFMA, AVX-NE-CONVERT, AVX-VNNI-INT16, AVX-VNNI-INT8, CMPccXADD, SHA512, SM3, SM4, AVX10.2-512, APX_F, AMX-AVX512, AMX-FP8, AMX-TF32, MOVRS y AMX-MOVRS del conjunto de instrucciones.

#### bonnell

#### atom

CPU Intel Bonnell con soporte de extensiones de 64 bits, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3 y CX16 del conjunto de instrucciones.

#### silvermont

#### slm

CPU Intel Silvermont con soporte de extensiones de 64 bits, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, PCLMUL, PREFETCHW y RDRND del conjunto de instrucciones.

#### goldmont

CPU Intel Goldmont con soporte de extensiones de 64 bits, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, PCLMUL, PREFETCHW, RDRND, AES, SHA, RDSEED, XSAVE, XSAVEC, XSAVES, XSAVEOPT, CLFLUSHOPT y FSGSBASE del conjunto de instrucciones.

#### goldmont-plus

CPU Intel Goldmont Plus con soporte de extensiones de 64 bits, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, PCLMUL, PREFETCHW, RDRND, AES, SHA, RDSEED, XSAVE, XSAVEC, XSAVES, XSAVEOPT, CLFLUSHOPT, FSGSBASE, PTWRITE, RDPID y SGX del conjunto de instrucciones.

#### tremont

CPU Intel Tremont con soporte de extensiones de 64 bits, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, SAHF, FXSR, PCLMUL, PREFETCHW, RDRND, AES, SHA, RDSEED, XSAVE, XSAVEC, XSAVES, XSAVEOPT, CLFLUSHOPT, FSGSBASE, PTWRITE, RDPID, SGX, CLWB, GFNI-SSE, MOVDIRI, MOVDIR64B, CLDEMOTE y WAITPKG del conjunto de instrucciones.

#### sierraforest

CPU Intel Sierra Forest con soporte de extensiones de 64 bits, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, AES, PREFETCHW, PCLMUL, RDRND, XSAVE, XSAVEC, XSAVES, XSAVEOPT, FSGSBASE, PTWRITE, RDPID, SGX, GFNI-SSE, CLWB, MOVDIRI, MOVDIR64B, CLDEMOTE, WAITPKG, ADCX, AVX, AVX2, BMI, BMI2, F16C, FMA, LZCNT, PCONFIG, PKU, VAES, VPCLMULQDQ, SERIALIZE, HRESET, KL, WIDEKL, AVX-VNNI, AVXIFMA, AVXVNNIINT8, AVXNECONVERT, CMPCCXADD, ENQCMD y UINTR del conjunto de instrucciones.

#### grandridge

CPU Intel Grand Ridge con soporte de extensiones de 64 bits, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, AES, PREFETCHW, PCLMUL, RDRND, XSAVE, XSAVEC, XSAVES, XSAVEOPT, FSGSBASE, PTWRITE, RDPID, SGX, GFNI-SSE, CLWB, MOVDIRI, MOVDIR64B, CLDEMOTE, WAITPKG, ADCX, AVX, AVX2, BMI, BMI2, F16C, FMA, LZCNT, PCONFIG, PKU, VAES, VPCLMULQDQ, SERIALIZE, HRESET, KL, WIDEKL, AVX-VNNI, AVXIFMA, AVXVNNIINT8, AVXNECONVERT, CMPCCXADD, ENQCMD y UINTR del conjunto de instrucciones.

#### clearwaterforest

CPU Intel Clearwater Forest con soporte de extensiones de 64 bits, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, CX16, AES, PREFETCHW, PCLMUL, RDRND, XSAVE, XSAVEC, XSAVES, XSAVEOPT, FSGSBASE, PTWRITE, RDPID, SGX, GFNI-SSE, CLWB, MOVDIRI, MOVDIR64B, CLDEMOTE, WAITPKG, ADCX, AVX, AVX2, BMI, BMI2, F16C, FMA, LZCNT, PCONFIG, PKU, VAES, VPCLMULQDQ, SERIALIZE, HRESET, AVX-VNNI, ENQCMD, UINTR, AVXIFMA, AVXVNNIINT8, AVXNECONVERT, CMPCCXADD, AVXVNNIINT16, SHA512, SM3, SM4, USER_MSR y PREFETCHI del conjunto de instrucciones.

#### k6

CPU AMD K6 con soporte de MMX del conjunto de instrucciones.

#### k6-2

#### k6-3

Versiones mejoradas de la CPU AMD K6 con soporte de los conjuntos de instrucciones MMX y 3DNow!.

#### athlon

#### athlon-tbird

CPU AMD Athlon con soporte de las instrucciones MMX, 3dNOW!, 3DNow! mejorado y de precarga SSE.

#### athlon-4

#### athlon-xp

#### athlon-mp

CPU AMD Athlon mejorada con soporte de MMX, 3DNow!, 3DNow! mejorado y del conjunto completo de instrucciones SSE.

#### k8

#### opteron

#### athlon64

#### athlon-fx

Procesadores basados en el núcleo AMD K8 con soporte del conjunto de instrucciones x86-64, incluidos los procesadores AMD Opteron, Athlon 64 y Athlon 64 FX. (Esto comprende MMX, SSE, SSE2, 3DNow!, 3DNow! mejorado y extensiones del conjunto de instrucciones de 64 bits).

#### k8-sse3

#### opteron-sse3

#### athlon64-sse3

Versiones mejoradas de los núcleos AMD K8 con soporte del conjunto de instrucciones SSE3.

#### amdfam10

#### barcelona

CPU basadas en núcleos AMD de la familia 10h con soporte del conjunto de instrucciones x86-64. (Esto comprende CX16, MMX, SSE, SSE2, SSE3, SSE4A, 3DNow!, enhanced 3DNow!, ABM y extensiones del conjunto de instrucciones de 64 bits).

#### bdver1

CPU basadas en núcleos AMD de la familia 15h con soporte del conjunto de instrucciones x86-64. (Esto comprende FMA4, AVX, XOP, LWP, AES, PCLMUL, CX16, MMX, SSE, SSE2, SSE3, SSE4A, SSSE3, SSE4.1, SSE4.2, ABM y extensiones del conjunto de instrucciones de 64 bits).

#### bdver2

CPU basadas en núcleos AMD de la familia 15h con soporte del conjunto de instrucciones x86-64. (Esto comprende BMI, TBM, F16C, FMA, FMA4, AVX, XOP, LWP, AES, PCLMUL, CX16, MMX, SSE, SSE2, SSE3, SSE4A, SSSE3, SSE4.1, SSE4.2, ABM y extensiones del conjunto de instrucciones de 64 bits).

#### bdver3

CPU basadas en núcleos AMD de la familia 15h con soporte del conjunto de instrucciones x86-64. (Esto comprende BMI, TBM, F16C, FMA, FMA4, FSGSBASE, AVX, XOP, LWP, AES, PCLMUL, CX16, MMX, SSE, SSE2, SSE3, SSE4A, SSSE3, SSE4.1, SSE4.2, ABM y extensiones del conjunto de instrucciones de 64 bits).

#### bdver4

CPU basadas en núcleos AMD de la familia 15h con soporte del conjunto de instrucciones x86-64. (Esto comprende BMI, BMI2, TBM, F16C, FMA, FMA4, FSGSBASE, AVX, AVX2, XOP, LWP, AES, PCLMUL, CX16, MOVBE, MMX, SSE, SSE2, SSE3, SSE4A, SSSE3, SSE4.1, SSE4.2, ABM y extensiones del conjunto de instrucciones de 64 bits).

#### znver1

CPU basadas en núcleos AMD de la familia 17h con soporte del conjunto de instrucciones x86-64. (Esto comprende BMI, BMI2, F16C, FMA, FSGSBASE, AVX, AVX2, ADCX, RDSEED, MWAITX, SHA, CLZERO, AES, PCLMUL, CX16, MOVBE, MMX, SSE, SSE2, SSE3, SSE4A, SSSE3, SSE4.1, SSE4.2, ABM, XSAVEC, XSAVES, CLFLUSHOPT, POPCNT, y extensiones del conjunto de instrucciones de 64 bits).

#### znver2

CPU basadas en núcleos AMD de la familia 17h con soporte del conjunto de instrucciones x86-64. (Esto comprende BMI, BMI2, CLWB, F16C, FMA, FSGSBASE, AVX, AVX2, ADCX, RDSEED, MWAITX, SHA, CLZERO, AES, PCLMUL, CX16, MOVBE, MMX, SSE, SSE2, SSE3, SSE4A, SSSE3, SSE4.1, SSE4.2, ABM, XSAVEC, XSAVES, CLFLUSHOPT, POPCNT, RDPID, WBNOINVD, y extensiones del conjunto de instrucciones de 64 bits).

#### znver3

CPU basadas en núcleos AMD de la familia 19h con soporte del conjunto de instrucciones x86-64. (Esto comprende BMI, BMI2, CLWB, F16C, FMA, FSGSBASE, AVX, AVX2, ADCX, RDSEED, MWAITX, SHA, CLZERO, AES, PCLMUL, CX16, MOVBE, MMX, SSE, SSE2, SSE3, SSE4A, SSSE3, SSE4.1, SSE4.2, ABM, XSAVEC, XSAVES, CLFLUSHOPT, POPCNT, RDPID, WBNOINVD, PKU, VPCLMULQDQ, VAES, y extensiones del conjunto de instrucciones de 64 bits).

<!-- Bloque 0156, invoke.texi 35262–35511 -->

#### znver4

CPU basadas en núcleos AMD de la familia 19h con soporte del conjunto de instrucciones x86-64. (Esto comprende BMI, BMI2, CLWB, F16C, FMA, FSGSBASE, AVX, AVX2, ADCX, RDSEED, MWAITX, SHA, CLZERO, AES, PCLMUL, CX16, MOVBE, MMX, SSE, SSE2, SSE3, SSE4A, SSSE3, SSE4.1, SSE4.2, ABM, XSAVEC, XSAVES, CLFLUSHOPT, POPCNT, RDPID, WBNOINVD, PKU, VPCLMULQDQ, VAES, AVX512F, AVX512DQ, AVX512IFMA, AVX512CD, AVX512BW, AVX512VL, AVX512BF16, AVX512VBMI, AVX512VBMI2, AVX512VNNI, AVX512BITALG, AVX512VPOPCNTDQ, GFNI y extensiones del conjunto de instrucciones de 64 bits).

#### znver5

CPU basadas en núcleos AMD de la familia 1ah con soporte del conjunto de instrucciones x86-64. (Esto comprende BMI, BMI2, CLWB, F16C, FMA, FSGSBASE, AVX, AVX2, ADCX, RDSEED, MWAITX, SHA, CLZERO, AES, PCLMUL, CX16, MOVBE, MMX, SSE, SSE2, SSE3, SSE4A, SSSE3, SSE4.1, SSE4.2, ABM, XSAVEC, XSAVES, CLFLUSHOPT, POPCNT, RDPID, WBNOINVD, PKU, VPCLMULQDQ, VAES, AVX512F, AVX512DQ, AVX512IFMA, AVX512CD, AVX512BW, AVX512VL, AVX512BF16, AVX512VBMI, AVX512VBMI2, AVX512VNNI, AVX512BITALG, AVX512VPOPCNTDQ, GFNI, AVXVNNI, MOVDIRI, MOVDIR64B, AVX512VP2INTERSECT, PREFETCHI y extensiones del conjunto de instrucciones de 64 bits).

#### znver6

CPU basadas en núcleos AMD de la familia 1ah con soporte del conjunto de instrucciones x86-64. (Esto comprende BMI, BMI2, CLWB, F16C, FMA, FSGSBASE, AVX, AVX2, ADCX, RDSEED, MWAITX, SHA, CLZERO, AES, PCLMUL, CX16, MOVBE, MMX, SSE, SSE2, SSE3, SSE4A, SSSE3, SSE4.1, SSE4.2, ABM, XSAVEC, XSAVES, CLFLUSHOPT, POPCNT, RDPID, WBNOINVD, PKU, VPCLMULQDQ, VAES, AVX512F, AVX512DQ, AVX512IFMA, AVX512CD, AVX512BW, AVX512VL, AVX512BF16, AVX512VBMI, AVX512VBMI2, AVX512VNNI, AVX512BITALG, AVX512VPOPCNTDQ, GFNI, AVXVNNI, MOVDIRI, MOVDIR64B, AVX512VP2INTERSECT, PREFETCHI, AVXVNNIINT8, AVXIFMA, AVX512FP16, AVXNECONVERT, AVX512BMM y extensiones del conjunto de instrucciones de 64 bits).

#### btver1

CPU basadas en núcleos AMD de la familia 14h con soporte del conjunto de instrucciones x86-64. (Esto comprende MMX, SSE, SSE2, SSE3, SSSE3, SSE4A, CX16, ABM y extensiones del conjunto de instrucciones de 64 bits).

#### btver2

CPU basadas en núcleos AMD de la familia 16h con soporte del conjunto de instrucciones x86-64. Esto incluye MOVBE, F16C, BMI, AVX, PCLMUL, AES, SSE4.2, SSE4.1, CX16, ABM, SSE4A, SSSE3, SSE3, SSE2, SSE, MMX y extensiones del conjunto de instrucciones de 64 bits.

#### winchip-c6

CPU IDT WinChip C6, tratada del mismo modo que i486 con soporte adicional del conjunto de instrucciones MMX.

#### winchip2

CPU IDT WinChip 2, tratada del mismo modo que i486 con soporte adicional de los conjuntos de instrucciones MMX y 3DNow!.

#### c3

CPU VIA C3 con soporte de MMX y 3DNow! del conjunto de instrucciones. (No se ha implementado planificación para este chip.)

#### c3-2

CPU VIA C3-2 (Nehemiah/C5XL) con soporte de MMX y SSE del conjunto de instrucciones. (No se ha implementado planificación para este chip.)

#### c7

CPU VIA C7 (Esther) con soporte de MMX, SSE, SSE2 y SSE3 del conjunto de instrucciones. (No se ha implementado planificación para este chip.)

#### samuel-2

CPU VIA Eden Samuel 2 con soporte de MMX y 3DNow! del conjunto de instrucciones. (No se ha implementado planificación para este chip.)

#### nehemiah

CPU VIA Eden Nehemiah con soporte de MMX y SSE del conjunto de instrucciones. (No se ha implementado planificación para este chip.)

#### esther

CPU VIA Eden Esther con soporte de MMX, SSE, SSE2 y SSE3 del conjunto de instrucciones. (No se ha implementado planificación para este chip.)

#### eden-x2

CPU VIA Eden X2 con soporte de x86-64, MMX, SSE, SSE2 y SSE3 del conjunto de instrucciones. (No se ha implementado planificación para este chip.)

#### eden-x4

CPU VIA Eden X4 con soporte de x86-64, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX y AVX2 del conjunto de instrucciones. (No se ha implementado planificación para este chip.)

#### nano

CPU genérica VIA Nano con soporte de x86-64, MMX, SSE, SSE2, SSE3 y SSSE3 del conjunto de instrucciones. (No se ha implementado planificación para este chip.)

#### nano-1000

CPU VIA Nano 1xxx con soporte de x86-64, MMX, SSE, SSE2, SSE3 y SSSE3 del conjunto de instrucciones. (No se ha implementado planificación para este chip.)

#### nano-2000

CPU VIA Nano 2xxx con soporte de x86-64, MMX, SSE, SSE2, SSE3 y SSSE3 del conjunto de instrucciones. (No se ha implementado planificación para este chip.)

#### nano-3000

CPU VIA Nano 3xxx con soporte de x86-64, MMX, SSE, SSE2, SSE3, SSSE3 y SSE4.1 del conjunto de instrucciones. (No se ha implementado planificación para este chip.)

#### nano-x2

CPU VIA Nano Dual Core con soporte de x86-64, MMX, SSE, SSE2, SSE3, SSSE3 y SSE4.1 del conjunto de instrucciones. (No se ha implementado planificación para este chip.)

#### nano-x4

CPU VIA Nano Quad Core con soporte de x86-64, MMX, SSE, SSE2, SSE3, SSSE3 y SSE4.1 del conjunto de instrucciones. (No se ha implementado planificación para este chip.)

#### lujiazui

CPU ZHAOXIN lujiazui con soporte de x86-64, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, POPCNT, AES, PCLMUL, RDRND, XSAVE, XSAVEOPT, FSGSBASE, CX16, ABM, BMI, BMI2, FXSR, RDSEED del conjunto de instrucciones. Aunque las CPU sí admiten AVX y F16C, `-march=lujiazui` no los habilita por motivos de rendimiento.

#### yongfeng

CPU ZHAOXIN yongfeng con soporte de x86-64, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, POPCNT, AES, PCLMUL, RDRND, XSAVE, XSAVEOPT, FSGSBASE, CX16, ABM, BMI, BMI2, F16C, FXSR, RDSEED, AVX2, FMA, SHA, LZCNT del conjunto de instrucciones.

#### shijidadao

CPU ZHAOXIN shijidadao con soporte de x86-64, MOVBE, MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, POPCNT, AES, PCLMUL, RDRND, XSAVE, XSAVEOPT, FSGSBASE, CX16, ABM, BMI, BMI2, F16C, FXSR, RDSEED, AVX2, FMA, SHA, LZCNT del conjunto de instrucciones.

#### geode

Procesador empotrado AMD Geode con soporte de los conjuntos de instrucciones MMX y 3DNow!.

<!-- @end table -->
<!-- @opindex mtune -->

### -mtune=cpu-type

Ajusta a *cpu-type* todo lo aplicable del código generado, excepto la ABI y el conjunto de instrucciones disponibles. Aunque seleccionar un *cpu-type* específico planifica las instrucciones adecuadamente para ese chip particular, el compilador no genera código que no pueda ejecutarse en el tipo de máquina predeterminado, salvo que utilice `-march=cpu-type`. Por ejemplo, si GCC está configurado para i686-pc-linux-gnu, `-mtune=pentium4` genera código ajustado para Pentium 4 pero que sigue ejecutándose en máquinas i686.

Las elecciones para *cpu-type* son las mismas que para `-march`. Además, `-mtune` admite dos elecciones adicionales:

<!-- @table @samp -->

#### generic

Produce código optimizado para los procesadores IA32/AMD64/EM64T más comunes. Si se conoce la CPU en la que se ejecutará el código, se debe utilizar la opción `-mtune` o `-march` correspondiente en lugar de `-mtune=generic`. Pero, si no sabe exactamente qué CPU tendrán los usuarios de la aplicación, se debe utilizar esta opción.

A medida que se introducen nuevos procesadores en el mercado, cambia el comportamiento de esta opción. Por tanto, si actualiza a una versión más reciente de GCC, la generación de código controlada por esta opción cambiará para reflejar los procesadores más comunes en el momento de publicación de esa versión.

No existe la opción `-march=generic` porque `-march` indica el conjunto de instrucciones que puede utilizar el compilador y no existe un conjunto de instrucciones genérico aplicable a todos los procesadores. En cambio, `-mtune` indica el procesador (o, en este caso, conjunto de procesadores) para el que se optimiza el código.

#### intel

Produce código optimizado para los procesadores Intel más actuales, que son Haswell y Silvermont para esta versión de GCC. Si se conoce la CPU en la que se ejecutará el código, se debe utilizar la opción `-mtune` o `-march` correspondiente en lugar de `-mtune=intel`. Pero, si se desea que la aplicación funcione mejor tanto en Diamond Rapids como en Clearwater Forest, se debe utilizar esta opción.

A medida que se introducen nuevos procesadores Intel en el mercado, cambia el comportamiento de esta opción. Por tanto, si actualiza a una versión más reciente de GCC, la generación de código controlada por esta opción cambiará para reflejar los procesadores Intel más actuales en el momento de publicación de esa versión.

No existe la opción `-march=intel` porque `-march` indica el conjunto de instrucciones que puede utilizar el compilador y no existe un conjunto de instrucciones común aplicable a todos los procesadores. En cambio, `-mtune` indica el procesador (o, en este caso, conjunto de procesadores) para el que se optimiza el código.

<!-- @end table -->
<!-- @end table -->

Las siguientes opciones permiten un control más detallado de las extensiones del conjunto de instrucciones que utiliza GCC como objetivo. Cada una tiene una opción `-mno-` correspondiente para deshabilitar el uso de estas instrucciones.

Estas extensiones también están disponibles como funciones incorporadas: véase «Funciones incorporadas x86» para detalles de las funciones habilitadas y deshabilitadas por estas opciones.

Estas opciones habilitan a GCC para utilizar estas instrucciones extendidas en el código generado. Las aplicaciones que realizan detección de CPU en tiempo de ejecución deben compilar archivos separados para cada arquitectura admitida, utilizando las opciones apropiadas. En particular, el archivo que contiene el código de detección de CPU debe compilarse sin estas opciones.

Para controlar si se generan automáticamente instrucciones 387 o SSE/AVX para aritmética de coma flotante, véase `-mfpmath=`, más adelante.

<!-- @table @gcctabopt -->

<!-- @opindex mmmx -->
<!-- @opindex mno-mmx -->
### -mmmx
Admite funciones incorporadas de MMX.

<!-- @opindex msse -->
<!-- @opindex mno-sse -->
### -msse
Admite funciones incorporadas y generación de código de MMX y SSE.

<!-- @opindex msse2 -->
<!-- @opindex mno-sse2 -->
### -msse2
Admite funciones incorporadas y generación de código de MMX, SSE y SSE2.

<!-- @opindex msse3 -->
<!-- @opindex mno-sse3 -->
### -msse3
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2 y SSE3.

<!-- @opindex mssse3 -->
<!-- @opindex mno-ssse3 -->
### -mssse3
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3 y SSSE3.

<!-- @opindex msse4.1 -->
<!-- @opindex mno-sse4.1 -->
### -msse4.1
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3 y SSE4.1.

<!-- @opindex msse4.2 -->
<!-- @opindex mno-sse4.2 -->
### -msse4.2
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1 y SSE4.2.

<!-- @opindex msse4 -->
<!-- @opindex mno-sse4 -->



<!-- Bloque 0157, invoke.texi 35512–35924 -->

### -msse4
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1 y SSE4.2.

Cabe señalar que `-msse4` habilita el soporte tanto de SSE4.1 como de SSE4.2, mientras que `-mno-sse4` desactiva estas características; ninguna de las dos formas afecta al soporte de SSE4A, controlado por separado mediante `-msse4a`.

<!-- @opindex msse4a -->
<!-- @opindex mno-sse4a -->
### -msse4a
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3 y SSE4A.

<!-- @opindex mavx -->
<!-- @opindex mno-avx -->
### -mavx
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2 y AVX.

<!-- @opindex mavx2 -->
<!-- @opindex mno-avx2 -->
### -mavx2
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX y AVX2.

<!-- @opindex mavx512f -->
<!-- @opindex mno-avx512f -->
### -mavx512f
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2 y AVX512F.

<!-- @opindex mavx512cd -->
<!-- @opindex mno-avx512cd -->
### -mavx512cd
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, AVX512F y AVX512CD.

<!-- @opindex mavx512vl -->
<!-- @opindex mno-avx512vl -->
### -mavx512vl
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, AVX512F y AVX512VL.

<!-- @opindex mavx512bw -->
<!-- @opindex mno-avx512bw -->
### -mavx512bw
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, AVX512F y AVX512BW.

<!-- @opindex mavx512dq -->
<!-- @opindex mno-avx512dq -->
### -mavx512dq
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, AVX512F y AVX512DQ.

<!-- @opindex mavx512ifma -->
<!-- @opindex mno-avx512ifma -->
### -mavx512ifma
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, AVX512F y AVX512IFMA.

<!-- @opindex mavx512vbmi -->
<!-- @opindex mno-avx512vbmi -->
### -mavx512vbmi
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, AVX512F y AVX512VBMI.

<!-- @opindex mavx512vpopcntdq -->
<!-- @opindex mno-avx512vpopcntdq -->
### -mavx512vpopcntdq
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, AVX512F y AVX512VPOPCNTDQ.

<!-- @opindex mavx512vp2intersect -->
<!-- @opindex mno-avx512vp2intersect -->
### -mavx512vp2intersect
Admite funciones incorporadas y generación de código de AVX512VP2INTERSECT.

<!-- @opindex mavx512vnni -->
<!-- @opindex mno-avx512vnni -->
### -mavx512vnni
Admite funciones incorporadas y generación de código de AVX512VNNI.

<!-- @opindex mavx512vbmi2 -->
<!-- @opindex mno-avx512vbmi2 -->
### -mavx512vbmi2
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, AVX512F y AVX512VBMI2.

<!-- @opindex mavx512bf16 -->
<!-- @opindex mno-avx512bf16 -->
### -mavx512bf16
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, AVX512F y AVX512BF16.

<!-- @opindex mavx512fp16 -->
<!-- @opindex mno-avx512fp16 -->
### -mavx512fp16
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, AVX512F y AVX512-FP16.

<!-- @opindex mavx512bitalg -->
<!-- @opindex mno-avx512bitalg -->
### -mavx512bitalg
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, AVX512F y AVX512BITALG.

<!-- @opindex mavx512bmm -->
<!-- @opindex mno-avx512bmm -->
### -mavx512bmm
Admite funciones incorporadas y generación de código de AVX512BMM.

<!-- @opindex mavxvnni -->
<!-- @opindex mno-avxvnni -->
### -mavxvnni
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, y AVXVNNI.

<!-- @opindex mavxifma -->
<!-- @opindex mno-avxifma -->
### -mavxifma
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, y AVXIFMA.

<!-- @opindex mavxvnniint8 -->
<!-- @opindex mno-avxvnniint8 -->
### -mavxvnniint8
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2 y AVXVNNIINT8.

<!-- @opindex mavxneconvert -->
<!-- @opindex mno-avxneconvert -->
### -mavxneconvert
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, y AVXNECONVERT.

<!-- @opindex mavxvnniint16 -->
<!-- @opindex mno-avxvnniint16 -->
### -mavxvnniint16
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2 y AVXVNNIINT16.

<!-- @opindex mavx10.1 -->
<!-- @opindex mno-avx10.1 -->
### -mavx10.1
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, y AVX10.1.

<!-- @opindex mavx10.2 -->
<!-- @opindex mno-avx10.2 -->
### -mavx10.2
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, AVX10.1 y AVX10.2.

<!-- @opindex msha -->
<!-- @opindex mno-sha -->
### -msha
Admite funciones incorporadas y generación de código de SHA1 y SHA256.

<!-- @opindex maes -->
<!-- @opindex mno-aes -->
### -maes
Admite funciones incorporadas y generación de código de AES.

<!-- @opindex mpclmul -->
<!-- @opindex mno-pclmul -->
### -mpclmul
Admite funciones incorporadas y generación de código de PCLMUL.

<!-- @opindex mclflushopt -->
<!-- @opindex mno-clflushopt -->
### -mclflushopt
Admite las instrucciones CLFLUSHOPT.

<!-- @opindex mclwb -->
<!-- @opindex mno-clwb -->
### -mclwb
Admite la instrucción CLWB.

<!-- @opindex mfsgsbase -->
<!-- @opindex mno-fsgsbase -->
### -mfsgsbase
Admite funciones incorporadas y generación de código de FSGSBASE.

<!-- @opindex mptwrite -->
<!-- @opindex mno-ptwrite -->
### -mptwrite
Admite funciones incorporadas y generación de código de PTWRITE.

<!-- @opindex mrdrnd -->
<!-- @opindex mno-rdrnd -->
### -mrdrnd
Admite funciones incorporadas y generación de código de RDRND.

<!-- @opindex mf16c -->
<!-- @opindex mno-f16c -->
### -mf16c
Admite funciones incorporadas y generación de código de F16C.

<!-- @opindex mfma -->
<!-- @opindex mno-fma -->
### -mfma
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX y FMA.

<!-- @opindex mfma4 -->
<!-- @opindex mno-fma4 -->
### -mfma4
Admite funciones incorporadas y generación de código de FMA4.

<!-- @opindex mpconfig -->
<!-- @opindex mno-pconfig -->
### -mpconfig
Admite funciones incorporadas y generación de código de PCONFIG.

<!-- @opindex mwbnoinvd -->
<!-- @opindex mno-wbnoinvd -->
### -mwbnoinvd
Admite funciones incorporadas y generación de código de WBNOINVD.

<!-- @opindex mprfchw -->
<!-- @opindex mno-prfchw -->
### -mprfchw
Admite la instrucción PREFETCHW.

<!-- @opindex mrdpid -->
<!-- @opindex mno-rdpid -->
### -mrdpid
Admite funciones incorporadas y generación de código de RDPID.

<!-- @opindex mrdseed -->
<!-- @opindex mno-rdseed -->
### -mrdseed
Admite la instrucción RDSEED.

<!-- @opindex msgx -->
<!-- @opindex mno-sgx -->
### -msgx
Admite funciones incorporadas y generación de código de SGX.

<!-- @opindex mxop -->
<!-- @opindex mno-xop -->
### -mxop
Admite funciones incorporadas y generación de código de XOP.

<!-- @opindex mlwp -->
<!-- @opindex mno-lwp -->
### -mlwp
Admite funciones incorporadas y generación de código de LWP.

<!-- @opindex m3dnow -->
<!-- @opindex mno-3dnow -->
### -m3dnow
Admite funciones incorporadas de 3DNow!.

<!-- @opindex m3dnowa -->
<!-- @opindex mno-3dnowa -->
### -m3dnowa
Admite funciones incorporadas de Athlon 3Dnow!.

<!-- @opindex mpopcnt -->
<!-- @opindex mno-popcnt -->
### -mpopcnt
Admite la generación de código de la instrucción popcnt.

<!-- @opindex mabm -->
<!-- @opindex mno-abm -->
### -mabm
Admite la generación de código de instrucciones avanzadas de manipulación de bits (ABM).

<!-- @opindex madx -->
<!-- @opindex mno-adx -->
### -madx
Admite instrucciones de suma con acarreo que conservan los indicadores.

<!-- @opindex mbmi -->
<!-- @opindex mno-bmi -->
### -mbmi
Admite funciones incorporadas y generación de código de BMI.

<!-- @opindex mbmi2 -->
<!-- @opindex mno-bmi2 -->
### -mbmi2
Admite funciones incorporadas y generación de código de BMI2.

<!-- @opindex mlzcnt -->
<!-- @opindex mno-lzcnt -->
### -mlzcnt
Admite funciones incorporadas y generación de código de LZCNT.

<!-- @opindex mfxsr -->
<!-- @opindex mno-fxsr -->
### -mfxsr
Admite las instrucciones FXSAVE y FXRSTOR.

<!-- @opindex mxsave -->
<!-- @opindex mno-xsave -->
### -mxsave
Admite las instrucciones XSAVE y XRSTOR.

<!-- @opindex mxsaveopt -->
<!-- @opindex mno-xsaveopt -->
### -mxsaveopt
Admite la instrucción XSAVEOPT.

<!-- @opindex mxsavec -->
<!-- @opindex mno-xsavec -->
### -mxsavec
Admite las instrucciones XSAVEC.

<!-- @opindex mxsaves -->
<!-- @opindex mno-xsaves -->
### -mxsaves
Admite las instrucciones XSAVES y XRSTORS.

<!-- @opindex mrtm -->
<!-- @opindex mno-rtm -->
### -mrtm
Admite funciones incorporadas y generación de código de RTM.

<!-- @opindex mhle -->
<!-- @opindex mno-hle -->
### -mhle
Admite prefijos de elisión de bloqueos por hardware (Hardware Lock Elision).

<!-- @opindex mtbm -->
<!-- @opindex mno-tbm -->
### -mtbm
Admite funciones incorporadas y generación de código de TBM.

<!-- @opindex mmwaitx -->
<!-- @opindex mno-mwaitx -->
### -mmwaitx
Admite funciones incorporadas y generación de código de MWAITX y MONITORX.

<!-- @opindex mclzero -->
<!-- @opindex mno-clzero -->
### -mclzero
Admite funciones incorporadas y generación de código de CLZERO.

<!-- @opindex mpku -->
<!-- @opindex mno-pku -->
### -mpku
Admite funciones incorporadas y generación de código de PKU.

<!-- @opindex mgfni -->
<!-- @opindex mno-gfni -->
### -mgfni
Admite funciones incorporadas y generación de código de GFNI.

<!-- @opindex mvaes -->
<!-- @opindex mno-vaes -->
### -mvaes
Admite funciones incorporadas y generación de código de VAES.

<!-- @opindex mwaitpkg -->
<!-- @opindex mno-waitpkg -->
### -mwaitpkg
Admite funciones incorporadas y generación de código de WAITPKG.

<!-- @opindex mvpclmulqdq -->
<!-- @opindex mno-vpclmulqdq -->
### -mvpclmulqdq
Admite funciones incorporadas y generación de código de VPCLMULQDQ.

<!-- @opindex mmovdiri -->
<!-- @opindex mno-movdiri -->
### -mmovdiri
Admite funciones incorporadas y generación de código de MOVDIRI.

<!-- @opindex mmovdir64b -->
<!-- @opindex mno-movdir64b -->
### -mmovdir64b
Admite funciones incorporadas y generación de código de MOVDIR64B.

<!-- @opindex menqcmd -->
<!-- @opindex mno-enqcmd -->
### -menqcmd
Admite funciones incorporadas y generación de código de ENQCMD.

<!-- @opindex muintr -->
<!-- @opindex mno-uintr -->
### -muintr
Admite funciones incorporadas y generación de código de UINTR.

<!-- @opindex mtsxldtrk -->
<!-- @opindex mno-tsxldtrk -->
### -mtsxldtrk
Admite funciones incorporadas y generación de código de TSXLDTRK.

<!-- @opindex mcldemote -->
<!-- @opindex mno-cldemote -->
### -mcldemote
Admite funciones incorporadas y generación de código de CLDEMOTE.

<!-- @opindex mserialize -->
<!-- @opindex mno-serialize -->
### -mserialize
Admite funciones incorporadas y generación de código de SERIALIZE.

<!-- @opindex mamx-tile -->
<!-- @opindex mno-amx-tile -->
### -mamx-tile
Admite funciones incorporadas y generación de código de AMX-TILE.

<!-- @opindex mamx-int8 -->
<!-- @opindex mno-amx-int8 -->
### -mamx-int8
Admite funciones incorporadas y generación de código de AMX-INT8.

<!-- @opindex mamx-bf16 -->
<!-- @opindex mno-amx-bf16 -->

<!-- Bloque 0158, invoke.texi 35925–36204 -->

### -mamx-bf16
Admite funciones incorporadas y generación de código de AMX-BF16.

<!-- @opindex mhreset -->
<!-- @opindex mno-hreset -->
### -mhreset
Admite funciones incorporadas y generación de código de HRESET.

<!-- @opindex mkl -->
<!-- @opindex mno-kl -->
### -mkl
Admite funciones incorporadas y generación de código de KL.

<!-- @opindex mwidekl -->
<!-- @opindex mno-widekl -->
### -mwidekl
Admite funciones incorporadas y generación de código de WIDEKL.

<!-- @opindex mcmpccxadd -->
<!-- @opindex mno-cmpccxadd -->
### -mcmpccxadd
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, y CMPCCXADD.

<!-- @opindex mamx-fp16 -->
<!-- @opindex mno-amx-fp16 -->
### -mamx-fp16
Admite funciones incorporadas y generación de código de AMX-FP16.

<!-- @opindex mprefetchi -->
<!-- @opindex mno-prefetchi -->
### -mprefetchi
Admite funciones incorporadas y generación de código de PREFETCHI.

<!-- @opindex mraoint -->
<!-- @opindex mno-raoint -->
### -mraoint
Admite funciones incorporadas y generación de código de RAOINT.

<!-- @opindex mamx-complex -->
<!-- @opindex mno-amx-complex -->
### -mamx-complex
Admite funciones incorporadas y generación de código de AMX-COMPLEX.

<!-- @opindex msm3 -->
<!-- @opindex mno-sm3 -->
### -msm3
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX y SM3.

<!-- @opindex msm4 -->
<!-- @opindex mno-sm4 -->
### -msm4
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX y SM4.

<!-- @opindex msha512 -->
<!-- @opindex mno-sha512 -->
### -msha512
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX y SHA512.

<!-- @opindex mapxf -->
<!-- @opindex mno-apxf -->
### -mapxf
Admite la generación de código para características APX, incluidas EGPR, PUSH2POP2, NDD, PPX, NF, CCMP y ZU.

<!-- @opindex musermsr -->
<!-- @opindex mno-usermsr -->
### -musermsr
Admite funciones incorporadas y generación de código de USER_MSR.

<!-- @opindex mamx-avx512 -->
<!-- @opindex mno-amx-avx512 -->
### -mamx-avx512
Admite funciones incorporadas y generación de código de MMX, SSE, SSE2, SSE3, SSSE3, SSE4.1, SSE4.2, AVX, AVX2, AVX10.1, AVX10.2 y AMX-AVX512.

<!-- @opindex mamx-tf32 -->
<!-- @opindex mno-amx-tf32 -->
### -mamx-tf32
Admite funciones incorporadas y generación de código de AMX-TF32.

<!-- @opindex mamx-fp8 -->
<!-- @opindex mno-amx-fp8 -->
### -mamx-fp8
Admite funciones incorporadas y generación de código de AMX-FP8.

<!-- @opindex mmovrs -->
<!-- @opindex mno-movrs -->
### -mmovrs
Admite funciones incorporadas y generación de código de MOVRS.

<!-- @opindex mamx-movrs -->
<!-- @opindex mno-amx-movrs -->
### -mamx-movrs
Admite funciones incorporadas y generación de código de AMX-MOVRS.

<!-- @end table -->

Estas opciones adicionales están disponibles para la familia de procesadores x86.

<!-- @table @gcctabopt -->
<!-- @opindex mfpmath -->

### -mfpmath=unit
Genera aritmética de coma flotante para la unidad seleccionada *unit*. Las elecciones para *unit* son:

<!-- @table @samp -->

#### 387
Utiliza el coprocesador de coma flotante 387 estándar presente en la mayoría de los chips y emulado en los demás. El código compilado con esta opción se ejecuta prácticamente en cualquier lugar. Los resultados temporales se calculan con precisión de 80 bits en lugar de la precisión especificada por el tipo, lo que produce resultados ligeramente distintos de los de la mayoría de los otros chips. Véase `-ffloat-store` para una descripción más detallada.

Es la elección predeterminada para los objetivos x86-32 distintos de Darwin.

#### sse
Utiliza las instrucciones escalares de coma flotante presentes en el conjunto de instrucciones SSE. Este conjunto es admitido por Pentium III y chips posteriores y, en la línea AMD, por Athlon-4, Athlon XP y Athlon MP. La versión anterior del conjunto SSE solo admite aritmética de precisión simple, por lo que la aritmética de precisión doble y extendida se sigue realizando mediante 387. Una versión posterior, presente únicamente en Pentium 4 y chips AMD x86-64, también admite aritmética de precisión doble.

Para el compilador x86-32, debe utilizar las opciones `-march=cpu-type`, `-msse` o `-msse2` para habilitar las extensiones SSE y hacer efectiva esta opción. Para el compilador x86-64, estas extensiones están habilitadas por defecto.

El código resultante debería ser considerablemente más rápido en la mayoría de los casos y evitar los problemas de inestabilidad numérica del código 387, pero puede romper código existente que espera temporales de 80 bits.

Es la elección predeterminada para el compilador x86-64, los objetivos Darwin x86-32 y los objetivos x86-32 con el conjunto de instrucciones SSE2 cuando está habilitada `-ffast-math`.

GCC suprime las instrucciones SSE cuando se utiliza `-mavx` (u otra opción que habilite extensiones AVX). En su lugar, genera nuevas instrucciones AVX o equivalentes AVX de todas las instrucciones SSE cuando es necesario.

#### sse,387
#### sse+387
#### both
Intenta utilizar ambos conjuntos de instrucciones a la vez. Esto duplica efectivamente la cantidad de registros disponibles y, en chips con unidades de ejecución separadas para 387 y SSE, también los recursos de ejecución. Utilícese esta opción con precaución, ya que todavía es experimental, pues el asignador de registros de GCC no modela bien las unidades funcionales separadas, lo que produce un rendimiento inestable.

<!-- @end table -->
<!-- @opindex mieee-fp -->
<!-- @opindex mno-ieee-fp -->

### -mieee-fp
### -mno-ieee-fp
Controla si el compilador utiliza comparaciones de coma flotante IEEE. Estas manejan correctamente el caso en que el resultado de una comparación es no ordenado.

<!-- @opindex m80387 -->
<!-- @opindex mhard-float -->

### -m80387
### -mhard-float
Genera salida que contiene instrucciones 80387 para coma flotante.

<!-- @opindex mno-80387 -->
<!-- @opindex msoft-float -->

### -mno-80387
### -msoft-float
Genera salida que contiene llamadas a biblioteca para coma flotante.

**Advertencia:** las bibliotecas necesarias no forman parte de GCC. Normalmente se utilizan las facilidades del compilador de C habitual de la máquina, pero esto no puede hacerse directamente en compilación cruzada. Se debe tomar las medidas necesarias para proporcionar funciones de biblioteca adecuadas para compilación cruzada.

En máquinas donde una función devuelve resultados de coma flotante en la pila de registros 80387, pueden emitirse algunos códigos de operación de coma flotante incluso si se utiliza `-msoft-float`.

<!-- @opindex mno-fp-ret-in-387 -->
<!-- @opindex mfp-ret-in-387 -->

### -mno-fp-ret-in-387
No utiliza los registros de la FPU para los valores de retorno de funciones.

La convención de llamada habitual hace que las funciones devuelvan valores de tipos `float` y `double` en un registro de la FPU, incluso si no existe FPU. La idea es que el sistema operativo debe emular una FPU.

La opción `-mno-fp-ret-in-387` hace que tales valores se devuelvan en registros ordinarios de CPU en su lugar.

<!-- @opindex mno-fancy-math-387 -->
<!-- @opindex mfancy-math-387 -->

### -mno-fancy-math-387
Algunos emuladores 387 no admiten las instrucciones `sin`, `cos` y `sqrt` para 387. Especifíquese esta opción para evitar generarlas. Esta opción se sustituye cuando `-march` indica que la CPU objetivo dispone siempre de una FPU y, por tanto, la instrucción no necesita emulación. Estas instrucciones no se generan a menos que también utilice `-funsafe-math-optimizations`.

<!-- @opindex malign-double -->
<!-- @opindex mno-align-double -->

### -malign-double
### -mno-align-double
Controla si GCC alinea las variables `double`, `long double` y `long long` a un límite de dos palabras o de una palabra. Alinear las variables `double` a un límite de dos palabras produce código que se ejecuta algo más rápido en un Pentium a costa de más memoria.

En x86-64, `-malign-double` está habilitada por defecto.

**Advertencia:** si se utiliza `-malign-double`, las estructuras que contienen los tipos anteriores se alinean de forma distinta a las especificaciones publicadas de la interfaz binaria de aplicaciones para x86-32 y no son compatibles binariamente con las estructuras del código compilado sin esa opción.

<!-- @opindex m96bit-long-double -->
<!-- @opindex m128bit-long-double -->

### -m96bit-long-double
### -m128bit-long-double
Estas opciones controlan el tamaño del tipo `long double`. La interfaz binaria de aplicaciones x86-32 especifica un tamaño de 96 bits, por lo que `-m96bit-long-double` es el valor predeterminado en modo de 32 bits.

Las arquitecturas modernas (Pentium y posteriores) prefieren que `long double` esté alineado a un límite de 8 o 16 bytes. En matrices o estructuras conformes con la ABI, esto no es posible. Así, especificar `-m128bit-long-double` alinea `long double` a un límite de 16 bytes rellenándolo con un cero adicional de 32 bits.

En el compilador x86-64, `-m128bit-long-double` es la elección predeterminada, pues su ABI especifica que `long double` se alinea a un límite de 16 bytes.

Cabe señalar que ninguna de estas opciones añade precisión más allá del estándar x87 de 80 bits para un `long double`.

**Advertencia:** si se sustituye el valor predeterminado de la ABI objetivo, esto cambia el tamaño de las estructuras y matrices que contienen variables `long double`, además de modificar la convención de llamada de las funciones que reciben `long double`. Por tanto, no son compatibles binariamente con el código compilado sin esa opción.

<!-- @opindex mlong-double-64 -->
<!-- @opindex mlong-double-80 -->
<!-- @opindex mlong-double-128 -->

### -mlong-double-64
### -mlong-double-80
### -mlong-double-128
Estas opciones controlan el tamaño del tipo `long double`. Un tamaño de 64 bits hace que el tipo `long double` sea equivalente al tipo `double`. Es el valor predeterminado de la biblioteca C Bionic de 32 bits. Un tamaño de 128 bits hace que `long double` sea equivalente al tipo `__float128`. Es el valor predeterminado de la biblioteca C Bionic de 64 bits.

**Advertencia:** si se sustituye el valor predeterminado de la ABI objetivo, esto cambia el tamaño de las estructuras y matrices que contienen variables `long double`, además de modificar la convención de llamada de las funciones que reciben `long double`. Por tanto, no son compatibles binariamente con el código compilado sin esa opción.

<!-- @opindex malign-data -->


---

<!-- Bloque 0159, invoke.texi 36205–36414 -->

### -malign-data=type

Controla cómo alinea GCC las variables. Los valores admitidos para `type` son `compat`, que aumenta la alineación de forma compatible con GCC 4.8 y versiones anteriores; `abi`, que usa la alineación especificada por la psABI; y `cacheline`, que aumenta la alineación para ajustarla al tamaño de la línea de caché. El valor predeterminado es `compat`.

<!-- @opindex mlarge-data-threshold -->
### -mlarge-data-threshold=threshold

Cuando se especifica `-mcmodel=medium` o `-mcmodel=large`, los objetos de datos cuyo tamaño supera `threshold` se colocan en secciones de datos grandes. El valor predeterminado es 65535.

<!-- @opindex mrtd -->
<!-- @opindex mno-rtd -->
### -mrtd

Usa una convención de llamada a funciones distinta: las funciones que reciben un número fijo de argumentos retornan con la instrucción `ret num`, que retira sus argumentos de la pila al retornar. Esto ahorra una instrucción en la función llamante, que ya no necesita retirar los argumentos de la pila.

Se puede especificar que se llame a una función concreta con esta convención mediante el atributo de función `stdcall`. También se puede anular la opción `-mrtd` con el atributo de función `cdecl`. Véase [Atributos de función de x86](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/x86-Function-Attributes.html).

**Advertencia:** esta convención de llamada es incompatible con la que se usa habitualmente en Unix, por lo que no puede utilizarse si se necesita llamar a bibliotecas compiladas con el compilador de Unix.

Además, se deben proporcionar prototipos para todas las funciones que acepten un número variable de argumentos (incluida `printf`); de lo contrario, se genera código incorrecto para las llamadas a esas funciones.

Si llamas a una función con demasiados argumentos, se genera código gravemente incorrecto. (Normalmente, los argumentos adicionales se ignoran sin consecuencias).

<!-- @opindex mregparm -->
### -mregparm=num

Controla cuántos registros se usan para pasar argumentos enteros. De forma predeterminada no se usa ningún registro para pasar argumentos, y pueden usarse como máximo 3. Se puede controlar este comportamiento para una función concreta mediante el atributo de función `regparm`. Véase [Atributos de función de x86](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/x86-Function-Attributes.html).

**Advertencia:** si se usa esta opción y `num` no es cero, se deben compilar todos los módulos con el mismo valor, incluidas todas las bibliotecas. Esto abarca las bibliotecas del sistema y los módulos de arranque.

<!-- @opindex msseregparm -->
### -msseregparm

Usa la convención de paso por registros SSE para argumentos y valores de retorno de tipo `float` y `double`. Se puede controlar este comportamiento para una función concreta mediante el atributo de función `sseregparm`. Véase [Atributos de función de x86](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/x86-Function-Attributes.html).

**Advertencia:** si se usa esta opción, se deben compilar todos los módulos con el mismo valor, incluidas todas las bibliotecas. Esto abarca las bibliotecas del sistema y los módulos de arranque.

<!-- @opindex mvect8-ret-in-mem -->
<!-- @opindex mno-vect8-ret-in-mem -->
### -mvect8-ret-in-mem

Devuelve vectores de 8 bytes en memoria en lugar de hacerlo en registros MMX. Es el comportamiento predeterminado en VxWorks para ajustarse a la ABI de los compiladores Sun Studio hasta la versión 12. Úsese esta opción *solo* si se necesita mantener la compatibilidad con código existente generado por esas versiones anteriores del compilador o por versiones antiguas de GCC.

<!-- @opindex mpc32 -->
<!-- @opindex mpc64 -->
<!-- @opindex mpc80 -->
### -mpc32

### -mpc64

### -mpc80

Fija la precisión de coma flotante del 80387 en 32, 64 u 80 bits. Con `-mpc32`, los significandos de los resultados de las operaciones en coma flotante se redondean a 24 bits (precisión simple); `-mpc64` los redondea a 53 bits (precisión doble) y `-mpc80` los redondea a 64 bits (precisión doble extendida), que es el valor predeterminado. Cuando se usa esta opción, el programador no tiene acceso a operaciones en coma flotante de mayor precisión sin configurar explícitamente la palabra de control de la FPU.

Reducir el ajuste de redondeo de las operaciones en coma flotante por debajo de los 80 bits predeterminados puede acelerar algunos programas un 2 % o más. Debe tenerse en cuenta que algunas bibliotecas matemáticas dan por hecho que las operaciones en coma flotante de precisión extendida (80 bits) están habilitadas de forma predeterminada. Las rutinas de esas bibliotecas podrían sufrir una pérdida considerable de exactitud, típicamente por la llamada «cancelación catastrófica», si esta opción fija una precisión inferior a la extendida.

<!-- @opindex mdaz-ftz -->
<!-- @opindex mno-daz-ftz -->
### -mdaz-ftz

### -mno-daz-ftz

Los indicadores FTZ (redondear a cero los resultados subnormales) y DAZ (tratar como cero los operandos subnormales) del registro MXCSR controlan los cálculos en coma flotante. Las opciones `-Ofast`, `-ffast-math` o `-funsafe-math-optimizations` normalmente enlazan código de arranque que activa estos indicadores, salvo al construir una biblioteca compartida (`-shared`). Se puede usar `-mdaz-ftz` y `-mno-daz-ftz` para activar o desactivar explícitamente el establecimiento de estos indicadores, con independencia de las demás opciones pasadas a GCC.

<!-- @opindex mstackrealign -->
<!-- @opindex mno-stackrealign -->
### -mstackrealign

Realinea la pila a la entrada. En x86, `-mstackrealign` genera un prólogo y un epílogo alternativos que realinean la pila en tiempo de ejecución si es necesario. Esto permite combinar código antiguo que mantiene la pila alineada a 4 bytes con código moderno que la mantiene alineada a 16 bytes por compatibilidad con SSE. Véase también el atributo `force_align_arg_pointer`, aplicable a funciones individuales.

<!-- @opindex mstack-arg-probe -->
<!-- @opindex mno-stack-arg-probe -->
### -mstack-arg-probe

Emite código de sondeo de la pila en el prólogo de la función.

<!-- @opindex mpreferred-stack-boundary -->
### -mpreferred-stack-boundary=num

Intenta mantener la pila alineada a un límite de 2 elevado a `num` bytes. Si no se especifica `-mpreferred-stack-boundary`, el valor predeterminado es 4 (16 bytes o 128 bits).

**Advertencia:** al generar código para x86-64 con las extensiones SSE deshabilitadas, se puede usar `-mpreferred-stack-boundary=3` para mantener la pila alineada a 8 bytes. Dado que la ABI de x86-64 requiere una alineación de pila de 16 bytes, esta configuración es incompatible con la ABI y está pensada para entornos controlados donde el espacio de pila es una limitación importante. La opción produce código incorrecto cuando se llama con la pila desalineada a funciones compiladas para una alineación de 16 bytes, como las de una biblioteca estándar. En ese caso, las instrucciones SSE pueden provocar excepciones por accesos a memoria desalineados. Además, los argumentos variables de objetos alineados a 16 bytes (incluidos `long double` de x87 y `__int128`) se procesan incorrectamente, lo que produce resultados erróneos. Se debe compilar todos los módulos con `-mpreferred-stack-boundary=3`, incluidas todas las bibliotecas. Esto abarca las bibliotecas del sistema y los módulos de arranque.

<!-- @opindex mincoming-stack-boundary -->
### -mincoming-stack-boundary=num

Supone que la pila de entrada está alineada a un límite de 2 elevado a `num` bytes. Si no se especifica `-mincoming-stack-boundary`, se usa la alineación especificada por `-mpreferred-stack-boundary`.

En Pentium y Pentium Pro, los valores `double` y `long double` deben alinearse a 8 bytes (véase `-malign-double`) para evitar una penalización importante de rendimiento en tiempo de ejecución. En Pentium III, el tipo de datos `__m128` de las extensiones SIMD de flujo (SSE) puede no funcionar correctamente si no está alineado a 16 bytes.

Para asegurar que estos valores queden correctamente alineados en la pila, la alineación de esta debe satisfacer la exigida por cualquier valor que se almacene en ella. Además, cada función debe generarse de modo que mantenga la pila alineada. Por tanto, si una función compilada con una alineación preferida menor llama a otra compilada con una alineación preferida mayor, lo más probable es que la pila quede desalineada. Se recomienda que las bibliotecas que usan funciones de devolución de llamada utilicen siempre el ajuste predeterminado.

Esta alineación adicional consume más espacio de pila y, por lo general, aumenta el tamaño del código. En código sensible al consumo de pila, como el de sistemas embebidos y núcleos de sistemas operativos, puede convenir reducir la alineación preferida a `-mpreferred-stack-boundary=2`.

<!-- @opindex mdump-tune-features -->
### -mdump-tune-features

Indica a GCC que vuelque los nombres de las características de ajuste de rendimiento de x86 y sus valores predeterminados. Los nombres pueden usarse en `-mtune-ctrl=feature-list`.

<!-- @opindex mtune-ctrl=@var{feature-list} -->
### -mtune-ctrl=feature-list

Permite controlar con precisión las características de generación de código x86. `feature-list` es una lista de nombres de características separados por comas. Véase también `-mdump-tune-features`. Cuando se especifica una característica, esta se activa si no va precedida de `^`; de lo contrario, se desactiva. `-mtune-ctrl=feature-list` está destinada a desarrolladores de GCC. Su uso puede recorrer rutas de código que las pruebas no cubren y provocar errores internos del compilador (ICE) o errores en tiempo de ejecución.

<!-- @opindex mno-default -->
### -mno-default

Indica a GCC que desactive todas las características ajustables. Véanse también `-mtune-ctrl=feature-list` y `-mdump-tune-features`.

<!-- @opindex mcld -->
<!-- @opindex mno-cld -->
### -mcld

Indica a GCC que emita una instrucción `cld` en el prólogo de las funciones que usan instrucciones de cadena. Estas instrucciones dependen del indicador DF para elegir entre el modo de autoincremento y el de autodecremento. Aunque la ABI especifica que DF debe estar a cero al entrar en una función, algunos sistemas operativos incumplen esta especificación porque sus despachadores de excepciones no limpian DF. El manejador de excepciones puede invocarse con DF activado, por lo que el sentido de recorrido es incorrecto al usar instrucciones de cadena. En objetivos x86 de 32 bits, esta opción puede habilitarse de forma predeterminada configurando GCC con `--enable-cld`. En ese caso, se puede suprimir la generación de instrucciones `cld` con la opción del compilador `-mno-cld`.

<!-- @opindex mvzeroupper -->
<!-- @opindex mno-vzeroupper -->


<!-- Bloque 0160, invoke.texi 36415–36600 -->

### -mvzeroupper

Indica a GCC que emita una instrucción `vzeroupper` antes de transferir el flujo de control fuera de la función, para reducir al mínimo la penalización de pasar de AVX a SSE y eliminar intrínsecos `zeroupper` innecesarios.

<!-- @opindex mstv -->
<!-- @opindex mno-stv -->

### -mstv

### -mno-stv

Activa o desactiva la pasada de vectorización de escalares, que convierte cálculos con enteros de 64 bits en cálculos vectoriales. Esta optimización solo se aplica con `-O2` o superior.

<!-- @opindex mprefer-avx128 -->
<!-- @opindex mno-prefer-avx128 -->

### -mprefer-avx128

Indica al vectorizador automático de GCC que use instrucciones AVX de 128 bits en lugar de instrucciones AVX de 256 bits.

<!-- @opindex mprefer-vector-width -->

### -mprefer-vector-width=opt

Indica a GCC que use en las instrucciones un ancho vectorial de `opt` bits en lugar del predeterminado para la plataforma seleccionada.

<!-- @opindex mpartial-vector-fp-math -->
<!-- @opindex mno-partial-vector-fp-math -->

### -mpartial-vector-fp-math

### -mno-partial-vector-fp-math

Permite a GCC generar operaciones de coma flotante que pueden afectar a los indicadores de estado de coma flotante en vectores parciales, cuyos elementos ocupan la parte baja del registro SSE de 128 bits. Salvo si se especifica `-fno-trapping-math`, el compilador garantiza el comportamiento correcto poniendo a cero la parte alta no utilizada del registro vectorial en todos los operandos de entrada. Al usar funciones incorporadas o ensamblador en línea con argumentos de vector parcial, pueden filtrarse NaN, valores subnormales o valores no válidos a la parte alta del vector, con posibles problemas de rendimiento si está activo `-fno-trapping-math`. Es posible mitigarlos limpiando manualmente la parte alta del registro del argumento vectorial parcial o usando `-mdaz-ftz` para activar en MXCSR el indicador DAZ, que trata los operandos subnormales como cero.

Esta opción está activada de forma predeterminada.

<!-- @opindex mmove-max -->

### -mmove-max=bits

Indica a GCC que fije en `bits` la cantidad máxima de bits que pueden transferirse eficientemente de memoria a memoria. Los valores válidos de `bits` son 128, 256 y 512.

<!-- @opindex mstore-max -->

### -mstore-max=bits

Indica a GCC que fije en `bits` la cantidad máxima de bits que pueden almacenarse eficientemente en memoria. Los valores válidos de `bits` son 128, 256 y 512.

#### `none`

No impone a GCC más limitaciones que las de la plataforma seleccionada.

#### `128`

Prefiere un ancho vectorial de 128 bits para las instrucciones.

#### `256`

Prefiere un ancho vectorial de 256 bits para las instrucciones.

#### `512`

Prefiere un ancho vectorial de 512 bits para las instrucciones.

<!-- @opindex mnoreturn-no-callee-saved-registers -->
<!-- @opindex mno-noreturn-no-callee-saved-registers -->

### -mnoreturn-no-callee-saved-registers

Optimiza las funciones con el atributo `noreturn` o el especificador `_Noreturn`: omite en el prólogo el guardado de los registros que usa la función y que normalmente debe preservar la función llamada, excepto `BP`. Puede interferir en la depuración de la función que llama a `noreturn` o de cualquiera situada más arriba en la pila de llamadas, por lo que no se activa de forma predeterminada.

<!-- @opindex mcx16 -->
<!-- @opindex mno-cx16 -->

### -mcx16

Permite a GCC generar instrucciones `CMPXCHG16B` en código de 64 bits para implementar operaciones de comparación e intercambio sobre objetos de 128 bits alineados a 16 bytes. Es útil para actualizar atómicamente estructuras de datos de más de una palabra de máquina. El compilador usa esta instrucción para implementar las [funciones incorporadas `__sync`](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/_005f_005fsync-Builtins.html). En cambio, para las [funciones incorporadas `__atomic`](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/_005f_005fatomic-Builtins.html) que operan sobre enteros de 128 bits, siempre usa una llamada a biblioteca.

<!-- @opindex msahf -->
<!-- @opindex mno-sahf -->

### -msahf

Permite generar instrucciones `SAHF` en código de 64 bits. Las primeras CPU Intel Pentium 4 con Intel 64, anteriores a la revisión Pentium 4 G1 de diciembre de 2005, carecían de `LAHF` y `SAHF`, admitidas por AMD64. Son, respectivamente, instrucciones de carga y almacenamiento de ciertos indicadores de estado. En modo de 64 bits, `SAHF` se usa para optimizar las funciones incorporadas `fmod`, `drem` y `remainder`; véase [Otras funciones incorporadas](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Other-Builtins.html).

<!-- @opindex mmovbe -->
<!-- @opindex mno-movbe -->

### -mmovbe

Permite usar `movbe` para optimizar la inversión del orden de los bytes en entidades de cuatro y ocho bytes.

<!-- @opindex mshstk -->
<!-- @opindex mno-shstk -->

### -mshstk

La opción `-mshstk` habilita las funciones incorporadas de pila en sombra de la tecnología de control del flujo de ejecución (CET) de x86.

<!-- @opindex mcrc32 -->
<!-- @opindex mno-crc32 -->

### -mcrc32

Permite que las funciones incorporadas `__builtin_ia32_crc32qi`, `__builtin_ia32_crc32hi`, `__builtin_ia32_crc32si` y `__builtin_ia32_crc32di` generen la instrucción de máquina `crc32`.

<!-- @opindex mmwait -->
<!-- @opindex mno-mwait -->

### -mmwait

Permite que las funciones incorporadas `__builtin_ia32_monitor` y `__builtin_ia32_mwait` generen las instrucciones de máquina `monitor` y `mwait`.

<!-- @opindex mrecip -->
<!-- @opindex mno-recip -->

### -mrecip

Permite usar `RCPSS` y `RSQRTSS` (y sus variantes vectorizadas `RCPPS` y `RSQRTPS`) con un paso adicional de Newton-Raphson para aumentar la precisión, en lugar de `DIVSS` y `SQRTSS` (y sus variantes vectorizadas), con argumentos de coma flotante de precisión simple. Estas instrucciones solo se generan con `-funsafe-math-optimizations`, `-ffinite-math-only` y `-fno-trapping-math` activadas conjuntamente. Aunque el caudal de la secuencia es mayor que el de la instrucción que no usa el recíproco, su precisión puede disminuir hasta 2 ULP (por ejemplo, el inverso de 1.0 resulta 0.99999994).

GCC ya implementa `1.0f/sqrtf(x)` con `RSQRTSS` (o `RSQRTPS`) si se usa `-ffast-math` (o la combinación anterior), sin necesidad de `-mrecip`.

GCC también emite ya la secuencia anterior con el paso adicional de Newton-Raphson para la división vectorizada en precisión simple y `sqrtf(x)` vectorizada con `-ffast-math` (o la combinación anterior), sin necesidad de `-mrecip`.

<!-- @opindex mrecip= -->

### -mrecip=opt

Controla qué instrucciones de estimación del recíproco pueden usarse. `opt` es una lista de opciones separadas por comas. Una opción puede ir precedida de `!` para invertirla:

#### `all`

Habilita todas las instrucciones de estimación.

#### `default`

Habilita las instrucciones predeterminadas; equivale a `-mrecip`.

#### `none`

Deshabilita todas las instrucciones de estimación; equivale a `-mno-recip`.

#### `div`

Habilita la aproximación para la división escalar.

#### `vec-div`

Habilita la aproximación para la división vectorizada.

#### `sqrt`

Habilita la aproximación para la raíz cuadrada escalar.

#### `vec-sqrt`

Habilita la aproximación para la raíz cuadrada vectorizada.

Así, por ejemplo, `-mrecip=all,!sqrt` habilita todas las aproximaciones del recíproco salvo la de la raíz cuadrada escalar.

<!-- @opindex mveclibabi -->

<!-- Bloque 0161, invoke.texi 36601–36802 -->

### -mveclibabi=type

Especifica el tipo de ABI para vectorizar intrínsecos mediante una biblioteca externa. Los valores admitidos para `type` son `svml`, para Intel Short Vector Math Library; `aocl`, para la biblioteca matemática (LibM) de AMD Optimizing CPU Libraries (AOCL); y `acml`, para AMD Core Math Library, ya retirada y sucedida por AOCL-LibM. Para usar esta opción deben estar activadas `-ftree-vectorize` y `-funsafe-math-optimizations`, y en el enlace debe especificarse una biblioteca compatible con la ABI SVML o ACML.

GCC emite actualmente llamadas a las siguientes funciones, según el tipo de función correspondiente y la opción seleccionada: con `-mveclibabi=svml`, `vmldExp2`, `vmldLn2`, `vmldLog102`, `vmldPow2`, `vmldTanh2`, `vmldTan2`, `vmldAtan2`, `vmldAtanh2`, `vmldCbrt2`, `vmldSinh2`, `vmldSin2`, `vmldAsinh2`, `vmldAsin2`, `vmldCosh2`, `vmldCos2`, `vmldAcosh2`, `vmldAcos2`, `vmlsExp4`, `vmlsLn4`, `vmlsLog104`, `vmlsPow4`, `vmlsTanh4`, `vmlsTan4`, `vmlsAtan4`, `vmlsAtanh4`, `vmlsCbrt4`, `vmlsSinh4`, `vmlsSin4`, `vmlsAsinh4`, `vmlsAsin4`, `vmlsCosh4`, `vmlsCos4`, `vmlsAcosh4`, `vmlsAcos4`; con `-mveclibabi=aocl`, `amd_vrs4_acosf`, `amd_vrs16_acosf`, `amd_vrd8_asin`, `amd_vrs4_asinf`, `amd_vrs8_asinf`, `amd_vrs16_asinf`, `amd_vrd2_atan`, `amd_vrd8_atan`, `amd_vrs4_atanf`, `amd_vrs8_atanf`, `amd_vrs16_atanf`, `amd_vrd2_cos`, `amd_vrd4_cos`, `amd_vrd8_cos`, `amd_vrs4_cosf`, `amd_vrs8_cosf`, `amd_vrs16_cosf`, `amd_vrs4_coshf`, `amd_vrs8_coshf`, `amd_vrd2_erf`, `amd_vrd4_erf`, `amd_vrd8_erf`, `amd_vrs4_erff`, `amd_vrs8_erff`, `amd_vrs16_erff`, `amd_vrd2_exp`, `amd_vrd4_exp`, `amd_vrd8_exp`, `amd_vrs4_expf`, `amd_vrs8_expf`, `amd_vrs16_expf`, `amd_vrd2_exp10`, `amd_vrs4_exp10f`, `amd_vrd2_exp2`, `amd_vrd4_exp2`, `amd_vrd8_exp2`, `amd_vrs4_exp2f`, `amd_vrs8_exp2f`, `amd_vrs16_exp2f`, `amd_vrs4_expm1f`, `amd_vrd2_log`, `amd_vrd4_log`, `amd_vrd8_log`, `amd_vrs4_logf`, `amd_vrs8_logf`, `amd_vrs16_logf`, `amd_vrd2_log10`, `amd_vrs4_log10f`, `amd_vrs8_log10f`, `amd_vrs16_log10f`, `amd_vrd2_log1p`, `amd_vrs4_log1pf`, `amd_vrd2_log2`, `amd_vrd4_log2`, `amd_vrd8_log2`, `amd_vrs4_log2f`, `amd_vrs8_log2f`, `amd_vrs16_log2f`, `amd_vrd2_pow`, `amd_vrd4_pow`, `amd_vrd8_pow`, `amd_vrs4_powf`, `amd_vrs8_powf`, `amd_vrs16_powf`, `amd_vrd2_sin`, `amd_vrd4_sin`, `amd_vrd8_sin`, `amd_vrs4_sinf`, `amd_vrs8_sinf`, `amd_vrs16_sinf`, `amd_vrd2_tan`, `amd_vrd4_tan`, `amd_vrd8_tan`, `amd_vrs16_tanf`, `amd_vrs4_tanhf`, `amd_vrs8_tanhf`, `amd_vrs16_tanhf`; con `-mveclibabi=acml`, `__vrd2_sin`, `__vrd2_cos`, `__vrd2_exp`, `__vrd2_log`, `__vrd2_log2`, `__vrd2_log10`, `__vrs4_sinf`, `__vrs4_cosf`, `__vrs4_expf`, `__vrs4_logf`, `__vrs4_log2f`, `__vrs4_log10f`, `__vrs4_powf`.

<!-- @opindex mabi -->

### -mabi=name

Genera código para la convención de llamada indicada. Los valores admitidos son `sysv`, para la ABI que se usa en GNU/Linux y otros sistemas, y `ms`, para la ABI de Microsoft. El valor predeterminado es la ABI de Microsoft para Microsoft Windows y la ABI SysV para los demás sistemas. Este comportamiento puede controlarse para funciones concretas con los atributos `ms_abi` y `sysv_abi`. Véase [Atributos de función de x86](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/x86-Function-Attributes.html).

<!-- @opindex masm=@var{dialect} -->

### -masm=dialect

Emite las instrucciones de ensamblador en el `dialect` elegido. Afecta también al dialecto de `asm` básico ([Ensamblador básico](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Basic-Asm.html)) y `asm` extendido ([Ensamblador extendido](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Extended-Asm.html)). Las opciones admitidas, por orden de dialecto, son `att` e `intel`. El valor predeterminado es `att`. Darwin no admite `intel`.

<!-- @opindex mforce-indirect-call -->
<!-- @opindex mno-force-indirect-call -->

### -mforce-indirect-call

Fuerza que todas las llamadas a funciones sean indirectas. Resulta útil con Intel Processor Trace, que así obtiene información temporal más precisa de las llamadas.

<!-- @opindex mmanual-endbr -->
<!-- @opindex mno-manual-endbr -->

### -mmanual-endbr

Inserta la instrucción ENDBR a la entrada de una función solo mediante el atributo de función `cf_check`. Es útil con `-fcf-protection=branch` para controlar la inserción de ENDBR a la entrada de la función.

<!-- @opindex mcet-switch -->
<!-- @opindex mno-cet-switch -->

### -mcet-switch

Por defecto, la instrumentación CET está desactivada en las sentencias switch que usan tablas de saltos, y el seguimiento de saltos indirectos está deshabilitado. Como las tablas se almacenan en memoria de solo lectura, esto no implica una pérdida directa de protección. Pero si un atacante controla el índice de la tabla, CET puede no restringir el salto indirecto. Esta opción activa la instrumentación CET y el seguimiento de saltos indirectos para sentencias switch con tablas de saltos, de modo que sus destinos resultan alcanzables mediante cualquier salto indirecto.

<!-- @opindex mcall-ms2sysv-xlogues -->
<!-- @opindex mno-call-ms2sysv-xlogues -->

### -mcall-ms2sysv-xlogues

Debido a diferencias entre las ABI de 64 bits, una función con la ABI de Microsoft que llame a una función con la ABI System V debe considerar que RSI, RDI y XMM6-15 pueden quedar alterados. El código que guarda y restaura esos registros se emite en línea de forma predeterminada, con prólogos y epílogos bastante largos. Con `-mcall-ms2sysv-xlogues`, los prólogos y epílogos usan rutinas auxiliares de la parte estática de libgcc para guardar y restaurar esos registros. Así se reduce el tamaño de la función a cambio de unas pocas instrucciones adicionales.

<!-- @opindex mtls-dialect -->

### -mtls-dialect=type

Genera código para acceder al almacenamiento local del hilo con las convenciones `gnu` o `gnu2`. El valor predeterminado conservador es `gnu`; `gnu2` es más eficiente, pero puede imponer requisitos de compilación y ejecución que no satisfacen todos los sistemas.

<!-- @opindex mpush-args -->
<!-- @opindex mno-push-args -->

### -mpush-args

### -mno-push-args

Usa operaciones PUSH para almacenar los parámetros salientes. Es un método más corto y normalmente tan rápido como el que usa operaciones SUB/MOV; se activa de forma predeterminada. En ciertos casos, desactivarlo puede mejorar el rendimiento gracias a una mejor planificación de instrucciones y a la reducción de dependencias.

<!-- @opindex maccumulate-outgoing-args -->
<!-- @opindex mno-accumulate-outgoing-args -->

### -maccumulate-outgoing-args

Si se activa, el espacio máximo necesario para los argumentos salientes se calcula en el prólogo de la función. Es más rápido en la mayoría de las CPU modernas gracias a la reducción de dependencias, a una mejor planificación y al menor uso de pila cuando el límite de alineación preferida de la pila no es 2. A cambio, el tamaño del código aumenta notablemente. Esta opción implica `-mno-push-args`.

<!-- @opindex mms-bitfields -->
<!-- @opindex mno-ms-bitfields -->

### -mms-bitfields

### -mno-ms-bitfields

Activa o desactiva la disposición de campos de bits compatible con el compilador nativo de Microsoft Windows.

Si se usa `packed` en una estructura o se usan campos de bits, la ABI de Microsoft puede disponer la estructura de otro modo que GCC normalmente. En particular, al intercambiar datos empaquetados entre funciones compiladas con GCC y con el compilador nativo de Microsoft, ya sea mediante una llamada o en un archivo, puede ser necesario acceder a cualquiera de los formatos.

Esta opción está activada de forma predeterminada para los objetivos Microsoft Windows. También se puede controlar localmente con atributos de variable o de tipo. Para más información, véase [Atributos de función de x86](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/x86-Function-Attributes.html).

El algoritmo de Microsoft para disponer estructuras es bastante sencillo, salvo por el empaquetado de campos de bits. El relleno y la alineación de los miembros, y si un campo de bits puede cruzar el límite de una unidad de almacenamiento, se determinan según estas reglas:

1. Los miembros de la estructura se almacenan consecutivamente en el orden en que se
   declaran: el primero ocupa la dirección de memoria más baja y el último, la más alta.

2. Todo objeto de datos tiene un requisito de alineación. El requisito de alineación
   de todos los datos salvo estructuras, uniones y matrices es el menor entre el tamaño del objeto y el tamaño de empaquetado actual (especificado con el atributo `aligned` o con la directiva `pack`). Para estructuras, uniones y matrices, se toma el requisito de alineación más exigente de sus miembros. A cada objeto se le asigna un desplazamiento que cumple lo siguiente:

   ```
   offset % alignment_requirement == 0
   ```

3. Los campos de bits adyacentes se empaquetan en la misma unidad de asignación de 1, 2 o 4 bytes
   si sus tipos enteros tienen el mismo tamaño y el siguiente campo cabe en la unidad actual sin cruzar el límite que imponen sus requisitos comunes de alineación.

MSVC interpreta los campos de bits de longitud cero de las siguientes maneras:

1. Si se inserta un campo de bits de longitud cero entre dos campos de bits que
   normalmente se agruparían, no se agrupan.

   Por ejemplo:

   ```c
   struct
    {
      unsigned long bf_1 : 12;
      unsigned long : 0;
      unsigned long bf_2 : 12;
    } t1;
   ```

   El tamaño de `t1` con el campo de bits de longitud cero es de 8 bytes. Si se eliminara ese campo, el tamaño de `t1` sería de 4 bytes.

   <!-- Bloque 0162, invoke.texi 36803–37077 -->

2. Si se inserta un campo de bits de longitud cero después de un campo de bits, `foo`, y
   su alineación es mayor que la del miembro que le sigue, `bar`, `bar` se alinea conforme al tipo del campo de bits de longitud cero.

   Por ejemplo:

   ```c
   struct
    {
      char foo : 4;
      short : 0;
      char bar;
    } t2;
   
   struct
    {
      char foo : 4;
      short : 0;
      double bar;
    } t3;
   ```

   En `t2`, `bar` se sitúa en el desplazamiento 2, no en el 1. Por tanto, el tamaño de `t2` es 4. En `t3`, el campo de bits de longitud cero no afecta a la alineación de `bar` ni, por tanto, al tamaño de la estructura.

   Teniendo esto en cuenta, conviene señalar lo siguiente:

   1. Si un campo de bits de longitud cero sigue a un campo de bits normal, el tipo del
      campo de longitud cero puede afectar a la alineación de toda la estructura. Por ejemplo, `t2` ocupa 4 bytes porque el campo de longitud cero sigue a un campo normal y es de tipo short.

   2. Aunque a un campo de bits de longitud cero no le siga un campo de bits normal,
      aún puede afectar a la alineación de la estructura:

      ```c
      struct
       {
         char foo : 6;
         long : 0;
       } t4;
      ```

      Aquí, `t4` ocupa 4 bytes.

3. Se ignoran los campos de bits de longitud cero que siguen a miembros que no son campos de bits:

   ```c
   struct
    {
      char foo;
      long : 0;
      char bar;
    } t5;
   ```

   Aquí, `t5` ocupa 2 bytes.

<!-- @opindex mno-align-stringops -->
<!-- @opindex malign-stringops -->

### -mno-align-stringops

No alinea el destino de las operaciones de cadena expandidas en línea. Reduce el tamaño del código y mejora el rendimiento si el destino ya está alineado, pero GCC no lo sabe.

<!-- @opindex minline-all-stringops -->
<!-- @opindex mno-inline-all-stringops -->

### -minline-all-stringops

Por defecto, GCC solo expande en línea operaciones de cadena cuando sabe que el destino está alineado al menos a 4 bytes. Esta opción permite más expansiones en línea y aumenta el tamaño del código, pero puede mejorar el rendimiento del código que depende de un `memcpy` y un `memset` rápidos para longitudes cortas. Habilita la expansión en línea de `strlen` con cualquier alineación del puntero.

<!-- @opindex minline-stringops-dynamically -->
<!-- @opindex mno-inline-stringops-dynamically -->

### -minline-stringops-dynamically

Para operaciones de cadena de tamaño desconocido, usa comprobaciones en tiempo de ejecución, con código en línea para bloques pequeños y una llamada a biblioteca para los grandes.

<!-- @opindex mstringop-strategy=@var{alg} -->

### -mstringop-strategy=alg

Sustituye la heurística interna que decide qué algoritmo usar para expandir operaciones de cadena en línea. Los valores admitidos de `alg` son:

#### `rep_byte`

#### `rep_4byte`

#### `rep_8byte`

Expande usando el prefijo `rep` de i386 del tamaño especificado.

#### `byte_loop`

#### `loop`

#### `unrolled_loop`

Expande en un bucle en línea.

#### `libcall`

Usa siempre una llamada a biblioteca.

<!-- @opindex mmemcpy-strategy=@var{strategy} -->

### -mmemcpy-strategy=strategy

Sustituye la heurística interna que decide si se expande `__builtin_memcpy` en línea y qué algoritmo usar si se conoce el tamaño previsto de la copia. `strategy` es una lista de ternas `alg`:`max_size`:`dest_align` separadas por comas. `alg` se especifica en `-mstringop-strategy`; `max_size` da el tamaño máximo en bytes para el que se permite el algoritmo en línea `alg`. En la última terna, `max_size` debe ser `-1`. Los valores de `max_size` de la lista deben especificarse en orden creciente. El tamaño mínimo en bytes para `alg` es `0` en la primera terna y `max_size + 1` del intervalo anterior en las demás.

<!-- @opindex mmemset-strategy=@var{strategy} -->

### -mmemset-strategy=strategy

Es similar a `-mmemcpy-strategy=`, salvo que controla la expansión de `__builtin_memset`.

<!-- @opindex momit-leaf-frame-pointer -->
<!-- @opindex mno-omit-leaf-frame-pointer -->

### -momit-leaf-frame-pointer

No conserva el puntero de marco en un registro para las funciones hoja. Así se evitan las instrucciones para guardar, establecer y restaurar dichos punteros, y queda disponible un registro adicional en esas funciones. La opción `-momit-leaf-frame-pointer` elimina el puntero de marco en las funciones hoja, lo que puede dificultar la depuración.

<!-- @opindex mtls-direct-seg-refs -->
<!-- @opindex mno-tls-direct-seg-refs -->

### -mtls-direct-seg-refs

### -mno-tls-direct-seg-refs

Controla si es posible acceder a variables TLS mediante desplazamientos desde el registro de segmento TLS (`%gs` para 32 bits, `%fs` para 64 bits), o si debe sumarse el puntero base del hilo. Que esto sea válido depende del sistema operativo y de si asigna el segmento de forma que abarque toda el área TLS.

En los sistemas que usan la biblioteca C de GNU, está activada de forma predeterminada.

<!-- @opindex msse2avx -->
<!-- @opindex mno-sse2avx -->

### -msse2avx

### -mno-sse2avx

Indica al ensamblador que codifique las instrucciones SSE con el prefijo VEX. La opción `-mavx` lo activa de forma predeterminada.

<!-- @opindex mfentry -->
<!-- @opindex mno-fentry -->

### -mfentry

### -mno-fentry

Si el perfilado está activo (`-pg`), sitúa la llamada al contador de perfilado antes del prólogo. Nota: en x86, el atributo `ms_hook_prologue` no está disponible actualmente para `-mfentry` y `-pg`.

<!-- @opindex mrecord-mcount -->
<!-- @opindex mno-record-mcount -->

### -mrecord-mcount

### -mno-record-mcount

Si el perfilado está activo (`-pg`), genera una sección con punteros a cada llamada de perfilado, útil para modificar automáticamente dichas llamadas. La opción `mfentry-section=` permite elegir el nombre de la sección; el predeterminado es `__mcount_loc`.

<!-- @opindex mnop-mcount -->
<!-- @opindex mno-nop-mcount -->

### -mnop-mcount

### -mno-nop-mcount

Si el perfilado está activo (`-pg`), genera las llamadas a las funciones de perfilado como instrucciones NOP. Es útil cuando se van a parchear dinámicamente más tarde. Probablemente solo resulte útil junto con `-mrecord-mcount`.

<!-- @opindex minstrument-return -->

### -minstrument-return=type

Con `-pg -mfentry`, instrumenta las salidas de función según `type`, que puede ser `none` para no instrumentarlas, `call` para generar una llamada a `__return__` o `nop5` para generar una secuencia NOP de 5 bytes. Solo instrumenta retornos reales que terminan en `ret`, no llamadas a funciones hermanas mediante un salto.

<!-- @opindex mrecord-return -->
<!-- @opindex mno-record-return -->

### -mrecord-return

### -mno-record-return

Genera una sección `__return_loc` que apunta a todo el código de instrumentación de retornos.

<!-- @opindex mfentry-name -->

### -mfentry-name=name

Fija el nombre del símbolo `__fentry__` invocado a la entrada de las funciones con `-pg -mfentry`.

<!-- @opindex mfentry-section -->

### -mfentry-section=name

Fija el nombre de la sección donde se registran las llamadas con `-mrecord-mcount`. El nombre predeterminado es `__mcount_loc`.

<!-- @opindex mskip-rax-setup -->
<!-- @opindex mno-skip-rax-setup -->

### -mskip-rax-setup

### -mno-skip-rax-setup

Al generar código para x86-64 con SSE deshabilitado, `-mskip-rax-setup` permite omitir la preparación del registro RAX cuando no se pasan argumentos variables en registros vectoriales.

<!-- @opindex m8bit-idiv -->
<!-- @opindex mno-8bit-idiv -->

### -m8bit-idiv

### -mno-8bit-idiv

En algunos procesadores, como Intel Atom, la división de enteros sin signo de 8 bits es mucho más rápida que la división de 32 o 64 bits. Esta opción genera una comprobación en tiempo de ejecución. Si dividendo y divisor están ambos entre 0 y 255, usa la división sin signo de 8 bits en lugar de la división de 32 o 64 bits.

<!-- @opindex mavx256-split-unaligned-load -->
<!-- @opindex mno-avx256-split-unaligned-load -->
<!-- @opindex mavx256-split-unaligned-store -->
<!-- @opindex mno-avx256-split-unaligned-store -->

### -mavx256-split-unaligned-load

### -mavx256-split-unaligned-store

Divide las cargas y los almacenamientos AVX desalineados de 32 bytes.

<!-- @opindex mstack-protector-guard -->
<!-- @opindex mstack-protector-guard-reg -->
<!-- @opindex mstack-protector-guard-offset -->
<!-- @opindex mstack-protector-guard-symbol -->

### -mstack-protector-guard=guard

### -mstack-protector-guard-reg=reg

### -mstack-protector-guard-offset=offset

### -mstack-protector-guard-symbol=symbol

Genera código de protección de la pila usando un canario en `guard`. Las ubicaciones admitidas son `global` para un canario global y `tls` para un canario por hilo en el bloque TLS (opción predeterminada). Solo tiene efecto si se especifica `-fstack-protector` o `-fstack-protector-all`.

Con esta última elección, `-mstack-protector-guard-reg=reg` y `-mstack-protector-guard-offset=offset` indican además qué registro de segmento (`%fs` o `%gs`) se usa como registro base para leer el canario y desde qué desplazamiento respecto de esa base. Los valores predeterminados son los de la ABI correspondiente.

`-mstack-protector-guard-symbol=symbol` sustituye el desplazamiento por una referencia simbólica a un canario en el bloque TLS.

<!-- @opindex mgeneral-regs-only -->

### -mgeneral-regs-only

Genera código que usa exclusivamente registros de propósito general. Impide al compilador usar registros de coma flotante, vectoriales, de máscara y de límites.

<!-- @opindex mrelax-cmpxchg-loop -->
<!-- @opindex mno-relax-cmpxchg-loop -->

### -mrelax-cmpxchg-loop

Al emitir un bucle de comparación e intercambio para las [funciones incorporadas `__sync`](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/_005f_005fsync-Builtins.html) y [funciones incorporadas `__atomic`](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/_005f_005fatomic-Builtins.html) que no disponen de una instrucción nativa, optimiza el caso de alta contención emitiendo una carga atómica antes de `CMPXCHG` y usando `PAUSE` para ahorrar energía de la CPU cuando el bucle se reinicia.

<!-- @opindex mindirect-branch -->

<!-- Bloque 0163, invoke.texi 37078–37338 -->

### -mindirect-branch=choice

Convierte las llamadas y los saltos indirectos según `choice`. El valor predeterminado es `keep`, que los deja sin cambios. `thunk` los convierte en una secuencia auxiliar (thunk) de llamada y retorno. `thunk-inline` usa esta secuencia insertada en línea. `thunk-extern` usa una secuencia externa, proporcionada en un archivo objeto independiente. Se puede controlar este comportamiento para una función concreta con el atributo `indirect_branch`. Véase [Atributos de función de x86](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/x86-Function-Attributes.html).

`-mcmodel=large` es incompatible con `-mindirect-branch=thunk` y `-mindirect-branch=thunk-extern`, porque la función auxiliar podría no ser alcanzable en el modelo de código grande.

`-mindirect-branch=thunk-extern` es compatible con `-fcf-protection=branch`, porque la secuencia auxiliar externa puede habilitar la comprobación del flujo de control.

<!-- @opindex mfunction-return -->

### -mfunction-return=choice

Convierte los retornos de función según `choice`. El valor predeterminado es `keep`, que los deja sin cambios. `thunk` convierte el retorno en una secuencia auxiliar de llamada y retorno. `thunk-inline` usa esta secuencia insertada en línea. `thunk-extern` usa una secuencia externa, proporcionada en un archivo objeto independiente. Se puede controlar este comportamiento para una función concreta con el atributo `function_return`. Véase [Atributos de función de x86](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/x86-Function-Attributes.html).

`-mindirect-return=thunk-extern` es compatible con `-fcf-protection=branch`, porque la secuencia auxiliar externa puede habilitar la comprobación del flujo de control.

`-mcmodel=large` es incompatible con `-mfunction-return=thunk` y `-mfunction-return=thunk-extern`, porque la función auxiliar podría no ser alcanzable en el modelo de código grande.

<!-- @opindex mindirect-branch-register -->
<!-- @opindex mno-indirect-branch-register -->

### -mindirect-branch-register

Fuerza que las llamadas y los saltos indirectos pasen por un registro.

<!-- @opindex mharden-sls -->

### -mharden-sls=choice

Genera código para mitigar la especulación en línea recta (SLS) según `choice`. El valor predeterminado, `none`, desactiva todas las protecciones contra SLS. `return` las activa para los retornos de función; `indirect-jmp`, para los saltos indirectos; y `all`, para todos los casos.

<!-- @opindex mindirect-branch-cs-prefix -->
<!-- @opindex mno-indirect-branch-cs-prefix -->

### -mindirect-branch-cs-prefix

Añade el prefijo CS a call y jmp hacia la secuencia auxiliar indirecta con destino de salto en los registros r8-r15, para que ambas instrucciones midan 6 bytes. Esto permite sustituirlas, en su caso, por `lfence; call *%r8-r15` o `lfence; jmp *%r8-r15` en tiempo de ejecución.

<!-- @opindex mapx-inline-asm-use-gpr32 -->
<!-- @opindex mno-apx-inline-asm-use-gpr32 -->

### -mapx-inline-asm-use-gpr32

Por defecto, las restricciones de ensamblador en línea no admiten el uso de EGPR, porque GCC no puede saber si las instrucciones de ensamblador admiten GP32. Si el ensamblador en línea admite EGPR, úsese `-mapx-inline-asm-use-gpr32`.

<!-- @opindex mgather -->
<!-- @opindex mno-gather -->
<!-- @opindex mscatter -->
<!-- @opindex mno-scatter -->

### -mgather

### -mscatter

Habilitan la vectorización de las instrucciones gather y scatter, respectivamente.

Además de las anteriores, se admiten las siguientes opciones `-m` en procesadores x86-64 en entornos de 64 bits.

<!-- @opindex m32 -->
<!-- @opindex m64 -->
<!-- @opindex mx32 -->
<!-- @opindex m16 -->

### -m32

### -m64

### -mx32

### -m16

Generan código para un entorno de 16, 32 o 64 bits. `-m32` establece en 32 bits los tipos `int`, `long` y puntero, y genera código que se ejecuta en modo de 32 bits.

`-m64` establece `int` en 32 bits y `long` y los tipos puntero en 64 bits, y genera código para x86-64. Solo en Darwin, `-m64` también desactiva `-fno-pic` y `-mdynamic-no-pic`.

`-mx32` establece en 32 bits los tipos `int`, `long` y puntero, y genera código para x86-64.

`-m16` es igual que `-m32`, salvo que emite la directiva de ensamblador `.code16gcc` al principio de la salida para que el binario pueda ejecutarse en modo de 16 bits.

<!-- @opindex miamcu -->
<!-- @opindex mno-iamcu -->

### -miamcu

`-miamcu` genera código conforme a la psABI de Intel MCU. Requiere que esté activada `-m32`.

<!-- @opindex mno-red-zone -->
<!-- @opindex mred-zone -->

### -mno-red-zone

No usa la llamada «zona roja» en código x86-64. La ABI x86-64 exige esta zona, un área de 128 bytes más allá de la posición del puntero de pila que no modifican los manejadores de señales ni de interrupciones. Por tanto, puede usarse para datos temporales sin ajustar el puntero de pila. `-mno-red-zone` deshabilita esta zona.

<!-- @opindex mcmodel= -->
<!-- @opindex mcmodel=small -->

### -mcmodel=small

Genera código para el modelo pequeño: el programa y sus símbolos deben enlazarse en los 2 GB inferiores del espacio de direcciones. Los punteros son de 64 bits. Los programas pueden enlazarse estática o dinámicamente. Es el modelo de código predeterminado.

<!-- @opindex mcmodel=kernel -->

### -mcmodel=kernel

Genera código para el modelo del núcleo. El núcleo se ejecuta en los 2 GB negativos del espacio de direcciones. Es obligatorio usar este modelo para el código del núcleo Linux.

<!-- @opindex mcmodel=medium -->

### -mcmodel=medium

Genera código para el modelo mediano: el programa se enlaza en los 2 GB inferiores del espacio de direcciones, donde también se colocan los símbolos pequeños. Los símbolos cuyo tamaño supera `-mlarge-data-threshold` se colocan en secciones de datos grandes o BSS grandes, y pueden situarse por encima de 2 GB. Los programas pueden enlazarse estática o dinámicamente.

<!-- @opindex mcmodel=large -->

### -mcmodel=large

Genera código para el modelo grande. Este modelo no presupone direcciones ni tamaños de secciones.

<!-- @opindex maddress-mode=long -->

### -maddress-mode=long

Genera código para el modo de direcciones largas. Solo está disponible en entornos de 64 bits y x32. Es el modo de direcciones predeterminado en entornos de 64 bits.

<!-- @opindex maddress-mode=short -->

### -maddress-mode=short

Genera código para el modo de direcciones cortas. Solo está disponible en entornos de 32 bits y x32. Es el modo de direcciones predeterminado en entornos de 32 bits y x32.

<!-- @opindex mneeded -->
<!-- @opindex mno-needed -->

### -mneeded

### -mno-needed

Emite la propiedad GNU GNU_PROPERTY_X86_ISA_1_NEEDED para el objetivo Linux, a fin de indicar el nivel de ISA de la microarquitectura requerido para ejecutar el binario.

<!-- @opindex mno-direct-extern-access -->
<!-- @opindex mdirect-extern-access -->

### -mno-direct-extern-access

Sin `-fpic` ni `-fPIC`, usa siempre el puntero a la GOT para acceder a símbolos externos. Con `-fpic` o `-fPIC`, trata los accesos a símbolos protegidos como accesos a símbolos locales. El valor predeterminado es `-mdirect-extern-access`.

**Advertencia:** las bibliotecas compartidas compiladas con `-mno-direct-extern-access` y el ejecutable compilado con `-mdirect-extern-access` podrían no ser compatibles a nivel binario si se usan símbolos protegidos en las bibliotecas compartidas y en el ejecutable.

<!-- @opindex munroll-only-small-loops -->
<!-- @opindex mno-unroll-only-small-loops -->

### -munroll-only-small-loops

### -mno-unroll-only-small-loops

Controla el desenrollado conservador de bucles pequeños. Se activa de forma predeterminada con `-O2` y desenrolla una vez los bucles de menos de 4 instrucciones. Esto mejora el aprovechamiento de la etapa de decodificación de instrucciones de los procesadores modernos. Puede desactivarse con `-mno-unroll-only-small-loops`. También se desactiva si las opciones más generales `-funroll-loops` o `-funroll-all-loops` están activadas o se desactivan explícitamente.

<!-- @opindex mdispatch-scheduler -->

### -mdispatch-scheduler

Activa la planificación de instrucciones. Solo se admite en procesadores `bdver1`, `bdver2`, `bdver3`, `bdver4` y `znver1`, y requiere además `-fschedule-insns -fsched-pressure`.

<!-- @opindex mlam -->

### -mlam=choice

LAM (enmascaramiento de direcciones lineales) permite usar determinados bits del puntero para metadatos. El valor predeterminado es `none`. Con `u48`, pueden usarse los bits del puntero en las posiciones 62:48; con `u57`, los de las posiciones 62:57.

<!-- @node x86 Windows Options -->

## Opciones de x86 para Windows

<!-- @cindex x86 Windows Options -->
<!-- @cindex Windows Options for x86 -->

Véase [Opciones de Cygwin y MinGW](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Cygwin-and-MinGW-Options.html).

<!-- @node Xstormy16 Options -->

## Opciones de Xstormy16

<!-- @cindex Xstormy16 Options -->

Se definen las siguientes opciones para Xstormy16:

<!-- @opindex msim -->

### -msim

Selecciona archivos de arranque y un script de enlazado adecuados para el simulador.

<!-- @node Xtensa Options -->

## Opciones de Xtensa

<!-- @cindex Xtensa Options -->

Los objetivos Xtensa admiten las siguientes opciones:

<!-- @opindex mconst16 -->
<!-- @opindex mno-const16 -->

### -mconst16

### -mno-const16

Activa o desactiva el uso de instrucciones `CONST16` para cargar constantes. Cuando está activo, se usa siempre `CONST16` en lugar de las instrucciones estándar `L32R`. El uso de `CONST16` se habilita de forma predeterminada solo si `L32R` no está disponible.

<!-- @opindex mserialize-volatile -->
<!-- @opindex mno-serialize-volatile -->

### -mserialize-volatile

### -mno-serialize-volatile

Al activar esta opción, GCC inserta instrucciones `MEMW` antes de las referencias a memoria `volatile` para garantizar la consistencia secuencial. El valor predeterminado es `-mserialize-volatile`. Usa `-mno-serialize-volatile` para omitir las instrucciones `MEMW`.

<!-- @opindex mforce-no-pic -->
<!-- @opindex mno-force-no-pic -->

### -mforce-no-pic

### -mno-force-no-pic

En objetivos como GNU/Linux, donde todo el código Xtensa en modo de usuario debe ser independiente de la posición (PIC), esta opción desactiva PIC al compilar código del núcleo.

<!-- @opindex mtext-section-literals -->
<!-- @opindex mno-text-section-literals -->

<!-- Bloque 0164, invoke.texi 37339–37451 -->

### -mtext-section-literals

### -mno-text-section-literals

Controlan cómo se tratan los depósitos de literales. Por defecto, `-mno-text-section-literals` coloca los literales en una sección independiente del archivo de salida. Así se puede situar el depósito de literales en RAM o ROM de datos, y el enlazador puede combinar depósitos de distintos archivos objeto para eliminar literales redundantes y reducir el tamaño del código. Con `-mtext-section-literals`, los literales se intercalan en la sección de texto para quedar lo más cerca posible de las referencias que los usan. Esto puede ser necesario en archivos de ensamblador grandes. Los literales de cada función se colocan justo antes de ella.

<!-- @opindex mauto-litpools -->
<!-- @opindex mno-auto-litpools -->

### -mauto-litpools

### -mno-auto-litpools

Controlan cómo se tratan los depósitos de literales. Por defecto, `-mno-auto-litpools` coloca los literales en una sección independiente del archivo de salida, salvo si se usa `-mtext-section-literals`. Con `-mauto-litpools`, el ensamblador intercala los literales en la sección de texto. El compilador no emite directivas `.literal` explícitas y carga los literales en registros con `MOVI` en lugar de `L32R`, de modo que el ensamblador pueda aplicar la relajación y situar los literales donde haga falta. Esta opción permite al ensamblador crear varios depósitos de literales por función y ensamblar funciones muy grandes, lo que podría no ser posible con `-mtext-section-literals`.

<!-- @opindex mtarget-align -->
<!-- @opindex mno-target-align -->

### -mtarget-align

### -mno-target-align

Al habilitar esta opción, GCC indica al ensamblador que alinee automáticamente las instrucciones para reducir las penalizaciones de salto a costa de densidad de código. El ensamblador intenta ensanchar instrucciones de formato compacto para alinear los destinos de salto y las instrucciones posteriores a una llamada. Si no hay suficientes instrucciones compactas anteriores que sea seguro ensanchar, no se realiza el ensanchamiento. La opción predeterminada es `-mtarget-align`. Estas opciones no afectan a instrucciones que se alinean automáticamente, como `LOOP`, que el ensamblador siempre alinea ensanchando instrucciones compactas o insertando instrucciones NOP.

<!-- @opindex mlongcalls -->
<!-- @opindex mno-longcalls -->

### -mlongcalls

### -mno-longcalls

Al activar esta opción, GCC indica al ensamblador que convierta llamadas directas en indirectas, salvo cuando pueda determinar que el destino de una llamada directa está dentro del alcance de la instrucción. La conversión suele darse en llamadas a funciones de otros archivos fuente. El ensamblador convierte una instrucción directa `CALL` en una `L32R` seguida de una `CALLX`. El valor predeterminado es `-mno-longcalls`. Debe usarse esta opción en programas donde el destino de la llamada pueda quedar fuera de alcance. Se implementa en el ensamblador, no en el compilador, por lo que la salida de ensamblador generada por GCC sigue mostrando llamadas directas; consúltese el desensamblado del código objeto para ver las instrucciones reales. El ensamblador usa una llamada indirecta para toda llamada entre archivos, no solo para las que quedan realmente fuera de alcance.

<!-- @opindex mabi -->

### -mabi=name

Genera código para la ABI especificada. Se admiten `call0` y `windowed`. La ABI predeterminada depende de la configuración del núcleo Xtensa.

<!-- @opindex mabi=call0 -->

### -mabi=call0

Si se activa esta opción, los parámetros de las funciones se pasan en los registros `a2` a `a7`; los registros `a12` a `a15` los guarda quien llama, y `a15` puede usarse como puntero de marco. Al activar esta versión de la ABI se define el símbolo de preprocesador C `__XTENSA_CALL0_ABI__`.

<!-- @opindex mabi=windowed -->

### -mabi=windowed

Si se activa esta opción, los parámetros se pasan en los registros `a10` a `a15`. La función llamada rota ocho registros la ventana de registros al entrar, de modo que sus argumentos quedan en `a2` a `a7`. `a7` puede usarse como puntero de marco. Al retornar se rota la ventana ocho registros en sentido inverso. Al activar esta versión de la ABI se define el símbolo de preprocesador C `__XTENSA_WINDOWED_ABI__`.

<!-- @opindex mextra-l32r-costs -->

### -mextra-l32r-costs=n

Especifica, en ciclos de reloj, un coste adicional para el acceso a la RAM o ROM de instrucciones con `L32R`. Al optimizar para velocidad, influye en la elección entre cargar una constante desde un depósito de literales con `L32R` o construirla a partir de una constante pequeña con un par de instrucciones aritméticas. El valor predeterminado es 0.

<!-- @opindex mstrict-align -->
<!-- @opindex mno-strict-align -->

### -mstrict-align

### -mno-strict-align

Evita o permite generar accesos a memoria que podrían no estar alineados con el límite natural del objeto según la especificación de la arquitectura. El valor predeterminado es `-mno-strict-align` en núcleos con soporte por hardware de cargas y almacenamientos desalineados, y `-mstrict-align` en los demás núcleos.

<!-- @node zSeries Options -->

## Opciones de zSeries

<!-- @cindex zSeries options -->

Se enumeran en [Opciones de S/390 y zSeries](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/S_002f390-and-zSeries-Options.html).

<!-- @c man end -->

**Nota editorial:** se conservan las marcas Texinfo como comentarios y las opciones en el orden de la fuente; las variantes se presentan como encabezados consecutivos. La tabla de arquitecturas AArch64 conserva sus valores originales, incluida la grafía cpa sin + en armv9.5-a. Las listas de CPU conservan todos los valores del original (incluida la referencia a gb10 en el párrafo big.LITTLE aunque no figure en la lista precedente); se normaliza únicamente la puntuación separadora. Se conserva la grafía -mxnack=no del original, aunque la lista de opciones enumera off, y la clasificación CDNA3 de gfx950; no se corrigen sin cotejo. Los adjuntos 0095–0102 coinciden por SHA de blob con la rama de exportación, comprobados mediante git hash-object. AArch64, Adapteva Epiphany, AMD GCN y ARC quedan completos según esta secuencia; ARM queda completo en 0106; AVR en 0111; Blackfin, C6X, CRIS, C-SKY, Cygwin/MinGW, Darwin, DEC Alpha, eBPF, FR30, FRV, FT32, GNU/Linux y H8/300 quedan completos según esta secuencia; HPPA, IA-64, LM32, LoongArch, LynxOS, M32C, M32R/D, M680x0, MCore y MicroBlaze quedan completos según la secuencia; MIPS continúa. Las tablas anidadas se presentan mediante encabezados de profundidad correspondiente; queda abierta la tabla de opciones MIPS al final. Los ocho adjuntos 0103–0110 coinciden por SHA de blob con la rama de exportación. Se incorpora avr-mmcu.texi (copyright © 2012–2026 FSF, generado automáticamente) en el punto @include; los 17 grupos y nombres de dispositivos se conservan. Se conserva la discrepancia del original entre CVE-2021-365465 en el texto y 2021-35465 en la opción, así como -fstack-protector-guard=tls y -mno-apcs-leaf-frame, pendientes de cotejo. Los ejemplos se conservan con escapes Texinfo decodificados. Los ocho adjuntos 0111–0118 coinciden por SHA de blob con la rama de exportación, comprobados sobre los archivos recibidos. Se mantienen los nombres de opciones, variantes y valores, incluyendo las grafías -mno-divdu/-mdivdu en C-SKY y la descripción repetida de instrucciones de coprocesador para -mcache; se conserva la referencia bfin-elf en FRV. No se corrigen las posibles erratas sin cotejo. Los ocho adjuntos 0119–0126 coinciden por SHA de blob con la rama de exportación, comprobados con git hash-object. Se conservan las 23 filas ColdFire, los ejemplos de reubicación y las posibles erratas originales (incluidas las grafías 68832, mno-id-shared-libary, libsim.a) y la descripción de -m68020-60). El índice mpcrel del original no tiene @item; se proporciona un encabezado editorial para facilitar la navegación. No se han ejecutado ensayos. Revisión humana y cotejo HTML pendientes.

**Entrega 0127–0128:** ambos adjuntos coinciden por SHA de blob con la rama de exportación. Se conserva la grafía `-mcode-data-in-code` del párrafo SDE tal como figura en el original; no se corrige sin cotejo. MIPS permanece parcial. No se han ejecutado ensayos ni realizado revisión humana o cotejo HTML íntegro.

**Entrega 0129–0130:** MIPS, MMIX, MN10300, Moxie y MSP430 completos según la secuencia. Se conserva `mhwmult=type` sin guion inicial tal como figura en el @item original; no se corrige sin cotejo. Los adjuntos coinciden por SHA de blob con la rama de exportación. No se han ejecutado ensayos ni realizado revisión humana o cotejo HTML íntegro.

**Entrega 0131–0132:** NDS32, Nvidia PTX, OpenRISC, PDP-11, Picolibc y referencia PowerPC completos según la secuencia. Se conserva `-crt0` en el párrafo de Picolibc aunque el encabezado dice `--crt0`; no se corrige sin cotejo. Los adjuntos coinciden por SHA de blob con la rama de exportación. No se han ejecutado ensayos ni realizado revisión humana o cotejo HTML íntegro.

**Entrega 0133–0134:** PRU completo según la secuencia; RISC-V parcial. Se incorpora riscv-ext.texi en el punto @include (copyright © 2025–2026 FSF, generado automáticamente), con 123 filas, nombres y versiones preservados. Las descripciones truncadas en el original de zvkn, zvknc, zvkng, zvks y zvksc se conservan sin completarlas por inferencia. Los ocho adjuntos 0127–0134 coinciden por SHA de blob con la rama de exportación. La tabla de extensiones permanece abierta; se continuará con sus filas restantes. No se han ejecutado ensayos ni realizado revisión humana o cotejo HTML íntegro.

**Entrega 0135–0139:** se completa la tabla de extensiones RISC-V con 61 filas adicionales, conservando nombres, versiones y orden. Se incluyen riscv-mcpu.texi y riscv-mtune.texi en sus puntos @include; se conservan los comentarios de autoría y generación automática. Los cinco adjuntos coinciden por SHA de blob con la rama de exportación, comprobados mediante git hash-object. Se mantiene la descripción de modo supervisor para smmpm y smnpm tal como figura en la fuente. Sin revisión humana ni cotejo HTML íntegro.

**Entrega 0140–0142:** RISC-V y RL78 completos según la secuencia; IBM RS/6000 y PowerPC parcial. Los tres adjuntos coinciden por SHA de blob con la rama de exportación, comprobados mediante git hash-object. Se conserva `mg10` en la descripción de `-mmul` de RL78 aunque el valor enumerado es `g10`; se conserva la palabra final aislada `Specifying` (Especificar) en la entrada `-mpowerpc-gpopt` sin inventar su continuación. Se conservan las entradas de índice de variantes negativas sin crear encabezados que no figuran como @item. No se han ejecutado ensayos ni realizado revisión humana o cotejo HTML íntegro.

**Entrega 0143–0144:** PowerPC continúa. Adjuntos cotejados por SHA de blob con la exportación. Se mantienen los encabezados según @item, incluso cuando el original contiene índices de variantes sin entrada. Revisión humana y cotejo HTML pendientes.

**Entrega 0145–0146:** IBM RS/6000 y PowerPC completos según la secuencia; RX parcial. Se conserva `-mma` en la descripción de `-mmma` tal como figura en la fuente. Adjuntos cotejados por SHA de blob con la exportación. Revisión humana y cotejo HTML pendientes.

**Entrega 0147–0148:** RX y S/390 y zSeries completos según la secuencia. Se conservan `mnop-mcount` y `mno-nop-mcount` sin guion inicial y el punto dentro de `-mfunction-return-mem.` del original. Adjuntos cotejados por SHA de blob con la exportación. Revisión humana y cotejo HTML pendientes.

**Entrega 0149–0150:** SH y Solaris 2 completos según la secuencia; SPARC parcial. Se mantienen las descripciones idénticas de -m4-300-single y -m4-300-single-only tal como figuran en la fuente; se normalizan en español las erratas gramaticales «without in such a way» y «enabled the default», sin modificar las opciones. Los ocho adjuntos 0143–0150 coinciden por SHA de blob con la rama de exportación, comprobados sobre los archivos recibidos. Revisión humana y cotejo HTML íntegro pendientes; sin ensayos.

**Entrega 0151–0152:** SPARC y System V completos según la secuencia; V850 parcial. Adjuntos cotejados por SHA de blob con la exportación. Revisión humana y cotejo HTML pendientes.

**Entrega 0153:** V850, VAX, Visium, VMS y VxWorks completos según la secuencia; se conserva la aparente contradicción de `-Xbind-lazy` y `-Wl,-z,now` en la fuente; pendiente de cotejo HTML. Adjunto cotejado por SHA de blob.

**Entrega 0154–0156:** x86 parcial. Catálogo de CPU traducido mediante patrones, conservando nombres, alias, listas de instrucciones y orden. Se conserva el texto de `-mtune=intel` sobre Haswell/Silvermont y Diamond Rapids/Clearwater Forest, como en la fuente; pendiente de cotejo HTML. Adjuntos cotejados por SHA de blob. Revisión humana pendiente.

**Entrega 0157–0158:** x86 parcial. Se conservan las listas de extensiones y los nombres de opciones; las grafías build-in y depresses se traducen según su sentido contextual. Ocho adjuntos 0151–0158 cotejados mediante git hash-object con la rama de exportación. Revisión humana y cotejo HTML íntegro pendientes; sin ensayos.

**Entrega 0159:** x86 parcial. Se conservan las entradas de índice de `-mvzeroupper` y `-mno-vzeroupper` al cierre del fragmento; la descripción comienza en el bloque 0160. Revisión humana y cotejo HTML íntegro pendientes.

**Entrega 0160–0164:** x86, x86 para Windows, Xstormy16, Xtensa y zSeries completos según la cola. Los cinco adjuntos coinciden con los fragmentos de la rama de exportación; el texto fuente coincide con las líneas 36415–37451 de `gcc/doc/invoke.texi` en GCC 16.1.0. Se conservan las entradas de índice, las listas y los cinco ejemplos de la fuente. En 0160 se mantiene la lista de anchos vectoriales en el lugar en que aparece en Texinfo; en 0163 se conserva `-mindirect-return=thunk-extern` tal como figura en la fuente. Sin revisión humana ni cotejo integral con HTML oficial.

[Anterior: 3.19](03-19-desarrolladores.md) · [Índice](README.md) · [Siguiente: 3.21 — Variables de entorno](03-21-entorno.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
