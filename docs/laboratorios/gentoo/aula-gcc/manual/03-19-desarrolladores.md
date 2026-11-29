# 3.19. Opciones para desarrolladores de GCC

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial, bloques 0089–0090; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [gcc/doc/invoke.texi, líneas 19714–20331](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L19714-L20331) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

Esta sección describe opciones de línea de órdenes que interesan principalmente a desarrolladores de GCC, incluidas las destinadas a apoyar las pruebas del compilador y la investigación de defectos y problemas de rendimiento en tiempo de compilación. Incluye opciones que producen volcados de depuración en diversos puntos de la compilación, imprimen estadísticas como el uso de memoria y tiempo de ejecución, e imprimen información sobre la configuración de GCC, como dónde busca bibliotecas. Rara vez necesitará utilizar estas opciones para tareas ordinarias de compilación y enlace.

Muchas opciones para desarrolladores que hacen que GCC vuelque la salida a un archivo aceptan un sufijo opcional `=filename`. Puede especificar `stdout` o `-` para volcar a la salida estándar, y `stderr` para el error estándar.

Si se omite `=filename`, se construye un nombre predeterminado concatenando el nombre base del volcado, un número de pasada, una letra de fase y el nombre de la pasada. El nombre base es el nombre del archivo de salida producido por el compilador si se especifica explícitamente y no es un ejecutable; de lo contrario, es el nombre del archivo fuente. El número de pasada se determina por el orden en que se registran las pasadas en el gestor de pasadas del compilador. Generalmente es el mismo que el orden de ejecución, pero las pasadas registradas por complementos, específicas del objetivo o registradas tardíamente por otros motivos reciben números superiores a la pasada llamada `final`, incluso si se ejecutan antes. La letra de fase es `i` (análisis interprocedimental), `l` (específica del lenguaje), `r` (RTL) o `t` (árbol). Los archivos se crean en el directorio del archivo de salida.

<!--
@node Developer Options
@cindex developer options
@cindex debugging GCC
@cindex debug dump options
@cindex dump options
@cindex compilation statistics
@table @gcctabopt
@opindex fcallgraph-info
-->

### -fcallgraph-info / -fcallgraph-info=MARKERS

Hace que el compilador emita información del grafo de llamadas del programa por archivo objeto. La información se genera en el formato común VCG. Puede complementarse con información adicional por nodo y/o arista si se especifica una lista de marcadores separados por comas. Con el marcador `su` se añade información sobre uso de pila; equivale a `-fstack-usage`. Con `da` se añade información sobre objetos asignados dinámicamente.

Al compilar con `-flto`, no se emite información del grafo de llamadas junto al archivo objeto. Durante el enlace LTO, `-fcallgraph-info` puede generar varios archivos de información del grafo de llamadas junto a los archivos intermedios de salida LTO.

<!--
@opindex d
@opindex dump
@opindex fdump-rtl-@var{pass}
-->

### -dletters / --dump=letters / --dump letters / -fdump-rtl-pass / -fdump-rtl-pass-options / -fdump-rtl-pass-options=filename

Indica que se generen volcados de depuración durante la compilación en los momentos especificados por *letters* al utilizar `-d`, o por *pass* al utilizar `-fdump-rtl`. Se utiliza para depurar las pasadas del compilador basadas en RTL.

Algunos indicadores `-dletters` tienen un significado distinto al utilizar `-E` para el preprocesamiento. Véase «Opciones del preprocesador» para información sobre los volcados específicos de este.

La forma `-options` permite controlar con mayor precisión los detalles del volcado. Véase `-fdump-tree`.

A continuación se muestran ejemplos concretos de opciones que siguen estos patrones y sus significados:

<!--
@table @gcctabopt
@opindex fdump-rtl-alignments
-->

### -fdump-rtl-alignments

Volcado después de calcular las alineaciones de los saltos.

<!--
@opindex fdump-rtl-asmcons
-->

### -fdump-rtl-asmcons

Volcado después de corregir las sentencias RTL que tienen restricciones de entrada/salida sin satisfacer.

<!--
@opindex fdump-rtl-auto_inc_dec
-->

