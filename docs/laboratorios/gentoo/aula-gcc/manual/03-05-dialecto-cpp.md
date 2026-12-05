# 3.5. Opciones que controlan el dialecto C++

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** texto completo de la sección según los diez bloques 0004–0013; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.  
**Original:** [gcc/doc/invoke.texi, líneas 2990–5216](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L2990-L5216) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.  
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- @node C++ Dialect Options
@cindex compiler options, C++
@cindex C++ options, command-line
@cindex options, C++
-->

Esta sección describe las opciones de línea de órdenes que solo tienen significado para programas C++. También se puede utilizar la mayoría de las opciones del compilador GNU independientemente del lenguaje en el que esté escrito el programa. Por ejemplo, podría compilar un archivo `firstClass.C` de la siguiente manera:

~~~sh
g++ -g -fstrict-enums -O -c firstClass.C
~~~

En este ejemplo, solo `-fstrict-enums` es una opción destinada exclusivamente a programas C++; pueden utilizarse las demás opciones con cualquier lenguaje admitido por GCC.

Algunas opciones para compilar programas C, como `-std`, también son pertinentes para programas C++. Véase [Opciones que controlan el dialecto C](03-04-dialecto-c.md).

<!-- @xref{C Dialect Options,,Options Controlling C Dialect}. -->

A continuación se presenta una lista de opciones que sirven *únicamente* para compilar programas C++:

<!-- @table @gcctabopt
@opindex compile-std-module
-->

### --compile-std-module

Construye las interfaces de módulo compiladas (véase «C++ Modules» en el [manual original](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/C_002b_002b-Modules.html)) para la unidad de cabecera `<bits/stdc++.h>` y los módulos `std` y `std.compat` antes de compilar cualquier archivo fuente especificado explícitamente en la línea de órdenes. Está concebida para facilitar la construcción de programas sencillos que utilizan `import std;` mediante una sola orden.

<!-- @pxref{C++ Modules}
@opindex fabi-version
-->

### -fabi-version=n

Utiliza la versión *n* de la ABI de C++. El valor predeterminado es la versión 0.

La versión 0 se refiere a la versión que se ajusta más estrechamente a la especificación de la ABI de C++. Por tanto, la ABI obtenida al utilizar la versión 0 cambiará entre las distintas versiones de G++ a medida que se corrijan errores de la ABI.

La versión 1 es la versión de la ABI de C++ que apareció por primera vez en G++ 3.2.

La versión 2 es la versión de la ABI de C++ que apareció por primera vez en G++ 3.4 y fue la predeterminada hasta G++ 4.9 inclusive.

La versión 3 corrige un error en la codificación de nombres (*mangling*) de una dirección constante utilizada como argumento de plantilla.

La versión 4, que apareció por primera vez en G++ 4.5, implementa una codificación de nombres estándar para los tipos vectoriales.

La versión 5, que apareció por primera vez en G++ 4.6, corrige la codificación de nombres de los atributos const/volatile en los tipos de puntero a función, de decltype aplicado a una declaración simple y del uso de un parámetro de función en la declaración de otro parámetro.

La versión 6, que apareció por primera vez en G++ 4.7, corrige el comportamiento de las promociones de las enumeraciones con ámbito de C++11 y la codificación de nombres de los paquetes de argumentos de plantilla, const/static_cast, los operadores prefijos ++ y --, y una función con ámbito de clase utilizada como argumento de plantilla.

La versión 7, que apareció por primera vez en G++ 4.8, trata nullptr_t como un tipo incorporado y corrige la codificación de nombres de las lambdas en el ámbito de los argumentos predeterminados.

La versión 8, que apareció por primera vez en G++ 4.9, corrige el comportamiento de sustitución de los tipos de función con calificadores cv de función.

La versión 9, que apareció por primera vez en G++ 5.2, corrige la alineación de `nullptr_t`.

La versión 10, que apareció por primera vez en G++ 6.1, añade la codificación de nombres de los atributos que afectan a la identidad del tipo, como los atributos de convención de llamada de ia32 (por ejemplo, `stdcall`).

La versión 11, que apareció por primera vez en G++ 7, corrige la codificación de nombres de las expresiones sizeof... y de los nombres de operadores. Para varias entidades con el mismo nombre dentro de una función, declaradas en ámbitos diferentes, la codificación de nombres cambia ahora a partir de la duodécima aparición. También implica `-fnew-inheriting-ctors`.

La versión 12, que apareció por primera vez en G++ 8, corrige las convenciones de llamada para las clases vacías en el objetivo x86_64 y para las clases cuyos constructores de copia/movimiento están todos eliminados. Cambia accidentalmente la convención de llamada para las clases con un constructor de copia eliminado y un constructor de movimiento trivial.

La versión 13, que apareció por primera vez en G++ 8.2, corrige el cambio accidental de la versión 12.

La versión 14, que apareció por primera vez en G++ 10, corrige la codificación de nombres de la expresión nullptr.

La versión 15, que apareció por primera vez en G++ 10.3, corrige una regresión de las etiquetas ABI de G++ 10.

La versión 16, que apareció por primera vez en G++ 11, cambia la codificación de nombres de `__alignof__` para distinguirla de la de `alignof`, y la de los nombres de operadores dependientes.

La versión 17, que apareció por primera vez en G++ 12, corrige la disposición de las clases que heredan de clases agregadas con inicializadores predeterminados de miembros en C++14 y posteriores.

La versión 18, que apareció por primera vez en G++ 13, corrige las codificaciones de nombres de las lambdas que tienen contexto adicional.

La versión 19, que apareció por primera vez en G++ 14, corrige las codificaciones de nombres de las vinculaciones estructuradas para incluir las etiquetas ABI, corrige el tratamiento de los miembros [[no_unique_address]] con calificadores cv y añade la codificación de nombres de las restricciones de C++20 en las plantillas de función.

La versión 20, que apareció por primera vez en G++ 15, corrige las codificaciones de nombres de las lambdas en los inicializadores de miembros de datos estáticos.

La versión 21, que apareció por primera vez en G++ 16, corrige las capturas innecesarias en lambdas noexcept (c++/119764), la disposición de una clase base con todos sus constructores explícitamente predeterminados (c++/120012) y la codificación de nombres de objetos de clase y de array con subobjetos no finales inicializados implícitamente a cero (c++/121231).

Véase también `-Wabi`.

<!-- @opindex fabi-compat-version -->

### -fabi-compat-version=n

En los objetivos que admiten alias fuertes, G++ sortea los cambios de codificación de nombres creando un alias con el nombre codificado correcto al definir un símbolo con un nombre codificado incorrecto. Esta opción especifica qué versión de la ABI se utiliza para el alias.

Con `-fabi-version=0` (el valor predeterminado), el valor predeterminado de esta opción es 13 (compatibilidad con GCC 8.2). Si se selecciona explícitamente otra versión de la ABI, el valor predeterminado es 0. Para obtener compatibilidad con las versiones 3.2 a 4.9 de GCC, utilícese `-fabi-compat-version=2`.

Si no se proporciona esta opción, pero sí `-Wabi=n`, se utiliza esa versión para los alias de compatibilidad. Si esta opción se proporciona junto con `-Wabi` (sin versión), la versión de esta opción se utiliza para la advertencia.

<!-- @opindex fno-access-control
@opindex faccess-control
-->

### -fno-access-control

Desactiva todas las comprobaciones de acceso. Esta opción resulta útil principalmente para sortear errores en el código de control de acceso.

<!-- @opindex faligned-new
@opindex fno-aligned-new
-->

### -faligned-new
### -faligned-new=alignment

Habilita la compatibilidad con `new` de C++17 para tipos que requieren una alineación mayor que la proporcionada por `void* ::operator new(std::size_t)`. Puede utilizarse un argumento numérico, como `-faligned-new=32`, para especificar la alineación (en bytes) que proporciona esa función, pero pocos usuarios necesitarán sustituir el valor predeterminado `alignof(std::max_align_t)`.

Este indicador está habilitado de manera predeterminada para `-std=c++17`.

<!-- @opindex fno-assume-sane-operators-new-delete
@opindex fassume-sane-operators-new-delete
-->

### -fno-assume-sane-operators-new

El estándar de C++ permite sustituir los operadores globales `new`, `new[]`, `delete` y `delete[]`, aunque muchos programas C++ no los sustituyen y se limitan a utilizar las versiones proporcionadas por la implementación.

Además, el estándar de C++ permite omitir esas llamadas si se realizan desde expresiones new o delete (y, por extensión, se supone lo mismo si se utilizan las funciones `__builtin_operator_new` o `__builtin_operator_delete`).

Esta opción permite controlar algunas optimizaciones en torno a las llamadas a dichos operadores.

Con la opción `-fassume-sane-operators-new-delete`, GCC puede suponer que las llamadas a los operadores globales reemplazables desde expresiones new o delete, o desde llamadas a `__builtin_operator_new` o `__builtin_operator_delete`, no leen ni modifican ninguna variable global ni ninguna variable cuya dirección pudiera escapar hacia los operadores (estado global; excepto `errno` para los operadores `new` y `new[]`).

Esto permite realizar la mayoría de las optimizaciones a través de dichas llamadas y es una condición que satisfacen los operadores proporcionados por la implementación, salvo que los detalles de implementación de `malloc` sean observables en el código o se utilicen mecanismos de enganche (*hooks*) de `malloc`, pero que podría no cumplirse si un programa sustituye esos operadores. Este comportamiento está habilitado de manera predeterminada.

Con la opción `-fno-assume-sane-operators-new-delete`, GCC debe suponer que todas esas llamadas (ya procedan de expresiones new o delete o se realicen directamente) pueden leer y escribir el estado global, a menos que se demuestre lo contrario (por ejemplo, cuando GCC compila su implementación). Utilícese esta opción si dichos operadores se sustituyen o pueden sustituirse y el código necesita tener en cuenta ese comportamiento.

<!-- @opindex fchar8_t
@opindex fno-char8_t
-->

### -fchar8_t
### -fno-char8_t

Habilita la compatibilidad con `char8_t` tal como se adoptó para C++20. Esto incluye la adición de un nuevo tipo fundamental `char8_t`, cambios en los tipos de los literales de cadena y de carácter UTF-8, nuevas signaturas para los literales definidos por el usuario, actualizaciones asociadas de la biblioteca estándar y nuevas macros de comprobación de características `__cpp_char8_t` y `__cpp_lib_char8_t`.

Esta opción permite sobrecargar funciones para cadenas ordinarias y UTF-8:

~~~cpp
int f(const char *);    // #1
int f(const char8_t *); // #2
int v1 = f("text");     // Calls #1
int v2 = f(u8"text");   // Calls #2
~~~

e introduce nuevas signaturas para los literales definidos por el usuario:

~~~cpp
int operator""_udl1(char8_t);
int v3 = u8'x'_udl1;
int operator""_udl2(const char8_t*, std::size_t);
int v4 = u8"text"_udl2;
template<typename T, T...> int operator""_udl3();
int v5 = u8"text"_udl3;
~~~

El cambio en los tipos de los literales de cadena y de carácter UTF-8 introduce incompatibilidades con ISO C++11 y estándares posteriores. Por ejemplo, el código siguiente está bien formado conforme a ISO C++11, pero está mal formado cuando se especifica `-fchar8_t`.

~~~cpp
const char *cp = u8"xx";// error: invalid conversion from
                        //        `const char8_t*' to `const char*'
int f(const char*);
auto v = f(u8"xx");     // error: invalid conversion from
                        //        `const char8_t*' to `const char*'
std::string s{u8"xx"};  // error: no matching function for call to
                        //        `std::basic_string<char>::basic_string()'
using namespace std::literals;
s = u8"xx"s;            // error: conversion from
                        //        `basic_string<char8_t>' to non-scalar
                        //        type `basic_string<char>' requested
~~~

<!-- @opindex fcheck-new
@opindex fno-check-new
-->

### -fcheck-new

Comprueba que el puntero devuelto por `operator new` no sea nulo antes de intentar modificar el almacenamiento asignado. Esta comprobación normalmente es innecesaria porque el estándar C++ especifica que `operator new` solo devuelve `0` si se declara con `throw()`, en cuyo caso el compilador comprueba siempre el valor devuelto, incluso sin esta opción. En todos los demás casos, cuando `operator new` tiene una especificación de excepciones no vacía, el agotamiento de la memoria se indica lanzando `std::bad_alloc`. Véase también `new (nothrow)`.

<!-- @opindex fconcepts
@opindex fno-concepts
-->

### -fconcepts

Habilita la compatibilidad con la característica de conceptos (*Concepts*) de C++ para restringir los argumentos de las plantillas. Con `-std=c++20` y posteriores, los conceptos forman parte del estándar del lenguaje, por lo que `-fconcepts` está habilitada de manera predeterminada.

