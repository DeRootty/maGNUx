# 3.6. Opciones que controlan los dialectos Objective-C y Objective-C++

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** texto completo de la sección según los dos bloques 0014–0015; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.  
**Original:** [gcc/doc/invoke.texi, líneas 5217–5488](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L5217-L5488) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.  
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- @node Objective-C and Objective-C++ Dialect Options
@cindex compiler options, Objective-C and Objective-C++
@cindex Objective-C and Objective-C++ options, command-line
@cindex options, Objective-C and Objective-C++
-->

(NOTA: este manual no describe los lenguajes Objective-C y Objective-C++ propiamente dichos. Véase [Estándares de lenguajes admitidos por GCC](02-estandares.md) para consultar referencias).

<!-- @xref{Standards,,Language Standards
Supported by GCC} -->

Esta sección describe las opciones de línea de órdenes que solo tienen significado para programas Objective-C y Objective-C++. También se puede utilizar la mayoría de las opciones del compilador GNU independientes del lenguaje.
Por ejemplo, podría compilar un archivo `some_class.m` de la siguiente manera:

~~~sh
gcc -g -fgnu-runtime -O -c some_class.m
~~~

En este ejemplo, `-fgnu-runtime` es una opción destinada únicamente a programas Objective-C y Objective-C++; pueden utilizarse las demás opciones con cualquier lenguaje admitido por GCC.

Debe tenerse en cuenta que, puesto que Objective-C es una extensión del lenguaje C, las compilaciones de Objective-C también pueden utilizar opciones específicas del frontal de C (por ejemplo, `-Wtraditional`). De manera similar, las compilaciones de Objective-C++ pueden utilizar opciones específicas de C++ (por ejemplo, `-Wabi`).

A continuación se presenta una lista de opciones que sirven *únicamente* para compilar programas Objective-C y Objective-C++:

<!-- @table @gcctabopt
@opindex fconstant-string-class
-->

### -fconstant-string-class=class-name

Utiliza *class-name* como nombre de la clase que se instanciará para cada literal de cadena especificado con la sintaxis `@"..."`. El nombre de clase predeterminado es `NXConstantString` si se utiliza el entorno de ejecución GNU, y `NSConstantString` si se utiliza el entorno de ejecución NeXT (véase más abajo). En las plataformas Darwin / macOS, la opción `-fconstant-cfstrings`, si también está presente, prevalece sobre el ajuste de `-fconstant-string-class` y hace que los literales `@"..."` se dispongan como cadenas constantes de CoreFoundation.
Debe tenerse en cuenta que `-fconstant-cfstrings` es un alias de su equivalente específico del objetivo, `-mconstant-cfstrings`.

<!-- @opindex fgnu-runtime -->

### -fgnu-runtime

Genera código objeto compatible con el entorno de ejecución estándar de Objective-C de GNU. Este es el comportamiento predeterminado para la mayoría de los tipos de sistemas.

<!-- @opindex fnext-runtime -->

### -fnext-runtime

Genera una salida compatible con el entorno de ejecución NeXT. Este es el comportamiento predeterminado para los sistemas basados en NeXT, incluidos Darwin / macOS. La macro `__NEXT_RUNTIME__` está predefinida si (y solo si) se utiliza esta opción.

<!-- @opindex fno-nil-receivers
@opindex fnil-receivers
-->

### -fno-nil-receivers

Supone que todos los envíos de mensajes de Objective-C (`[receiver message:arg]`) de esta unidad de traducción garantizan que el receptor no es `nil`. Esto permite utilizar puntos de entrada más eficientes en el entorno de ejecución. Esta opción solo está disponible junto con el entorno de ejecución NeXT y la versión 0 o 1 de la ABI.

<!-- @opindex fobjc-abi-version -->

### -fobjc-abi-version=n

