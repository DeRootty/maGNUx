# 3.19. Opciones para desarrolladores de GCC

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción de la sección completa según la cola Texinfo, bloques 0089–0094; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [gcc/doc/invoke.texi, líneas 19714–21144](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L19714-L21144) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

Esta sección describe opciones de línea de órdenes que interesan principalmente a desarrolladores de GCC, incluidas las destinadas a apoyar las pruebas del compilador y la investigación de defectos y problemas de rendimiento en tiempo de compilación. Incluye opciones que producen volcados de depuración en diversos puntos de la compilación, imprimen estadísticas como el uso de memoria y tiempo de ejecución, e imprimen información sobre la configuración de GCC, como dónde busca bibliotecas. Rara vez necesitará utilizar estas opciones para tareas ordinarias de compilación y enlace.

Muchas opciones para desarrolladores que hacen que GCC vuelque la salida a un archivo aceptan un sufijo opcional `=filename`. Se puede especificar `stdout` o `-` para volcar a la salida estándar, y `stderr` para el error estándar.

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

**Campo 3.** Un número que representa de manera única la función que se clona en el grafo de llamadas. Cabe señalar que el número solo es único dentro de una unidad de compilación o dentro del análisis de programa completo, pero probablemente sea diferente en ambas fases.

**Campo 4.** Nombre del archivo fuente donde se define la función.

**Campo 5.** Línea donde se encuentra la definición de la función.

**Campo 6.** Columna donde se encuentra la definición de la función.

**Campo 7.** Nombre del nuevo clon de la función tal como se presenta al ensamblador.

**Campo 8.** Un número que representa de manera única el nuevo clon de la función en el grafo de llamadas. Cabe señalar que el número solo es único dentro de una unidad de compilación o dentro del análisis de programa completo, pero probablemente sea diferente en ambas fases.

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

**Campo 3.** Un número que representa de manera única la función que se clona en el grafo de llamadas. Cabe señalar que el número solo es único dentro de una unidad de compilación o dentro del análisis de programa completo, pero probablemente sea diferente en ambas fases.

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

#### graph

Para cada uno de los demás archivos de volcado indicados (`-fdump-rtl-pass`), vuelca una representación del grafo de flujo de control adecuada para visualizarla con GraphViz en `file.passid.pass.dot`. Cada función del archivo se formatea como un subgrafo, de modo que GraphViz puede representarlas todas en un único gráfico.

RTL siempre se vuelca en forma condensada.

#### vops

Habilita la visualización de operandos virtuales de cada sentencia.

#### lineno

Habilita la visualización de números de línea de las sentencias.

#### uid

Habilita la visualización del ID único (`DECL_UID`) de cada variable.

#### verbose

Habilita la visualización del volcado de árbol de cada sentencia.

#### eh

Habilita la visualización del número de región EH que contiene cada sentencia.

#### scev

Habilita la visualización de detalles del análisis de evolución escalar.

#### optimized

Habilita la visualización de información de optimización (solo disponible en determinadas pasadas).

#### missed

Habilita la visualización de información sobre optimizaciones no realizadas (solo disponible en determinadas pasadas).

#### note

Habilita otra información detallada de optimización (solo disponible en determinadas pasadas).

#### folding

Habilita el volcado de información sobre patrones de coincidencia y simplificación (match.pd) cuando se aplican.

#### all

Activa todas las opciones salvo `raw`, `slim`, `verbose` y `lineno`.

#### optall

Activa todas las opciones de optimización, es decir, `optimized`, `missed` y `note`.

Para determinar qué volcados de árboles están disponibles o encontrar el volcado de una pasada de interés, siga los pasos siguientes.

<!--
@end table
@enumerate
-->

**1.** Invóquese GCC con `-fdump-passes` y búsquese en la salida de `stderr` un código correspondiente a la pasada que le interesa. Por ejemplo, los códigos `tree-evrp`, `tree-vrp1` y `tree-vrp2` corresponden a las tres pasadas de propagación de rangos de valores. El número final distingue distintas invocaciones de una misma pasada.

**2.** Para habilitar la creación del archivo de volcado, añádase el código de pasada al prefijo de opción `-fdump-` e invóquese GCC con él. Por ejemplo, para habilitar el volcado de la pasada temprana de propagación de rangos de valores, invóquese GCC con `-fdump-tree-evrp`. Opcionalmente se puede especificar el nombre del archivo de volcado. Si no se especifica, GCC lo crea como se describe a continuación.