Algunas construcciones que permitía la especificación técnica anterior *C++ Extensions for Concepts Technical Specification*, ISO 19217 (2015), pero que no se incorporaron al estándar, podían habilitarse adicionalmente mediante `-fconcepts-ts`. La opción `-fconcepts-ts` quedó obsoleta en GCC 14 y se eliminó en GCC 15; se espera que los usuarios conviertan su código a los conceptos de C++20.

<!-- @opindex fconcepts-diagnostics-depth -->

### -fconcepts-diagnostics-depth=n

Especifica la profundidad máxima de repetición de errores durante el diagnóstico recursivo de un fallo de satisfacción de restricciones. El valor predeterminado es 1.

<!-- @opindex fconstexpr-depth -->

### -fconstexpr-depth=n

Establece en *n* la profundidad máxima de evaluación anidada de las funciones constexpr de C++11. Es necesario un límite para detectar la recursión interminable durante la evaluación de expresiones constantes. El mínimo especificado por el estándar es 512.

<!-- @opindex fconstexpr-cache-depth -->

### -fconstexpr-cache-depth=n

Establece en *n* el nivel máximo de profundidad de evaluación anidada de las funciones constexpr de C++11 que se almacenará en caché. Se trata de una heurística que establece un compromiso entre la velocidad de compilación (cuando la caché evita cálculos repetidos) y el consumo de memoria (cuando la caché crece mucho debido a evaluaciones altamente recursivas). El valor predeterminado es 8. Es probable que muy pocos usuarios quieran ajustarlo, pero si el código realiza cálculos constexpr intensivos, puede convenir experimentar para encontrar el valor más adecuado.

<!-- @opindex fconstexpr-fp-except
@opindex fno-constexpr-fp-except
-->

### -fconstexpr-fp-except

El anexo F del estándar C especifica que las excepciones de coma flotante IEC559 encontradas en tiempo de compilación no deben detener la compilación. Históricamente, los compiladores de C++ no han seguido esta indicación, sino que han tratado la división por cero en coma flotante como no constante, aunque tenga un valor bien definido. Este indicador indica al compilador que dé prioridad al anexo F sobre otras reglas que establecen que una operación concreta no está definida.

~~~cpp
constexpr float inf = 1./0.; // OK with -fconstexpr-fp-except
~~~

<!-- @opindex fconstexpr-loop-limit -->

### -fconstexpr-loop-limit=n

Establece en *n* el número máximo de iteraciones de un bucle en las funciones constexpr de C++14. Es necesario un límite para detectar bucles infinitos durante la evaluación de expresiones constantes. El valor predeterminado es 262144 (`1<<18`).

<!-- @opindex fconstexpr-ops-limit -->

### -fconstexpr-ops-limit=n

Establece el número máximo de operaciones durante una sola evaluación constexpr. Incluso cuando el número de iteraciones de un único bucle está limitado por el límite anterior, si hay varios bucles anidados y cada uno tiene muchas iteraciones, aunque todavía menos que el límite anterior, o si en el cuerpo de algún bucle o incluso fuera de un bucle hay que evaluar demasiadas expresiones, la evaluación constexpr resultante podría tardar demasiado.

El valor predeterminado es 33554432 (`1<<25`).

<!-- @opindex fcontracts
@opindex fno-contracts
-->

### -fcontracts

Habilita la compatibilidad con la característica de contratos (*Contracts*) de C++, tal como se especifica en el borrador de trabajo de C++26 (N5003).

Cuando se incumple un contrato de cumplimiento obligatorio u observado (véase `-fcontract-evaluation-semantic` más abajo), se llama a un manejador de incumplimiento; la biblioteca estándar proporciona un manejador predeterminado que emite información sobre el contrato que ha fallado.

Los usuarios pueden sustituir el manejador de incumplimiento predeterminado definiendo:

~~~cpp
void
handle_contract_violation (const std::contracts::contract_violation&);
~~~

<!-- @opindex fcontract-evaluation-semantic -->

### -fcontract-evaluation-semantic=semantic

Establece en *semantic* la semántica con la que se evaluarán los contratos.

Los valores disponibles para el modo de evaluación son:

- `ignored`: se omitirán las comprobaciones de contratos, sin añadir comprobaciones ni en tiempo de compilación ni en tiempo de ejecución.
- `observed`: se realizan las comprobaciones de contratos (en tiempo de ejecución) y, si alguna falla, se llama a un manejador que permite acciones como registrar información o emitir advertencias en tiempo de ejecución. Cuando el manejador retorna, la ejecución del código continúa. En tiempo de compilación, se realizan las comprobaciones para las evaluaciones `constexpr`; en este caso se emite un diagnóstico si falla la comprobación.
- `enforce`: se realizan las comprobaciones de contratos y se llama al manejador si alguna falla. Cuando el manejador retorna, se termina la ejecución del código, impidiendo que continúe más allá del caso fallido. En tiempo de compilación, las comprobaciones se aplican a `constexpr` y, si alguna falla, el programa está mal formado; se emitirá un error.
- `quick_enforce`: se realizan las comprobaciones de contratos (en tiempo de ejecución) y, si alguna falla, la ejecución termina inmediatamente (sin llamar a ningún manejador). En tiempo de compilación no hay diferencia de comportamiento entre esta opción y el caso `enforce`, puesto que no se invoca ningún manejador en tiempo de compilación.

<!-- @opindex fcontracts-conservative-ipa
@opindex fno-contracts-conservative-ipa
-->

### -fcontracts-conservative-ipa

Impide que el análisis interprocedimental actúe cuando el cuerpo de una función inline es visible en una determinada unidad de traducción (TU). Esto contempla el caso en que se permite que las condiciones de evaluación de contratos difieran entre unidades de traducción, lo que significa que tales acciones serían potencialmente incorrectas.

<!-- @opindex fcontract-checks-outlined
@opindex fno-contract-checks-outlined
-->

### -fcontract-checks-outlined

De manera predeterminada, las comprobaciones de contratos correspondientes a las condiciones `pre` y `post` se expanden en línea dentro de los cuerpos de las funciones. Esta opción hace que, en su lugar, se cree una pequeña función (que contiene las comprobaciones) a la que se llama en la posición pertinente. Esto permite aplicar criterios diferentes a la compilación de las comprobaciones y a la del resto del cuerpo de la función.

<!-- @opindex fcontract-disable-optimized-checks
@opindex fno-contract-disable-optimized-checks
-->

### -fcontract-disable-optimized-checks

Cuando las comprobaciones de las condiciones `pre` y `post` se extraen a funciones separadas (utilizando `-fcontract-checks-outlined`), esta opción desactiva los pasos de optimización para dichas funciones, lo que puede evitar la omisión no deseada de pasos de comprobación.

<!-- @opindex fcontracts-client-check -->

### -fcontracts-client-check=mode

Esta opción habilita la inserción de comprobaciones en los puntos de llamada (comprobación en el lado del llamador).

El valor de *mode* determina qué comprobaciones de contratos se realizan:

- `none`: ninguna comprobación en el lado del llamador/cliente (valor predeterminado).
- `pre`: las precondiciones se comprueban en el lado del llamador/cliente.
- `all`: tanto las precondiciones como las poscondiciones se comprueban en el lado del llamador/cliente.

<!-- @opindex fcontracts-definition-check -->

### -fcontracts-definition-check=mode

Esta opción introduce la posibilidad de desactivar las comprobaciones en el lado de la función llamada/de la definición, que de otro modo están habilitadas de manera predeterminada cuando la característica de contratos está activa.

La variable *mode* tiene los valores `on` y `off`.

<!-- @opindex fcoroutines
@opindex fno-coroutines
-->

### -fcoroutines

Habilita la compatibilidad con la extensión de corrutinas de C++. Con `-std=c++20` y posteriores, las corrutinas forman parte del estándar del lenguaje, por lo que `-fcoroutines` está habilitada de manera predeterminada.

<!-- @opindex fdiagnostics-all-candidates
@opindex fno-diagnostics-all-candidates
-->

### -fdiagnostics-all-candidates

Permite que el frontal de C++ indique todos los candidatos cuando falla la resolución de sobrecargas, incluso cuando se selecciona una función eliminada.

### -fdump-lang-
### -fdump-lang-switch
### -fdump-lang-switch-options
### -fdump-lang-switch-options=filename

Controla el volcado de información específica de C++. Las partes *options* y *filename* se comportan como se describe en la opción `-fdump-tree`. Se aceptan los siguientes valores de *switch*:

<!-- @table @samp -->

#### all

Habilita todos los siguientes.

<!-- @opindex fdump-lang-class -->

#### class

Vuelca información de la jerarquía de clases. Se emite información de las tablas virtuales a menos que se especifique `slim`.

<!-- @opindex fdump-lang-module -->

#### module

Vuelca información de módulos. Las opciones `lineno` (ubicaciones), `graph` (alcanzabilidad), `blocks` (agrupaciones), `uid` (serialización), `alias` (fusionable), `asmname` (Elrond), `eh` (mapeador) y `vops` (macros) pueden proporcionar información adicional.

<!-- @opindex fdump-lang-raw -->

#### raw

Vuelca los datos brutos del árbol interno.

<!-- @opindex fdump-lang-tinst -->

#### tinst

Vuelca la secuencia de instanciaciones de plantillas, con sangrado para mostrar la profundidad de recursión. La opción `lineno` añade la ubicación en el código fuente donde se desencadenó la instanciación, y la opción `details` vuelca también las sustituciones previas a la instanciación, como las realizadas durante la deducción de argumentos de plantilla.

Las líneas del volcado `.tinst` comienzan con `I` para una instanciación, `S` para otra sustitución y `R[IS]` para el contexto reabierto de una instanciación diferida.

<!-- @end table
@opindex fno-elide-constructors
@opindex felide-constructors
-->

### -fno-elide-constructors

El estándar C++ permite que una implementación omita la creación de un objeto temporal que solo se utiliza para inicializar otro objeto del mismo tipo. Especificar esta opción desactiva esa optimización y obliga a G++ a llamar al constructor de copia en todos los casos. Esta opción también hace que G++ llame a las funciones miembro triviales que, de otro modo, se expandirían en línea.

En C++17, el compilador está obligado a omitir estos objetos temporales, pero esta opción sigue afectando a las funciones miembro triviales.

<!-- @opindex fno-enforce-eh-specs
@opindex fenforce-eh-specs
-->

### -fno-enforce-eh-specs

No genera código para comprobar en tiempo de ejecución el incumplimiento de las especificaciones de excepciones. Esta opción infringe el estándar C++, pero puede resultar útil para reducir el tamaño del código en compilaciones de producción, de forma muy similar a definir `NDEBUG`. Esto no autoriza al código del usuario a lanzar excepciones que incumplan las especificaciones de excepciones; el compilador sigue optimizando basándose en dichas especificaciones, de modo que lanzar una excepción inesperada da lugar a un comportamiento indefinido en tiempo de ejecución.

<!-- @opindex fextern-tls-init
@opindex fno-extern-tls-init
-->

### -fextern-tls-init
### -fno-extern-tls-init

Los estándares C++11 y OpenMP permiten que las variables `thread_local` y `threadprivate` tengan inicialización dinámica (en tiempo de ejecución). Para admitir esto, todo uso de una variable de este tipo pasa por una función envolvente que realiza cualquier inicialización necesaria. Cuando el uso y la definición de la variable se encuentran en la misma unidad de traducción, este coste adicional puede eliminarse mediante optimización, pero cuando el uso tiene lugar en una unidad de traducción diferente existe un coste adicional considerable, incluso si la variable no necesita realmente inicialización dinámica. Si el programador puede tener la certeza de que ningún uso de la variable en una unidad de traducción (TU) distinta de aquella que la define necesita desencadenar una inicialización dinámica (bien porque la variable se inicializa estáticamente, bien porque un uso de la variable en la TU que la define se ejecutará antes de cualquier uso en otra TU), puede evitar este coste adicional mediante la opción `-fno-extern-tls-init`.

En los objetivos que admiten alias de símbolos, el valor predeterminado es `-fextern-tls-init`. En los objetivos que no admiten alias de símbolos, el valor predeterminado es `-fno-extern-tls-init`.

<!-- @opindex ffold-simple-inlines
@opindex fno-fold-simple-inlines
-->

### -ffold-simple-inlines
### -fno-fold-simple-inlines

Permite que el frontal de C++ simplifique (*fold*) las llamadas a `std::move`, `std::forward`, `std::addressof`, `std::to_underlying` y `std::as_const`. A diferencia de la expansión en línea, esto significa que no se generará información de depuración para dichas llamadas. Como rara vez resulta interesante depurar estas funciones, este indicador está habilitado de manera predeterminada a menos que esté activa la opción `-fno-inline`.