Utiliza la versión *n* de la ABI de Objective-C para el entorno de ejecución seleccionado.
Actualmente, esta opción solo se admite para el entorno de ejecución NeXT. En ese caso, la versión 0 es la ABI tradicional (de 32 bits) sin soporte para propiedades ni otras incorporaciones de Objective-C 2.0. La versión 1 es la ABI tradicional (de 32 bits) con soporte para propiedades y otras incorporaciones de Objective-C 2.0. La versión 2 es la ABI moderna (de 64 bits). Si no se especifica nada, el valor predeterminado es la versión 0 en máquinas objetivo de 32 bits y la versión 2 en máquinas objetivo de 64 bits.

<!-- @opindex fobjc-call-cxx-cdtors
@opindex fno-objc-call-cxx-cdtors
-->

### -fobjc-call-cxx-cdtors

Para cada clase de Objective-C, comprueba si alguna de sus variables de instancia es un objeto C++ con un constructor predeterminado no trivial. En tal caso, sintetiza un método de instancia especial `- (id) .cxx_construct` que ejecuta, en orden, los constructores predeterminados no triviales de todas esas variables de instancia y después devuelve `self`. De manera similar, comprueba si alguna variable de instancia es un objeto C++ con un destructor no trivial y, en tal caso, sintetiza un método especial `- (void) .cxx_destruct` que ejecuta todos esos destructores predeterminados en orden inverso.

Los métodos `- (id) .cxx_construct` y `- (void) .cxx_destruct` generados de esta manera solo actúan sobre las variables de instancia declaradas en la clase Objective-C actual, y no sobre las heredadas de superclases. Es responsabilidad del entorno de ejecución de Objective-C invocar todos esos métodos en la jerarquía de herencia de un objeto. El entorno de ejecución invoca los métodos `- (id) .cxx_construct` inmediatamente después de asignar una nueva instancia de objeto; los métodos `- (void) .cxx_destruct` se invocan inmediatamente antes de que el entorno de ejecución libere una instancia de objeto.

En el momento de redactar este texto, solo el entorno de ejecución NeXT en Mac OS X 10.4 y posteriores admite la invocación de los métodos `- (id) .cxx_construct` y `- (void) .cxx_destruct`.

<!-- @opindex fobjc-direct-dispatch
@opindex fno-objc-direct-dispatch
-->

### -fobjc-direct-dispatch

Permite saltos rápidos al despachador de mensajes. En Darwin esto se consigue mediante la página de comunicación (*comm page*).

<!-- @opindex fobjc-exceptions
@opindex fno-objc-exceptions
-->

### -fobjc-exceptions

Habilita el soporte sintáctico para el tratamiento estructurado de excepciones en Objective-C, similar al que ofrece C++. Esta opción es necesaria para utilizar las palabras clave de Objective-C `@try`, `@throw`, `@catch`, `@finally` y `@synchronized`. Esta opción está disponible tanto con el entorno de ejecución GNU como con el entorno de ejecución NeXT (pero no está disponible junto con el entorno de ejecución NeXT en Mac OS X 10.2 y anteriores).

<!-- @opindex fobjc-gc
@opindex fno-objc-gc
-->

### -fobjc-gc

Habilita la recolección de basura (GC) en programas Objective-C y Objective-C++. Esta opción solo está disponible con el entorno de ejecución NeXT; el entorno de ejecución GNU tiene una implementación diferente de la recolección de basura que no requiere indicadores especiales del compilador.

<!-- @opindex fobjc-nilcheck
@opindex fno-objc-nilcheck
-->

### -fobjc-nilcheck

Para el entorno de ejecución NeXT con la versión 2 de la ABI, comprueba si el receptor es nil en las invocaciones de métodos antes de realizar la llamada al método propiamente dicha.
Este es el comportamiento predeterminado y puede desactivarse mediante `-fno-objc-nilcheck`. Los métodos de clase y las llamadas a super nunca se comprueban de esta manera para detectar nil, independientemente del ajuste de este indicador.
Actualmente, este indicador no tiene efecto cuando se utiliza el entorno de ejecución GNU o una versión anterior de la ABI del entorno de ejecución NeXT.

<!-- @opindex fobjc-std -->