**3.** Búsquese el volcado de pasada en un archivo cuyo nombre se compone de tres elementos separados por un punto: el nombre del archivo fuente que GCC fue invocado para compilar, un sufijo numérico que indica el número de pasada seguido de la letra `t` para pasadas de árbol (y la letra `r` para pasadas RTL) y, finalmente, el código de pasada. Por ejemplo, el volcado de la pasada temprana VRP podría encontrarse en un archivo llamado `myfile.c.038t.evrp` en el directorio de trabajo actual. Cabe señalar que los códigos numéricos no son estables y pueden cambiar de una versión de GCC a otra.

<!--
@end enumerate
@opindex fopt-info
@opindex fno-opt-info
-->

### -fopt-info / -fopt-info-options / -fopt-info-options=filename

Controla los volcados de optimización de diversas pasadas de optimización. Si se utiliza la forma `-options`, *options* es una lista de palabras clave de opciones separadas por `-` para seleccionar los detalles del volcado y las optimizaciones.

Las *options* pueden dividirse en tres grupos:

<!--
@enumerate
-->

**1.** opciones que describen qué clases de mensajes deben emitirse,

**2.** opciones que describen el grado de detalle del volcado, y

**3.** opciones que describen qué optimizaciones deben incluirse.

Las opciones de cada grupo pueden mezclarse libremente, pues no se solapan. Sin embargo, en caso de conflicto, las opciones posteriores anulan las anteriores en la línea de órdenes.

Las opciones siguientes controlan qué clases de mensajes deben emitirse:

<!--
@end enumerate
@table @samp
-->

#### optimized

Imprime información cuando se aplica satisfactoriamente una optimización. Cada pasada decide qué información es relevante. Por ejemplo, las pasadas de vectorización imprimen la ubicación en el fuente de los bucles vectorizados satisfactoriamente.

#### missed

Imprime información sobre optimizaciones no realizadas. Las pasadas individuales controlan qué información incluir en la salida.

#### note

Imprime información detallada sobre optimizaciones, como determinadas transformaciones, mensajes más detallados sobre decisiones, etc.

#### all

Imprime información detallada de optimización. Incluye `optimized`, `missed` y `note`.

La siguiente opción controla el grado de detalle del volcado:

<!--
@end table
@table @samp
-->

#### internals

De manera predeterminada solo se emiten mensajes de «alto nivel». Esta opción habilita mensajes adicionales más detallados, que probablemente solo interesen a desarrolladores de GCC.

Pueden utilizarse una o más de las siguientes palabras clave para describir un grupo de optimizaciones:

<!--
@end table
@table @samp
-->

#### ipa

Habilita volcados de todas las optimizaciones interprocedimentales.

#### loop

Habilita volcados de todas las optimizaciones de bucles.

#### inline

Habilita volcados de todas las optimizaciones de expansión en línea.

#### omp

Habilita volcados de todas las optimizaciones OMP (descarga de trabajo y multiprocesamiento).

#### vec

Habilita volcados de todas las optimizaciones de vectorización.

#### optall

Habilita volcados de todas las optimizaciones. Es un superconjunto de los grupos de optimización enumerados anteriormente.

Si se omite *options*, su valor predeterminado es `optimized-optall`, que significa volcar mensajes sobre optimizaciones satisfactorias de todas las pasadas, omitiendo los mensajes tratados como «internos».

Si se proporciona *filename*, los volcados de todas las optimizaciones aplicables se concatenan en *filename*. De lo contrario, el volcado se emite en `stderr`. Aunque se aceptan múltiples opciones `-fopt-info`, solo una puede incluir un *filename*. Si se proporcionan otros nombres de archivo, se ignoran todas esas opciones salvo la primera.

Cabe señalar que el archivo de salida *filename* se sobrescribe en caso de múltiples unidades de traducción. Si se desea una salida combinada de múltiples unidades de traducción, debe utilizarse `stderr`.

En el siguiente ejemplo, la información de optimización se emite en `stderr`:

~~~bash
gcc -O3 -fopt-info
~~~

Este ejemplo:

~~~bash
gcc -O3 -fopt-info-missed=missed.all
~~~

emite el informe de optimizaciones no realizadas de todas las pasadas en `missed.all`, y este otro:

~~~bash
gcc -O2 -ftree-vectorize -fopt-info-vec-missed
~~~

imprime información sobre oportunidades de optimización no aprovechadas por las pasadas de vectorización en `stderr`.
Cabe señalar que `-fopt-info-vec-missed` equivale a `-fopt-info-missed-vec`. El orden de los nombres de grupos de optimización y tipos de mensajes enumerados después de `-fopt-info` no importa.

Como otro ejemplo,

~~~bash
gcc -O3 -fopt-info-inline-optimized-missed=inline.txt
~~~

emite información sobre optimizaciones no realizadas, así como ubicaciones optimizadas de todas las pasadas de expansión en línea, en `inline.txt`.

Por último, considérese:

~~~bash
gcc -fopt-info-vec-missed=vec.miss -fopt-info-loop-optimized=loop.opt
~~~