<!-- @opindex fno-gnu-keywords
@opindex fgnu-keywords
-->

### -fno-gnu-keywords

No reconoce `typeof` como palabra clave, de modo que el código puede utilizar esta palabra como identificador. Se puede utilizar en su lugar la palabra clave `__typeof__`. Esta opción está implícita en los dialectos estrictos de ISO C++: `-ansi`, `-std=c++98`, `-std=c++11`, etc.

<!-- @opindex fno-immediate-escalation
@opindex fimmediate-escalation
-->

### -fno-immediate-escalation

No habilita la escalada de funciones inmediatas, mediante la cual ciertas funciones pueden promoverse a `consteval`, tal como se especifica en P2564R3. Por ejemplo:

~~~cpp
consteval int id(int i) { return i; }

constexpr int f(auto t)
{
  return t + id(t); // id causes f<int> to be promoted to consteval
}

void g(int i)
{
  f (3);
}
~~~

Este código compila en C++20: `f` es una función susceptible de escalada inmediata (debido a `auto` es una plantilla de función y está declarada `constexpr`) y `id(t)` es una expresión de escalada inmediata, por lo que `f` se promueve a `consteval`. En consecuencia, la llamada a `id(t)` se encuentra en un contexto inmediato, por lo que no tiene que producir una constante (ese es el mecanismo que permite la composición de funciones consteval). Sin embargo, con `-fno-immediate-escalation`, `f` no se promueve a `consteval` y, como la llamada a la función consteval `id(t)` no es una expresión constante, el compilador rechaza el código.

Esta opción está activada de manera predeterminada; solo tiene efecto en el modo C++20 o posterior.

<!-- @opindex fimplicit-constexpr
@opindex fno-implicit-constexpr
-->

### -fimplicit-constexpr

Hace que las funciones inline sean implícitamente constexpr, si satisfacen los requisitos de una función constexpr. Esta opción puede utilizarse en el modo C++14 o posterior. Esto puede dar lugar a que la inicialización pase de dinámica a estática, así como a otras optimizaciones.

<!-- @opindex fno-implicit-templates
@opindex fimplicit-templates
-->

### -fno-implicit-templates

Nunca emite código para las plantillas no inline que se instancian implícitamente (es decir, mediante su uso); solo emite código para las instanciaciones explícitas. Si se utiliza esta opción, se debe procurar estructurar el código de modo que incluya todas las instanciaciones explícitas necesarias para evitar obtener símbolos indefinidos en tiempo de enlace. Véase «Template Instantiation» en el [manual original](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/) para más información.

<!-- @xref{Template Instantiation}
@opindex fno-implicit-inline-templates
@opindex fimplicit-inline-templates
-->

### -fno-implicit-inline-templates

Tampoco emite código para las instanciaciones implícitas de plantillas inline. El comportamiento predeterminado es tratar las funciones inline de manera diferente, de modo que las compilaciones con y sin optimización necesiten el mismo conjunto de instanciaciones explícitas.

<!-- @opindex fno-implement-inlines
@opindex fimplement-inlines
-->

### -fno-implement-inlines

Para ahorrar espacio, no emite copias fuera de línea de las funciones inline controladas por `#pragma implementation`. Esto provoca errores del enlazador si estas funciones no se expanden en línea en todos los lugares donde se las llama.

<!-- @opindex fmodules
@opindex fno-modules
-->

### -fmodules
### -fno-modules

Habilita la compatibilidad con los módulos de C++20 (véase «C++ Modules» en el [manual original](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/C_002b_002b-Modules.html)). Por lo general no es necesario indicar `-fno-modules`, puesto que ese es el comportamiento predeterminado. Aunque se trata de una característica de C++20, actualmente no se habilita implícitamente al seleccionar esa versión del estándar.

<!-- @pxref{C++ Modules}
@opindex fmodule-header
-->

### -fmodule-header
### -fmodule-header=user
### -fmodule-header=system

Compila un archivo de cabecera para crear una unidad de cabecera importable.

<!-- @opindex fmodule-implicit-inline
@opindex fno-module-implicit-inline
-->

### -fmodule-implicit-inline

Las funciones miembro definidas dentro de las definiciones de sus clases no son implícitamente inline en el código modular. Esto difiere del comportamiento tradicional de C++, por buenas razones. Sin embargo, puede ocasionar dificultades al portar código. Esta opción hace que dichas definiciones de funciones sean implícitamente inline. No obstante, genera una incompatibilidad de ABI, por lo que debe utilizarla en todas partes o en ninguna. (Dichas definiciones fuera de un módulo con nombre siguen siendo implícitamente inline, en cualquier caso).

<!-- @opindex fno-module-lazy
@opindex fmodule-lazy
-->

### -fno-module-lazy

Desactiva la importación diferida de módulos y la creación diferida del mapeador de módulos.

<!-- @vindex CXX_MODULE_MAPPER @r{environment variable}
@opindex fmodule-mapper
-->

### -fmodule-mapper

Formas admitidas:

- `-fmodule-mapper=[hostname]:port[?ident]`
- `-fmodule-mapper=|program[?ident] args...`
- `-fmodule-mapper==socket[?ident]`
- `-fmodule-mapper=<>[inout][?ident]`
- `-fmodule-mapper=<in>out[?ident]`
- `-fmodule-mapper=file[?ident]`

Un oráculo al que consultar las correspondencias entre nombres de módulos y nombres de archivo. Si no se especifica, se utiliza la variable de entorno `CXX_MODULE_MAPPER` y, si esta no está definida, se proporciona un mecanismo predeterminado dentro del propio proceso.

<!-- @opindex fmodule-only -->

### -fmodule-only

Emite únicamente la interfaz de módulo compilada (*Compiled Module Interface*), impidiendo la generación de cualquier archivo objeto.

<!-- @opindex fms-extensions
@opindex fno-ms-extensions
-->

### -fms-extensions

Desactiva las advertencias de Wpedantic relativas a construcciones utilizadas en MFC, como el tipo int implícito y la obtención de un puntero a una función miembro mediante sintaxis no estándar.

<!-- @opindex fnew-inheriting-ctors
@opindex fno-new-inheriting-ctors
-->

### -fnew-inheriting-ctors

Habilita el ajuste P0136 a la semántica de la herencia de constructores de C++11. Forma parte de C++17, pero también se considera un informe de defecto (*Defect Report*) relativo a C++11 y C++14. Este indicador está habilitado de manera predeterminada a menos que se especifique `-fabi-version=10` o un valor inferior.

<!-- @opindex fnew-ttp-matching
@opindex fno-new-ttp-matching
-->

### -fnew-ttp-matching

Habilita la resolución P0522 de la cuestión 150 del núcleo del lenguaje (*Core issue 150*), relativa a los parámetros de plantilla que son a su vez plantillas y a los argumentos predeterminados: esto permite utilizar una plantilla con argumentos de plantilla predeterminados como argumento para un parámetro de plantilla de tipo plantilla con menos parámetros de plantilla. Este indicador está habilitado de manera predeterminada para `-std=c++17`.

<!-- @opindex fno-nonansi-builtins
@opindex fnonansi-builtins
-->

### -fno-nonansi-builtins

Desactiva las declaraciones incorporadas de funciones que no exige ANSI/ISO C. Entre ellas se incluyen `ffs`, `alloca`, `_exit`, `index`, `bzero`, `conjf` y otras funciones relacionadas.

<!-- @opindex fnothrow-opt
@opindex fno-nothrow-opt
-->

### -fnothrow-opt

Trata una especificación de excepciones `throw()` como si fuera una especificación `noexcept` para reducir o eliminar el coste adicional en tamaño de código respecto a una función sin especificación de excepciones. Si la función tiene variables locales de tipos con destructores no triviales, la especificación de excepciones hace que la función sea realmente más pequeña, porque las operaciones de limpieza asociadas al tratamiento de excepciones (EH) para esas variables pueden eliminarse mediante optimización. El efecto semántico es que una excepción que sale de una función con tal especificación de excepciones da lugar a una llamada a `terminate` en lugar de a `unexpected`.

<!-- @opindex fno-operator-names
@opindex foperator-names
-->

### -fno-operator-names

No trata como palabras clave sinónimas de operadores los nombres de operador `and`, `bitand`, `bitor`, `compl`, `not`, `or` y `xor`.

<!-- @opindex fno-optional-diags
@opindex foptional-diags
-->

### -fno-optional-diags

Desactiva los diagnósticos que, según el estándar, un compilador no está obligado a emitir. Actualmente, el único diagnóstico de este tipo que emite G++ es el relativo a un nombre que tiene varios significados dentro de una clase.

<!-- @opindex fno-pretty-templates
@opindex fpretty-templates
-->

### -fno-pretty-templates

Cuando un mensaje de error hace referencia a una especialización de una plantilla de función, el compilador normalmente imprime la signatura de la plantilla seguida de los argumentos de plantilla y de cualquier typedef o nombre de tipo presente en la signatura (por ejemplo, `void f(T) [with T = int]` en lugar de `void f(int)`), de modo que quede claro qué plantilla está implicada. Cuando un mensaje de error hace referencia a una especialización de una plantilla de clase, el compilador omite los argumentos de plantilla que coinciden con los argumentos de plantilla predeterminados de esa plantilla. Si alguno de estos comportamientos dificulta la comprensión del mensaje de error en vez de facilitarla, puede utilizar `-fno-pretty-templates` para desactivarlos.

<!-- @opindex frange-for-ext-temps
@opindex fno-range-for-ext-temps
-->

### -frange-for-ext-temps

Habilita la prolongación del tiempo de vida de los objetos temporales de los bucles for basados en rangos de C++. Con `-std=c++23` y posteriores, esto forma parte del estándar del lenguaje, por lo que, de manera predeterminada, el tiempo de vida de los objetos temporales se prolonga hasta el final del bucle. Esta opción permite habilitar ese comportamiento también en versiones anteriores del estándar.

<!-- @opindex freflection -->

### -freflection

Habilita la reflexión (*Reflection*) experimental de C++26.

<!-- @opindex fno-rtti
@opindex frtti
-->

### -fno-rtti

Desactiva la generación de información sobre cada clase con funciones virtuales para su uso por las características de identificación de tipos en tiempo de ejecución de C++ (`dynamic_cast` y `typeid`). Si no utiliza esas partes del lenguaje, puede ahorrar algo de espacio utilizando este indicador. Debe tenerse en cuenta que el tratamiento de excepciones utiliza la misma información, pero G++ la genera según sea necesario. El operador `dynamic_cast` puede seguir utilizándose para conversiones que no requieren información de tipos en tiempo de ejecución, es decir, conversiones a `void *` o a clases base no ambiguas.

Mezclar código compilado con `-frtti` y código compilado con `-fno-rtti` puede no funcionar. Por ejemplo, los programas pueden no enlazarse si una clase compilada con `-fno-rtti` se utiliza como base de una clase compilada con `-frtti`.

<!-- @opindex fsized-deallocation
@opindex fno-sized-deallocation
-->

### -fsized-deallocation

Habilita las declaraciones globales incorporadas

~~~cpp
void operator delete (void *, std::size_t) noexcept;
void operator delete[] (void *, std::size_t) noexcept;
~~~

tal como se introdujeron en C++14. Esto resulta útil para funciones de desasignación de reemplazo definidas por el usuario que, por ejemplo, utilizan el tamaño del objeto para acelerar la desasignación. Está habilitada de manera predeterminada con `-std=c++14` y posteriores. El indicador `-Wsized-deallocation` advierte de los lugares en los que podría convenir añadir una definición.

<!-- @opindex fstrict-enums
@opindex fno-strict-enums
-->

### -fstrict-enums

Permite al compilador optimizar suponiendo que un valor de tipo enumerado solo puede ser uno de los valores de la enumeración (tal como se definen en el estándar C++; básicamente, un valor que puede representarse con el número mínimo de bits necesarios para representar todos los enumeradores). Esta suposición puede no ser válida si el programa utiliza una conversión explícita para convertir un valor entero arbitrario al tipo enumerado. Esta opción no tiene efecto para un tipo enumerado con un tipo subyacente fijo.

<!-- @opindex fstrong-eval-order
@opindex fno-strong-eval-order
-->

### -fstrong-eval-order
### -fstrong-eval-order=kind

Evalúa las expresiones de acceso a miembros, indexación de arrays y desplazamiento de izquierda a derecha, y evalúa las asignaciones de derecha a izquierda, tal como se adoptó para C++17. `-fstrong-eval-order` equivale a `-fstrong-eval-order=all` y está habilitada de manera predeterminada con `-std=c++17` o posterior.

`-fstrong-eval-order=some` habilita únicamente la ordenación de las expresiones de acceso a miembros y desplazamiento, y es el comportamiento predeterminado para los dialectos de C++ anteriores a C++17.