### -fdump-rtl-auto_inc_dec

Volcado después de descubrir incrementos y decrementos automáticos. Esta pasada solo se ejecuta en arquitecturas que disponen de instrucciones de incremento o decremento automático.

<!--
@opindex fdump-rtl-barriers
-->

### -fdump-rtl-barriers

Volcado después de limpiar las instrucciones de barrera.

<!--
@opindex fdump-rtl-bbpart
-->

### -fdump-rtl-bbpart

Volcado después de dividir los bloques básicos calientes y fríos.

<!--
@opindex fdump-rtl-bbro
-->

### -fdump-rtl-bbro

Volcado después de reordenar los bloques.

<!--
@opindex fdump-rtl-btl2
@opindex fdump-rtl-btl2
-->

### -fdump-rtl-btl1 / -fdump-rtl-btl2

`-fdump-rtl-btl1` y `-fdump-rtl-btl2` habilitan el volcado después de las dos pasadas de optimización de carga de destinos de salto.

<!--
@opindex fdump-rtl-bypass
-->

### -fdump-rtl-bypass

Volcado después de evitar saltos y optimizar el flujo de control.

<!--
@opindex fdump-rtl-combine
-->

### -fdump-rtl-combine

Volcado después de la pasada de combinación de instrucciones RTL.

<!--
@opindex fdump-rtl-compgotos
-->

### -fdump-rtl-compgotos

Volcado después de duplicar los goto calculados.

<!--
@opindex fdump-rtl-ce1
@opindex fdump-rtl-ce2
@opindex fdump-rtl-ce3
-->

### -fdump-rtl-ce1 / -fdump-rtl-ce2 / -fdump-rtl-ce3

`-fdump-rtl-ce1`, `-fdump-rtl-ce2` y `-fdump-rtl-ce3` habilitan el volcado después de las tres pasadas de conversión de condicionales.

<!--
@opindex fdump-rtl-cprop_hardreg
-->

### -fdump-rtl-cprop_hardreg

Volcado después de propagar copias de registros físicos.

<!--
@opindex fdump-rtl-csa
-->

### -fdump-rtl-csa

Volcado después de combinar ajustes de pila.

<!--
@opindex fdump-rtl-cse1
@opindex fdump-rtl-cse2
-->

### -fdump-rtl-cse1 / -fdump-rtl-cse2

`-fdump-rtl-cse1` y `-fdump-rtl-cse2` habilitan el volcado después de las dos pasadas de eliminación de subexpresiones comunes.

<!--
@opindex fdump-rtl-dce
-->

### -fdump-rtl-dce

Volcado después de las pasadas independientes de eliminación de código muerto.

<!--
@opindex fdump-rtl-dbr
-->

### -fdump-rtl-dbr

Volcado después de planificar saltos retardados.

<!--
@opindex fdump-rtl-dce1
@opindex fdump-rtl-dce2
-->

### -fdump-rtl-dce1 / -fdump-rtl-dce2

`-fdump-rtl-dce1` y `-fdump-rtl-dce2` habilitan el volcado después de las dos pasadas de eliminación de escrituras muertas.

<!--
@opindex fdump-rtl-eh
-->

### -fdump-rtl-eh

Volcado después de finalizar el código de manejo de excepciones (EH).

<!--
@opindex fdump-rtl-eh_ranges
-->

### -fdump-rtl-eh_ranges

Volcado después de convertir las regiones de rangos de manejo de excepciones.

<!--
@opindex fdump-rtl-expand
-->

### -fdump-rtl-expand

Volcado después de generar RTL.

<!--
@opindex fdump-rtl-fwprop1
@opindex fdump-rtl-fwprop2
-->

### -fdump-rtl-fwprop1 / -fdump-rtl-fwprop2

`-fdump-rtl-fwprop1` y `-fdump-rtl-fwprop2` habilitan el volcado después de las dos pasadas de propagación hacia delante.

<!--
@opindex fdump-rtl-gcse1
@opindex fdump-rtl-gcse2
-->

### -fdump-rtl-gcse1 / -fdump-rtl-gcse2