Aquí los dos nombres de archivo de salida `vec.miss` y `loop.opt` están en conflicto, dado que solo se permite un archivo de salida. En este caso, solo tiene efecto la primera opción y las posteriores se ignoran. Por tanto, solo se produce `vec.miss`, que contiene los volcados del vectorizador sobre oportunidades no aprovechadas.

<!--
@end table
@opindex fsave-optimization-record
@opindex fno-save-optimization-record
-->

### -fsave-optimization-record

Escribe un archivo `SRCFILE.opt-record.json.gz` que detalla qué optimizaciones se realizaron, para aquellas que admiten `-fopt-info`.

Esta opción es experimental y el formato de los datos del archivo JSON comprimido está sujeto a cambios.

Equivale aproximadamente a una versión legible por máquinas de `-fopt-info-all`, como una colección de mensajes con archivo fuente, número de línea y número de columna, con los siguientes datos adicionales para cada mensaje:

<!--
@itemize @bullet
-->

**1.** el recuento de ejecuciones del código que se optimiza, junto con metadatos sobre si procede de datos reales de perfil o de una mera estimación, lo que permite a los consumidores priorizar mensajes según la frecuencia de ejecución del código;

**2.** el nombre de la función del código que se optimiza, cuando corresponda;

**3.** la «cadena de expansión en línea» del código que se optimiza, de modo que, cuando una función se expande en línea en varios lugares distintos (que a su vez podrían estar expandidos en línea), el lector pueda distinguir las copias;

**4.** objetos que identifican las partes del mensaje que hacen referencia a expresiones, sentencias o nodos de la tabla de símbolos, a cuál de estas categorías pertenecen y, cuando está disponible, su ubicación en el código fuente;

**5.** la pasada de GCC que emitió el mensaje, y

**6.** la ubicación en el propio código de GCC desde la que se emitió el mensaje.

Además, algunos mensajes se anidan lógicamente dentro de otros mensajes, reflejando detalles de implementación de las pasadas de optimización.

<!--
@end itemize
@opindex fsched-verbose
-->

### -fsched-verbose=n

En objetivos que utilizan planificación de instrucciones, esta opción controla la cantidad de información de depuración que el planificador imprime en los archivos de volcado.

Para *n* mayor que cero, `-fsched-verbose` emite la misma información que `-fdump-rtl-sched1` y `-fdump-rtl-sched2`. Para *n* mayor que uno, también emite probabilidades de bloques básicos, información detallada de la lista de instrucciones listas e información de unidades/instrucciones. Para *n* mayor que dos, incluye RTL en el punto de interrupción, información de flujo de control y regiones. Para *n* superior a cuatro, `-fsched-verbose` también incluye información de dependencias.

<!--
@opindex fdisable-
@opindex fenable-
-->

### -fenable-kind-pass / -fdisable-kind-pass=range-list

Este es un conjunto de opciones utilizadas para deshabilitar/habilitar explícitamente pasadas de optimización. Estas opciones están destinadas a la depuración de GCC. Los usuarios del compilador deberían utilizar las opciones normales de habilitación/deshabilitación de pasadas.

<!--
@table @gcctabopt
-->

### -fdisable-ipa-pass

Deshabilita la pasada IPA *pass*. *pass* es el nombre de la pasada. Si la misma pasada se invoca estáticamente varias veces en el compilador, debe añadirse al nombre de pasada un número secuencial que comienza en 1.

### -fdisable-rtl-pass / -fdisable-rtl-pass=range-list

Deshabilita la pasada RTL *pass*. *pass* es el nombre de la pasada. Si la misma pasada se invoca estáticamente varias veces en el compilador, debe añadirse al nombre un número secuencial que comienza en 1. *range-list* es una lista de rangos de funciones o nombres de ensamblador separados por comas. Cada rango es un par de números separados por dos puntos. El rango incluye ambos extremos. Si el rango es trivial, el par puede simplificarse como un único número. Si el *uid* del nodo del grafo de llamadas de una función está dentro de uno de los rangos especificados, se deshabilita *pass* para dicha función. El *uid* se muestra en la cabecera de función de un archivo de volcado, y los nombres de pasadas pueden volcarse mediante `-fdump-passes`.

### -fdisable-tree-pass / -fdisable-tree-pass=range-list

Deshabilita la pasada de árbol *pass*. Véase `-fdisable-rtl` para la descripción de los argumentos de la opción.

### -fenable-ipa-pass

Habilita la pasada IPA *pass*. *pass* es el nombre de la pasada. Si la misma pasada se invoca estáticamente varias veces en el compilador, debe añadirse al nombre un número secuencial que comienza en 1.

### -fenable-rtl-pass / -fenable-rtl-pass=range-list

