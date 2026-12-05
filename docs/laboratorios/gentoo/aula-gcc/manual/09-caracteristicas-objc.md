# 9. Características de GNU Objective-C

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción directa completa según la cola Texinfo, bloques 0343–0347, apartados 9.1–9.10. Traducción no oficial asistida por IA, pendiente de revisión humana y cotejo HTML íntegro.
**Original:** [objc.texi, líneas 1–1210](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/objc.texi#L1-L1210), blob `b87f9db480a6d8249f896ed06885d9b908aec710`.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0343, objc.texi 1–280 -->
<a id="bloque-0343"></a>

<!-- @node Objective-C -->
<!-- @comment node-name, next, previous, up -->
<!-- @chapter GNU Objective-C Features -->

Este documento tiene por objeto describir algunas características de GNU Objective-C. No pretende enseñar Objective-C. Existen varios recursos en Internet que presentan el lenguaje.

<!--
@menu
* GNU Objective-C runtime API::
* Executing code before main::
* Type encoding::
* Garbage Collection::
* Constant string objects::
* compatibility_alias::
* Exceptions::
* Synchronization::
* Fast enumeration::
* Messaging with the GNU Objective-C runtime::
@end menu
-->

## 9.1. API del entorno de ejecución de GNU Objective-C

<!-- @node GNU Objective-C runtime API -->

Este apartado es específico del entorno de ejecución de GNU Objective-C. Si utiliza un entorno de ejecución distinto, puede omitirlo.

El entorno de ejecución de GNU Objective-C proporciona una API que permite interactuar con el sistema de ejecución de Objective-C, consultar las estructuras activas en tiempo de ejecución e incluso manipularlas. Esto permite, por ejemplo, inspeccionar y recorrer clases, métodos y protocolos; definir nuevas clases o nuevos métodos, e incluso modificar clases o protocolos existentes.

Si utiliza una biblioteca «Foundation» como GNUstep-Base, esta le proporcionará un amplio conjunto de funcionalidades para realizar la mayor parte de las tareas de inspección, y probablemente solo necesite acceso directo a la API del entorno de ejecución de GNU Objective-C para definir nuevas clases o métodos.

<!--
@menu
* Modern GNU Objective-C runtime API::
* Traditional GNU Objective-C runtime API::
@end menu
-->

### 9.1.1. API moderna del entorno de ejecución de GNU Objective-C

<!-- @node Modern GNU Objective-C runtime API -->

El entorno de ejecución de GNU Objective-C proporciona una API similar a la que ofrece el entorno de ejecución de Objective-C «Objective-C 2.0» de Apple/NeXT. La API está documentada en los archivos de cabecera públicos del entorno de ejecución de GNU Objective-C:

- `objc/objc.h`: es la cabecera básica de Objective-C, que define los tipos básicos de Objective-C, como `id`, `Class` y `BOOL`. Debe incluir esta cabecera para hacer casi cualquier cosa con Objective-C.
- `objc/runtime.h`: esta cabecera declara la mayoría de las funciones de la API pública del entorno de ejecución que permiten inspeccionar y manipular las estructuras de datos del entorno de ejecución de Objective-C. Estas funciones están bastante estandarizadas entre los entornos de ejecución de Objective-C y son casi idénticas a las del entorno de ejecución de Objective-C de Apple/NeXT. No declara funciones de ciertas áreas especializadas (construcción y reenvío de invocaciones de mensajes, gestión de hilos), que se encuentran en las demás cabeceras que se indican a continuación. Debe incluir `objc/objc.h` y `objc/runtime.h` para utilizar cualquiera de las funciones, como `class_getName()`, declaradas en `objc/runtime.h`.
- `objc/message.h`: esta cabecera declara funciones públicas utilizadas para construir, descomponer y reenviar invocaciones de mensajes. Como el envío de mensajes se realiza de manera bastante distinta en diferentes entornos de ejecución, las funciones de esta cabecera son específicas de la implementación del entorno de ejecución de GNU Objective-C.
- `objc/objc-exception.h`: esta cabecera declara algunas funciones públicas relacionadas con las excepciones de Objective-C. Por ejemplo, las funciones de esta cabecera permiten lanzar una excepción de Objective-C desde código C/C++ ordinario.
- `objc/objc-sync.h`: esta cabecera declara algunas funciones públicas relacionadas con la sintaxis `@synchronized()` de Objective-C, que permiten emular un bloque `@synchronized()` de Objective-C en código C/C++ ordinario.
- `objc/thr.h`: esta cabecera declara una capa de la API pública del entorno de ejecución para la gestión de hilos que solo proporciona el entorno de ejecución de GNU Objective-C. Declara funciones como `objc_mutex_lock()`, que proporcionan un conjunto de funciones de gestión de hilos independiente de la plataforma.

Los archivos de cabecera contienen documentación detallada de cada función de la API del entorno de ejecución de GNU Objective-C.

### 9.1.2. API tradicional del entorno de ejecución de GNU Objective-C

<!-- @node Traditional GNU Objective-C runtime API -->

El entorno de ejecución de GNU Objective-C proporcionaba anteriormente una API diferente, que llamamos API «tradicional» del entorno de ejecución de GNU Objective-C. Las funciones pertenecientes a esta API son fáciles de reconocer porque utilizan una convención de nombres distinta, como `class_get_super_class()` (API tradicional) en lugar de `class_getSuperclass()` (API moderna). El software que utiliza esta API incluye el archivo `objc/objc-api.h`, donde está declarada.

A partir de GCC 4.7.0, la API tradicional del entorno de ejecución de GNU ya no está disponible.

## 9.2. `+load`: ejecución de código antes de `main`

<!-- @node Executing code before main -->

Este apartado es específico del entorno de ejecución de GNU Objective-C. Si utiliza un entorno de ejecución distinto, puede omitirlo.

El entorno de ejecución de GNU Objective-C proporciona un mecanismo que permite ejecutar código antes de que la ejecución del programa entre en la función `main`. El código se ejecuta por cada clase y por cada categoría, mediante un método especial de clase, `+load`.

Este mecanismo resulta muy útil si desea inicializar variables globales a las que el programa pueda acceder directamente, sin enviar antes un mensaje a la clase. La forma habitual de inicializar variables globales, en el método `+initialize`, podría no ser útil porque `+initialize` solo se invoca cuando se envía el primer mensaje a un objeto de clase, lo que en algunos casos podría ser demasiado tarde.

Suponga, por ejemplo, que tiene una clase `FileStream` que declara `Stdin`, `Stdout` y `Stderr` como variables globales, del modo siguiente:

~~~objc
FileStream *Stdin = nil;
FileStream *Stdout = nil;
FileStream *Stderr = nil;

@implementation FileStream

+ (void)initialize
{
    Stdin = [[FileStream new] initWithFd:0];
    Stdout = [[FileStream new] initWithFd:1];
    Stderr = [[FileStream new] initWithFd:2];
}

/* Other methods here */
@end
~~~

En este ejemplo, la inicialización de `Stdin`, `Stdout` y `Stderr` en `+initialize` se produce demasiado tarde. El programador puede enviar un mensaje a uno de estos objetos antes de que las variables se hayan inicializado realmente, enviando así mensajes al objeto `nil`. El método `+initialize` que inicializa efectivamente las variables globales no se invoca hasta que se envía el primer mensaje al objeto de clase. La solución exigiría que estas variables se inicializaran justo antes de entrar en `main`.

La solución correcta del problema anterior consiste en utilizar el método `+load` en lugar de `+initialize`:

~~~objc
@implementation FileStream

+ (void)load
{
    Stdin = [[FileStream new] initWithFd:0];
    Stdout = [[FileStream new] initWithFd:1];
    Stderr = [[FileStream new] initWithFd:2];
}

/* Other methods here */
@end
~~~

`+load` es un método que las categorías no sobrescriben. Si tanto una clase como una categoría de dicha clase implementan `+load`, se invocan ambos métodos. Esto permite realizar inicializaciones adicionales en una categoría.

Este mecanismo no pretende sustituir a `+initialize`. Debe conocer sus limitaciones cuando decida utilizarlo en lugar de `+initialize`.

<!--
@menu
* What you can and what you cannot do in +load::
@end menu
-->

### 9.2.1. Qué puede y qué no puede hacer en `+load`

<!-- @node What you can and what you cannot do in +load -->

`+load` debe utilizarse únicamente como último recurso. Como se ejecuta muy pronto, la mayor parte de los mecanismos del entorno de ejecución de Objective-C no estarán preparados cuando se ejecute `+load`; por tanto, `+load` funciona mejor para ejecutar código C independiente del entorno de ejecución de Objective-C.

La implementación de `+load` en el entorno de ejecución de GNU garantiza lo siguiente:

- Puede escribir cualquier código C que desee.
- Puede asignar memoria a objetos y enviarles mensajes cuando su clase está implementada en el mismo archivo.
- La implementación de `+load` de todas las superclases de una clase se ejecuta antes de que se ejecute el `+load` de dicha clase.
- La implementación de `+load` de una clase se ejecuta antes que la implementación de `+load` de cualquier categoría.

En particular, no se garantizan las siguientes operaciones, aunque puedan funcionar en un caso concreto:

- Asignar memoria a objetos arbitrarios o enviarles mensajes.
- Asignar memoria a objetos o enviarles mensajes cuando sus clases tienen una categoría implementada en el mismo archivo.
- Enviar mensajes a cadenas constantes de Objective-C (`@"this is a constant string"`).

Al escribir el `+load` de una clase, no debe presuponer nada sobre la recepción de `+load` en clases hermanas. No se garantiza el orden en que las clases hermanas reciben `+load`.

El orden en el que se invocan `+load` y `+initialize` puede resultar problemático si dicho orden importa. Si no asigna memoria a objetos dentro de `+load`, se garantiza que `+load` se invoque antes que `+initialize`. Si crea un objeto dentro de `+load`, el método `+initialize` de la clase del objeto se invoca aunque no se haya invocado `+load`. Observe que, si invoca explícitamente `+load` en una clase, se invocará primero `+initialize`. Para evitar posibles problemas, intente implementar solo uno de estos métodos.

El método `+load` también se invoca cuando se carga dinámicamente un paquete (bundle) en un programa en ejecución. Esto sucede automáticamente, sin ninguna operación por su parte. Cuando escriba paquetes y necesite escribir `+load`, podrá crear objetos y enviar mensajes de forma segura a aquellos cuyas clases ya existan en el programa en ejecución. Las mismas restricciones anteriores se aplican a las clases definidas en el paquete.

<!-- Bloque 0344, objc.texi 281–582 -->
<a id="bloque-0344"></a>

## 9.3. Codificación de tipos

<!-- @node Type encoding -->

Este es un apartado avanzado. El compilador y el entorno de ejecución utilizan extensamente las codificaciones de tipos, pero por lo general no es necesario conocerlas para utilizar Objective-C.

El compilador de Objective-C genera codificaciones para todos los tipos. Estas se utilizan en tiempo de ejecución para obtener información sobre selectores y métodos, así como sobre objetos y clases.

Los tipos se codifican de la siguiente manera:

| Tipo | Codificación |
|---|---|
| `_Bool` | `B` |
| `char` | `c` |
| `unsigned char` | `C` |
| `short` | `s` |
| `unsigned short` | `S` |
| `int` | `i` |
| `unsigned int` | `I` |
| `long` | `l` |
| `unsigned long` | `L` |
| `long long` | `q` |
| `unsigned long long` | `Q` |
| `float` | `f` |
| `double` | `d` |
| `long double` | `D` |
| `void` | `v` |
| `id` | `@` |
| `Class` | `#` |
| `SEL` | `:` |
| `char*` | `*` |
| `enum` | Se codifica exactamente como el tipo entero que utiliza el compilador, que depende de los valores de la enumeración. A menudo utiliza `unsigned int`, que se codifica como `I`. |
| Tipo desconocido | `?` |
| Tipos complejos | `j` seguido del tipo interno. Por ejemplo, `_Complex double` se codifica como «jd». |
| Campos de bits | `b` seguido de la posición inicial, el tipo y el tamaño del campo de bits (la codificación de campos de bits cambió respecto de la del compilador de NeXT; véase más adelante). |

La codificación de campos de bits ha cambiado para que las funciones del entorno de ejecución que calculan tamaños y alineaciones de tipos que contienen campos de bits puedan tratarlos correctamente. La codificación anterior contenía únicamente el tamaño del campo. Con solo esta información no es posible calcular de manera fiable el tamaño ocupado por el campo de bits. Esto es muy importante en presencia del recolector de basura de Boehm, porque los objetos se asignan utilizando el mecanismo de memoria tipada disponible en este recolector. La asignación de memoria tipada requiere información sobre dónde se encuentran los punteros dentro del objeto.

La posición en el campo de bits es la posición, contada en bits, del bit más próximo al principio de la estructura.

Los tipos no atómicos se codifican de la siguiente manera:

| Tipo | Codificación |
|---|---|
| Punteros | `^` seguido del tipo apuntado. |
| Arrays | `[` seguido del número de elementos del array, del tipo de los elementos y de `]`. |
| Estructuras | `{` seguido del nombre de la estructura (o `?` si no tiene nombre), el signo `=`, el tipo de los miembros y `}`. |
| Uniones | `(` seguido del nombre de la estructura (o `?` si la unión no tiene nombre), el signo `=`, el tipo de los miembros y `)`. |
| Vectores | `![` seguido de vector_size (número de bytes que componen el vector), una coma, la alineación del vector en bytes, el tipo de los elementos y `]`. |

A continuación se muestran algunos tipos y sus codificaciones, tal como las genera el compilador en una máquina i386:


~~~objc
int a[10];
~~~

Codificación del compilador: `[10i]`.


~~~objc
struct {
  int i;
  float f[3];
  int a:3;
  int b:2;
  char c;
}
~~~

Codificación del compilador: `{?=i[3f]b128i3b131i2c}`.


~~~objc
int a __attribute__ ((vector_size (16)));
~~~

Codificación del compilador: `![16,16i]` (la alineación depende de la máquina).

Además de los tipos, el compilador codifica también los especificadores de tipo. La tabla siguiente describe la codificación de los especificadores actuales de Objective-C:

| Especificador | Codificación |
|---|---|
| `const` | `r` |
| `in` | `n` |
| `inout` | `N` |
| `out` | `o` |
| `bycopy` | `O` |
| `byref` | `R` |
| `oneway` | `V` |

Los especificadores de tipo se codifican justo antes del tipo. Sin embargo, a diferencia de los tipos, solo se codifican cuando aparecen en los tipos de los argumentos de métodos.

Observe cómo interactúa `const` con los punteros:


~~~objc
const int
~~~

Codificación: `ri`.


~~~objc
const int*
~~~

Codificación: `^ri`.


~~~objc
int *const
~~~

Codificación: `r^i`.

`const int*` es un puntero a un `const int` y por tanto se codifica como `^ri`. En cambio, `int* const` es un puntero `const` a un `int` y por tanto se codifica como `r^i`.

Por último, existe una complicación al codificar `const char *` frente a `char * const`. Como `char *` se codifica como `*` y no como `^c`, no hay forma de expresar si `r` se aplica al puntero o al objeto apuntado.

Por ello se adopta la convención de que `r*` significa `const char *` (puesto que es lo que se quiere expresar con mayor frecuencia), y no hay forma de codificar `char *const`. Este se codificaría simplemente como `*` y se perdería `const`.

<!--
@menu
* Legacy type encoding::
* @@encode::
* Method signatures::
@end menu
-->

### 9.3.1. Codificación histórica de tipos

<!-- @node Legacy type encoding -->

Por desgracia, históricamente GCC tenía varios errores en su código de codificación. El entorno de ejecución de NeXT espera que GCC emita codificaciones de tipos en ese formato histórico (compatible con GCC-3.3), de modo que, cuando se utiliza dicho entorno de ejecución, GCC introduce deliberadamente varias codificaciones incorrectas:

- El calificador de solo lectura del objeto apuntado se emite antes de «^». Se ignora el calificador de solo lectura del propio puntero, salvo que sea un typedef. Además, «r» solo se emite para el tipo más externo.
- Los long de 32 bits se codifican como «l» o «L», pero no siempre. Para typedefs, el compilador utiliza «i» o «I» en su lugar si codifica un campo de estructura o un puntero.
- Los `enum` se codifican siempre como «i» (int), aunque sean realmente unsigned o long.

Además, el entorno de ejecución de NeXT utiliza una codificación diferente para los campos de bits: los codifica como `b` seguido del tamaño, sin desplazamiento en bits ni tipo subyacente del campo.

### 9.3.2. `@encode`

<!-- @node @@encode -->

GNU Objective-C admite la sintaxis `@encode`, que permite crear una codificación de tipo a partir de un tipo C/Objective-C. Por ejemplo, el compilador convierte `@encode(int)` en `"i"`.

`@encode` no admite calificadores de tipo distintos de `const`. Por ejemplo, `@encode(const char*)` es válido y se compila como `"r*"`, mientras que `@encode(bycopy char *)` no es válido y provocará un error de compilación.

### 9.3.3. Firmas de métodos

<!-- @node Method signatures -->

Este apartado documenta la codificación de los tipos de métodos, que rara vez se necesita para utilizar Objective-C. Conviene omitirlo en una primera lectura; el entorno de ejecución proporciona funciones que trabajan sobre métodos y pueden recorrer la lista de parámetros e interpretarlos por usted. Estas funciones forman parte de la «API» pública y son la forma preferida de interactuar con las firmas de métodos desde código de usuario.

Pero si necesita depurar un problema con las firmas de métodos y conocer cómo se implementan (es decir, la «ABI»), siga leyendo.

Los métodos tienen su «firma» codificada y puesta a disposición del entorno de ejecución. La «firma» codifica toda la información necesaria para construir dinámicamente invocaciones del método en tiempo de ejecución: tipo de retorno y argumentos.

La «firma» es una cadena terminada en nulo, compuesta por lo siguiente:

- El tipo de retorno, incluidos los calificadores de tipo. Por ejemplo, un método que devuelve `int` tendría aquí `i`.
- El tamaño total (en bytes) necesario para pasar todos los parámetros. Esto incluye los dos parámetros ocultos (el objeto `self` y el selector de método `_cmd`).
- Cada argumento, con la codificación del tipo seguida de su desplazamiento (en bytes) en la lista de parámetros.

Por ejemplo, un método sin argumentos que devuelve `int` tendría la firma `i8@0:4` si el tamaño de un puntero es 4. La firma se interpreta de la siguiente manera: `i` es el tipo de retorno (un `int`), `8` es el tamaño total de los parámetros en bytes (dos punteros de tamaño 4 cada uno), `@0` es el primer parámetro (un objeto en el desplazamiento de byte `0`) y `:4` es el segundo parámetro (un `SEL` en el desplazamiento de byte `4`).

Puede encontrar fácilmente más ejemplos ejecutando el programa «strings» sobre un archivo objeto de Objective-C compilado por GCC. Verá muchas cadenas parecidas a `i8@0:4`. Son firmas de métodos de Objective-C.


<!-- Bloque 0345, objc.texi 583–827 -->
<a id="bloque-0345"></a>

## 9.4. Recolección de basura

<!-- @node Garbage Collection -->

Este apartado es específico del entorno de ejecución de GNU Objective-C. Si utiliza otro entorno de ejecución, puede omitirlo.

Se ha añadido soporte para la recolección de basura en el entorno de ejecución de GNU mediante un potente recolector conservador, conocido como recolector de basura conservador de Boehm-Demers-Weiser.

Para habilitar su soporte debe configurar el compilador utilizando un argumento adicional, `--enable-objc-gc`. Esto construirá la biblioteca boehm-gc y una biblioteca adicional del entorno de ejecución que incorpora varias mejoras para soportar el recolector de basura. La nueva biblioteca tiene un nombre nuevo, `libobjc_gc.a`, para no entrar en conflicto con la biblioteca sin recolección de basura.

Cuando se utiliza el recolector de basura, los objetos se asignan mediante el denominado mecanismo de asignación de memoria tipada disponible en el recolector Boehm-Demers-Weiser. Este modo requiere información precisa sobre dónde se encuentran los punteros dentro de los objetos. Esta información se calcula una vez por clase, inmediatamente después de que se haya inicializado la clase.

Existe una nueva función del entorno de ejecución, `class_ivar_set_gcinvisible()`, que puede utilizarse para declarar una referencia denominada *puntero débil*. Tal puntero queda básicamente oculto para el recolector de basura; esto puede ser útil en ciertas situaciones, especialmente cuando se desea llevar un seguimiento de los objetos asignados pero permitir que se recolecten. Esta clase de punteros solo puede ser miembro de objetos; no se puede declarar un puntero global como referencia débil. Todo tipo que sea un tipo puntero puede declararse puntero débil, incluidos `id`, `Class` y `SEL`.

He aquí un ejemplo de cómo utilizar esta característica. Suponga que desea implementar una clase cuyas instancias mantengan una referencia de puntero débil; la siguiente clase lo hace:


~~~objc
@interface WeakPointer : Object
{
    const void* weakPointer;
}

- initWithPointer:(const void*)p;
- (const void*)weakPointer;
@end


@implementation WeakPointer

+ (void)initialize
{
  if (self == objc_lookUpClass ("WeakPointer"))
    class_ivar_set_gcinvisible (self, "weakPointer", YES);
}

- initWithPointer:(const void*)p
{
  weakPointer = p;
  return self;
}

- (const void*)weakPointer
{
  return weakPointer;
}

@end
~~~

Los punteros débiles se soportan mediante un nuevo carácter especificador de tipo, representado por el carácter `!`. La función `class_ivar_set_gcinvisible()` añade o elimina este especificador en la cadena de descripción del tipo de la variable de instancia cuyo nombre se pasa como argumento.

## 9.5. Objetos de cadena constante

<!-- @node Constant string objects -->

GNU Objective-C proporciona objetos de cadena constante que genera directamente el compilador. Se declara un objeto de cadena constante anteponiendo el carácter `@` a una cadena constante de C:


~~~objc
id myString = @"this is a constant string object";
~~~

Los objetos de cadena constante son por defecto instancias de la clase `NXConstantString`, proporcionada por el entorno de ejecución de GNU Objective-C. Para obtener la definición de esta clase debe incluir el archivo de cabecera `objc/NXConstStr.h`.

Las bibliotecas definidas por el usuario pueden querer implementar su propia clase de cadena constante. Para poder darles soporte, el compilador GNU Objective-C proporciona una nueva opción de línea de órdenes, `-fconstant-string-class=class-name`. La clase proporcionada debe ajustarse a una estructura estricta, la misma que la de `NXConstantString`:


~~~objc
@interface MyConstantStringClass
{
  Class isa;
  char *c_string;
  unsigned int len;
}
@end
~~~

`NXConstantString` hereda de `Object`; las bibliotecas de clases del usuario pueden optar por que la clase personalizada de cadena constante herede de una clase diferente de `Object`. No hay requisitos respecto de los métodos que debe implementar la clase de cadena constante, pero la disposición final de las variables de instancia de la clase debe ser compatible con la estructura dada.

Cuando el compilador crea el objeto de cadena constante asignado estáticamente, el compilador rellenará el campo `c_string` con la cadena; rellenará el campo `length` con la longitud de la cadena; rellenará el puntero `isa` con `NULL` y, más tarde, la biblioteca del entorno de ejecución de GNU Objective-C lo ajustará automáticamente en tiempo de ejecución para que apunte a la clase establecida por la opción `-fconstant-string-class` al cargar el archivo objeto (si se pregunta cómo funciona internamente, el compilador guarda el nombre de la clase que se va a utilizar y la lista de objetos estáticos que hay que ajustar en un lugar del archivo objeto donde la biblioteca del entorno de ejecución de GNU los encontrará en tiempo de ejecución).

<!-- Nota editorial: el original usa len en el ejemplo y length en la explicación; se conservan ambos sin rectificar. -->

Como resultado, cuando se compila un archivo con la opción `-fconstant-string-class`, todos los objetos de cadena constante serán instancias de la clase especificada como argumento de esta opción. Es posible tener varias unidades de compilación que hagan referencia a distintas clases de cadena constante; ni el compilador ni el enlazador imponen restricciones al respecto.

## 9.6. `compatibility_alias`

<!-- @node compatibility_alias -->

La palabra clave `@compatibility_alias` permite definir un nombre de clase como equivalente a otro. Por ejemplo:


~~~objc
@compatibility_alias WOApplication GSWApplication;
~~~

indica al compilador que cada vez que encuentre `WOApplication` como nombre de clase debe sustituirlo por `GSWApplication` (es decir, `WOApplication` no es más que un alias de `GSWApplication`).

Existen algunas restricciones sobre cómo puede utilizarse:

- `WOApplication` (el alias) no debe ser una clase existente;
- `GSWApplication` (la clase real) debe ser una clase existente.

## 9.7. Excepciones

<!-- @node Exceptions -->

GNU Objective-C proporciona soporte de excepciones integrado en el lenguaje, como en el siguiente ejemplo:


~~~objc
@try {
    ...
       @throw expr;
    ...
  }
  @catch (AnObjCClass *exc) {
    ...
      @throw expr;
    ...
      @throw;
    ...
  }
  @catch (AnotherClass *exc) {
    ...
  }
  @catch (id allOthers) {
    ...
  }
  @finally {
    ...
      @throw expr;
    ...
  }
~~~

La sentencia `@throw` puede aparecer en cualquier lugar de un programa Objective-C u Objective-C++; cuando se utiliza dentro de un bloque `@catch`, `@throw` puede aparecer sin argumento (como se muestra arriba), en cuyo caso se volverá a lanzar el objeto capturado por `@catch`.

Observe que con este esquema solo pueden lanzarse y capturarse (punteros a) objetos Objective-C. Cuando se lanza un objeto, lo capturará la cláusula `@catch` más próxima capaz de tratar objetos de ese tipo, de forma análoga a cómo funcionan los bloques `catch` en C++ y Java. También se puede proporcionar una cláusula `@catch(id ...)` (como se muestra arriba) para capturar todas las excepciones de Objective-C que no hayan capturado las cláusulas `@catch` anteriores (si las hay).

La cláusula `@finally`, si está presente, se ejecutará al salir de la sección `@try ... @catch` inmediatamente anterior. Esto sucederá independientemente de que se lancen, capturen o vuelvan a lanzar excepciones dentro de la sección `@try ... @catch`, de forma análoga al comportamiento de la cláusula `finally` en Java.

Hay varias advertencias sobre el uso del nuevo mecanismo de excepciones:

- Debe utilizarse la opción de línea de órdenes `-fobjc-exceptions` al compilar archivos Objective-C que utilicen excepciones.
- Con el entorno de ejecución de GNU, las excepciones se implementan siempre como excepciones «nativas» y se recomienda utilizar las opciones `-fexceptions` y `-shared-libgcc` al enlazar.
- Con el entorno de ejecución de NeXT, aunque actualmente están diseñadas para ser compatibles a nivel binario con los modismos al estilo de `NS_HANDLER` proporcionados por la clase `NSException`, las nuevas excepciones solo pueden utilizarse en Mac OS X 10.3 (Panther) y sistemas posteriores, debido a la funcionalidad adicional necesaria en el entorno de ejecución de Objective-C de NeXT.
- Como se mencionó antes, las nuevas excepciones no admiten el tratamiento de tipos distintos de objetos Objective-C. Además, cuando se utilizan desde Objective-C++, el modelo de excepciones de Objective-C no interopera actualmente con las excepciones de C++. Esto significa que no se puede lanzar (`@throw`) una excepción desde Objective-C y capturarla (`catch`) en C++, ni viceversa (es decir, `throw ... @catch`).


<!-- Bloque 0346, objc.texi 828–1077 -->
<a id="bloque-0346"></a>

## 9.8. Sincronización

<!-- @node Synchronization -->

GNU Objective-C proporciona soporte para bloques sincronizados:


~~~objc
@synchronized (ObjCClass *guard) {
    ...
  }
~~~

Al entrar en el bloque `@synchronized`, un hilo de ejecución comprobará primero si otro hilo ha colocado un bloqueo sobre el objeto `guard` correspondiente. Si es así, el hilo actual esperará hasta que el otro hilo libere su bloqueo. Una vez que `guard` esté disponible, el hilo actual colocará su propio bloqueo sobre él, ejecutará el código contenido en el bloque `@synchronized` y finalmente liberará el bloqueo (haciendo así que `guard` quede disponible para otros hilos).

A diferencia de Java, Objective-C no permite marcar métodos completos como `@synchronized`. Observe que se permite lanzar excepciones fuera de bloques `@synchronized`, lo que hará que el objeto de guarda se desbloquee correctamente.

Debido a las interacciones entre la sincronización y el tratamiento de excepciones, solo se puede utilizar `@synchronized` al compilar con las excepciones habilitadas, es decir, con la opción de línea de órdenes `-fobjc-exceptions`.

## 9.9. Enumeración rápida

<!-- @node Fast enumeration -->
<!--
@menu
* Using fast enumeration::
* c99-like fast enumeration syntax::
* Fast enumeration details::
* Fast enumeration protocol::
@end menu
-->

### 9.9.1. Uso de la enumeración rápida

<!-- @node Using fast enumeration -->

GNU Objective-C proporciona soporte para la sintaxis de enumeración rápida:


~~~objc
id array = ...;
  id object;

  for (object in array)
  {
    /* Do something with 'object' */
  }
~~~

`array` debe ser un objeto Objective-C (habitualmente un objeto colección, por ejemplo, un array, un diccionario o un conjunto) que implemente el «protocolo de enumeración rápida» (véase más adelante). Si utiliza una biblioteca Foundation como GNUstep Base o Apple Cocoa Foundation, todos los objetos colección de la biblioteca implementan este protocolo y pueden utilizarse de esta manera.

El código anterior recorrería todos los objetos de `array`. Para cada uno de ellos, lo asigna a `object` y luego ejecuta las sentencias `Do something with 'object'`.

He aquí un ejemplo completamente desarrollado que utiliza una biblioteca Foundation (que proporciona la implementación de `NSArray`, `NSString` y `NSLog`):


~~~objc
NSArray *array = [NSArray arrayWithObjects: @"1", @"2", @"3", nil];
  NSString *object;

  for (object in array)
    NSLog (@"Iterating over %@", object);
~~~

### 9.9.2. Sintaxis de enumeración rápida similar a C99

<!-- @node c99-like fast enumeration syntax -->

También se permite una sintaxis de declaración similar a C99:


~~~objc
id array = ...;

  for (id object in array)
  {
    /* Do something with 'object'  */
  }
~~~

Esto es completamente equivalente a:


~~~objc
id array = ...;

  {
    id object;
    for (object in array)
    {
      /* Do something with 'object'  */
    }
  }
~~~

pero puede ahorrar algo de escritura.

Observe que no se requiere la opción `-std=c99` para permitir esta sintaxis en Objective-C.

### 9.9.3. Detalles de la enumeración rápida

<!-- @node Fast enumeration details -->

He aquí una descripción más técnica con todos los pormenores. Considere el código:


~~~objc
for (object expression in collection expression)
  {
    statements
  }
~~~

Esto es lo que sucede al ejecutarlo:

- `collection expression` se evalúa exactamente una vez y el resultado se utiliza como objeto colección que se va a recorrer. Esto significa que es seguro escribir código como `for (object in [NSDictionary keyEnumerator]) ...`.
- El compilador implementa la iteración obteniendo repetidamente lotes de objetos del objeto colección mediante el protocolo de enumeración rápida (véase más adelante) y recorriendo después todos los objetos del lote. Esto es más rápido que una enumeración normal en la que se recuperan los objetos uno a uno (de ahí el nombre «enumeración rápida»).
- Si no hay objetos en la colección, `object expression` se establece en `nil` y el bucle termina inmediatamente.
- Si hay objetos en la colección, para cada objeto de la colección (en el orden en que se devuelven), `object expression` se establece en el objeto y después se ejecuta `statements`.
- `statements` puede contener órdenes `break` y `continue`, que interrumpirán la iteración o saltarán a la siguiente iteración del bucle, tal como se espera.
- Cuando la iteración termina porque no quedan más objetos que recorrer, `object expression` se establece en `nil`. Esto permite determinar si la iteración terminó porque se utilizó una orden `break` (en cuyo caso `object expression` seguirá establecido en el último objeto recorrido) o porque recorrió todos los objetos (en cuyo caso `object expression` se establecerá en `nil`).
- `statements` no debe efectuar ningún cambio en el objeto colección; si lo hace, se produce un error grave y la enumeración rápida termina invocando `objc_enumerationMutation`, una función del entorno de ejecución que normalmente aborta el programa, pero que las bibliotecas Foundation pueden personalizar mediante `objc_set_mutation_handler` para hacer algo distinto, como lanzar una excepción.

### 9.9.4. Protocolo de enumeración rápida

<!-- @node Fast enumeration protocol -->

Si desea que su propio objeto colección pueda utilizarse con enumeración rápida, necesita que implemente el método


~~~objc
- (unsigned long) countByEnumeratingWithState: (NSFastEnumerationState *)state
                                      objects: (id *)objects
                                        count: (unsigned long)len;
~~~

donde `NSFastEnumerationState` debe definirse en su código de la siguiente manera:


~~~objc
typedef struct
{
  unsigned long state;
  id            *itemsPtr;
  unsigned long *mutationsPtr;
  unsigned long extra[5];
} NSFastEnumerationState;
~~~

Si en su código no se define `NSFastEnumerationState`, el compilador sustituirá automáticamente `NSFastEnumerationState *` por `struct __objcFastEnumerationState *`, cuyo tipo define silenciosamente el compilador de manera idéntica. Esto puede resultar confuso y recomendamos que defina `NSFastEnumerationState` (como se muestra arriba) en su lugar.

El método se invoca repetidamente durante una enumeración rápida para recuperar lotes de objetos. Cada invocación del método debe recuperar el siguiente lote de objetos.

El valor de retorno del método es el número de objetos en el lote actual; este no debe superar `len`, que es el tamaño máximo del lote solicitado por el invocador. El lote propiamente dicho se devuelve en el campo `itemsPtr` de la estructura `NSFastEnumerationState`.

Para ayudar a devolver los objetos, el array `objects` es un array de C de tamaño `len`, preasignado por el invocador (en la pila). En muchos casos puede colocar los objetos que desea devolver en ese array `objects` y luego hacer `itemsPtr = objects`. Pero no tiene que hacerlo; si su colección ya tiene los objetos que va a devolver en algún tipo de array de C, podría devolverlos desde allí.

Los campos `state` y `extra` de la estructura `NSFastEnumerationState` permiten que su objeto colección lleve un seguimiento del estado de la enumeración. En una implementación sencilla de un array, `state` puede llevar un seguimiento del índice del último objeto devuelto y `extra` puede quedar sin utilizar.

El campo `mutationsPtr` de `NSFastEnumerationState` se utiliza para llevar un seguimiento de las mutaciones. Debe apuntar a un número; antes de trabajar con cada objeto, el bucle de enumeración rápida comprobará que ese número no ha cambiado. Si ha cambiado, se ha producido una mutación y la enumeración rápida se abortará. Así, `mutationsPtr` podría establecerse para apuntar a algún tipo de número de versión de su colección, que se incrementa en uno cada vez que hay un cambio (por ejemplo, cuando se añade o elimina un objeto). O bien, si se conforma con comprobaciones de mutaciones menos estrictas, podría apuntar al número de objetos de su colección o a algún otro valor que pueda comprobarse para efectuar una comprobación aproximada de que la colección no ha mutado.

Por último, observe que hemos declarado el argumento `len` y el valor de retorno como de tipo `unsigned long`. También podrían declararse de tipo `unsigned int` y todo seguiría funcionando.


<!-- Bloque 0347, objc.texi 1078–1210 -->
<a id="bloque-0347"></a>

## 9.10. Envío de mensajes con el entorno de ejecución de GNU Objective-C

<!-- @node Messaging with the GNU Objective-C runtime -->

Este apartado es específico del entorno de ejecución de GNU Objective-C. Si utiliza un entorno de ejecución diferente, puede omitirlo.

La implementación del envío de mensajes en el entorno de ejecución de GNU Objective-C está diseñada para ser portable y, por tanto, se basa en C estándar.

El envío de un mensaje en el entorno de ejecución de GNU Objective-C consta de dos pasos separados. Primero, se realiza una llamada a la función de búsqueda `objc_msg_lookup ()` (o, en el caso de mensajes a super, `objc_msg_lookup_super ()`). Esta función del entorno de ejecución recibe como argumentos el receptor y el selector del método que se va a llamar; devuelve el `IMP`, es decir, un puntero a la función que implementa el método. El segundo paso de la invocación del método consiste en convertir ese puntero a función al tipo de puntero a función adecuado y llamar a la función a la que apunta con los argumentos correctos.

Por ejemplo, cuando el compilador encuentra una invocación de método como `[object init]`, la compila como una llamada a `objc_msg_lookup (object, @selector(init))` seguida de una conversión del valor devuelto al tipo de puntero a función adecuado, y después la llama.

<!--
@menu
* Dynamically registering methods::
* Forwarding hook::
@end menu
-->

### 9.10.1. Registro dinámico de métodos

<!-- @node Dynamically registering methods -->

Si `objc_msg_lookup()` no encuentra una implementación adecuada del método porque el receptor no implementa el método requerido, intenta averiguar si la clase puede registrar dinámicamente el método.

Para ello, el entorno de ejecución comprueba si la clase del receptor implementa el método


~~~objc
+ (BOOL) resolveInstanceMethod: (SEL)selector;
~~~

en el caso de un método de instancia, o


~~~objc
+ (BOOL) resolveClassMethod: (SEL)selector;
~~~

en el caso de un método de clase. Si la clase lo implementa, el entorno de ejecución lo invoca pasando como argumento el selector del método original y, si devuelve `YES`, el entorno de ejecución vuelve a intentar la búsqueda, que ahora podría tener éxito si `+resolveInstanceMethod:` o `+resolveClassMethod:` añadió dinámicamente un método coincidente.

Esto permite a las clases registrar métodos dinámicamente (añadiéndolos a la clase mediante `class_addMethod`) cuando se llaman por primera vez. Para ello, una clase debe implementar `+resolveInstanceMethod:` (o, según el caso, `+resolveClassMethod:`) y hacer que reconozca los selectores de los métodos que pueden registrarse dinámicamente en tiempo de ejecución, los registre y devuelva `YES`. Debe devolver `NO` para los métodos que no registra dinámicamente en tiempo de ejecución.

Si `+resolveInstanceMethod:` (o `+resolveClassMethod:`) no está implementado o devuelve `NO`, el entorno de ejecución intenta entonces utilizar el mecanismo de enganche de reenvío.

Se añadió soporte para `+resolveInstanceMethod:` y `resolveClassMethod:` al entorno de ejecución de GNU Objective-C en la versión 4.6 de GCC.

### 9.10.2. Mecanismo de enganche de reenvío

<!-- @node Forwarding hook -->

El entorno de ejecución de GNU Objective-C proporciona un mecanismo de enganche (hook), llamado `__objc_msg_forward2`, al que llama `objc_msg_lookup()` cuando no puede encontrar una implementación del método en las tablas del entorno de ejecución y después de que se haya intentado llamar a `+resolveInstanceMethod:` y `+resolveClassMethod:` sin conseguir registrar dinámicamente el método.

Para configurar el hook, establezca la variable global `__objc_msg_forward2` a una función con los mismos tipos de argumentos y de retorno de `objc_msg_lookup()`. Cuando `objc_msg_lookup()` no puede encontrar una implementación de método, invoca la función de enganche que usted proporcionó para obtener una implementación de método que devolver. Así, en la práctica, `__objc_msg_forward2` permite ampliar `objc_msg_lookup()` añadiendo código personalizado al que se llama para realizar una búsqueda adicional cuando no se encuentra ninguna implementación estándar del método mediante la búsqueda normal.

Este mecanismo se reserva generalmente para bibliotecas «Foundation» como GNUstep Base, que lo utilizan para implementar su API de alto nivel de reenvío de métodos, habitualmente basada en el método `forwardInvocation:`. Por tanto, salvo que esté implementando su propia biblioteca «Foundation», no debe establecer este hook.

En una implementación típica del reenvío, la función de enganche `__objc_msg_forward2` determina los tipos de argumentos y de retorno del método que se está buscando, crea después una función que recibe esos argumentos y tiene ese tipo de retorno, y la devuelve al invocador. Crear esta función no es trivial y habitualmente se realiza utilizando una biblioteca especializada, como `libffi`.

La implementación del método de reenvío así creada es devuelta por `objc_msg_lookup()` y se ejecuta como si fuera una implementación de método normal. Cuando se llama a la implementación del método de reenvío, normalmente se espera que empaquete todos los argumentos en algún tipo de objeto (habitualmente, un `NSInvocation` en una biblioteca «Foundation») y lo entregue al programador (`forwardInvocation:`), al que entonces se permite manipular la invocación del método mediante una API de alto nivel proporcionada por la biblioteca «Foundation». Por ejemplo, el programador puede querer examinar los argumentos y el nombre de la invocación del método y posiblemente cambiarlos antes de reenviar la invocación a uno o más objetos locales (`performInvocation:`) o incluso a objetos remotos (mediante Distributed Objects o algún otro mecanismo). Cuando todo esto termina, el valor de retorno se pasa de vuelta y debe devolverse correctamente al invocador original.

Observe que actualmente el entorno de ejecución de GNU Objective-C no proporciona soporte para el reenvío o la invocación de métodos aparte del hook `__objc_msg_forward2`.

Si el hook de reenvío no existe o devuelve `NULL`, el entorno de ejecución intenta actualmente reenviar mediante una API antigua y obsoleta y, si eso falla, aborta el programa. En futuras versiones del entorno de ejecución de GNU Objective-C, el entorno de ejecución abortará inmediatamente.


**Fin del capítulo 9.** El bloque `0348-10-compat.texi` abre el capítulo 10, Compatibilidad binaria.

---

[Anterior: capítulo 8, Extensiones del lenguaje C++](08-extensiones-cpp.md) · [Índice](README.md) · [Siguiente: capítulo 10, Compatibilidad binaria](10-compatibilidad-binaria.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