`-fdump-rtl-gcse1` y `-fdump-rtl-gcse2` habilitan el volcado después de la eliminación global de subexpresiones comunes.

<!--
@opindex fdump-rtl-init-regs
-->

### -fdump-rtl-init-regs

Volcado después de inicializar los registros.

<!--
@opindex fdump-rtl-initvals
-->

### -fdump-rtl-initvals

Volcado después de calcular los conjuntos de valores iniciales.

<!--
@opindex fdump-rtl-into_cfglayout
-->

### -fdump-rtl-into_cfglayout

Volcado después de convertir al modo cfglayout.

<!--
@opindex fdump-rtl-ira
-->

### -fdump-rtl-ira

Volcado después de la asignación iterada de registros.

<!--
@opindex fdump-rtl-jump
-->

### -fdump-rtl-jump

Volcado después de la segunda optimización de saltos.

<!--
@opindex fdump-rtl-loop2
-->

### -fdump-rtl-loop2

`-fdump-rtl-loop2` habilita el volcado después de las pasadas de optimización de bucles RTL.

<!--
@opindex fdump-rtl-mach
-->

### -fdump-rtl-mach

Volcado después de realizar la pasada de reorganización dependiente de la máquina, si existe.

<!--
@opindex fdump-rtl-mode_sw
-->

### -fdump-rtl-mode_sw

Volcado después de eliminar cambios de modo redundantes.

<!--
@opindex fdump-rtl-rnreg
-->

### -fdump-rtl-rnreg

Volcado después de renumerar registros.

<!--
@opindex fdump-rtl-outof_cfglayout
-->

### -fdump-rtl-outof_cfglayout

Volcado después de salir del modo cfglayout.

<!--
@opindex fdump-rtl-peephole2
-->

### -fdump-rtl-peephole2

Volcado después de la pasada de optimización de mirilla (peephole).

<!--
@opindex fdump-rtl-postreload
-->

### -fdump-rtl-postreload

Volcado después de las optimizaciones posteriores a la recarga.

<!--
@opindex fdump-rtl-pro_and_epilogue
-->

### -fdump-rtl-pro_and_epilogue

Volcado después de generar prólogos y epílogos de funciones.

<!--
@opindex fdump-rtl-sched1
@opindex fdump-rtl-sched2
-->

### -fdump-rtl-sched1 / -fdump-rtl-sched2

`-fdump-rtl-sched1` y `-fdump-rtl-sched2` habilitan el volcado después de las pasadas de planificación de bloques básicos.

<!--
@opindex fdump-rtl-ree
-->

### -fdump-rtl-ree

Volcado después de eliminar extensiones de signo/cero.

<!--
@opindex fdump-rtl-seqabstr
-->

### -fdump-rtl-seqabstr

Volcado después de descubrir secuencias comunes.

<!--
@opindex fdump-rtl-shorten
-->

### -fdump-rtl-shorten

Volcado después de acortar saltos.

<!--
@opindex fdump-rtl-split1
@opindex fdump-rtl-split2
@opindex fdump-rtl-split3
@opindex fdump-rtl-split4
@opindex fdump-rtl-split5
-->

### -fdump-rtl-split1 / -fdump-rtl-split2 / -fdump-rtl-split3 / -fdump-rtl-split4 / -fdump-rtl-split5

Estas opciones habilitan el volcado después de cinco rondas de división de instrucciones.

<!--
@opindex fdump-rtl-sms
-->

### -fdump-rtl-sms

Volcado después de la planificación modular. Esta pasada solo se ejecuta en algunas arquitecturas.

<!--
@opindex fdump-rtl-stack
-->

### -fdump-rtl-stack

Volcado después de convertir los registros del «banco plano de registros» de GCC a los registros de tipo pila de x87. Esta pasada solo se ejecuta en variantes de x86.

<!--
@opindex fdump-rtl-subreg1
@opindex fdump-rtl-subreg2
-->

### -fdump-rtl-subreg1 / -fdump-rtl-subreg2

`-fdump-rtl-subreg1` y `-fdump-rtl-subreg2` habilitan el volcado después de las dos pasadas de expansión de subregistros.

<!--
@opindex fdump-rtl-vartrack
-->