`-fstrong-eval-order=none` equivale a `-fno-strong-eval-order`.

<!-- @opindex ftemplate-backtrace-limit -->

### -ftemplate-backtrace-limit=n

Establece en *n* el número máximo de notas de instanciación de plantillas para una sola advertencia o error. El valor predeterminado es 10.

<!-- @opindex ftemplate-depth -->

### -ftemplate-depth=n

Establece en *n* la profundidad máxima de instanciación de las plantillas de clase. Es necesario un límite de profundidad de instanciación de plantillas para detectar recursiones interminables durante la instanciación de plantillas de clase. Los programas conformes a ANSI/ISO C++ no deben depender de una profundidad máxima superior a 17 (modificada a 1024 en C++11). El valor predeterminado es 900, puesto que en algunas situaciones el compilador puede agotar el espacio de pila antes de alcanzar 1024.

<!-- @opindex fno-threadsafe-statics
@opindex fthreadsafe-statics
-->

### -fno-threadsafe-statics

No emite el código adicional necesario para utilizar las rutinas especificadas en la ABI de C++ para la inicialización de variables estáticas locales de forma segura entre hilos. Se puede utilizar esta opción para reducir ligeramente el tamaño del código cuando este no necesita ser seguro entre hilos.

<!-- @opindex fuse-cxa-atexit
@opindex fno-use-cxa-atexit
-->

### -fuse-cxa-atexit

Registra los destructores de objetos con duración de almacenamiento estática mediante la función `__cxa_atexit` en lugar de la función `atexit`. Esta opción es necesaria para un tratamiento de los destructores estáticos plenamente conforme al estándar, pero solo funciona si su biblioteca C admite `__cxa_atexit`.

<!-- @opindex fno-use-cxa-get-exception-ptr
@opindex fuse-cxa-get-exception-ptr
-->

### -fno-use-cxa-get-exception-ptr

No utiliza la rutina de tiempo de ejecución `__cxa_get_exception_ptr`. Esto hace que `std::uncaught_exception` funcione incorrectamente, pero resulta necesario si la rutina de tiempo de ejecución no está disponible.

<!-- @opindex fvisibility-inlines-hidden
@opindex fno-visibility-inlines-hidden
-->

### -fvisibility-inlines-hidden

Esta opción declara que el usuario no intenta comparar punteros a funciones o métodos inline cuando las direcciones de las dos funciones se obtienen en objetos compartidos diferentes.

El efecto de esto es que GCC puede, en la práctica, marcar los métodos inline con `__attribute__ ((visibility ("hidden")))` para que no aparezcan en la tabla de exportación de un objeto compartido dinámico (DSO) y no requieran una indirección a través de la PLT cuando se utilicen dentro del DSO. Habilitar esta opción puede tener un efecto muy considerable sobre los tiempos de carga y enlace de un DSO, puesto que reduce enormemente el tamaño de la tabla de exportación dinámica cuando la biblioteca hace un uso intensivo de plantillas.

El comportamiento de esta opción no es exactamente el mismo que el de marcar directamente los métodos como ocultos, porque no afecta a las variables estáticas locales de la función ni hace que el compilador deduzca que la función está definida en un único objeto compartido.

Se puede especificar explícitamente la visibilidad de un método para anular el efecto de la opción sobre ese método. Por ejemplo, si se desea comparar punteros a un método inline concreto, puede marcarlo con visibilidad predeterminada. Marcar explícitamente la visibilidad de la clase que lo contiene no tiene efecto.

Los métodos inline instanciados explícitamente no se ven afectados por esta opción, puesto que su vinculación podría atravesar los límites de una biblioteca compartida. Véase «Template Instantiation» en el [manual original](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Template-Instantiation.html).

<!-- @xref{Template Instantiation}.
@opindex fvisibility-ms-compat
@opindex fno-visibility-ms-compat
-->

### -fvisibility-ms-compat

Este indicador intenta utilizar los ajustes de visibilidad para hacer compatible el modelo de vinculación de C++ de GCC con el de Microsoft Visual Studio.

El indicador introduce los siguientes cambios en el modelo de vinculación de GCC:

1. Establece la visibilidad predeterminada en `hidden`, como `-fvisibility=hidden`.
2. Los tipos, pero no sus miembros, no se ocultan de manera predeterminada.
3. Se flexibiliza la regla de definición única (ODR) para los tipos sin especificaciones explícitas de visibilidad que se definen en más de un objeto compartido: esas declaraciones se permiten si están permitidas cuando no se utiliza esta opción.

En código nuevo, es preferible utilizar `-fvisibility=hidden` y exportar aquellas clases que deban ser visibles externamente. Por desgracia, es posible que el código dependa, quizá accidentalmente, del comportamiento de Visual Studio.

Entre las consecuencias de estos cambios se encuentran que los miembros de datos estáticos del mismo tipo y con el mismo nombre, pero definidos en objetos compartidos diferentes, son distintos, de modo que cambiar uno no modifica el otro; y que los punteros a miembros de función definidos en objetos compartidos diferentes pueden no resultar iguales al compararlos. Cuando se especifica este indicador, definir de manera diferente tipos con el mismo nombre constituye una infracción de la ODR.

<!-- @opindex fno-weak
@opindex fweak
-->

### -fno-weak

No utiliza el soporte de símbolos débiles, aunque lo proporcione el enlazador. De manera predeterminada, G++ utiliza símbolos débiles si están disponibles. Esta opción existe únicamente para realizar pruebas y no debería ser utilizada por los usuarios finales; produce código de inferior calidad y no tiene ventajas. Esta opción puede eliminarse en una futura versión de G++.

<!-- @opindex fext-numeric-literals
@opindex fno-ext-numeric-literals
-->

### -fext-numeric-literals (solo C++ y Objective-C++)

Acepta como extensiones GNU los sufijos de literales numéricos imaginarios, de punto fijo o definidos por la máquina. Cuando esta opción está desactivada, estos sufijos se tratan como sufijos de literales numéricos definidos por el usuario de C++11.

Está habilitada de manera predeterminada para todos los dialectos anteriores a C++11 y todos los dialectos GNU: `-std=c++98`, `-std=gnu++98`, `-std=gnu++11`, `-std=gnu++14`. Está desactivada de manera predeterminada para ISO C++11 y posteriores (`-std=c++11`, ...).

<!-- @opindex nostdinc++ -->

### -nostdinc++

No busca archivos de cabecera en los directorios estándar específicos de C++, pero sigue buscando en los demás directorios estándar. (Esta opción se utiliza al construir la biblioteca C++).

<!-- @opindex flang-info-include-translate
@opindex fno-lang-info-include-translate
@opindex flang-info-include-translate-not
@opindex fno-lang-info-include-translate-not
-->

### -flang-info-include-translate
### -flang-info-include-translate-not
### -flang-info-include-translate=header

Informa de los eventos de traducción de inclusiones. La primera opción indica las traducciones de inclusiones aceptadas; la segunda indica las rechazadas. La forma con *header* informa de las traducciones de inclusiones relacionadas con esa cabecera concreta. Si *header* tiene la forma `"user"` o `<system>`, se resolverá a una cabecera concreta de usuario o del sistema utilizando la ruta de búsqueda de inclusiones.

<!-- @opindex flang-info-module-cmi
@opindex fno-lang-info-module-cmi
-->

### -flang-info-module-cmi
### -flang-info-module-cmi=module

Informa de los nombres de ruta de las interfaces de módulo compiladas (CMI). La primera opción indica todos los nombres de ruta de CMI leídos. La forma con *module* indica la lectura de la CMI de un módulo concreto. *module* puede ser un módulo con nombre o una unidad de cabecera (esta última se indica mediante un nombre de ruta que contiene separadores de directorio o que está delimitado por `<>` o `""`).

<!-- @opindex stdlib -->

### -stdlib=libstdc++,libc++

Cuando G++ está configurado para admitir esta opción, permite especificar bibliotecas de ejecución alternativas de C++. Hay dos opciones disponibles: `libstdc++` (la biblioteca de ejecución de C++ nativa de G++, que es la predeterminada) y `libc++`, que es la biblioteca de ejecución de C++ instalada en algunos sistemas operativos (por ejemplo, las versiones de Darwin a partir de Darwin11). La opción hace que G++ utilice las cabeceras de la biblioteca especificada y emita `-lstdc++` o `-lc++`, respectivamente, cuando se necesita una biblioteca de ejecución de C++ para el enlace.

<!-- @end table -->

Además, las siguientes opciones de advertencia solo tienen significado para programas C++:

<!-- @table @gcctabopt
@opindex Wabi-tag
@opindex Wno-abi-tag
-->

### -Wabi-tag (solo C++ y Objective-C++)

Advierte cuando se utiliza un tipo con una etiqueta ABI en un contexto que no tiene esa etiqueta ABI. Véase «C++ Attributes» en el [manual original](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/C_002b_002b-Attributes.html) para más información sobre las etiquetas ABI.

<!-- @ref{C++ Attributes}
@opindex Wabbreviated-auto-in-template-arg
@opindex Wno-abbreviated-auto-in-template-arg
-->

### -Wno-abbreviated-auto-in-template-arg

Desactiva el error relativo a un tipo marcador de posición `auto` utilizado dentro de una lista de argumentos de plantilla para declarar una plantilla de función abreviada de C++20, por ejemplo:

~~~cpp
void f(S<auto>);
~~~

Esta característica se propuso en la especificación técnica de conceptos (Concepts TS), pero no se adoptó en C++20; en el estándar, un marcador de posición en una declaración de parámetro debe aparecer como especificador de declaración (*decl-specifier*). También puede reducirse el error a una advertencia mediante `-fpermissive` o `-Wno-error=abbreviated-auto-in-template-arg`.

<!-- @opindex Wcomma-subscript
@opindex Wno-comma-subscript
-->

### -Wcomma-subscript (solo C++ y Objective-C++)

Advierte sobre el uso de una expresión de coma dentro de una expresión de subíndice. Este uso quedó obsoleto en C++20 y se eliminará en C++23. Sin embargo, una expresión de coma rodeada por `( )` no está obsoleta. Ejemplo:

~~~cpp
void f(int *a, int b, int c) {
    a[b,c];     // deprecated in C++20, invalid in C++23
    a[(b,c)];   // OK
}
~~~

En C++23 es válido tener expresiones separadas por comas en un subíndice cuando se encuentra un operador de subíndice sobrecargado que admite el número y los tipos de argumentos adecuados. Para el código que no es válido en C++23, pero que era válido, aunque obsoleto, en C++20, G++ aceptará la sintaxis anteriormente válida con una advertencia pedante que puede desactivarse mediante `-Wno-comma-subscript`.

Está habilitada de manera predeterminada con `-std=c++20`, salvo si se especifica `-Wno-deprecated`, y a partir de `-std=c++23` independientemente de `-Wno-deprecated`. Antes de `-std=c++20`, se habilita mediante la especificación explícita de `-Wdeprecated`.

Esta advertencia se convierte en un error mediante `-pedantic-errors` en modo C++23 o posterior.

<!-- @opindex Wctad-maybe-unsupported
@opindex Wno-ctad-maybe-unsupported
-->

### -Wctad-maybe-unsupported (solo C++ y Objective-C++)

Advierte cuando se realiza la deducción de argumentos de plantillas de clase (CTAD) sobre un tipo que no tiene guías de deducción escritas explícitamente. Esta advertencia señala los casos en que CTAD ha tenido éxito únicamente porque el compilador ha sintetizado las guías de deducción implícitas, lo que podría no coincidir con la intención del programador. Algunas guías de estilo permiten CTAD solo en los tipos que se acogen expresamente a ella (*opt-in*); es decir, en los tipos diseñados para admitir CTAD. Esta advertencia puede suprimirse mediante el siguiente patrón:

~~~cpp
struct allow_ctad_t; // any name works
template <typename T> struct S {
  S(T) { }
};
// Guide with incomplete parameter type will never be considered.
S(allow_ctad_t) -> S<void>;
~~~

<!-- @opindex Wctor-dtor-privacy
@opindex Wno-ctor-dtor-privacy
-->

### -Wctor-dtor-privacy (solo C++ y Objective-C++)

Advierte cuando una clase parece inutilizable porque todos sus constructores o destructores son privados y no tiene amigos ni funciones miembro estáticas públicas. También advierte si no hay métodos no privados y existe al menos una función miembro privada que no es un constructor ni un destructor.

<!-- @opindex Wdangling-reference
@opindex Wno-dangling-reference
-->

### -Wdangling-reference (solo C++ y Objective-C++)

Advierte cuando una referencia está vinculada a un objeto temporal cuyo tiempo de vida ha terminado. Por ejemplo:

~~~cpp
int n = 1;
const int& r = std::max(n - 1, n + 1); // r is dangling
~~~