### -fobjc-std=objc1

Se ajusta a la sintaxis del lenguaje Objective-C 1.0, el lenguaje reconocido por GCC 4.0. Esto solo afecta a las incorporaciones de Objective-C al lenguaje C/C++; no afecta a la conformidad con los estándares de C/C++, que se controla mediante los indicadores de opciones de dialecto de C/C++ correspondientes. Cuando se utiliza esta opción con el compilador de Objective-C u Objective-C++, se rechaza toda sintaxis de Objective-C que GCC 4.0 no reconozca.
Esto resulta útil si es necesario asegurarse de que el código Objective-C puede compilarse con versiones anteriores de GCC.

<!-- @opindex freplace-objc-classes
@opindex fno-replace-objc-classes
-->

### -freplace-objc-classes

Emite un marcador especial que indica a `ld(1)` que no enlace estáticamente el archivo objeto resultante y que, en su lugar, permita a `dyld(1)` cargarlo en tiempo de ejecución. Esto se utiliza junto con el modo de depuración Fix-and-Continue, en el que el archivo objeto en cuestión puede recompilarse y volver a cargarse dinámicamente durante la ejecución del programa, sin necesidad de reiniciar el propio programa. Actualmente, la funcionalidad Fix-and-Continue solo está disponible junto con el entorno de ejecución NeXT en Mac OS X 10.3 y posteriores.

<!-- @opindex fzero-link
@opindex fno-zero-link
-->

### -fzero-link

Al compilar para el entorno de ejecución NeXT, el compilador normalmente sustituye las llamadas a `objc_getClass("...")` (cuando el nombre de la clase se conoce en tiempo de compilación) por referencias estáticas a clases que se inicializan en tiempo de carga, lo que mejora el rendimiento en tiempo de ejecución. Especificar el indicador `-fzero-link` suprime este comportamiento y hace que se conserven las llamadas a `objc_getClass("...")`. Esto resulta útil en el modo de depuración Zero-Link, puesto que permite modificar implementaciones individuales de clases durante la ejecución del programa.
Actualmente, el entorno de ejecución GNU siempre conserva las llamadas a `objc_get_class("...")`, con independencia de las opciones de línea de órdenes.

<!-- @opindex fno-local-ivars
@opindex flocal-ivars
-->

### -fno-local-ivars

De manera predeterminada, puede accederse a las variables de instancia de Objective-C como si fueran variables locales desde los métodos de la clase en la que se declaran. Esto puede provocar ocultación de nombres (*shadowing*) entre variables de instancia y otras variables del mismo nombre, declaradas bien localmente dentro de un método de la clase, bien globalmente. Especificar el indicador `-fno-local-ivars` desactiva este comportamiento, evitando así problemas de ocultación de variables.

<!-- @opindex fivar-visibility -->

### -fivar-visibility=[public|protected|private|package]

Establece la visibilidad predeterminada de las variables de instancia en la opción especificada, de modo que las variables de instancia declaradas fuera del ámbito de cualquier directiva de modificación de acceso tengan de manera predeterminada la visibilidad especificada.

<!-- @opindex gen-decls -->

### -gen-decls

Vuelca las declaraciones de interfaz de todas las clases encontradas en el archivo fuente a un archivo denominado `sourcename.decl`.

<!-- @opindex Wassign-intercept
@opindex Wno-assign-intercept
-->

### -Wassign-intercept (solo Objective-C y Objective-C++)

Advierte cada vez que una asignación de Objective-C es interceptada por el recolector de basura.

<!-- @opindex Wproperty-assign-default
@opindex Wno-property-assign-default
-->

### -Wno-property-assign-default (solo Objective-C y Objective-C++)

No advierte si una propiedad de un objeto Objective-C no tiene especificada una semántica de asignación (`assign`).

<!-- @opindex Wno-protocol
@opindex Wprotocol
-->

### -Wno-protocol (solo Objective-C y Objective-C++)