### -fdump-rtl-vartrack

Volcado después del seguimiento de variables.

<!--
@opindex fdump-rtl-vregs
-->

### -fdump-rtl-vregs

Volcado después de convertir registros virtuales en registros físicos.

<!--
@opindex fdump-rtl-web
-->

### -fdump-rtl-web

Volcado después de dividir intervalos de vida.

<!--
@opindex fdump-rtl-regclass
@opindex fdump-rtl-subregs_of_mode_init
@opindex fdump-rtl-subregs_of_mode_finish
@opindex fdump-rtl-dfinit
@opindex fdump-rtl-dfinish
-->

### -fdump-rtl-regclass / -fdump-rtl-subregs_of_mode_init / -fdump-rtl-subregs_of_mode_finish / -fdump-rtl-dfinit / -fdump-rtl-dfinish

Estos volcados están definidos, pero siempre producen archivos vacíos.

<!--
@opindex da
@opindex fdump-rtl-all
-->

### -da / --dump=a / -fdump-rtl-all

Produce todos los volcados enumerados anteriormente.

<!--
@opindex dA
-->

### -dA / --dump=A

Anota la salida ensamblador con información de depuración diversa.

<!--
@opindex dD
-->

### -dD / --dump=D

Vuelca todas las definiciones de macros al final del preprocesamiento, además de la salida normal.

<!--
@opindex dH
-->

### -dH / --dump=H

Produce un volcado de núcleo (core dump) cada vez que se produce un error.

<!--
@opindex dp
-->

### -dp / --dump=p

Anota la salida ensamblador con un comentario que indica qué patrón y alternativa se utilizan. También se imprimen la longitud y el coste de cada instrucción.

<!--
@opindex dP
-->

### -dP / --dump=P

Vuelca el RTL en la salida ensamblador como comentario antes de cada instrucción. También activa la anotación `-dp`.

<!--
@opindex dx
-->

### -dx / --dump=x

Solo genera RTL para una función en lugar de compilarla. Habitualmente se utiliza con `-fdump-rtl-expand`.

<!--
@end table
@opindex fdump-debug
-->

### -fdump-debug

Vuelca información de depuración generada durante la fase de generación de información de depuración.

<!--
@opindex fdump-earlydebug
-->

### -fdump-earlydebug

Vuelca información de depuración generada durante la fase temprana de generación de información de depuración.

<!--
@opindex fdump-noaddr
@opindex fno-dump-noaddr
-->

### -fdump-noaddr

Al generar volcados de depuración, suprime la salida de direcciones. Esto facilita el uso de diff sobre volcados de invocaciones del compilador con binarios del compilador distintos y/o ubicaciones de inicio distintas de text / bss / data / heap / stack / dso.

<!--
@opindex freport-bug
@opindex fno-report-bug
-->

### -freport-bug

Recopila y vuelca información de depuración en un archivo temporal si se produce un error interno del compilador (ICE).

<!--
@opindex fdump-unnumbered
@opindex fno-dump-unnumbered
-->

### -fdump-unnumbered

Al generar volcados de depuración, suprime los números de instrucciones y las direcciones. Esto facilita utilizar diff sobre volcados de invocaciones del compilador con opciones diferentes, en particular con y sin `-g`.

<!--
@opindex fdump-unnumbered-links
@opindex fno-dump-unnumbered-links
-->

### -fdump-unnumbered-links

Al generar volcados de depuración (véase `-d`), suprime los números de instrucción de los enlaces a las instrucciones anterior y siguiente de una secuencia.

<!--
@opindex fdump-internal-locations
@opindex fno-dump-internal-locations
-->

### -fdump-internal-locations

Vuelca información detallada sobre la representación interna de GCC de las ubicaciones del código fuente.

<!--
@opindex fdump-ipa
-->

### -fdump-ipa-switch / -fdump-ipa-switch-options

Controla el volcado a un archivo en distintas etapas del árbol del lenguaje durante el análisis interprocedimental. El nombre del archivo se genera añadiendo un sufijo específico del indicador al nombre del archivo fuente, y el archivo se crea en el mismo directorio que el de salida. Son posibles los siguientes volcados:

<!--
@table @samp
-->

#### all

Habilita todos los volcados de análisis interprocedimental.

#### cgraph

Vuelca información sobre optimización del grafo de llamadas, eliminación de funciones no utilizadas y decisiones de expansión en línea.

#### inline

Volcado después de expandir funciones en línea.

#### strubm

Volcado después de seleccionar los modos `strub` y registrar las selecciones como atributos de función.

#### strub

Vuelca las transformaciones `strub`: cambios de interfaz, envoltura de funciones e inserción de llamadas incorporadas para saneamiento de pila y marcado de límites (watermarking).

Además, pueden proporcionarse las opciones `-optimized`, `-missed`, `-note` y `-all`, con el mismo significado que para `-fopt-info`; el valor predeterminado es `-optimized`.

Por ejemplo, `-fdump-ipa-inline-optimized-missed` emitirá información sobre los lugares de llamada que se expandieron en línea y los que no.

De manera predeterminada, el volcado contendrá mensajes sobre optimizaciones satisfactorias (equivalentes a `-optimized`) junto con detalles de bajo nivel del análisis.

<!--
@end table
@opindex fdump-ipa-clones
-->

### -fdump-ipa-clones

Crea un archivo de volcado con información sobre la creación de clones de nodos del grafo de llamadas y la eliminación de nodos de dicho grafo durante optimizaciones y transformaciones interprocedimentales. Su finalidad principal es permitir que las herramientas que crean parches en vivo determinen el conjunto de funciones que deben parchearse en vivo para sustituir por completo una función determinada (véase `-flive-patching`). El nombre del archivo se genera añadiendo el sufijo `ipa-clones` al nombre del archivo fuente y se crea en el mismo directorio que el archivo de salida. Cada entrada ocupa una línea separada que contiene campos separados por punto y coma.

En el caso de la creación de un clon del grafo de llamadas, los campos individuales son:

<!--
@enumerate
-->

**Campo 1.** Cadena `Callgraph clone`.

**Campo 2.** Nombre de la función que se clona tal como se presenta al ensamblador.

**Campo 3.** Un número que representa de manera única la función que se clona en el grafo de llamadas. Obsérvese que el número solo es único dentro de una unidad de compilación o dentro del análisis de programa completo, pero probablemente sea diferente en ambas fases.

**Campo 4.** Nombre del archivo fuente donde se define la función.

**Campo 5.** Línea donde se encuentra la definición de la función.

**Campo 6.** Columna donde se encuentra la definición de la función.

**Campo 7.** Nombre del nuevo clon de la función tal como se presenta al ensamblador.

**Campo 8.** Un número que representa de manera única el nuevo clon de la función en el grafo de llamadas. Obsérvese que el número solo es único dentro de una unidad de compilación o dentro del análisis de programa completo, pero probablemente sea diferente en ambas fases.

**Campo 9.** Nombre del archivo fuente al que apunta la ubicación de código fuente del nuevo clon.

**Campo 10.** Línea a la que apunta la ubicación de código fuente del nuevo clon.

**Campo 11.** Columna a la que apunta la ubicación de código fuente del nuevo clon.

**Campo 12.** Una cadena que determina el motivo de la clonación.

En el caso de la eliminación de un clon del grafo de llamadas, los campos individuales son:

<!--
@end enumerate
@enumerate
-->

**Campo 1.** Cadena `Callgraph removal`.

**Campo 2.** Nombre de la función que se elimina tal como se presentaría al ensamblador.

**Campo 3.** Un número que representa de manera única la función que se clona en el grafo de llamadas. Obsérvese que el número solo es único dentro de una unidad de compilación o dentro del análisis de programa completo, pero probablemente sea diferente en ambas fases.

**Campo 4.** Nombre del archivo fuente donde se define la función.

**Campo 5.** Línea donde se encuentra la definición de la función.

**Campo 6.** Columna donde se encuentra la definición de la función.

<!--
@end enumerate
@opindex fdump-lang
-->

### -fdump-lang

Vuelca información específica del lenguaje. El nombre del archivo se obtiene añadiendo `.lang` al nombre del archivo fuente.