En el ejemplo anterior se crean dos objetos temporales, uno por cada argumento, y se devuelve una referencia a uno de ellos. Sin embargo, ambos objetos temporales se destruyen al final de la expresión completa, por lo que la referencia `r` queda colgante. Esta advertencia también detecta referencias colgantes en las listas de inicialización de miembros:

~~~cpp
const int& f(const int& i) { return i; }
struct S {
  const int &r; // r is dangling
  S() : r(f(10)) { }
};
~~~

También se comprueban las funciones miembro, pero únicamente su argumento objeto:

~~~cpp
struct S {
   const S& self () { return *this; }
};
const S& s = S().self(); // s is dangling
~~~

Ciertas funciones son seguras a este respecto, por ejemplo `std::use_facet`: reciben y devuelven una referencia, pero no devuelven uno de sus argumentos, lo que puede inducir a error a la advertencia. Tales funciones pueden excluirse de la advertencia rodeándolas con una directiva `#pragma`:

~~~cpp
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wdangling-reference"
const T& foo (const T&) { ... }
#pragma GCC diagnostic pop
~~~

La directiva `#pragma` también puede rodear la clase; en ese caso, la advertencia se desactivará para todas las funciones miembro.

`-Wdangling-reference` también advierte sobre código como

~~~cpp
auto p = std::minmax(1, 2);
~~~

donde `std::minmax` devuelve `std::pair<const int&, const int&>`, y ambas referencias quedan colgantes después del final de la expresión completa que contiene la llamada a `std::minmax`.

La advertencia no se emite para clases similares a `std::span`. Consideramos que las clases de la forma:

~~~cpp
template<typename T>
struct Span {
  T* data_;
  std::size len_;
};
~~~

son similares a `std::span`; es decir, la clase no es una unión, tiene un miembro de datos de tipo puntero y un destructor trivial.

La advertencia puede desactivarse mediante el atributo `gnu::no_dangling` (véase «C++ Attributes» en el [manual original](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/C_002b_002b-Attributes.html)).

<!-- @pxref{C++ Attributes} -->

Esta advertencia se habilita mediante `-Wextra`.

<!-- @opindex Wdelete-non-virtual-dtor
@opindex Wno-delete-non-virtual-dtor
-->

### -Wdelete-non-virtual-dtor (solo C++ y Objective-C++)

Advierte cuando se utiliza `delete` para destruir una instancia de una clase que tiene funciones virtuales y un destructor no virtual. No es seguro eliminar una instancia de una clase derivada a través de un puntero a una clase base si esta no tiene un destructor virtual. Esta advertencia se habilita mediante `-Wall`.

<!-- @opindex Wdeprecated-copy
@opindex Wno-deprecated-copy
-->

### -Wdeprecated-copy (solo C++ y Objective-C++)

Advierte de que la declaración implícita de un constructor de copia o un operador de asignación de copia está obsoleta si la clase tiene un constructor de copia o un operador de asignación de copia proporcionado por el usuario, en C++11 y posteriores. Esta advertencia se habilita mediante `-Wextra`.

<!-- @opindex Wdeprecated-copy-dtor
@opindex Wno-deprecated-copy-dtor
-->

### -Wdeprecated-copy-dtor (solo C++ y Objective-C++)

Similar a `-Wdeprecated-copy`, pero también considera obsoleta la declaración si la clase tiene un destructor proporcionado por el usuario.

<!-- @opindex Wdeprecated-enum-enum-conversion
@opindex Wno-deprecated-enum-enum-conversion
-->

### -Wno-deprecated-enum-enum-conversion (solo C++ y Objective-C++)

Desactiva la advertencia relativa al caso en el que las conversiones aritméticas usuales se aplican a operandos de los cuales uno es de tipo enumerado y el otro es de un tipo enumerado diferente. Esta conversión quedó obsoleta en C++20. Por ejemplo:

~~~cpp
enum E1 { e };
enum E2 { f };
int k = f - e;
~~~

`-Wdeprecated-enum-enum-conversion` está habilitada de manera predeterminada con `-std=c++20`. En dialectos anteriores a C++20, esta advertencia puede habilitarse mediante `-Wenum-conversion` o `-Wdeprecated`.

<!-- @opindex Wdeprecated-enum-float-conversion
@opindex Wno-deprecated-enum-float-conversion
-->

### -Wno-deprecated-enum-float-conversion (solo C++ y Objective-C++)

Desactiva la advertencia relativa al caso en el que las conversiones aritméticas usuales se aplican a operandos de los cuales uno es de tipo enumerado y el otro es de tipo de coma flotante. Esta conversión quedó obsoleta en C++20. Por ejemplo:

~~~cpp
enum E1 { e };
enum E2 { f };
bool b = e <= 3.7;
~~~

`-Wdeprecated-enum-float-conversion` está habilitada de manera predeterminada con `-std=c++20`. En dialectos anteriores a C++20, esta advertencia puede habilitarse mediante `-Wenum-conversion` o `-Wdeprecated`.

<!-- @opindex Wdeprecated-literal-operator
@opindex Wno-deprecated-literal-operator
-->

### -Wdeprecated-literal-operator (solo C++ y Objective-C++)

Advierte de que la declaración de un operador de literal definido por el usuario con un espacio antes del sufijo está obsoleta. Esta advertencia está habilitada de manera predeterminada en C++23, o al especificar explícitamente `-Wdeprecated`.

~~~cpp
string operator "" _i18n(const char*, std::size_t); // deprecated
string operator ""_i18n(const char*, std::size_t); // preferred
~~~

<!-- @opindex Wdeprecated-variadic-comma-omission
@opindex Wno-deprecated-variadic-comma-omission
-->

### -Wdeprecated-variadic-comma-omission (solo C++ y Objective-C++)

Advierte de que la omisión de una coma antes de los argumentos variables `...` al final de la lista de parámetros de una función está obsoleta. Esta advertencia está habilitada de manera predeterminada en C++26, o al especificar explícitamente `-Wdeprecated`.

~~~cpp
void f1(int...); // deprecated
void f1(int, ...); // preferred
template <typename ...T>
void f2(T...); // ok
template <typename ...T>
void f3(T......); // deprecated
~~~

<!-- @opindex Welaborated-enum-base
@opindex Wno-elaborated-enum-base
-->

### -Wno-elaborated-enum-base

Para C++11 y posteriores, advierte si se utiliza una base de enumeración adicional (no válida) en un especificador de tipo elaborado (*elaborated-type-specifier*). Es decir, si se utiliza una enumeración con un tipo subyacente dado y sin lista de enumeradores en una declaración que no sea simplemente una declaración independiente de la enumeración. Habilitada de manera predeterminada. Esta advertencia se convierte en un error con `-pedantic-errors`.

<!-- @opindex Winit-list-lifetime
@opindex Wno-init-list-lifetime
-->

### -Wno-init-list-lifetime (solo C++ y Objective-C++)

No advierte sobre usos de `std::initializer_list` que probablemente den lugar a punteros colgantes. Puesto que el array subyacente de un `initializer_list` se trata como un objeto temporal normal de C++, es fácil conservar inadvertidamente un puntero al array más allá del final de su tiempo de vida. Por ejemplo:

- Si una función devuelve un `initializer_list` temporal o una variable local de tipo `initializer_list`, el tiempo de vida del array termina al final de la sentencia return, por lo que el valor devuelto contiene un puntero colgante.
- Si una expresión new crea un `initializer_list`, el array solo vive hasta el final de la expresión completa que lo contiene, por lo que el `initializer_list` situado en el montículo (*heap*) contiene un puntero colgante.
- Cuando se asigna a una variable `initializer_list` una lista de inicialización entre llaves, el array temporal creado para el lado derecho de la asignación solo vive hasta el final de la expresión completa, por lo que en la siguiente sentencia la variable `initializer_list` contiene un puntero colgante.

  ~~~cpp
  // li's initial underlying array lives as long as li
  std::initializer_list<int> li = { 1,2,3 };
  // assignment changes li to point to a temporary array
  li = { 4, 5 };
  // now the temporary is gone and li has a dangling pointer
  int i = li.begin()[0] // undefined behavior
  ~~~

- Cuando un constructor de lista almacena el puntero `begin` del argumento `initializer_list`, esto no prolonga el tiempo de vida del array; por tanto, si se construye una variable de clase a partir de un `initializer_list` temporal, el puntero queda colgante al final de la sentencia de declaración de la variable.

<!-- @opindex Winvalid-constexpr
@opindex Wno-invalid-constexpr
-->

### -Winvalid-constexpr

Advierte cuando una función nunca produce una expresión constante. En C++20 y anteriores, para cada función y plantilla de función `constexpr`, debe existir al menos un conjunto de argumentos de función en al menos una instanciación tal que una invocación de la función o del constructor pueda ser una subexpresión evaluada de una expresión constante del núcleo del lenguaje (*core constant expression*). C++23 eliminó esta restricción, por lo que es posible tener una función o una plantilla de función marcada como `constexpr` para la que ninguna invocación satisfaga los requisitos de una expresión constante del núcleo del lenguaje.

Esta advertencia está habilitada de manera predeterminada como advertencia pedante en C++20 y anteriores. En C++23 puede habilitarse `-Winvalid-constexpr`, en cuyo caso será una advertencia ordinaria. Por ejemplo:

~~~cpp
void f (int& i);
constexpr void
g (int& i)
{
  // Warns by default in C++20, in C++23 only with -Winvalid-constexpr.
  f(i);
}
~~~

<!-- @opindex Winvalid-imported-macros
@opindex Wno-invalid-imported-macros
-->

### -Winvalid-imported-macros

Verifica que todas las definiciones de macros importadas sean válidas al final de la compilación. No está habilitada de manera predeterminada, pues determinarlo requiere procesamiento adicional. Puede ser útil al preparar conjuntos de unidades de cabecera para garantizar la coherencia de las macros.

<!-- @opindex Wliteral-suffix
@opindex Wno-literal-suffix
-->

### -Wno-literal-suffix (solo C++ y Objective-C++)

No advierte cuando un literal de cadena o de carácter va seguido de un sufijo definido por el usuario (*ud-suffix*) que no comienza por un guion bajo. Como extensión conforme al estándar, GCC trata dichos sufijos como elementos léxicos (*tokens*) de preprocesamiento separados para mantener la compatibilidad con código anterior que utiliza macros de formato de `<inttypes.h>`. Por ejemplo:

~~~cpp
#define __STDC_FORMAT_MACROS
#include <inttypes.h>
#include <stdio.h>

int main() {
  int64_t i64 = 123;
  printf("My int64: %" PRId64"\n", i64);
}
~~~

En este caso, `PRId64` se trata como un token de preprocesamiento separado.

Esta opción también controla las advertencias cuando se declara un operador de literal definido por el usuario con un identificador de sufijo de literal que no comienza por un guion bajo. Los identificadores de sufijo de literal que no comienzan por un guion bajo están reservados para una futura normalización.

Estas advertencias están habilitadas de manera predeterminada.

<!-- @opindex Wnarrowing
@opindex Wno-narrowing
-->

### -Wno-narrowing (solo C++ y Objective-C++)

Para C++11 y estándares posteriores, las conversiones con estrechamiento (*narrowing conversions*) se diagnostican de manera predeterminada, tal como exige el estándar. Una conversión con estrechamiento a partir de una constante produce un error, y una conversión con estrechamiento a partir de un valor no constante produce una advertencia, pero `-Wno-narrowing` suprime el diagnóstico. Debe tenerse en cuenta que esto no afecta al significado del código bien formado; las conversiones con estrechamiento siguen considerándose mal formadas en contextos SFINAE.

Con `-Wnarrowing` en C++98, advierte cuando se produce dentro de `{ }` una conversión con estrechamiento prohibida por C++11, por ejemplo:

~~~cpp
int i = { 2.2 }; // error: narrowing from double to int
~~~

Este indicador está incluido en `-Wall` y `-Wc++11-compat`.

<!-- @opindex Wnoexcept
@opindex Wno-noexcept
-->

### -Wnoexcept (solo C++ y Objective-C++)

Advierte cuando una expresión noexcept se evalúa como falsa debido a una llamada a una función que no tiene una especificación de excepciones que indique que no lanza excepciones (es decir, `throw()` o `noexcept`), pero de la que el compilador sabe que nunca lanza una excepción.

<!-- @opindex Wnoexcept-type
@opindex Wno-noexcept-type
-->

### -Wnoexcept-type (solo C++ y Objective-C++)

Advierte si la característica de C++17 que hace que `noexcept` forme parte del tipo de una función cambia el nombre codificado (*mangled name*) de un símbolo respecto a C++14. Habilitada por `-Wabi` y `-Wc++17-compat`.

Como ejemplo:

~~~cpp
template <class T> void f(T t) { t(); };
void g() noexcept;
void h() { f(g); }
~~~

