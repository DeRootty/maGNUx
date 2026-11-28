# 3.5. Opciones que controlan el dialecto C++

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial; bloques 0004–0005, dos de los diez de la sección 3.5; pendiente de revisión humana.  
**Original:** [gcc/doc/invoke.texi, líneas 2990–3442](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L2990-L3442) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.  
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- @node C++ Dialect Options
@cindex compiler options, C++
@cindex C++ options, command-line
@cindex options, C++
-->

Esta sección describe las opciones de línea de órdenes que solo tienen significado para programas C++. También puede utilizar la mayoría de las opciones del compilador GNU independientemente del lenguaje en el que esté escrito su programa. Por ejemplo, podría compilar un archivo `firstClass.C` de la siguiente manera:

~~~sh
g++ -g -fstrict-enums -O -c firstClass.C
~~~

En este ejemplo, solo `-fstrict-enums` es una opción destinada exclusivamente a programas C++; puede utilizar las demás opciones con cualquier lenguaje admitido por GCC.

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

Con `-fabi-version=0` (el valor predeterminado), el valor predeterminado de esta opción es 13 (compatibilidad con GCC 8.2). Si se selecciona explícitamente otra versión de la ABI, el valor predeterminado es 0. Para obtener compatibilidad con las versiones 3.2 a 4.9 de GCC, utilice `-fabi-compat-version=2`.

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

Con la opción `-fno-assume-sane-operators-new-delete`, GCC debe suponer que todas esas llamadas (ya procedan de expresiones new o delete o se realicen directamente) pueden leer y escribir el estado global, a menos que se demuestre lo contrario (por ejemplo, cuando GCC compila su implementación). Utilice esta opción si dichos operadores se sustituyen o pueden sustituirse y el código necesita tener en cuenta ese comportamiento.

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

Establece en *n* el nivel máximo de profundidad de evaluación anidada de las funciones constexpr de C++11 que se almacenará en caché. Se trata de una heurística que establece un compromiso entre la velocidad de compilación (cuando la caché evita cálculos repetidos) y el consumo de memoria (cuando la caché crece mucho debido a evaluaciones altamente recursivas). El valor predeterminado es 8. Es probable que muy pocos usuarios quieran ajustarlo, pero si su código realiza cálculos constexpr intensivos, quizá desee experimentar para encontrar el valor que mejor le funcione.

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

---

**Nota editorial (fuera de la traducción):** se conserva el encabezado `-fno-assume-sane-operators-new` tal como figura en el original; la descripción y las entradas de índice utilizan `-fno-assume-sane-operators-new-delete`. No se corrige silenciosamente la discrepancia. Las marcas de índice se conservan en comentarios Markdown; los ejemplos de código se mantienen en el idioma original. La tabla exterior de opciones y la tabla interior de valores de `-fdump-lang-` continúan en el siguiente fragmento.

**Punto de continuación:** bloque `0006-03-05-invoke.texi`, líneas 3443–3664. Comienza con `@item tinst`, dentro de los valores de `-fdump-lang-`.

[Anterior: 3.4](03-04-dialecto-c.md) · [Índice](README.md) · 3.6 pendiente.