<!--
@opindex fdump-lang-all
@opindex fdump-lang
-->

### -fdump-lang-all / -fdump-lang-switch / -fdump-lang-switch-options / -fdump-lang-switch-options=filename

Controla el volcado de información específica del lenguaje. Las partes *options* y *filename* se comportan como se describe en la opción `-fdump-tree`. `-fdump-tree-all` habilita todos los volcados específicos del lenguaje; las demás opciones varían según el lenguaje. Por ejemplo, véase «Opciones del dialecto C++» para los indicadores `-fdump-lang` admitidos por el frontal C++.

<!--
@opindex fdump-passes
@opindex fno-dump-passes
-->

### -fdump-passes

Imprime en `stderr` la lista de pasadas de optimización activadas y desactivadas por las opciones actuales de la línea de órdenes.

<!--
@opindex fdump-statistics
-->

### -fdump-statistics-option

Habilita y controla el volcado de estadísticas de las pasadas en un archivo separado. El nombre del archivo se genera añadiendo un sufijo terminado en `.statistics` al nombre del archivo fuente y el archivo se crea en el mismo directorio que el de salida. Si se utiliza la forma `-option`, `-stats` hace que se sumen los contadores de toda la unidad de compilación, mientras que `-details` vuelca cada acontecimiento a medida que lo generan las pasadas. De manera predeterminada, sin opción se suman los contadores de cada función compilada.

<!--
@opindex fdump-tree-all
@opindex fdump-tree
-->

### -fdump-tree-all / -fdump-tree-switch / -fdump-tree-switch-options / -fdump-tree-switch-options=filename

Controla el volcado a un archivo en distintas etapas de procesamiento del árbol del lenguaje intermedio. Si se utiliza la forma `-options`, *options* es una lista de opciones separadas por `-` que controlan los detalles del volcado. No todas las opciones son aplicables a todos los volcados; las que carecen de significado se ignoran. Están disponibles las siguientes opciones:

<!--
@table @samp
-->

#### address

Imprime la dirección de cada nodo. Normalmente esto no es significativo, pues cambia según el entorno y el archivo fuente. Su principal utilidad es vincular un archivo de volcado con un entorno de depuración.

#### asmname

Si se ha establecido `DECL_ASSEMBLER_NAME` para una declaración dada, lo utiliza en el volcado en lugar de `DECL_NAME`. Su uso principal es facilitar el trabajo hacia atrás a partir de nombres codificados en el archivo ensamblador.

#### slim

Al volcar representaciones intermedias del frontal, impide volcar miembros de un ámbito o el cuerpo de una función simplemente porque se haya alcanzado ese ámbito. Solo vuelca dichos elementos cuando son directamente alcanzables por alguna otra ruta.

Al volcar árboles formateados para facilitar su lectura, esta opción impide volcar los cuerpos de las estructuras de control.

Al volcar RTL, imprime el RTL en forma condensada (slim) en lugar de la representación predeterminada semejante a LISP.

#### raw

Imprime una representación sin procesar del árbol. De manera predeterminada, los árboles se formatean en una representación semejante a C.

#### details

Habilita volcados más detallados (no todas las opciones de volcado la respetan). Incluye también información de las pasadas de optimización.

#### stats

Habilita el volcado de estadísticas diversas sobre la pasada (no todas las opciones de volcado la respetan).

#### blocks

Habilita la visualización de los límites de los bloques básicos (deshabilitada en volcados sin procesar).

---

**Nota editorial:** se conservan las marcas de índice, las listas de campos y las variantes de opción. Se mantiene la repetición de fdump-rtl-btl2 en el índice, los nombres dce1/dce2 descritos como eliminación de escrituras muertas, la referencia a -fdump-tree-all en la entrada de volcados de lenguaje, y la redacción sobre la función clonada en el registro de eliminación, conforme al original. Pendientes revisión humana y cotejo HTML. No se han ejecutado ensayos.

**Punto de continuación:** bloque `0091-03-19-invoke.texi`, líneas 20332–20610, continuación de `-fdump-tree`.

[Anterior: 3.18](03-18-generacion-codigo.md) · [Índice](README.md)