Habilita la pasada RTL *pass*. Véase `-fdisable-rtl` para la descripción de los argumentos y ejemplos.

### -fenable-tree-pass / -fenable-tree-pass=range-list

Habilita la pasada de árbol *pass*. Véase `-fdisable-rtl` para la descripción de los argumentos de la opción.

A continuación se muestran ejemplos de uso de estas opciones:

~~~text

# disable ccp1 for all functions
   -fdisable-tree-ccp1
# disable complete unroll for function whose cgraph node uid is 1
   -fenable-tree-cunroll=1
# disable gcse2 for functions at the following ranges [1,1],
# [300,400], and [400,1000]
# disable gcse2 for functions foo and foo2
   -fdisable-rtl-gcse2=foo,foo2
# disable early inlining
   -fdisable-tree-einline
# disable ipa inlining
   -fdisable-ipa-inline
# enable tree full unroll
   -fenable-tree-unroll

~~~

<!--
@end table
@opindex fchecking
@opindex fno-checking
-->

### -fchecking / -fchecking=n

Habilita las comprobaciones internas de coherencia. El valor predeterminado depende de la configuración del compilador. `-fchecking=2` habilita comprobaciones internas de coherencia adicionales que podrían afectar a la generación de código.

<!--
@opindex frandom-seed
@opindex fno-random-seed
-->

### -frandom-seed=string

Esta opción proporciona una semilla que GCC utiliza en lugar de números aleatorios al generar ciertos nombres de símbolos que deben ser distintos en cada archivo compilado. También se utiliza para colocar marcas únicas en archivos de datos de cobertura y los archivos objeto que los producen. Se puede utilizar `-frandom-seed` para producir archivos objeto reproduciblemente idénticos.

*string* puede ser un número (decimal, octal o hexadecimal) o una cadena arbitraria (en cuyo caso se convierte en un número calculando CRC32).

*string* debe ser distinta para cada archivo que compile.

<!--
@opindex save-temps
-->

### -save-temps / --save-temps

Conserva permanentemente los archivos intermedios «temporales» habituales; les asigna nombres como archivos de salida auxiliares, según lo descrito en `-dumpbase` y `-dumpdir`.

Cuando se utiliza en combinación con la opción de línea de órdenes `-x`, `-save-temps` evita sobrescribir un archivo fuente de entrada que tenga la misma extensión que un archivo intermedio. El archivo intermedio correspondiente puede obtenerse renombrando el archivo fuente antes de utilizar `-save-temps`.

<!--
@opindex save-temps=cwd
-->

### -save-temps=cwd

Equivale a `-save-temps -dumpdir ./`.

<!--
@opindex save-temps=obj
-->

### -save-temps=obj

Equivale a `-save-temps -dumpdir outdir/`, donde `outdir/` es el directorio del archivo de salida especificado después de la opción `-o`, incluidos los separadores de directorio. Si no se utiliza `-o`, el indicador `-save-temps=obj` se comporta como `-save-temps=cwd`.

<!--
@opindex specs
-->

### -specs=file / --specs=file / --specs file

Procesa *file* después de que el compilador lea el archivo estándar `specs`, con el fin de anular los valores predeterminados que utiliza el programa controlador `gcc` al determinar qué indicadores transmitir a `cc1`, `cc1plus`, `as`, `ld`, etc. Puede especificarse más de una opción `-specs=file` en la línea de órdenes, y se procesan en orden, de izquierda a derecha. Véase «Archivos Spec: especificación de subprocesos y los indicadores que se les transmiten», en GNU Compiler Collection (GCC) Internals, para información sobre el formato de *file*.

<!--
@opindex time
-->

### -time[=file]

Informa del tiempo de CPU empleado por cada subproceso en la secuencia de compilación. Para archivos fuente C, se trata del compilador propiamente dicho y el ensamblador (más el enlazador si se realiza el enlace).

Sin especificar un archivo de salida, la salida tiene este aspecto:

~~~text
# cc1 0.12 0.01
# as 0.00 0.01
~~~

El primer número de cada línea es el «tiempo de usuario», es decir, el tiempo empleado en ejecutar el propio programa. El segundo número es el «tiempo de sistema», el tiempo empleado en ejecutar rutinas del sistema operativo en nombre del programa. Ambos números se expresan en segundos.

Al especificar un archivo de salida, la salida se añade al archivo indicado y tiene este aspecto:

~~~text
0.12 0.01 cc1 options
0.00 0.01 as options
~~~

El «tiempo de usuario» y el «tiempo de sistema» se desplazan antes del nombre del programa, y se muestran las opciones transmitidas al programa para que posteriormente pueda saberse qué archivo se estaba compilando y con qué opciones.

<!--
@opindex fdump-final-insns
-->

### -fdump-final-insns[=file]

