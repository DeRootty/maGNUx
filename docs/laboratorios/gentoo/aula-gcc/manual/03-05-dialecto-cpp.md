# 3.5. Opciones que controlan el dialecto C++

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial; bloque 0004, primero de los diez de la sección 3.5; pendiente de revisión humana.  
**Original:** [gcc/doc/invoke.texi, líneas 2990–3219](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L2990-L3219) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.  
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

---

**Nota editorial (fuera de la traducción):** se conserva el encabezado `-fno-assume-sane-operators-new` tal como figura en el original; la descripción y las entradas de índice utilizan `-fno-assume-sane-operators-new-delete`. No se corrige silenciosamente la discrepancia. Las marcas de índice se conservan en comentarios Markdown; los ejemplos de código se mantienen en el idioma original. La tabla exterior de opciones continúa en el siguiente fragmento.

**Punto de continuación:** bloque `0005-03-05-invoke.texi`, líneas 3220–3442. Comienza con el ejemplo de incompatibilidad de `char8_t` anunciado al final del bloque 0004.

[Anterior: 3.4](03-04-dialecto-c.md) · [Índice](README.md) · 3.6 pendiente.