En C++14, `f` llama a `f<void(*)()>`, pero en C++17 llama a `f<void(*)()noexcept>`.

<!-- @opindex Wclass-memaccess
@opindex Wno-class-memaccess
-->

### -Wclass-memaccess (solo C++ y Objective-C++)

Advierte cuando el destino de una llamada a una función de acceso directo a la memoria, como `memset` o `memcpy`, es un objeto de tipo clase, y cuando escribir en dicho objeto podría eludir el constructor o la asignación de copia no triviales o eliminados de la clase, infringir la corrección respecto de const (*const-correctness*) o la encapsulación, o corromper los punteros a tablas virtuales. Modificar la representación de tales objetos puede infringir las invariantes mantenidas por las funciones miembro de la clase. Por ejemplo, la llamada a `memset` que aparece a continuación tiene un comportamiento indefinido porque modifica un objeto de clase no trivial y, por tanto, se diagnostica. La forma segura de inicializar o limpiar el almacenamiento de objetos de tales tipos consiste en utilizar el constructor o el operador de asignación adecuado, si está disponible.

~~~cpp
std::string str = "abc";
memset (&str, 0, sizeof str);
~~~

La opción `-Wclass-memaccess` está habilitada por `-Wall`. Convertir explícitamente el puntero al objeto de clase a `void *` o a un tipo al que la función de acceso directo a la memoria pueda acceder de manera segura suprime la advertencia.

<!-- @opindex Wnon-virtual-dtor
@opindex Wno-non-virtual-dtor
-->

### -Wnon-virtual-dtor (solo C++ y Objective-C++)

Advierte cuando una clase tiene funciones virtuales y un destructor no virtual accesible, ya sea en la propia clase o en una clase base polimórfica accesible; en ese caso, es posible, pero inseguro, destruir mediante delete una instancia de una clase derivada a través de un puntero a la propia clase o a la clase base. Esta advertencia se habilita automáticamente si se especifica `-Weffc++`. Debe preferirse la opción `-Wdelete-non-virtual-dtor` (habilitada por `-Wall`), porque advierte sobre los casos inseguros sin falsos positivos.

<!-- @opindex Wregister
@opindex Wno-register
-->

### -Wregister (solo C++ y Objective-C++)

Advierte sobre los usos del especificador de clase de almacenamiento `register`, excepto cuando forma parte de la extensión GNU [Variables de registro explícitas (original)](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Explicit-Register-Variables.html).
El uso de la palabra clave `register` como especificador de clase de almacenamiento quedó obsoleto en C++11 y se eliminó en C++17.
Habilitada de manera predeterminada con `-std=c++17`.

<!-- @opindex Wreorder
@opindex Wno-reorder
@cindex reordering, warning
@cindex warning for reordering of member initializers
-->

### -Wreorder (solo C++ y Objective-C++)

Advierte cuando el orden de los inicializadores de miembros indicado en el código no coincide con el orden en que deben ejecutarse. Por ejemplo:

~~~cpp
struct A {
  int i;
  int j;
  A(): j (0), i (1) { }
};
~~~

El compilador reordena los inicializadores de los miembros `i` y `j` para ajustarlos al orden de declaración de los miembros, emitiendo una advertencia al respecto. Esta advertencia se habilita mediante `-Wall`.

<!-- @opindex Wpessimizing-move
@opindex Wno-pessimizing-move
-->

### -Wno-pessimizing-move (solo C++ y Objective-C++)

Esta advertencia avisa cuando una llamada a `std::move` impide la elisión de copia. Un caso típico en el que puede producirse la elisión de copia es el retorno desde una función cuyo tipo de retorno es una clase, cuando la expresión devuelta es el nombre de un objeto automático no volátil, no es un parámetro de la función y tiene el mismo tipo que el tipo de retorno de la función.

~~~cpp
struct T {
...
};
T fn()
{
  T t;
  ...
  return std::move (t);
}
~~~

Sin embargo, en este ejemplo la llamada a `std::move` impide la elisión de copia.

Esta advertencia se habilita mediante `-Wall`.

<!-- @opindex Wredundant-move
@opindex Wno-redundant-move
-->

### -Wno-redundant-move (solo C++ y Objective-C++)

Esta advertencia avisa sobre llamadas redundantes a `std::move`; es decir, cuando se habría realizado una operación de movimiento incluso sin la llamada a `std::move`. Esto ocurre porque el compilador está obligado a tratar el objeto como si fuera un valor r (*rvalue*) en determinadas situaciones, como al devolver una variable local, en las que no es aplicable la elisión de copia. Considérese:

~~~cpp
struct T {
...
};
T fn(T t)
{
  ...
  return std::move (t);
}
~~~

Aquí, la llamada a `std::move` es redundante. Dado que G++ implementa la cuestión 1579 del núcleo del lenguaje (*Core Issue 1579*), otro ejemplo es:

~~~cpp
struct T { // convertible to U
...
};
struct U {
...
};
U fn()
{
  T t;
  ...
  return std::move (t);
}
~~~

En este ejemplo, la elisión de copia no es aplicable porque el tipo de la expresión devuelta y el tipo de retorno de la función son diferentes; aun así, G++ trata el valor devuelto como si estuviera designado por un valor r.

Esta advertencia se habilita mediante `-Wextra`.

<!-- @opindex Wrange-loop-construct
@opindex Wno-range-loop-construct
-->

### -Wrange-loop-construct (solo C++ y Objective-C++)

Esta advertencia avisa cuando un bucle for basado en rangos de C++ crea una copia innecesaria. Esto puede ocurrir cuando la declaración del rango no es una referencia, pero probablemente debería serlo. Por ejemplo:

~~~cpp
struct S { char arr[128]; };
void fn () {
  S arr[5];
  for (const auto x : arr) { ... }
}
~~~

No advierte cuando el tipo que se copia es un tipo trivialmente copiable cuyo tamaño es inferior a 64 bytes.

Esta advertencia también avisa cuando una variable de un bucle for basado en rangos se inicializa con un valor de un tipo diferente, lo que da lugar a una copia. Por ejemplo:

~~~cpp
void fn() {
  int arr[10];
  for (const double &x : arr) { ... }
}
~~~

En el ejemplo anterior, en cada iteración del bucle se crea y se destruye un valor temporal de tipo `double`, al que queda vinculada la referencia `const double &`.

Esta advertencia se habilita mediante `-Wall`.

<!-- @opindex Wredundant-tags
@opindex Wno-redundant-tags
-->

### -Wredundant-tags (solo C++ y Objective-C++)

Advierte sobre palabras clave de clase (*class-key*) y de enumeración (*enum-key*) redundantes en las referencias a tipos de clase y tipos enumerados, en contextos en los que la palabra clave puede eliminarse sin causar ambigüedad. Por ejemplo:

~~~cpp
struct foo;
struct foo *p;   // warn that keyword struct can be eliminated
~~~

Por otra parte, en el siguiente ejemplo no se emite ninguna advertencia:

~~~cpp
struct foo;
void foo ();   // "hides" struct foo
void bar (struct foo&);  // no warning, keyword struct is necessary
~~~

<!-- @opindex Wsubobject-linkage
@opindex Wno-subobject-linkage
-->

### -Wno-subobject-linkage (solo C++ y Objective-C++)

No advierte si un tipo de clase tiene una base o un campo cuyo tipo utiliza el espacio de nombres anónimo o depende de un tipo sin vinculación (*linkage*). Si un tipo A depende de un tipo B sin vinculación o con vinculación interna, definir A en varias unidades de traducción constituiría una infracción de la regla de definición única (ODR), porque el significado de B es diferente en cada unidad de traducción. Si A solo aparece en una unidad de traducción, la mejor forma de silenciar la advertencia es darle también vinculación interna, situándolo en un espacio de nombres anónimo. El compilador no emite esta advertencia para los tipos definidos en el archivo .C principal, pues es poco probable que tengan varias definiciones.
`-Wsubobject-linkage` está habilitada de manera predeterminada.

<!-- @opindex Weffc++
@opindex Wno-effc++
-->

### -Weffc++ (solo C++ y Objective-C++)

Advierte sobre las infracciones de las siguientes directrices de estilo de la serie de libros *Effective C++* de Scott Meyers:

- Defina un constructor de copia y un operador de asignación para las clases con memoria asignada dinámicamente.
- Es preferible la inicialización a la asignación en los constructores.
- Hágase que `operator=` devuelva una referencia a `*this`.
- No intente devolver una referencia cuando deba devolver un objeto.
- Distinga entre las formas prefija y posfija de los operadores de incremento y decremento.
- Nunca sobrecargue `&&`, `||` ni `,`.

Esta opción también habilita `-Wnon-virtual-dtor`, que es asimismo una de las recomendaciones de *Effective C++*. No obstante, la comprobación se amplía para advertir también de la ausencia de destructor virtual en clases base accesibles no polimórficas.

Al seleccionar esta opción, debe tenerse en cuenta que las cabeceras de la biblioteca estándar no siguen todas estas directrices; utilícese `grep -v` para filtrar esas advertencias.

<!-- @opindex Wexceptions
@opindex Wno-exceptions
-->

### -Wno-exceptions (solo C++ y Objective-C++)

Desactiva la advertencia relativa al caso en el que un manejador de excepciones queda ocultado por otro manejador, lo que puede poner de manifiesto un orden incorrecto de los manejadores de excepciones.

<!-- @opindex Wsfinae-incomplete
@opindex Wno-sfinae-incomplete
-->

### -Wsfinae-incomplete (solo C++ y Objective-C++)

Advierte sobre una clase que resulta estar incompleta, o una función con tipo de retorno auto que todavía no se ha deducido, en un contexto en el que ello provoca un fallo de sustitución en lugar de un error, cuando posteriormente se define la clase o la función en la misma unidad de traducción. Esto es problemático porque las instanciaciones de plantillas o las comprobaciones de conceptos podrían producir resultados diferentes según tengan lugar por primera vez antes o después de la definición.

Esta advertencia está habilitada de manera predeterminada. `-Wsfinae-incomplete=2` añade una advertencia en el punto del fallo de sustitución, para facilitar la localización de los problemas señalados por el modo predeterminado.

<!-- @opindex Wstrict-null-sentinel
@opindex Wno-strict-null-sentinel
-->

### -Wstrict-null-sentinel (solo C++ y Objective-C++)

Advierte sobre el uso de `NULL` sin conversión explícita de tipo como centinela. Cuando se compila exclusivamente con GCC, este es un centinela válido, dado que `NULL` se define como `__null`. Aunque se trata de una constante de puntero nulo y no de un puntero nulo, está garantizado que tiene el mismo tamaño que un puntero. Sin embargo, este uso no es portable entre diferentes compiladores.

<!-- @opindex Wno-non-c-typedef-for-linkage
@opindex Wnon-c-typedef-for-linkage
-->

### -Wno-non-c-typedef-for-linkage (solo C++ y Objective-C++)

Desactiva la advertencia pedante (*pedwarn*) para las clases sin nombre que tienen un nombre typedef a efectos de vinculación y que contienen miembros específicos de C++, clases base, inicializadores de miembros predeterminados o expresiones lambda, incluidos los presentes en clases miembro anidadas.

~~~cpp
typedef struct {
  int a; // non-static data members are ok
  struct T { int b; }; // member classes too
  enum E { E1, E2, E3 }; // member enumerations as well
  int c = 42; // default member initializers are not ok
  struct U : A { int c; }; // classes with base classes are not ok
  typedef int V; // typedef is not ok
  using W = int; // using declaration is not ok
  decltype([](){}) x; // lambda expressions not ok
} S;
~~~

En todos estos casos, el nombre de etiqueta S debe añadirse después de la palabra clave struct.

<!-- @opindex Wno-non-template-friend
@opindex Wnon-template-friend
-->

### -Wno-non-template-friend (solo C++ y Objective-C++)

Desactiva las advertencias cuando se declaran funciones amigas que no son plantillas dentro de una plantilla. En versiones muy antiguas de GCC, anteriores a la implementación del estándar ISO, declaraciones tales como `friend int foo(int)`, en las que el nombre de la función amiga es un identificador no cualificado (*unqualified-id*), podían interpretarse como una especialización concreta de una plantilla de función; la advertencia existe para diagnosticar problemas de compatibilidad y está habilitada de manera predeterminada.

<!-- @opindex Wold-style-cast
@opindex Wno-old-style-cast
-->

### -Wold-style-cast (solo C++ y Objective-C++)

Advierte si se utiliza una conversión explícita al estilo antiguo (estilo C) a un tipo distinto de void dentro de un programa C++. Las conversiones del nuevo estilo (`dynamic_cast`, `static_cast`, `reinterpret_cast` y `const_cast`) son menos propensas a producir efectos no deseados y mucho más fáciles de localizar mediante búsquedas.

