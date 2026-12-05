# 8. Extensiones del lenguaje C++

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción directa completa según la cola Texinfo, bloques 0338–0342 (apartados 8.1–8.11). Traducción no oficial asistida por IA, pendiente de revisión humana. [HTML oficial de GCC 16.1.0](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/C_002b_002b-Extensions.html).  
**Original:** [extend.texi, líneas 30577–31609](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/extend.texi#L30577-L31609), blob `47e0865c676c76377e411543cf44cea5270b6176`.  
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0338, extend.texi 30577–30787 -->

<a id="bloque-0338"></a>

<!-- @node C++ Extensions -->

<!-- @chapter Extensions to the C++ Language -->

<!-- @cindex extensions, C++ language -->

<!-- @cindex C++ language extensions -->

El compilador de GNU ofrece estas extensiones al lenguaje C++. En los programas C++ también se pueden usar la mayoría de las extensiones del lenguaje C. Para comprobar si estas características están disponibles, se puede detectar el compilador de GNU del mismo modo que en C: comprobando si está definida la macro `__GNUC__`. Para detectar específicamente GNU C++, se puede usar `__GNUG__` (véanse las [macros predefinidas comunes del preprocesador de GNU](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/cpp/Common-Predefined-Macros.html)).

<!--
@menu
* C++ Volatiles::       What constitutes an access to a volatile object.
* Restricted Pointers:: C99 restricted pointers and references.
* Vague Linkage::       Where G++ puts inlines, vtables and such.
* C++ Interface::       You can use a single C++ header file for both
                        declarations and definitions.
* Template Instantiation:: Methods for ensuring that exactly one copy of
                        each needed template instantiation is emitted.
* Bound member functions:: You can extract a function pointer to the
                        method denoted by a @samp{->*} or @samp{.*} expression.
* C++ Attributes::      Variable, function, and type attributes for C++ only.
* Function Multiversioning::   Declaring multiple function versions.
* Type Traits::         Compiler support for type traits.
* Deprecated Features:: Things will disappear from G++.
* Backwards Compatibility:: Compatibilities with earlier definitions of C++.
@end menu
-->

- [8.1. ¿Cuándo se accede a un objeto volatile de C++?](#81-cuándo-se-accede-a-un-objeto-volatile-de-c)
- [8.2. Restricción del aliasing de punteros](#82-restricción-del-aliasing-de-punteros)
- [8.3. Enlace difuso](#83-enlace-difuso)
- [8.4. Directivas pragma de interfaz e implementación de C++](#84-directivas-pragma-de-interfaz-e-implementación-de-c)
- [8.5. Instanciación de plantillas](#85-instanciación-de-plantillas)
- [8.6. Extracción de un puntero a función desde un puntero a función miembro ligado a un objeto](#86-extracción-de-un-puntero-a-función-desde-un-puntero-a-función-miembro-ligado-a-un-objeto)
- [8.7. Atributos de variables, funciones y tipos específicos de C++](#87-atributos-de-variables-funciones-y-tipos-específicos-de-c)
- [8.8. Versiones múltiples de funciones](#88-versiones-múltiples-de-funciones)
- [8.9. Rasgos de tipos](#89-rasgos-de-tipos)
- [8.10. Características obsoletas](#810-características-obsoletas)
- [8.11. Compatibilidad con versiones anteriores](#811-compatibilidad-con-versiones-anteriores)

<!-- @node C++ Volatiles -->

<!-- @section When is a Volatile C++ Object Accessed? -->

## 8.1. ¿Cuándo se accede a un objeto volatile de C++?

<!-- @cindex accessing volatiles -->

<!-- @cindex volatile read -->

<!-- @cindex volatile write -->

<!-- @cindex volatile access -->

El estándar de C++ difiere del de C en el tratamiento de los objetos `volatile`. No precisa qué constituye un acceso a ellos, salvo para indicar que C++ debe comportarse como C en lo posible. Las diferencias entre ambos lenguajes en cuanto al carácter de *lvalue* de las expresiones complican ese comportamiento. G++ sigue el mismo criterio que GCC para los [accesos a objetos volatile](06-extensiones-c.md#610-cuándo-se-accede-a-un-objeto-volátil).

Las especificaciones de C y C++ difieren cuando se accede a un objeto en un contexto `void`:

```cpp
volatile int *src = somevalue;
*src;
```

El estándar de C++ especifica que esas expresiones no se convierten de *lvalue* a *rvalue* y que el objeto al que se accede indirectamente puede tener un tipo incompleto. No indica expresamente que la conversión sea lo que provoca el acceso. Hay motivos para pensar que lo es, pues de otro modo ciertas expresiones sencillas quedan indefinidas. Sin embargo, para evitar un comportamiento inesperado, G++ trata la indirección de un puntero a un objeto `volatile` de tipo completo como GCC trata el tipo equivalente en C. Si el tipo es incompleto, G++ emite una advertencia. Para forzar un error, debe forzarse la conversión a *rvalue*, por ejemplo mediante `static_cast`.

Si se usa una referencia a un objeto `volatile`, G++ no trata las expresiones equivalentes como accesos a él: advierte que no se ha accedido a ningún objeto `volatile`. De lo contrario sería difícil localizar esos accesos e imposible ignorar el valor devuelto por funciones que devuelven referencias a objetos `volatile`. Para forzar una lectura, conviértase la referencia a *rvalue*.

Al asignar a un objeto `volatile`, G++ se comporta como GCC: no vuelve a leer el objeto de destino, sino que reutiliza el *rvalue* asignado. En C++, las expresiones de asignación son *lvalues*; si se usan como tales, designan el objeto `volatile`. Por ejemplo, `vref` hace referencia a `vobj`, como cabe esperar:

```cpp
volatile int vobj;
volatile int &vref = vobj = something;
```

<!-- @node Restricted Pointers -->

<!-- @section Restricting Pointer Aliasing -->

## 8.2. Restricción del aliasing de punteros

<!-- @cindex restricted pointers -->

<!-- @cindex restricted references -->

<!-- @cindex restricted this pointer -->

Al igual que el compilador de C, G++ admite los punteros restringidos de C99 con los calificadores `__restrict__` o `__restrict`. Como no se puede compilar C++ con `-std=c99`, `restrict` no es una palabra clave de C++.

También pueden declararse referencias restringidas. Indican que, en el contexto local, la referencia no comparte el acceso al objeto con otro alias.

```cpp
void fn (int *__restrict__ rptr, int &__restrict__ rref)
{
  /* ... */
}
```

En el cuerpo de `fn`, `rptr` apunta a un entero sin alias y `rref` hace referencia a otro entero, también sin alias.

Para indicar que el puntero `this` de una función miembro no tiene alias, se puede calificar la función miembro con `__restrict__`.

```cpp
void T::fn () __restrict__
{
  /* ... */
}
```

En el cuerpo de `T::fn`, la definición efectiva de `this` es `T *__restrict__ const this`. El calificador `__restrict__` de una función miembro se interpreta de forma distinta de `const` o `volatile`: se aplica al puntero, no al objeto. Esto coincide con el comportamiento de otros compiladores que admiten punteros restringidos.

Como cualquier calificador del nivel más externo de un parámetro, `__restrict__` se ignora al determinar si coincide con la definición de la función. Basta con indicarlo en la definición, sin repetirlo en el prototipo.

<!-- @node Vague Linkage -->

<!-- @section Vague Linkage -->

## 8.3. Enlace difuso

<!-- @cindex vague linkage -->

C++ tiene construcciones que ocupan espacio en el archivo objeto sin estar claramente ligadas a una sola unidad de traducción. Se dice que tienen «enlace difuso» (*vague linkage*). Por lo general se emiten donde hacen falta, aunque a veces puede evitarse esa duplicación.

**Funciones en línea**

Las funciones en línea suelen definirse en una cabecera que puede incluirse en muchas compilaciones. Normalmente se pueden expandir en línea, pero a veces hace falta una copia independiente: si se toma la dirección de la función o si no se puede expandir. Por regla general, GCC la emite en cada unidad de traducción que la necesita. Como excepción, solo emite las funciones virtuales en línea junto a la tabla virtual, puesto que esta siempre necesita una copia.

También tienen enlace difuso las variables estáticas locales y las constantes de cadena usadas en una función en línea, porque deben compartirse entre todas sus instancias, tanto las expandidas como las que se llaman por separado.

<!-- @cindex vtable -->

**Tablas virtuales**

La mayoría de los compiladores implementan las funciones virtuales de C++ con una tabla de consulta, denominada *vtable*. La tabla contiene punteros a las funciones virtuales de una clase, y cada objeto contiene un puntero a la tabla (o a varias tablas, en ciertos casos de herencia múltiple). Si la clase declara funciones virtuales no puras que no son en línea, se elige la primera como «método clave». La tabla virtual solo se emite en la unidad de traducción que define ese método.

**Nota:** si el método clave se define posteriormente en línea, la tabla virtual se emite en todas las unidades de traducción que lo definen. Declárense en línea las funciones virtuales pertinentes en el cuerpo de la clase, aunque no se definan allí.

<!-- @cindex @code{type_info} -->

<!-- @cindex RTTI -->

**Objetos `type_info`**

C++ necesita que se emita información de tipos para implementar `dynamic_cast`, `typeid` y el tratamiento de excepciones. En las clases polimórficas (con funciones virtuales), el objeto `type_info` se emite junto a la tabla virtual para que `dynamic_cast` pueda determinar el tipo dinámico del objeto en tiempo de ejecución. Para otros tipos, el objeto `type_info` se emite al usarlo: al aplicar `typeid` a una expresión, lanzar un objeto como excepción o mencionar un tipo en una cláusula `catch` o en una especificación de excepciones.

**Instanciaciones de plantillas**

Casi todo lo descrito en este apartado se aplica también a las instanciaciones de plantillas, pero hay otras opciones; véase [Instanciación de plantillas](#85-instanciación-de-plantillas).

Con GNU ld 2.8 o posterior en un sistema ELF, como GNU/Linux o Solaris 2, o en Microsoft Windows, las copias duplicadas se descartan al enlazar. Esto se conoce como soporte COMDAT.

Si el objetivo no admite COMDAT pero sí símbolos débiles, GCC los usa. Una copia prevalece sobre las demás, pero las copias no usadas siguen ocupando espacio en el ejecutable.

Si el objetivo no admite ni COMDAT ni símbolos débiles, la mayoría de las entidades con enlace difuso se emiten como símbolos locales para evitar errores de definición duplicada del enlazador. Se exceptúan las variables estáticas locales de funciones en línea, porque tener varias copias casi con certeza alteraría el comportamiento.

Para otra forma de controlar dónde se emiten estas construcciones, véanse las [directivas pragma de interfaz e implementación](#84-directivas-pragma-de-interfaz-e-implementación-de-c).

<!-- Bloque 0339, extend.texi 30788–31001 -->

<a id="bloque-0339"></a>

<!-- @node C++ Interface -->

<!-- @section C++ Interface and Implementation Pragmas -->

## 8.4. Directivas pragma de interfaz e implementación de C++

<!-- @cindex interface and implementation headers, C++ -->

<!-- @cindex C++ interface and implementation headers -->

<!-- @cindex pragmas, interface and implementation -->

`#pragma interface` y `#pragma implementation` permiten indicar expresamente al compilador en qué unidad de traducción debe emitir entidades con enlace difuso e información de depuración.

**Nota:** desde GCC 2.7.2, estas directivas han sido sustituidas por el soporte COMDAT y la heurística del «método clave» descrita en [Enlace difuso](#83-enlace-difuso). Su uso puede aumentar el tamaño del programa al generar copias independientes innecesarias de funciones en línea.

<!-- @kindex #pragma interface -->

**`#pragma interface`**

**`#pragma interface "subdir/objects.h"`**

Úsese esta directiva en las **cabeceras** que definen clases para ahorrar espacio en la mayoría de los archivos objeto que las usan. Normalmente, cada archivo objeto que incluye las definiciones de clase debe conservar copias locales de información auxiliar: copias de respaldo de funciones miembro en línea, información de depuración y las tablas internas que implementan las funciones virtuales. La directiva evita esa duplicación. Si una compilación incluye una cabecera con `#pragma interface`, no se genera la información auxiliar, salvo que el archivo fuente principal use `#pragma implementation`. En su lugar se emiten referencias que se resuelven al enlazar.

La segunda forma resulta útil si hay varias cabeceras con el mismo nombre en distintos directorios. Debe pasarse la misma cadena a `#pragma implementation`.

<!-- @kindex #pragma implementation -->

**`#pragma implementation`**

**`#pragma implementation "objects.h"`**

Úsese esta directiva en un **archivo de entrada principal** cuando se quiera generar toda la salida de las cabeceras incluidas y hacerla visible globalmente. La cabecera incluida debe usar `#pragma interface`. Las copias de respaldo de funciones miembro en línea, la información de depuración y las tablas internas que implementan las funciones virtuales se generan en los archivos de implementación.

<!-- @cindex implied @code{#pragma implementation} -->

<!-- @cindex @code{#pragma implementation}, implied -->

<!-- @cindex naming convention, implementation headers -->

Si se usa `#pragma implementation` sin argumento, se aplica a una cabecera con el mismo nombre base que el archivo fuente. El nombre base se obtiene al eliminar la ruta inicial y el sufijo, como `.h`, `.C` o `.cc`. Por ejemplo, en `allclass.cc`, `#pragma implementation` por sí sola equivale a `#pragma implementation "allclass.h"`.

Úsese el argumento de cadena si un archivo de implementación debe incluir código de varias cabeceras. También es necesario incluir cada cabecera con `#include`: `#pragma implementation` solo indica cómo usar el archivo; no lo incluye.

No es posible repartir el contenido de una sola cabecera entre varios archivos de implementación.

<!-- @cindex inlining and C++ pragmas -->

<!-- @cindex C++ pragmas, effect on inlining -->

<!-- @cindex pragmas in C++, effect on inlining -->

`#pragma implementation` y `#pragma interface` también afectan a la expansión en línea de funciones.

Si se define una clase en una cabecera marcada con `#pragma interface`, el efecto sobre una función en línea definida en ella es parecido al de una declaración explícita `extern`. El compilador no emite una versión independiente de la función; solo usa su definición para expandirla en los puntos de llamada.

<!-- @opindex fno-implement-inlines -->

En cambio, al incluir esa cabecera desde un archivo fuente principal que la declara con `#pragma implementation`, se emite código para la función misma. La versión resultante es accesible mediante punteros o desde llamadas compiladas sin expansión en línea. Si todas las llamadas pueden expandirse, se puede evitar emitir la función compilando con `-fno-implement-inlines`. Si alguna no se expande, se producen errores de enlace.

<!-- @node Template Instantiation -->

<!-- @section Where's the Template? -->

## 8.5. Instanciación de plantillas

<!-- @cindex template instantiation -->

Las plantillas de C++ fueron la primera característica del lenguaje que exigió al entorno algo más de lo que tradicionalmente ofrecía UNIX. El compilador y el enlazador deben asegurar que cada instancia necesaria de una plantilla aparezca exactamente una vez en el ejecutable y que, si no se necesita, no aparezca. Hay dos enfoques básicos: el modelo Borland y el modelo Cfront.

**Modelo Borland**

Borland C++ resolvió el problema añadiendo a su enlazador el equivalente, para código, de los bloques comunes. El compilador emite las instancias de plantilla en cada unidad de traducción que las usa y el enlazador reúne las copias duplicadas. La ventaja es que el enlazador solo tiene que considerar los propios archivos objeto, sin mecanismos externos. El inconveniente es que se compila repetidamente el código de las plantillas y aumenta el tiempo de compilación. El código escrito para este modelo suele incluir todas las definiciones de plantilla en la cabecera, porque deben estar visibles para poder instanciarlas.

**Modelo Cfront**

Cfront, el traductor de C++ de AT&T, introdujo el repositorio de plantillas, donde se guardan automáticamente las instancias. En una variante más moderna, al generar los archivos objeto el compilador deposita en el repositorio las definiciones e instanciaciones que encuentra. En el enlace, un programa intermediario añade los objetos del repositorio y compila las instancias necesarias aún no emitidas. Sus ventajas son un menor tiempo de compilación y la posibilidad de usar el enlazador del sistema: para implementar el modelo Borland, el proveedor del compilador también tiene que sustituir el enlazador. Sus desventajas son la complejidad y el mayor riesgo de errores. Aunque puede ser transparente para cierto código, en la práctica resulta difícil construir varios programas en un mismo directorio o un programa repartido entre varios. El código escrito para este modelo tiende a separar las definiciones de plantillas de miembros no definidas en línea en un archivo aparte, que conviene compilar por separado.

G++ implementa el modelo Borland cuando lo admite el enlazador del objetivo. Entre estos objetivos están los sistemas ELF como GNU/Linux, macOS y Microsoft Windows. En los demás, G++ no implementa ninguno de los dos modelos automáticos.

Hay varias opciones para gestionar las instanciaciones de plantillas:

1. No hacer nada. El código del modelo Borland funciona correctamente, pero cada unidad de traducción contiene instancias de las plantillas que usa. El enlazador descarta los duplicados. En un programa grande, sin embargo, puede quedar una cantidad inaceptable de código duplicado en los archivos objeto o en las bibliotecas compartidas.

   Para evitar duplicar instancias, puede definirse una instanciación explícita en un archivo objeto e impedir la instanciación implícita en los demás mediante una declaración con la sintaxis `extern template`:

   ```cpp
   extern template int max (int, int);
   ```

   Esta sintaxis forma parte del estándar C++ de 2011, aunque G++ y otros compiladores la admitían desde bastante antes.

   Se pueden instanciar explícitamente las plantillas más grandes o las que más se duplican, sin conocer con exactitud qué otras instancias usa el resto del programa. Las instanciaciones explícitas pueden distribuirse por el programa, quizá en las unidades de traducción que las usan o definen las plantillas; reunirse en un solo archivo; o colocarse en archivos pequeños como el siguiente:

   ```cpp
   #include "Foo.h"
   #include "Foo.cc"
   
   template class Foo<int>;
   template ostream& operator <<
                   (ostream&, const Foo<int>&);
   ```

   Puede crearse uno de esos archivos por instancia y construir con ellos una biblioteca de instanciaciones de plantillas.

   Esta opción es la más sencilla y también ofrece flexibilidad y control detallado cuando hacen falta. Es la alternativa más portable y funciona con la mayoría de los compiladores modernos.

<!-- @opindex fno-implicit-templates -->

2. Compilar con `-fno-implicit-templates` para desactivar la generación implícita de instancias y explicitar todas las que se usen. Este enfoque requiere conocer mejor qué instancias hacen falta, pero es más explícito y permite controlar que solo se usen las previstas.

   Si se compila código del modelo Cfront, probablemente pueda omitirse `-fno-implicit-templates` al compilar archivos que no incluyen con `#include` las definiciones de las plantillas de miembros.

   Si se concentran las instanciaciones en un solo archivo, puede compilarse ese archivo sin `-fno-implicit-templates`. Así se obtienen todas las instancias que requieren las instanciaciones explícitas, pero ninguna que requieran otros archivos, sin tener que enumerarlas también.

   Además de permitir declaraciones anticipadas de instanciaciones explícitas con `extern`, G++ amplía la sintaxis para instanciar los datos auxiliares de una plantilla de clase, como su tabla virtual, sin instanciar sus miembros (con `inline`), y para instanciar solo sus miembros de datos estáticos, sin los datos auxiliares ni las funciones miembro (con `static`):

<!-- Bloque 0340, extend.texi 31002–31329 -->

<a id="bloque-0340"></a>

   ```cpp
   inline template class Foo<int>;
   static template class Foo<int>;
   ```

<!-- @node Bound member functions -->

<!-- @section Extracting the Function Pointer from a Bound Pointer to Member Function -->

## 8.6. Extracción de un puntero a función desde un puntero a función miembro ligado a un objeto

<!-- @cindex pmf -->

<!-- @cindex pointer to member function -->

<!-- @cindex bound pointer to member function -->

En C++, los punteros a funciones miembro (PMF) se representan mediante una especie de puntero ampliado capaz de contemplar todos los mecanismos de llamada. El PMF guarda información sobre cómo ajustar `this` y, si la función es virtual, dónde encontrar la tabla virtual y en qué posición buscar. Conviene replantearse su uso en un bucle interno. Si no puede evitarse, para ahorrar algo de tiempo se puede extraer el puntero a la función que se llamaría para un par objeto/PMF y llamar directamente a esa función dentro del bucle.

Se sigue pagando el coste de llamar a través de un puntero a función: en la mayoría de las arquitecturas modernas, esa llamada impide aprovechar la predicción de saltos de la CPU. Lo mismo sucede con las llamadas virtuales ordinarias.

La sintaxis de esta extensión es:

```cpp
extern A a;
extern int (A::*fp)();
typedef int (*fptr)(A *);

fptr p = (fptr)(a.*fp);
```

Para constantes PMF, es decir, expresiones de la forma `&Klasse::Member`, no hace falta un objeto para obtener la dirección. Pueden convertirse directamente a punteros a función:

```cpp
fptr p1 = (fptr)(&A::foo);
```

<!-- @opindex Wno-pmf-conversions -->

Para usar esta extensión debe especificarse `-Wno-pmf-conversions`.

<!-- @node C++ Attributes -->

<!-- @section C++-Specific Variable, Function, and Type Attributes -->

## 8.7. Atributos de variables, funciones y tipos específicos de C++

Algunos atributos solo tienen sentido en programas C++.

<!-- @atindex @code{abi_tag} -->

**`abi_tag ("tag", ...)`**

El atributo `abi_tag` puede aplicarse a una función, variable, declaración de clase o espacio de nombres en línea.

Si se aplica a una función, variable o declaración de clase, incorpora la etiqueta al nombre codificado (*mangled name*) de la entidad. Así se distingue de una versión anterior con una ABI diferente: por ejemplo, si ha cambiado el tamaño de la clase o el tipo de retorno de la función no queda reflejado en el nombre codificado.

Si se aplica a un espacio de nombres en línea, no altera el nombre codificado del espacio de nombres. Solo interviene en las advertencias de `-Wabi-tag` y en el etiquetado automático de funciones y variables. En general conviene etiquetar espacios de nombres en línea en vez de declaraciones individuales, aunque esto último a veces es necesario, por ejemplo si solo deben etiquetarse algunos miembros de una clase.

El argumento puede ser una lista de cadenas de longitud arbitraria. Se ordenan al generar la salida, por lo que su orden original es irrelevante.

Una redeclaración no debe añadir etiquetas de ABI, ya que cambiaría el nombre codificado.

Las etiquetas de ABI se aplican al nombre. Todas las instanciaciones y especializaciones de una plantilla tienen las mismas etiquetas. El atributo se ignora en una especialización o instanciación explícita.

`-Wabi-tag` advierte si a una clase le faltan etiquetas de ABI que usan sus subobjetos o funciones virtuales. Si el código debe coexistir con una ABI anterior, esta opción puede ayudar a localizar los tipos que deben etiquetarse.

Si un tipo tiene una etiqueta de ABI ausente de la firma de la función donde se usa como tipo de una variable o como tipo de retorno, la etiqueta se aplica automáticamente a la variable o función. `-Wabi-tag` también avisa en este caso. Se puede evitar la advertencia etiquetando de forma explícita la variable o la función, o trasladándola a un espacio de nombres en línea etiquetado.

<!-- @atindex @code{init_priority} -->

**`init_priority (priority)`**

Este atributo se aplica a variables con ámbito de espacio de nombres.

En C++ estándar, los objetos definidos en un espacio de nombres se inicializan en el orden estricto de sus definiciones **dentro de una misma unidad de traducción**. No se garantiza el orden entre unidades distintas. GNU C++ permite controlarlo para los objetos de ámbito de espacio de nombres mediante `init_priority`, asignando una prioridad relativa con el mismo significado que para el atributo `constructor` (véanse los [atributos comunes](06-extensiones-c.md#atributos-comunes)).

En el siguiente ejemplo, normalmente se crea `A` antes que `B`, pero `init_priority` invierte el orden:

```cpp
Some_Class  A  __attribute__ ((init_priority (2000)));
Some_Class  B  __attribute__ ((init_priority (543)));
```

Los valores concretos de `priority` no importan; solo importa su orden relativo.

Como sucede con el argumento `priority` de `constructor` y `destructor`, algunos objetivos no admiten `init_priority`. En ese caso, el atributo se rechaza con un error en lugar de ignorarse.

<!-- @atindex @code{no_dangling} -->

**`no_dangling`**

Este atributo puede aplicarse a un tipo de clase, una función o una función miembro.

Se suprime el diagnóstico `-Wdangling-reference` para referencias colgantes a clases marcadas con este atributo, así como para las que devuelvan funciones marcadas con `gnu::no_dangling`. Por ejemplo:

```cpp
class [[gnu::no_dangling]] S { ... };
```

O bien:

```cpp
class A {
  int *p;
  [[gnu::no_dangling]] int &foo() { return *p; }
};

[[gnu::no_dangling]] const int &
foo (const int &i)
{
  ...
}
```

Este atributo acepta un argumento opcional, que debe ser una expresión cuyo valor sea verdadero o falso:

```cpp
template <typename T>
struct [[gnu::no_dangling(std::is_reference_v<T>)]] S {
  ...
};
```

O bien:

```cpp
template <typename T>
[[gnu::no_dangling(std::is_lvalue_reference_v<T>)]]
decltype(auto) foo(T&& t) {
  ...
};
```

<!-- @atindex @code{warn_unused} -->

**`warn_unused`**

Este atributo se aplica a tipos.

Para los tipos C++ con constructores o destructores no triviales, el compilador no puede saber si una variable no referenciada está realmente sin usar. Este atributo indica que se debe advertir sobre las variables de esos tipos que parezcan no usarse, igual que con las variables de tipos fundamentales.

Es apropiado para tipos que solo representan un valor, como `std::string`, pero no para los que controlan un recurso, como `std::lock_guard`.

También se acepta en C, aunque allí no es necesario porque C carece de constructores y destructores.

<!-- @atindex @code{cold} -->

<!-- @atindex @code{hot} -->

**`cold`**

**`hot`**

Además de aplicarlos a funciones y etiquetas, GNU C++ permite aplicar `cold` y `hot` a clases, estructuras o uniones de C++.

Si se aplican a un tipo, se propagan a todas sus funciones miembro, incluidas las funciones miembro especiales implícitas. Véanse los [atributos comunes](06-extensiones-c.md#atributos-comunes).

<!-- @node Function Multiversioning -->

<!-- @section Function Multiversioning -->

## 8.8. Versiones múltiples de funciones

<!-- @cindex function versions -->

Este mecanismo permite compilar varias versiones de una función, cada una especializada para una combinación distinta de extensiones de arquitectura. Además, el compilador genera un resolutor que el enlazador dinámico usa para detectar qué admite la arquitectura y elegir la versión adecuada en tiempo de ejecución.

El mecanismo se basa en la extensión de funciones indirectas del estándar ELF. Requiere Binutils 2.20.1 o posterior y GNU C Library 2.11.1 o posterior.

GCC admite dos modalidades de versiones múltiples de funciones.

En los objetivos que admiten `target_version` (AArch64, LoongArch y RISC-V), al compilar C o C++ se puede definir un conjunto de versiones combinando definiciones de funciones con los atributos `target_version` y `target_clones` en distintas unidades de traducción.

Por ejemplo:

```cpp
// fmv.h:
int foo ();
int foo [[gnu::target_clones("sve", "sve2")]] ();
int foo [[gnu::target_version("dotprod;priority=1")]] ();

// fmv1.cc
#include "fmv.h"

int foo ()
{
  // The default version of foo.
  return 0;
}

// fmv2.cc:
#include "fmv.h"

int foo [[gnu::target_clones("sve", "sve2")]] ()
{
  // foo versions for sve and sve2
  return 1;
}

int foo [[gnu::target_version("dotprod")]] ()
{
  // foo version for dotprod extension
  return 2;
}

// main.cc
#include "fmv.h"

int main ()
{
  int (*p)() = &foo;
  assert ((*p) () == foo ());
  return 0;
}
```

El ejemplo genera cuatro versiones de `foo` y un resolutor que el enlazador dinámico utiliza para elegir la adecuada.

En AArch64, GCC aplica la semántica y las cadenas de versión de las [extensiones del lenguaje C de Arm (ACLE)](07-funciones-integradas.md#7135-extensiones-del-lenguaje-c-de-arm-acle).

En objetivos que admiten versiones múltiples con `target` (x86), puede usarse más de una definición con el atributo `target` en una unidad de traducción de C++, o una sola definición con el atributo `target_clones`.

Por ejemplo:

```cpp
__attribute__ ((target ("default")))
int foo ()
{
  // The default version of foo.
  return 0;
}

__attribute__ ((target ("sse4.2")))
int foo ()
{
  // foo version for SSE4.2
  return 1;
}

__attribute__ ((target ("arch=atom")))
int foo ()
{
  // foo version for the Intel ATOM processor
  return 2;
}

__attribute__ ((target ("arch=amdfam10")))
int foo ()
{
  // foo version for the AMD Family 0x10 processors.
  return 3;
}

int main ()
{
  int (*p)() = &foo;
  assert ((*p) () == foo ());
  return 0;
}
```

<!-- Bloque 0341, extend.texi 31330–31543 -->

<a id="bloque-0341"></a>

En el ejemplo se crean cuatro versiones de `foo`. La primera, con el atributo de objetivo `"default"`, es la predeterminada. Se ejecuta cuando ninguna otra versión específica del objetivo es apta para la plataforma. Una nueva versión de `foo` se crea con la misma firma y una cadena de objetivo distinta. Se llama a `foo` o se obtiene un puntero a ella igual que con una función ordinaria. GCC selecciona en tiempo de ejecución la versión adecuada. Para más detalles, véase la [wiki de GCC sobre versiones múltiples de funciones](https://gcc.gnu.org/wiki/FunctionMultiVersioning).

<!-- @node Type Traits -->

<!-- @section Type Traits -->

## 8.9. Rasgos de tipos

El compilador de C++ implementa extensiones sintácticas para determinar en tiempo de compilación características de un tipo o de un par de tipos.

`bool __has_nothrow_assign (type)`

Si `type` está calificado con `const` o es un tipo referencia, el rasgo vale `false`. En caso contrario, vale `true` si `__has_trivial_assign (type)` vale `true`, o si `type` es una clase o unión con calificadores *cv* y operadores de asignación por copia que se sabe que no lanzan excepciones. En los demás casos vale `false`. **Requisito:** `type` debe ser un tipo completo, `void` (con posibles calificadores *cv*) o un array de longitud desconocida.

`bool __has_nothrow_copy (type)`

Vale `true` si `__has_trivial_copy (type)` vale `true`, o si `type` es una clase o unión con calificadores *cv* y constructores de copia que se sabe que no lanzan excepciones; en los demás casos vale `false`. **Requisito:** `type` debe ser un tipo completo, `void` (con posibles calificadores *cv*) o un array de longitud desconocida.

`bool __has_nothrow_constructor (type)`

Vale `true` si `__has_trivial_constructor (type)` vale `true`, o si `type` es una clase o unión con calificadores *cv*, o un array de estas, con un constructor predeterminado que se sabe que no lanza excepciones; en los demás casos vale `false`. **Requisito:** `type` debe ser un tipo completo, `void` (con posibles calificadores *cv*) o un array de longitud desconocida.

`bool __has_trivial_assign (type)`

Si `type` está calificado con `const` o es un tipo referencia, vale `false`. En caso contrario, vale `true` si `__is_trivial (type)` vale `true` o si `type` es una clase o unión con calificadores *cv* y un operador de asignación por copia trivial ([class.copy]); en los demás casos vale `false`. **Requisito:** `type` debe ser un tipo completo, `void` (con posibles calificadores *cv*) o un array de longitud desconocida.

`bool __has_trivial_copy (type)`

Vale `true` si `__is_trivial (type)` vale `true` o si `type` es un tipo referencia o una clase o unión con calificadores *cv* y un constructor de copia trivial ([class.copy]); en los demás casos vale `false`. **Requisito:** `type` debe ser un tipo completo, `void` (con posibles calificadores *cv*) o un array de longitud desconocida.

`bool __has_trivial_constructor (type)`

Vale `true` si `__is_trivial (type)` vale `true` o si `type` es una clase o unión con calificadores *cv*, o un array de estas, con un constructor predeterminado trivial ([class.ctor]); en los demás casos vale `false`. **Requisito:** `type` debe ser un tipo completo, `void` (con posibles calificadores *cv*) o un array de longitud desconocida.

`bool __has_trivial_destructor (type)`

Vale `true` si `__is_trivial (type)` vale `true`, si `type` es un tipo referencia, o si es una clase o unión con calificadores *cv*, o un array de estas, con un destructor trivial ([class.dtor]); en los demás casos vale `false`. **Requisito:** `type` debe ser un tipo completo, `void` (con posibles calificadores *cv*) o un array de longitud desconocida.

`bool __has_virtual_destructor (type)`

Vale `true` si `type` es una clase con destructor virtual ([class.dtor]); en los demás casos vale `false`. **Requisito:** si `type` es una clase que no es una unión, debe ser un tipo completo.

`bool __is_abstract (type)`

Vale `true` si `type` es una clase abstracta ([class.abstract]); en los demás casos vale `false`. **Requisito:** si `type` es una clase que no es una unión, debe ser un tipo completo.

`bool __is_aggregate (type)`

Vale `true` si `type` es un tipo agregado ([dcl.init.aggr]); en los demás casos vale `false`. **Requisito:** si `type` es una clase, debe ser un tipo completo.

`bool __is_base_of (base_type, derived_type)`

Vale `true` si `base_type` es una clase base de `derived_type` ([class.derived]); en los demás casos vale `false`. Se ignoran los calificadores *cv* del nivel más externo de ambos tipos. Para este rasgo, una clase se considera su propia base. El resultado es `true` aunque `base_type` sea una base ambigua o inaccesible de `derived_type`. **Requisito:** si `__is_class (base_type)` y `__is_class (derived_type)` valen `true` y los dos tipos difieren tras ignorar los calificadores *cv*, `derived_type` debe ser completo. Si no se cumple, se emite un diagnóstico.

`bool __builtin_is_virtual_base_of (base_type, derived_type)`

Vale `true` si `base_type` es una clase base virtual de `derived_type` ([class.derived], [class.mi]); en los demás casos vale `false`. Se ignoran los calificadores *cv* del nivel más externo de ambos tipos. El resultado es `true` aunque `base_type` sea una base virtual ambigua o inaccesible de `derived_type`. **Requisito:** si `__is_class (base_type)` y `__is_class (derived_type)` valen `true`, `derived_type` debe ser completo. Si no se cumple, se emite un diagnóstico.

`bool __is_class (type)`

Vale `true` si `type` es un tipo de clase con calificadores *cv* y no es una unión ([basic.compound]); en los demás casos vale `false`.

<!-- @c FIXME Commented out for GCC 13, discuss user interface for GCC 14. -->

<!-- @c @defbuiltin{bool __is_deducible (@var{template}, @var{type})} -->

<!-- @c If template arguments for @code{template} can be deduced from -->

<!-- @c @code{type} or obtained from default template arguments. -->

<!-- @c @enddefbuiltin -->

`bool __is_empty (type)`

Si `__is_class (type)` vale `false`, este rasgo vale `false`. En otro caso, `type` se considera vacío si y solo si no tiene miembros de datos no estáticos, o todos ellos son campos de bits de longitud cero, y además no tiene miembros virtuales, clases base virtuales ni clases base `base_type` para las que `__is_empty (base_type)` valga `false`. **Requisito:** si `type` es una clase que no es una unión, debe ser un tipo completo.

`bool __is_enum (type)`

Vale `true` si `type` es un tipo enumerado con calificadores *cv* ([basic.compound]); en los demás casos vale `false`.

`bool __is_final (type)`

Vale `true` si `type` es una clase o unión marcada con `final`; en los demás casos vale `false`. **Requisito:** si `type` es una clase, debe ser un tipo completo.

`bool __is_literal_type (type)`

Vale `true` si `type` es un tipo literal ([basic.types]); en los demás casos vale `false`. **Requisito:** `type` debe ser un tipo completo, `void` (con posibles calificadores *cv*) o un array de longitud desconocida.

`bool __is_pod (type)`

Vale `true` si `type` es un tipo POD con calificadores *cv* ([basic.types]); en los demás casos vale `false`. **Requisito:** `type` debe ser un tipo completo, `void` (con posibles calificadores *cv*) o un array de longitud desconocida.

`bool __is_polymorphic (type)`

Vale `true` si `type` es una clase polimórfica ([class.virtual]); en los demás casos vale `false`. **Requisito:** si `type` es una clase que no es una unión, debe ser un tipo completo.

`bool __is_standard_layout (type)`

Vale `true` si `type` es un tipo de disposición estándar ([basic.types]); en los demás casos vale `false`. **Requisito:** `type` debe ser un tipo completo, un array de tipos completos o `void` (con posibles calificadores *cv*).

`bool __is_trivial (type)`

Vale `true` si `type` es un tipo trivial ([basic.types]); en los demás casos vale `false`. **Requisito:** `type` debe ser un tipo completo, un array de tipos completos o `void` (con posibles calificadores *cv*).

`bool __is_union (type)`

Vale `true` si `type` es un tipo unión con calificadores *cv* ([basic.compound]); en los demás casos vale `false`.

`bool __underlying_type (type)`

Devuelve el tipo subyacente de `type`. **Requisito:** `type` debe ser un tipo enumerado ([dcl.enum]).

**Nota editorial:** se conserva la firma con retorno `bool` del Texinfo, aunque la descripción indique que el resultado es un tipo.

`bool __integer_pack (length)`

Cuando se usa como patrón de una expansión de paquete dentro de una definición de plantilla, se expande a un paquete de argumentos de plantilla que contiene los enteros de `0` a `length-1`. Permite implementar de forma eficiente `std::make_integer_sequence`.

<!-- Bloque 0342, extend.texi 31544–31609 -->

<a id="bloque-0342"></a>

`bool __is_same (type1, type2)`

Rasgo binario: vale `true` cuando `type1` y `type2` son el mismo tipo.

`size_t __builtin_structured_binding_size (type)`

Devuelve el número de componentes de la vinculación estructurada ([dcl.struct.bind]) de `type`. Si el tipo no admite ese número, se emite un error salvo en contextos SFINAE.

<!-- @node Deprecated Features -->

<!-- @section Deprecated Features -->

## 8.10. Características obsoletas

Cuando el lenguaje C++ aún evolucionaba, se amplió el compilador GNU de C++ para experimentar con nuevas características. Una vez completado el estándar, algunas quedaron sustituidas por alternativas mejores. Su uso puede provocar una advertencia de que desaparecerán en una versión futura; otras ya pueden haberse eliminado.

G++ permite sobrescribir una función virtual que devuelve `void *` con otra que devuelve un tipo de puntero distinto. Esta ampliación de las reglas de covarianza del tipo de retorno está obsoleta y se eliminará en una versión futura.

El uso de argumentos predeterminados en punteros a funciones, declaraciones `typedef` de funciones y otros lugares donde el estándar no los permite está obsoleto y se eliminará en una versión futura de G++.

G++ permite colocar atributos después de un inicializador directo entre paréntesis, por ejemplo `int f (0) __attribute__ ((something));`. La extensión se ignora desde G++ 3.3 y está obsoleta.

G++ permite que las estructuras y uniones anónimas tengan miembros distintos de los miembros de datos públicos no estáticos (campos). Estas extensiones están obsoletas.

<!-- @node Backwards Compatibility -->

<!-- @section Backwards Compatibility -->

## 8.11. Compatibilidad con versiones anteriores

<!-- @cindex Backwards Compatibility -->

<!-- @cindex ARM [Annotated C++ Reference Manual] -->

Con un estándar ISO definitivo de C++, G++ dispone de una especificación a la que ajustarse. El lenguaje evolucionó con el tiempo: ya no se aceptan características de borradores anteriores, como el ARM (*Annotated C++ Reference Manual*). Para compilar código escrito para esos borradores, G++ proporciona mecanismos de compatibilidad. **Cualquiera de estas características puede desaparecer en versiones futuras de G++.** Deben considerarse obsoletas. Véanse las [características obsoletas](#810-características-obsoletas).

**Ámbito implícito del lenguaje C**

Las cabeceras antiguas de sistemas C no declaraban un ámbito `extern "C" {…}` para fijar el lenguaje. En esos sistemas, todas las cabeceras del sistema se sitúan implícitamente dentro de un ámbito de lenguaje C. Sus prototipos deben especificar correctamente los tipos de los argumentos de las funciones; no se puede usar `()` para indicar una lista de argumentos no especificada.

<!-- @c  LocalWords:  emph deftypefn builtin ARCv2EM SIMD builtins msimd -->

<!-- @c  LocalWords:  typedef v4si v8hi DMA dma vdiwr vdowr -->

**Fin del capítulo 8.** El bloque `0343-09-objc.texi` abre el capítulo 9, *Características de GNU Objective-C*.

---

[Anterior: capítulo 7, Funciones integradas de GCC](07-funciones-integradas.md) · [Índice](README.md) · [Siguiente: capítulo 9, Características de GNU Objective-C](09-caracteristicas-objc.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