Vuelca la representación interna final (RTL) a *file*. Si se omite el argumento opcional (o si *file* es `.`), el nombre del archivo de volcado se determina añadiendo `.gkd` al nombre base de volcado; véase `-dumpbase`.

<!--
@opindex fcompare-debug
@opindex fno-compare-debug
-->

### -fcompare-debug[=opts]

Si no se produce ningún error durante la compilación, ejecuta el compilador una segunda vez añadiendo *opts* y `-fcompare-debug-second` a los argumentos transmitidos a la segunda compilación. Vuelca la representación interna final en ambas compilaciones e imprime un error si difieren.

Si se omite el signo igual, se utiliza la opción predeterminada `-gtoggle`.

La variable de entorno `GCC_COMPARE_DEBUG`, si está definida, no está vacía y no es cero, habilita implícitamente `-fcompare-debug`. Si `GCC_COMPARE_DEBUG` está definida como una cadena que comienza por un guion, se utiliza como *opts*; de lo contrario, se utiliza la opción predeterminada `-gtoggle`.

`-fcompare-debug=`, con signo igual pero sin *opts*, equivale a `-fno-compare-debug`, que deshabilita el volcado de la representación final y la segunda compilación, impidiendo incluso que `GCC_COMPARE_DEBUG` surta efecto.

Para verificar una cobertura completa durante las pruebas con `-fcompare-debug`, establézcase `GCC_COMPARE_DEBUG`, por ejemplo, en `-fcompare-debug-not-overridden`, que GCC rechaza como opción inválida en cualquier compilación propiamente dicha (en lugar de preprocesamiento, ensamblado o enlace). Para obtener únicamente una advertencia, basta establecer `GCC_COMPARE_DEBUG` en `-w%n-fcompare-debug not overridden`.

<!--
@opindex fcompare-debug-second
-->

### -fcompare-debug-second

Esta opción se transmite implícitamente al compilador para la segunda compilación solicitada por `-fcompare-debug`, junto con opciones para silenciar advertencias, omitiendo otras opciones que provocarían que el compilador produjera salida a archivos o a la salida estándar como efecto secundario. Los archivos de volcado y los archivos temporales conservados se renombran para que contengan la extensión adicional `.gk` durante la segunda compilación y evitar así sobrescribir los generados por la primera.

Cuando esta opción se transmite al controlador del compilador, hace que se omita la *primera* compilación, por lo que apenas resulta útil para otra cosa que depurar el compilador propiamente dicho.

<!--
@opindex gtoggle
-->

### -gtoggle

Desactiva la generación de información de depuración si se genera al omitir esta opción, o la activa en el nivel 2 en caso contrario. La posición de este argumento en la línea de órdenes no importa; surte efecto después de procesarse todas las demás opciones, y lo hace una sola vez, independientemente de cuántas veces se proporcione. Está destinada principalmente a utilizarse con `-fcompare-debug`.

<!--
@opindex fvar-tracking-assignments-toggle
@opindex fno-var-tracking-assignments-toggle
-->

### -fvar-tracking-assignments-toggle

Conmuta `-fvar-tracking-assignments` del mismo modo que `-gtoggle` conmuta `-g`.

<!--
@opindex Q
-->

### -Q

Cuando se utiliza en la línea de órdenes antes de `--help=`, `-Q` actúa como modificador de la salida de ayuda. Véase «Opciones generales» para los detalles de `--help=`.

En caso contrario, esta opción hace que el compilador imprima el nombre de cada función a medida que se compila, y algunas estadísticas sobre cada pasada al finalizar.

<!--
@opindex ftime-report
@opindex fno-time-report
-->

### -ftime-report

Hace que el compilador imprima en stderr algunas estadísticas sobre el tiempo consumido por cada pasada al finalizar.

Si se solicitó la salida de diagnósticos SARIF mediante `-fdiagnostics-format=sarif-file` o `-fdiagnostics-format=sarif-stderr`, la información de `-ftime-report` se emite en formato JSON como parte de la salida SARIF. El formato preciso de estos datos JSON está sujeto a cambios, y los valores pueden no coincidir exactamente con los emitidos en stderr, debido a que se escriben en un punto ligeramente distinto del compilador.

<!--
@opindex ftime-report-details
@opindex fno-time-report-details
-->

### -ftime-report-details

Registra por separado, para cada pasada, el tiempo consumido por los componentes de infraestructura.

<!--
@opindex fira-verbose
-->

### -fira-verbose=n

Controla el grado de detalle del archivo de volcado del asignador integrado de registros. El valor predeterminado es 5. Si el valor *n* es mayor o igual que 10, la salida del volcado se envía a stderr utilizando el mismo formato que para *n* menos 10.

<!--
@opindex flto-report
@opindex fno-lto-report
-->

### -flto-report