<!-- @opindex Woverloaded-virtual
@opindex Wno-overloaded-virtual
@cindex overloaded virtual function, warning
@cindex warning for overloaded virtual function
-->

### -Woverloaded-virtual (solo C++ y Objective-C++)
### -Woverloaded-virtual=n

Advierte cuando una declaración de función oculta funciones virtuales de una clase base. Por ejemplo, en:

~~~cpp
struct A {
  virtual void f();
};

struct B: public A {
  void f(int); // does not override
};
~~~

la versión de `f` de la clase `A` queda oculta en `B`, y código como:

~~~cpp
B* b;
b->f();
~~~

no compila.

En los casos en que las distintas signaturas no son accidentales, la solución más sencilla es añadir una declaración using a la clase derivada para dejar de ocultar la función de la clase base; por ejemplo, añadir `using A::f;` a `B`.

El sufijo de nivel opcional controla el comportamiento cuando todas las declaraciones de la clase derivada redefinen funciones virtuales de la clase base, aunque no se redefinan todas las funciones de la clase base:

~~~cpp
struct C {
  virtual void f();
  virtual void f(int);
};

struct D: public C {
  void f(int); // does override
}
~~~

Es menos probable que este patrón sea un error; si D solo se utiliza virtualmente, el usuario podría haber decidido que la semántica de la clase base para algunas de las sobrecargas es adecuada.

En el nivel 1, este caso no produce una advertencia; en el nivel 2, sí. `-Woverloaded-virtual` por sí sola selecciona el nivel 2. El nivel 1 está incluido en `-Wall`.

<!-- @opindex Wno-pmf-conversions
@opindex Wpmf-conversions
-->

### -Wno-pmf-conversions (solo C++ y Objective-C++)

Desactiva el diagnóstico de la conversión de un puntero a función miembro vinculado a un objeto en un puntero ordinario.

<!-- @opindex Wsign-promo
@opindex Wno-sign-promo
-->

### -Wsign-promo (solo C++ y Objective-C++)

Advierte cuando la resolución de sobrecargas elige una promoción desde un tipo sin signo o enumerado a un tipo con signo, en lugar de una conversión a un tipo sin signo del mismo tamaño. Las versiones anteriores de G++ intentaban conservar el carácter sin signo, pero el estándar exige el comportamiento actual.

<!-- @opindex Wtemplates
@opindex Wno-templates
-->

### -Wtemplates (solo C++ y Objective-C++)

Advierte cuando se encuentra una declaración de plantilla primaria. Algunas reglas de programación no permiten las plantillas, y esta opción puede utilizarse para hacer cumplir esa regla. La advertencia está inactiva dentro de un archivo de cabecera del sistema, como los de la STL, por lo que se puede seguir utilizando la STL. También se pueden instanciar o especializar plantillas.

<!-- @opindex Wmismatched-new-delete
@opindex Wno-mismatched-new-delete
-->

### -Wmismatched-new-delete (solo C++ y Objective-C++)

Advierte de las incompatibilidades entre las llamadas a `operator new` u `operator delete` y la correspondiente llamada a la función de asignación o desasignación de memoria. Esto incluye las invocaciones de `operator delete` de C++ con punteros devueltos por formas incompatibles de `operator new`, o por otras funciones que asignan objetos para los que `operator delete` no es una función de desasignación adecuada, así como las llamadas a otras funciones de desasignación con punteros devueltos por `operator new` para los que la función de desasignación no es adecuada.

Por ejemplo, la expresión `delete` de la función siguiente se diagnostica porque no corresponde a la forma de array de la expresión `new` que devolvió el puntero utilizado como argumento. De manera similar, también se diagnostica la llamada a `free`.

~~~cpp
void f ()
{
  int *a = new int[n];
  delete a;   // warning: mismatch in array forms of expressions

  char *p = new char[n];
  free (p);   // warning: mismatch between new and free
}
~~~

La opción relacionada `-Wmismatched-dealloc` diagnostica incompatibilidades entre funciones de asignación y desasignación distintas de `operator new` y `operator delete`.

`-Wmismatched-new-delete` está incluida en `-Wall`.

<!-- @opindex Wmismatched-tags
@opindex Wno-mismatched-tags
-->

### -Wmismatched-tags (solo C++ y Objective-C++)

Advierte sobre declaraciones de estructuras, clases y plantillas de clase, y sus especializaciones, con una palabra clave de clase (*class-key*) que no coincide con la definición, o con la primera declaración si no se proporciona una definición.

Por ejemplo, la declaración `struct Object` en la lista de argumentos de `draw` desencadena la advertencia. Para evitarla, elimine la palabra clave de clase redundante `struct` o sustitúyala por `class` para que coincida con su definición.

~~~cpp
class Object {
public:
  virtual ~Object () = 0;
};
void draw (struct Object*);
~~~

No es incorrecto declarar una clase con la palabra clave de clase `struct`, como muestra el ejemplo anterior. La opción `-Wmismatched-tags` pretende ayudar a conseguir un estilo coherente en las declaraciones de clases. En código destinado a ser portable a compiladores basados en Windows, la advertencia ayuda a prevenir referencias sin resolver debidas a la diferencia en la codificación de nombres (*mangling*) de los símbolos declarados con distintas palabras clave de clase. La opción puede utilizarse por sí sola o junto con `-Wredundant-tags`.

<!-- @opindex Wmultiple-inheritance
@opindex Wno-multiple-inheritance
-->

### -Wmultiple-inheritance (solo C++ y Objective-C++)

Advierte cuando se define una clase con varias clases base directas. Algunas reglas de programación no permiten la herencia múltiple, y esta opción puede utilizarse para hacer cumplir esa regla. La advertencia está inactiva dentro de un archivo de cabecera del sistema, como los de la STL, por lo que se puede seguir utilizando la STL. También se pueden definir clases que utilicen indirectamente la herencia múltiple.

<!-- @opindex Wvirtual-inheritance
@opindex Wno-virtual-inheritance
-->

### -Wvirtual-inheritance

Advierte cuando se define una clase con una clase base directa virtual. Algunas reglas de programación no permiten la herencia múltiple, y esta opción puede utilizarse para hacer cumplir esa regla. La advertencia está inactiva dentro de un archivo de cabecera del sistema, como los de la STL, por lo que se puede seguir utilizando la STL. También se pueden definir clases que utilicen indirectamente la herencia virtual.

<!-- @opindex Wvirtual-move-assign
@opindex Wno-virtual-move-assign
-->

### -Wno-virtual-move-assign

Suprime las advertencias sobre la herencia de una clase base virtual con un operador de asignación por movimiento no trivial de C++11. Esto es peligroso porque, si se puede alcanzar la clase base virtual por más de un camino, se efectúal movimiento varias veces, lo que puede hacer que ambos objetos terminen en el estado posterior al movimiento (*moved-from*). Si el operador de asignación por movimiento está escrito de manera que evite mover desde un objeto que ya se encuentra en ese estado, puede desactivarse esta advertencia.

<!-- @opindex Wnamespaces
@opindex Wno-namespaces
-->

### -Wnamespaces

Advierte cuando se abre una definición de espacio de nombres. Algunas reglas de programación no permiten los espacios de nombres, y esta opción puede utilizarse para hacer cumplir esa regla. La advertencia está inactiva dentro de un archivo de cabecera del sistema, como los de la STL, por lo que se puede seguir utilizando la STL. También pueden utilizarse directivas using y nombres cualificados.

<!-- @opindex Wtemplate-body
@opindex Wno-template-body
-->

### -Wno-template-body (solo C++ y Objective-C++)

Desactiva el diagnóstico de errores durante el análisis sintáctico de una plantilla y, en su lugar, emite un error únicamente cuando se instancia la plantilla. Este indicador también puede utilizarse para reducir tales errores a advertencias mediante `Wno-error=` o `-fpermissive`.

<!-- @opindex Wtemplate-id-cdtor
@opindex Wno-template-id-cdtor
-->

### -Wno-template-id-cdtor (solo C++ y Objective-C++)

Desactiva la advertencia sobre el uso de un *simple-template-id* como *declarator-id* de un constructor o destructor, que dejó de ser válido en C++20 mediante el informe de defecto DR 2237. Por ejemplo:

~~~cpp
template<typename T> struct S {
  S<T>(); // should be S();
  ~S<T>();  // should be ~S();
};
~~~

`-Wtemplate-id-cdtor` está habilitada de manera predeterminada con `-std=c++20`; también se habilita mediante `-Wc++20-compat`.

<!-- @opindex Wtemplate-names-tu-local
@opindex Wno-template-names-tu-local
-->

### -Wtemplate-names-tu-local

Advierte cuando el cuerpo de una plantilla oculta una exposición de una entidad local a una unidad de traducción (*translation-unit-local*). En la mayoría de los casos, hacer referencia a una entidad local a una unidad de traducción (como una declaración con vinculación interna) dentro de una entidad que se emite en la interfaz de módulo compilada (CMI) de un módulo constituye un error. Sin embargo, dentro del inicializador de una variable o en el cuerpo de una función no inline, esto no constituye una exposición y no se emite ningún error.

Esto puede hacer que las plantillas de variables o funciones se vuelvan accidentalmente inutilizables si hacen referencia a tal entidad, porque las demás unidades de traducción que importen la plantilla nunca podrán instanciarla. Esta advertencia intenta detectar los casos en los que esto podría ocurrir. La presencia de una instanciación explícita silencia la advertencia.

Este indicador se habilita mediante `-Wextra`.

<!-- @opindex Wexpose-global-module-tu-local
@opindex Wno-expose-global-module-tu-local
-->

### -Wno-expose-global-module-tu-local

La exposición de una entidad local a una unidad de traducción desde una interfaz de módulo no es válida, ya que puede provocar infracciones de la regla de definición única (ODR) que se manifiesten en errores de enlace u otros comportamientos inesperados. Sin embargo, muchas bibliotecas existentes declaran entidades locales a una unidad de traducción (TU-local) en su interfaz, y en algunos casos puede resultar difícil evitar la exposición de esas entidades.

Como extensión, GCC permite la exposición de variables y funciones internas que se declararon en el fragmento de módulo global. Esta advertencia indica cuándo se ha producido una exposición no válida de este tipo y puede silenciarse mediante pragmas de diagnóstico, bien en el lugar de la exposición, bien en el punto de la declaración interna. Esto también se aplica a las declaraciones `export using` que nombran tales entidades.

Cuando se combina con `-Wtemplate-names-tu-local`, GCC también advierte sobre las referencias a entidades TU-local que no constituyen una exposición en los cuerpos de las plantillas. Tales plantillas pueden seguir instanciándose en otras unidades de traducción, pero se aplican los riesgos antes mencionados relativos a la exposición de entidades locales a una unidad de traducción.

Esta advertencia está habilitada de manera predeterminada y se convierte en un error mediante `-pedantic-errors`.

<!-- @opindex Wexternal-tu-local
@opindex Wno-external-tu-local
-->

### -Wno-external-tu-local

Advierte cuando se nombra una entidad local a una unidad de traducción (TU-local) fuera de la unidad de traducción en la que fue declarada. Tales declaraciones se ignorarán durante la búsqueda de nombres. Esto puede ocurrir al realizar una búsqueda dependiente de los argumentos (ADL) desde una plantilla declarada en la misma unidad de traducción que la función interna:

~~~cpp
export module M;
template <typename T> void foo(T t) {
  bar(t);
}
struct S {} s;
static void bar(S) {}  // internal linkage

// instantiating foo(s) from outside this TU can see ::bar,
// but naming it there is ill-formed.
~~~

Esto puede evitarse haciendo que `bar` quede adscrita al módulo global mediante `extern "C++"`.

Esta advertencia está habilitada de manera predeterminada y se convierte en un error mediante `-pedantic-errors`.

<!-- @opindex Wterminate
@opindex Wno-terminate
-->

### -Wno-terminate (solo C++ y Objective-C++)

Desactiva la advertencia sobre una expresión throw que dará lugar inmediatamente a una llamada a `terminate`.

<!-- @opindex Wvexing-parse
@opindex Wno-vexing-parse
-->

### -Wno-vexing-parse (solo C++ y Objective-C++)

Advierte sobre la ambigüedad sintáctica conocida como *most vexing parse*. Advierte de los casos en que una declaración parece una definición de variable, pero el lenguaje C++ exige que se interprete como una declaración de función. Por ejemplo:

~~~cpp
void f(double a) {
  int i();        // extern int i (void);
  int n(int(a));  // extern int n (int);
}
~~~

Otro ejemplo:

~~~cpp
struct S { S(int); };
void f(double a) {
  S x(int(a));   // extern struct S x (int);
  S y(int());    // extern struct S y (int (*) (void));
  S z();         // extern struct S z (void);
}
~~~