Si se declara que una clase implementa un protocolo, se emite una advertencia por cada método del protocolo que la clase no implementa. El comportamiento predeterminado consiste en emitir una advertencia por cada método que no se implemente explícitamente en la clase, incluso si se hereda de la superclase una implementación del método. Si se utiliza la opción `-Wno-protocol`, los métodos heredados de la superclase se consideran implementados y no se emite ninguna advertencia sobre ellos.

<!-- @opindex Wobjc-root-class
@opindex Wno-objc-root-class
-->

### -Wobjc-root-class (solo Objective-C y Objective-C++)

Advierte si la interfaz de una clase carece de superclase. La mayoría de las clases heredarán, por ejemplo, de `NSObject` (o de `Object`). Al declarar clases destinadas a ser clases raíz, puede suprimirse la advertencia marcando sus interfaces con `__attribute__((objc_root_class))`.

<!-- @opindex Wselector
@opindex Wno-selector
-->

### -Wselector (solo Objective-C y Objective-C++)

Advierte si durante la compilación se encuentran varios métodos de distintos tipos para el mismo selector. La comprobación se realiza sobre la lista de métodos en la etapa final de la compilación. Además, se realiza una comprobación para cada selector que aparece en una expresión `@selector(...)` y para el que se ha encontrado un método correspondiente durante la compilación. Dado que estas comprobaciones examinan la tabla de métodos únicamente al final de la compilación, no se emiten estas advertencias si no se alcanza la etapa final de la compilación, por ejemplo, porque se encuentra un error durante la compilación o porque se está utilizando la opción `-fsyntax-only`.

<!-- @opindex Wstrict-selector-match
@opindex Wno-strict-selector-match
-->

### -Wstrict-selector-match (solo Objective-C y Objective-C++)

Advierte si se encuentran varios métodos con distintos tipos de argumentos y/o de retorno para un selector dado al intentar enviar un mensaje utilizando este selector a un receptor de tipo `id` o `Class`. Cuando este indicador está desactivado (que es el comportamiento predeterminado), el compilador omite tales advertencias si las diferencias encontradas se limitan a tipos que tienen el mismo tamaño y alineación.

<!-- @opindex Wundeclared-selector
@opindex Wno-undeclared-selector
-->

### -Wundeclared-selector (solo Objective-C y Objective-C++)

Advierte si se encuentra una expresión `@selector(...)` que hace referencia a un selector no declarado. Un selector se considera no declarado si antes de la expresión `@selector(...)` no se ha declarado ningún método con ese nombre, ya sea explícitamente en una declaración `@interface` o `@protocol`, o implícitamente en una sección `@implementation`. Esta opción realiza siempre sus comprobaciones tan pronto como se encuentra una expresión `@selector(...)`, mientras que `-Wselector` solo realiza sus comprobaciones en la etapa final de la compilación. Esto también hace cumplir la convención de estilo de programación según la cual los métodos y los selectores deben declararse antes de utilizarse.

<!-- @opindex print-objc-runtime-info -->

### -print-objc-runtime-info

Genera una cabecera C que describe la estructura de mayor tamaño que se pasa por valor, si existe alguna.

<!-- @end table -->

---

**Nota editorial (fuera de la traducción):** se conservan las referencias históricas a versiones de Mac OS X y a los entornos de ejecución GNU y NeXT tal como aparecen en el original; no constituyen una comprobación de compatibilidad con plataformas actuales. Las marcas de índice se conservan en comentarios Markdown. La tabla de opciones queda cerrada con el bloque 0015. Los dos intervalos de la cola cubren consecutivamente las líneas 5217–5488; la cobertura de intervalos no sustituye la revisión de fidelidad de la traducción.

**Continuación:** [3.7 — OpenMP y OpenACC](03-07-openmp-openacc.md), bloques 0016. Véase el [registro de entregas](registro-bloques.md) para el punto actual de la cola.

[Anterior: 3.5](03-05-dialecto-cpp.md) · [Índice](README.md) · [Siguiente: 3.7](03-07-openmp-openacc.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