Imprime un informe con detalles internos del funcionamiento del optimizador en tiempo de enlace. El contenido de este informe varía de una versión a otra. Está destinado a resultar útil a los desarrolladores de GCC al procesar archivos objeto en modo LTO (mediante `-flto`).

Deshabilitada de manera predeterminada.

<!--
@opindex flto-report-wpa
@opindex fno-lto-report-wpa
-->

### -flto-report-wpa

Como `-flto-report`, pero solo imprime información de la fase WPA de la optimización en tiempo de enlace.

<!--
@opindex fmem-report
@opindex fno-mem-report
-->

### -fmem-report

Hace que el compilador imprima algunas estadísticas sobre la asignación permanente de memoria al finalizar.

<!--
@opindex fmem-report-wpa
@opindex fno-mem-report-wpa
-->

### -fmem-report-wpa

Hace que el compilador imprima algunas estadísticas sobre la asignación permanente de memoria únicamente para la fase WPA.

<!--
@opindex fpre-ipa-mem-report
@opindex fno-pre-ipa-mem-report
@opindex fpost-ipa-mem-report
@opindex fno-post-ipa-mem-report
-->

### -fpre-ipa-mem-report / -fpost-ipa-mem-report

Hace que el compilador imprima algunas estadísticas sobre la asignación permanente de memoria antes o después de la optimización interprocedimental.

<!--
@opindex fmultiflags
-->

### -fmultiflags

Esta opción permite utilizar `TFLAGS` conscientes de las variantes multilib para construir bibliotecas del objetivo con opciones distintas de las que el compilador está configurado para utilizar de manera predeterminada, mediante especificaciones (specs) establecidas por los componentes internos del compilador, por el objetivo o por quienes realizan la construcción en tiempo de configuración (véase «Archivos Spec: especificación de subprocesos y los indicadores que se les transmiten», en GNU Compiler Collection (GCC) Internals).

Al igual que `TFLAGS`, esto permite construir las bibliotecas del objetivo para entornos base portables, mientras que los valores predeterminados del compilador corresponden a entornos más exigentes. Esto resulta útil porque los usuarios pueden anular fácilmente los valores predeterminados que el compilador está configurado para utilizar al construir sus propios programas, si estos no son ideales para su entorno objetivo, mientras que reconstruir las bibliotecas de ejecución normalmente no es tan fácil ni deseable.

A diferencia de `TFLAGS`, el uso de specs permite seleccionar indicadores distintos para distintas variantes multilib. Para conseguirlo, construya con `make TFLAGS=-fmultiflags` después de configurar `--with-specs=%{fmultiflags:...}`.

El controlador descarta esta opción una vez que termina de procesar sus propias especificaciones (driver self spec).

También resulta útil para comprobar que se utiliza `TFLAGS` al construir todas las bibliotecas del objetivo: configúrese un compilador sin bootstrap con `--with-specs='%{!fmultiflags:%emissing TFLAGS}'` y construya el compilador y las bibliotecas del objetivo.

<!--
@opindex fprofile-report
@opindex fno-profile-report
-->

### -fprofile-report

Hace que el compilador imprima algunas estadísticas sobre la coherencia del perfil (estimado) y el efecto de las distintas pasadas.

<!--
@opindex fstack-usage
-->

### -fstack-usage

Hace que el compilador emita información sobre el uso de pila del programa, por función. El nombre del archivo de volcado se obtiene añadiendo `.su` a *auxname*. *auxname* se genera a partir del nombre del archivo de salida, si se especificó explícitamente y no es un ejecutable; de lo contrario, es el nombre base del archivo fuente. Cada entrada consta de tres campos:

<!-- @itemize -->
- El nombre de la función.
- Un número de bytes.
- Uno o varios calificadores: `static`, `dynamic`, `bounded`.
<!-- @end itemize -->

El calificador `static` significa que la función manipula la pila de manera estática: se asigna un número fijo de bytes para el marco al entrar en la función y se liberan al salir; no se realizan otros ajustes de pila dentro de la función. El segundo campo es este número fijo de bytes.

El calificador `dynamic` significa que la función manipula la pila dinámicamente: además de la asignación estática descrita anteriormente, se realizan ajustes de pila en el cuerpo de la función, por ejemplo, para introducir o extraer argumentos de la pila en torno a las llamadas a funciones. Si también está presente el calificador `bounded`, la magnitud de estos ajustes está acotada en tiempo de compilación y el segundo campo es una cota superior de la cantidad total de pila utilizada por la función. Si no está presente, la magnitud de estos ajustes no está acotada en tiempo de compilación y el segundo campo representa únicamente la parte acotada.

<!--
@opindex fstats
@opindex fno-stats
-->

### -fstats