La advertencia sugerirá opciones para resolver tal ambigüedad; por ejemplo, puede sugerir eliminar los paréntesis o utilizar llaves en su lugar.

Esta advertencia está habilitada de manera predeterminada.

<!-- @opindex Wno-class-conversion
@opindex Wclass-conversion
-->

### -Wno-class-conversion (solo C++ y Objective-C++)

No advierte cuando una función de conversión convierte un objeto al mismo tipo, a una clase base de ese tipo o a void; nunca se llamará a tal función de conversión.

<!-- @opindex Wvolatile
@opindex Wno-volatile
-->

### -Wvolatile (solo C++ y Objective-C++)

Advierte sobre usos obsoletos del calificador `volatile`. Esto incluye las expresiones posfijas y prefijas `++` y `--` de tipos calificados con `volatile`, el uso del valor de asignaciones simples cuyo operando izquierdo es de un tipo que no es de clase y está calificado con `volatile`, las asignaciones compuestas cuyo operando izquierdo es de un tipo que no es de clase y está calificado con `volatile`, los tipos de retorno de función calificados con `volatile`, los tipos de parámetros calificados con `volatile` y las vinculaciones estructuradas de un tipo calificado con `volatile`. Este uso quedó obsoleto en C++20.

Habilitada de manera predeterminada con `-std=c++20`. Antes de `-std=c++20`, se habilita mediante la especificación explícita de `-Wdeprecated`.

<!-- @opindex Waligned-new
@opindex Wno-aligned-new
-->

### -Waligned-new
### -Waligned-new=[none|global|all]

Advierte sobre una expresión new de un tipo que requiere una alineación mayor que `alignof(std::max_align_t)`, pero que utiliza una función de asignación sin un parámetro de alineación explícito. Esta opción se habilita mediante `-Wall`.

Normalmente solo advierte sobre las funciones de asignación globales, pero `-Waligned-new=all` también advierte sobre las funciones de asignación que son miembros de una clase.

<!-- @opindex Wplacement-new
@opindex Wno-placement-new
-->

### -Wno-placement-new
### -Wplacement-new=n

Advierte sobre expresiones placement new con comportamiento indefinido, como la construcción de un objeto en un búfer más pequeño que el tipo del objeto. Por ejemplo, la expresión placement new que aparece a continuación se diagnostica porque intenta construir un array de 64 enteros en un búfer de solo 64 bytes.

~~~cpp
char buf [64];
new (buf) int[64];
~~~

Esta advertencia está habilitada de manera predeterminada.

<!-- @table @gcctabopt -->

#### -Wplacement-new=1

Este es el nivel de advertencia predeterminado de `-Wplacement-new`. En este nivel no se emite la advertencia para algunas construcciones estrictamente indefinidas que GCC permite como extensiones por compatibilidad con código antiguo. Por ejemplo, la siguiente expresión `new` no se diagnostica en este nivel, aunque tiene un comportamiento indefinido según el estándar C++, porque escribe más allá del final del array de un elemento.

~~~cpp
struct S { int n, a[1]; };
S *s = (S *)malloc (sizeof *s + 31 * sizeof s->a[0]);
new (s->a)int [32]();
~~~

#### -Wplacement-new=2

En este nivel, además de diagnosticar todas las mismas construcciones que en el nivel 1, también se emite un diagnóstico para las expresiones placement new que construyen un objeto en el último miembro de una estructura cuyo tipo es un array de un solo elemento y cuyo tamaño es menor que el del objeto que se está construyendo. Aunque el ejemplo anterior sería diagnosticado, la siguiente construcción utiliza la extensión de miembro de array flexible para evitar la advertencia en el nivel 2.

~~~cpp
struct S { int n, a[]; };
S *s = (S *)malloc (sizeof *s + 32 * sizeof s->a[0]);
new (s->a)int [32]();
~~~

<!-- @end table
@opindex Wcatch-value
@opindex Wno-catch-value
-->

### -Wcatch-value
### -Wcatch-value=n (solo C++ y Objective-C++)

Advierte sobre manejadores catch que no capturan por referencia.
Con `-Wcatch-value=1` (o simplemente `-Wcatch-value`), advierte sobre los tipos de clase polimórficos que se capturan por valor.
Con `-Wcatch-value=2`, advierte sobre todos los tipos de clase que se capturan por valor. Con `-Wcatch-value=3`, advierte sobre todos los tipos que no se capturan por referencia. `-Wcatch-value` se habilita mediante `-Wall`.

<!-- @opindex Wconditionally-supported
@opindex Wno-conditionally-supported
-->

### -Wconditionally-supported (solo C++ y Objective-C++)

Advierte sobre construcciones admitidas condicionalmente (C++11 [intro.defs]).

<!-- @opindex Wdefaulted-function-deleted
@opindex Wno-defaulted-function-deleted
-->

### -Wno-defaulted-function-deleted (solo C++ y Objective-C++)

Advierte cuando el compilador elimina una función explícitamente predeterminada. Esto puede ocurrir cuando el tipo declarado de la función no coincide con el tipo de la función que se habría declarado implícitamente. Esta advertencia está habilitada de manera predeterminada.

<!-- @opindex Wdelete-incomplete
@opindex Wno-delete-incomplete
-->

### -Wno-delete-incomplete (solo C++ y Objective-C++)

No advierte al eliminar un objeto a través de un puntero a un tipo incompleto, lo que puede provocar un comportamiento indefinido en tiempo de ejecución. Esta advertencia está habilitada de manera predeterminada.

<!-- @opindex Wextra-semi
@opindex Wno-extra-semi
-->

### -Wextra-semi (solo C++ y Objective-C++)

Advierte sobre puntos y coma redundantes. Hay varios contextos en los que puede aparecer un punto y coma adicional. Uno de ellos es un punto y coma después de las definiciones de funciones dentro de una clase, lo cual es válido en todos los dialectos de C++ (y nunca constituye una advertencia pedante):

~~~cpp
struct S {
  void foo () {};
};
~~~

Otro es un punto y coma adicional en el ámbito de un espacio de nombres, lo cual está permitido desde C++11 (por tanto, constituye una advertencia pedante en C++98):

~~~cpp
struct S {
};
;
~~~

Y otro más es un punto y coma adicional en las definiciones de clases, lo cual está permitido desde C++11 (por tanto, constituye una advertencia pedante en C++98):

~~~cpp
struct S {
  int a;
  ;
};
~~~

<!-- @opindex Wno-global-module
@opindex Wglobal-module
-->

### -Wno-global-module (solo C++ y Objective-C++)

Desactiva el diagnóstico para el caso en que el fragmento de módulo global de una unidad de módulo no consta exclusivamente de directivas del preprocesador.

<!-- @opindex Winaccessible-base
@opindex Wno-inaccessible-base
-->

### -Wno-inaccessible-base (solo C++ y Objective-C++)

Esta opción controla las advertencias cuando una clase base es inaccesible en una clase derivada de ella debido a una ambigüedad. La advertencia está habilitada de manera predeterminada. Debe tenerse en cuenta que la advertencia sobre bases virtuales ambiguas se habilita mediante la opción `-Wextra`.

~~~cpp
struct A { int a; };

struct B : A { };

struct C : B, A { };
~~~

<!-- @opindex Winherited-variadic-ctor
@opindex Wno-inherited-variadic-ctor
-->

### -Wno-inherited-variadic-ctor

Suprime las advertencias sobre el uso de constructores heredados de C++11 cuando la clase base de la que se hereda tiene un constructor variádico de C; la advertencia está activada de manera predeterminada porque los puntos suspensivos no se heredan.

<!-- @opindex Wno-invalid-offsetof
@opindex Winvalid-offsetof
-->

### -Wno-invalid-offsetof (solo C++ y Objective-C++)

Suprime las advertencias resultantes de aplicar la macro `offsetof` a un tipo que no es POD. Según el estándar ISO C++ de 2014, aplicar `offsetof` a un tipo que no tiene una disposición estándar (*standard-layout*) constituye un comportamiento indefinido. Sin embargo, en las implementaciones existentes de C++, `offsetof` suele proporcionar resultados significativos. Este indicador está destinado a usuarios que saben que están escribiendo código no portable y que han decidido deliberadamente ignorar la advertencia al respecto.

Las restricciones sobre `offsetof` podrían flexibilizarse en una futura versión del estándar C++.

<!-- @opindex Wsized-deallocation
@opindex Wno-sized-deallocation
-->

### -Wsized-deallocation (solo C++ y Objective-C++)

Advierte sobre una definición de una función de desasignación sin parámetro de tamaño

~~~cpp
void operator delete (void *) noexcept;
void operator delete[] (void *) noexcept;
~~~

sin una definición de la función de desasignación correspondiente con parámetro de tamaño

~~~cpp
void operator delete (void *, std::size_t) noexcept;
void operator delete[] (void *, std::size_t) noexcept;
~~~

o viceversa. Se habilita mediante `-Wextra` junto con `-fsized-deallocation`.

<!-- @opindex Wno-suggest-final-types
@opindex Wsuggest-final-types
-->

### -Wsuggest-final-types

Advierte sobre los tipos con métodos virtuales cuya calidad de código mejoraría si el tipo se declarase con el especificador `final` de C++11 o, si fuera posible, en un espacio de nombres anónimo. Esto permite a GCC desvirtualizar de manera más agresiva las llamadas polimórficas. Esta advertencia es más eficaz con la optimización en tiempo de enlace, donde la información sobre el grafo de la jerarquía de clases es más completa.

<!-- @opindex Wno-suggest-final-methods
@opindex Wsuggest-final-methods
-->

### -Wsuggest-final-methods

Advierte sobre los métodos virtuales cuya calidad de código mejoraría si el método se declarase con el especificador `final` de C++11 o, si fuera posible, si su tipo se declarase en un espacio de nombres anónimo o con el especificador `final`. Esta advertencia es más eficaz con la optimización en tiempo de enlace, donde la información sobre el grafo de la jerarquía de clases es más completa. Se recomienda considerar primero las sugerencias de `-Wsuggest-final-types` y después volver a compilar con las nuevas anotaciones.

<!-- @opindex Wsuggest-override
@opindex Wno-suggest-override
-->

### -Wsuggest-override

Advierte sobre las funciones virtuales que redefinen otras funciones virtuales y no están marcadas con la palabra clave `override`.

<!-- @opindex Wconversion-null
@opindex Wno-conversion-null
-->

### -Wno-conversion-null (solo C++ y Objective-C++)

No advierte sobre las conversiones entre `NULL` y tipos que no son punteros. `-Wconversion-null` está habilitada de manera predeterminada.

<!-- @end table -->

---

**Nota editorial (fuera de la traducción):** se conserva el encabezado `-fno-assume-sane-operators-new` tal como figura en el original; la descripción y las entradas de índice utilizan `-fno-assume-sane-operators-new-delete`. No se corrige silenciosamente la discrepancia. Las marcas de índice se conservan en comentarios Markdown; los ejemplos de código se mantienen en el idioma original. La tabla de opciones de compilación queda cerrada y comienza la de advertencias específicas de C++ en el bloque 0008. Se conserva literalmente `std::size len_;` en el ejemplo de Span, tal como aparece en el original; no se ha corregido ni compilado el ejemplo. En el bloque 0009 se conserva el encabezado `-Wno-elaborated-enum-base` y la descripción afirmativa del original, sin reconciliarlos; también se conserva la ausencia de punto y coma en la última sentencia del ejemplo de `initializer_list`. En el bloque 0010 se conservan los encabezados negativos `-Wno-pessimizing-move` y `-Wno-redundant-move` y las descripciones afirmativas del original; no se reconcilian ni se modifica su sentido. En el bloque 0011 se conservan la ausencia de punto y coma tras la definición de D, la grafía `Wno-error=` sin guion inicial y la referencia a la herencia múltiple en la descripción de `-Wvirtual-inheritance`, tal como aparecen en el original. En el bloque 0012 se conservan los encabezados negativos `-Wno-external-tu-local`, `-Wno-vexing-parse`, `-Wno-placement-new` y `-Wno-defaulted-function-deleted` con sus descripciones afirmativas, tal como figuran en el original; no se han reconciliado. La tabla de advertencias se cierra con el bloque 0013. Los diez intervalos de la cola cubren consecutivamente las líneas 2990–5216; la cobertura de intervalos no sustituye la revisión de fidelidad de la traducción.

**Continuación:** [3.6 — Dialectos Objective-C y Objective-C++](03-06-dialectos-objc.md), bloques 0014–0015. Véase el [registro de entregas](registro-bloques.md) para el punto actual de la cola.

[Anterior: 3.4](03-04-dialecto-c.md) · [Índice](README.md) · [Siguiente: 3.6](03-06-dialectos-objc.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