Emite estadísticas sobre el procesamiento del frontal al finalizar la compilación. Esta opción solo está soportada por el frontal de C++, y la información generalmente solo resulta útil al equipo de desarrollo de G++.

<!--
@opindex fdbg-cnt-list
@opindex fno-dbg-cnt-list
-->

### -fdbg-cnt-list

Imprime el nombre y la cota superior de todos los contadores de depuración.

<!--
@opindex fdbg-cnt
-->

### -fdbg-cnt=counter-value-list

Establece las cotas inferior y superior de los contadores internos de depuración. *counter-value-list* es una lista separada por comas de tuplas de la forma `name:lower_bound1-upper_bound1[:lower_bound2-upper_bound2...]` que establece el nombre del contador y una lista de intervalos cerrados. *lower_bound* es opcional y se inicializa a cero si no se especifica.

Por ejemplo, con `-fdbg-cnt=dce:2-4:10-11,tail_call:10`, `dbg_cnt(dce)` devuelve verdadero únicamente en la segunda, tercera, cuarta, décima y undécima invocaciones. Para `dbg_cnt(tail_call)` se devuelve verdadero en las primeras diez invocaciones.

<!--
@opindex print-autofdo-gcov-version
-->

### -print-autofdo-gcov-version / --print-autofdo-gcov-version

Imprime la versión actual de GCOV utilizada por la infraestructura AutoFDO.

<!--
@opindex print-file-name
-->

### -print-file-name=library / --print-file-name=library / --print-file-name library

Imprime el nombre absoluto completo del archivo de biblioteca *library* que se utilizaría al enlazar, sin hacer nada más. Con esta opción, GCC no compila ni enlaza nada; solo imprime el nombre de archivo.

<!--
@opindex print-multi-directory
-->

### -print-multi-directory / --print-multi-directory

Imprime el nombre de directorio correspondiente a la variante multilib seleccionada por los demás indicadores presentes en la línea de órdenes. Se supone que este directorio existe en `GCC_EXEC_PREFIX`.

<!--
@opindex print-multi-lib
-->

### -print-multi-lib / --print-multi-lib

Imprime la correspondencia entre los nombres de directorio multilib y los indicadores del compilador que los habilitan. El nombre de directorio se separa de los indicadores mediante `;` y cada indicador comienza por `@` en lugar de `-`, sin espacios entre varios indicadores. Esto pretende facilitar el procesamiento desde el shell.

<!--
@opindex print-multi-os-directory
-->

### -print-multi-os-directory / --print-multi-os-directory

Imprime la ruta a las bibliotecas del sistema operativo para la variante multilib seleccionada, relativa a algún subdirectorio `lib`. Si las bibliotecas del sistema operativo están presentes en el subdirectorio `lib` y no se utilizan multilibs, normalmente es simplemente `.`; si están presentes en directorios hermanos `libsuffix`, imprime, por ejemplo, `../lib64`, `../lib` o `../lib32`; o, si están presentes en subdirectorios `lib/subdir`, imprime, por ejemplo, `amd64`, `sparcv9` o `ev6`.

<!--
@opindex print-multiarch
-->

### -print-multiarch / --print-multiarch

Imprime la ruta a las bibliotecas del sistema operativo para la variante multiarch seleccionada, relativa a algún subdirectorio `lib`.

<!--
@opindex print-prog-name
-->

### -print-prog-name=program / --print-prog-name=program / --print-prog-name program

Como `-print-file-name`, pero busca un programa como `cpp`.

<!--
@opindex print-libgcc-file-name
-->

### -print-libgcc-file-name / --print-libgcc-file-name

Equivale a `-print-file-name=libgcc.a`.

Resulta útil cuando se utiliza `-nostdlib` o `-nodefaultlibs`, pero sí se desea enlazar con `libgcc.a`. Se puede hacer lo siguiente:

~~~bash
gcc -nostdlib files... `gcc -print-libgcc-file-name`
~~~

<!--
@opindex print-search-dirs
-->

### -print-search-dirs / --print-search-dirs

Imprime el nombre del directorio de instalación configurado y una lista de los directorios de programas y bibliotecas en los que busca `gcc`, sin hacer nada más.

Esto resulta útil cuando `gcc` imprime el mensaje de error `installation problem, cannot exec cpp0: No such file or directory`. Para resolverlo, debe colocar `cpp0` y los demás componentes del compilador donde `gcc` espera encontrarlos, o establecer la variable de entorno `GCC_EXEC_PREFIX` en el directorio donde los instaló. No olvide la barra `/` final.

Véase «Variables de entorno».

<!--
@opindex print-sysroot
-->

### -print-sysroot / --print-sysroot

Imprime el directorio sysroot del objetivo que se utiliza durante la compilación. Se trata del sysroot del objetivo especificado en tiempo de configuración o mediante la opción `--sysroot`, posiblemente con un sufijo adicional que depende de las opciones de compilación. Si no se especifica ningún sysroot del objetivo, la opción no imprime nada.

<!--
@opindex print-sysroot-headers-suffix
-->

### -print-sysroot-headers-suffix / --print-sysroot-headers-suffix

Imprime el sufijo añadido al sysroot del objetivo al buscar cabeceras, o produce un error si el compilador no está configurado con tal sufijo, sin hacer nada más.

<!--
@opindex dumpmachine
-->

### -dumpmachine

Imprime la máquina objetivo del compilador (por ejemplo, `i686-pc-linux-gnu`), sin hacer nada más.

<!--
@opindex dumpversion
-->

### -dumpversion

Imprime la versión del compilador (por ejemplo, `3.0`, `6.3.0` o `7`), sin hacer nada más. Esta es la versión del compilador utilizada en rutas del sistema de archivos y specs. Dependiendo de cómo se haya configurado el compilador, puede ser un solo número (versión principal), dos números separados por un punto (versión principal y secundaria), o tres números separados por puntos (versión principal, secundaria y nivel de parche).

<!--
@opindex dumpfullversion
-->

### -dumpfullversion

Imprime la versión completa del compilador, sin hacer nada más. La salida siempre consta de tres números separados por puntos: versión principal, secundaria y nivel de parche.

<!--
@opindex dumpspecs
-->

### -dumpspecs

Imprime las especificaciones (specs) incorporadas del compilador, sin hacer nada más. (Se utiliza al construir el propio GCC).

Véase «Archivos Spec: especificación de subprocesos y los indicadores que se les transmiten», en GNU Compiler Collection (GCC) Internals.

<!--
@opindex param
-->

### --param name=value / --param=name=value

Por convención, GCC utiliza parámetros que pueden especificarse en la línea de órdenes en lugar de constantes fijadas en el código para representar límites arbitrarios o heurísticas del compilador. Muchos parámetros están relacionados con la optimización; por ejemplo, GCC no expande en línea funciones que contienen más de un determinado número de instrucciones. Del mismo modo, el analizador estático utiliza parámetros para limitar la complejidad, la optimización en tiempo de enlace utiliza parámetros para controlar el particionado, etc. Otros parámetros controlan aspectos de GCC que son completamente internos, como su estrategia de asignación de memoria y recolección de basura. Otros controlan comportamientos específicos del objetivo.

La opción `--param` proporciona una interfaz uniforme para especificar valores de estos parámetros del compilador. Sin embargo, los nombres de parámetros concretos y el significado de sus valores están ligados a los componentes internos del compilador y están sujetos a cambios sin aviso previo en versiones futuras. No se debería depender de ajustes de parámetros para la correcta compilación del programa. Se exponen mediante la línea de órdenes para facilitar a los desarrolladores la depuración de problemas de compilación o, en algunos casos, proporcionar soluciones alternativas a defectos del compilador.

Véase «Parámetros», en GNU Compiler Collection (GCC) Internals, para la documentación de estos parámetros internos.

<!--
@end table
@anchor{Submodel Options}
-->

---

**Nota editorial:** se conservan las marcas de índice, las listas de campos y las variantes de opción. Se mantiene la repetición de fdump-rtl-btl2 en el índice, los nombres dce1/dce2 descritos como eliminación de escrituras muertas, la referencia a -fdump-tree-all en la entrada de volcados de lenguaje, y la redacción sobre la función clonada en el registro de eliminación, conforme al original. Los cuatro adjuntos coinciden por SHA de blob con la rama de exportación, comprobados mediante git hash-object. Se conservan los ocho ejemplos, incluida la aparente contradicción entre el comentario «disable complete unroll» y -fenable-tree-cunroll=1 y el comentario de rangos sin orden correspondiente. Se mantienen los dos marcadores de índice de -ftime-report al final de 0092; su entrada se completa en 0093. Los adjuntos 0093–0094 coinciden por SHA de blob con la rama de exportación, comprobados mediante git hash-object. Se conserva el ejemplo de enlace, los tres campos de -fstack-usage, las condiciones de -fmultiflags, las variantes de opción y el anclaje final @anchor{Submodel Options}. Las dos entradas consecutivas -fpre-ipa-mem-report y -fpost-ipa-mem-report comparten descripción y se presentan en un encabezado conjunto. La sección queda completa según la cola. Pendientes revisión humana y cotejo HTML. No se han ejecutado ensayos.

**Continuación:** [3.20 — Opciones específicas del objetivo](03-20-objetivos.md), iniciada con el bloque 0095.

[Anterior: 3.18](03-18-generacion-codigo.md) · [Índice](README.md) · [Siguiente: 3.20](03-20-objetivos.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
