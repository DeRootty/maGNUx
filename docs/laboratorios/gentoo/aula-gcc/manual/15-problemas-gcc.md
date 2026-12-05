# 15. Causas conocidas de problemas con GCC

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción directa parcial según cola Texinfo, bloques 0359–0361; apartados 15.1–15.7.1. Traducción no oficial asistida por IA, pendiente de revisión humana y cotejo HTML íntegro.
**Original:** [trouble.texi, líneas 1–679](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/trouble.texi#L1-L679), blob `ad13357c30a7540755cbde108c6aa2c121ea111a`.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0359, trouble.texi 1–209 -->
<a id="bloque-0359"></a>

<!--
@node Trouble
@chapter Known Causes of Trouble with GCC
@cindex bugs, known
@cindex installation trouble
@cindex known causes of trouble
@node Actual Bugs
@section Actual Bugs We Haven't Fixed Yet
@node Interoperation
@section Interoperation
@opindex fdollars-in-identifiers
@menu
* Actual Bugs::         Bugs we will fix later.
* Interoperation::      Problems using GCC with other compilers,
                        and with certain linkers, assemblers and debuggers.
* Incompatibilities::   GCC is incompatible with traditional C.
* Fixed Headers::       GCC uses corrected versions of system header files.
                        This is necessary, but doesn't always work smoothly.
* Standard Libraries::  GCC uses the system C library, which might not be
                        compliant with the ISO C standard.
* Disappointments::     Regrettable things we cannot change, but not quite bugs.
* C++ Misunderstandings:: Common misunderstandings with GNU C++.
* Non-bugs::            Things we think are right, but some others disagree.
* Warnings and Errors:: Which problems in your code get warnings,
                        and which get errors.
@end menu
-->

Esta sección describe problemas conocidos que afectan a los usuarios de GCC. La mayoría no son errores de GCC propiamente dichos: si lo fueran, los corregiríamos. Sin embargo, para el usuario el resultado puede ser semejante al de un error.

Algunos de estos problemas se deben a errores de otros programas, otros son funcionalidades ausentes cuya incorporación supone demasiado trabajo y otros son cuestiones en las que las opiniones de las personas difieren sobre qué es mejor.

## 15.1. Errores reales que todavía no hemos corregido

- El script `fixincludes` interactúa mal con los montadores automáticos; si el directorio de archivos de cabecera del sistema se monta automáticamente, tiende a desmontarse mientras se ejecuta `fixincludes`. Esto parecería ser un error del montador automático. No conocemos ninguna buena forma de evitarlo.

## 15.2. Interoperación

Esta sección enumera diversas dificultades encontradas al utilizar GCC junto con otros compiladores o con los ensambladores, enlazadores, bibliotecas y depuradores de determinados sistemas.

- En muchas plataformas, GCC admite una ABI para C++ distinta de la de otros compiladores, de modo que los archivos objeto compilados por GCC no pueden utilizarse con archivos objeto generados por otro compilador de C++.

  Un ámbito donde la diferencia resulta más evidente es la codificación de nombres (*name mangling*). El uso de una codificación distinta es intencional, para protegerle de problemas más sutiles. Los compiladores difieren en numerosos detalles internos de la implementación de C++, entre ellos la disposición de las instancias de clases, la implementación de la herencia múltiple y el tratamiento de las llamadas a funciones virtuales. Si la codificación de nombres fuese la misma, sus programas enlazarían con bibliotecas proporcionadas por otros compiladores, pero fallarían al ejecutarse. De este modo, las bibliotecas incompatibles se detectan en tiempo de enlace, en lugar de en tiempo de ejecución.

- En algunos sistemas BSD, incluidas algunas versiones de Ultrix, el uso del perfilado hace que no se ejecuten los destructores de variables estáticas (utilizados actualmente solo en C++).

- En SPARC, GCC alinea todos los valores de tipo `double` en límites de 8 bytes y espera que todos los `double` estén así alineados. El compilador de Sun suele proporcionar alineación de 8 bytes para los valores `double`, con una excepción: los argumentos de función de tipo `double` pueden no estar alineados.

  Como consecuencia, si una función compilada con Sun CC toma la dirección de un argumento de tipo `double` y pasa ese puntero de tipo `double *` a una función compilada con GCC, desreferenciar el puntero puede provocar una señal fatal.

  Una forma de resolver este problema es compilar todo el programa con GCC. Otra solución es modificar la función compilada con Sun CC para copiar el argumento en una variable local; las variables locales siempre están correctamente alineadas. Una tercera solución es modificar la función que utiliza el puntero para desreferenciarlo mediante la siguiente función `access_double`, en lugar de directamente con `*`:

~~~text
inline double
access_double (double *unaligned_ptr)
{
  union d2i { double d; int i[2]; };

  union d2i *p = (union d2i *) unaligned_ptr;
  union d2i u;

  u.i[0] = p->i[0];
  u.i[1] = p->i[1];

  return u.d;
}
~~~

  También se puede almacenar un valor a través del puntero de manera análoga con la misma unión.

- En Solaris, la función `malloc` de la biblioteca `libmalloc.a` puede asignar memoria alineada únicamente a 4 bytes. Dado que GCC en SPARC supone que los doubles están alineados a 8 bytes, esto puede provocar una señal fatal si se almacenan doubles en memoria asignada por la biblioteca `libmalloc.a`.

  La solución es no utilizar la biblioteca `libmalloc.a`. Utilice en su lugar `malloc` y las funciones relacionadas de `libc.a`; estas no presentan el problema.

- En la máquina HP PA, ADB a veces no funciona con funciones compiladas con GCC. En concreto, no funciona con funciones que utilizan `alloca` o matrices de tamaño variable. Esto se debe a que GCC no genera descriptores de desenrollado de HP-UX para tales funciones. Puede incluso ser imposible generarlos.

- La depuración (`-g`) no se admite en la máquina HP PA, a menos que utilice las herramientas preliminares de GNU.

- Tomar la dirección de una etiqueta puede generar errores del ensamblador PA de HP-UX. GAS para PA no presenta este problema.

- Utilizar parámetros de coma flotante para llamadas indirectas a funciones estáticas no funcionará con el ensamblador HP. Sencillamente no hay forma de que GCC especifique qué registros contienen los argumentos de las funciones estáticas al utilizar ese ensamblador. GAS para PA no presenta este problema.

- En casos extremadamente raros que afectan a algunas funciones muy grandes, puede recibir errores del enlazador HP acerca de un desplazamiento de salto incondicional fuera de límites. Esto ocurría con mayor frecuencia en versiones anteriores de GCC, pero ahora es excepcionalmente raro. Si se encuentra con ello, puede evitarlo reduciendo el tamaño de la función.

- El código compilado por GCC a veces emite advertencias del ensamblador HP-UX de la forma:

~~~text
(warning) Use of GR3 when
  frame >= 8192 may cause conflict.
~~~

  Estas advertencias son inofensivas y pueden ignorarse con seguridad.

- En casos extremadamente raros que afectan a algunas funciones muy grandes, puede recibir errores del ensamblador AIX acerca de un desplazamiento demasiado grande. Si se encuentra con ello, puede evitarlo reduciendo el tamaño de la función.

- La biblioteca `libstdc++.a` de GCC depende de la semántica del enlazador dinámico SVR4, que combina símbolos globales entre bibliotecas y aplicaciones, algo especialmente necesario para el funcionamiento de los flujos de C++. Este no es el comportamiento predeterminado de las bibliotecas compartidas y del enlace dinámico de AIX. En AIX, `libstdc++.a` se construye con el enlace en tiempo de ejecución («runtime-linking») activado para permitir la combinación de símbolos. Para utilizar esta funcionalidad, la aplicación enlazada con `libstdc++.a` debe incluir la opción `-Wl,-brtl` en la línea de enlace. G++ no puede imponerlo porque esta opción puede interferir con la semántica del programa del usuario, y los usuarios no siempre utilizan `g++` para enlazar su aplicación. No se exige que las aplicaciones utilicen `-Wl,-brtl` en la línea de enlace: el resto de la biblioteca `libstdc++.a` que no depende de la semántica de combinación de símbolos seguirá funcionando correctamente.

- Una aplicación puede interponer su propia definición de funciones para las funciones invocadas por `libstdc++.a` con «runtime-linking» activado en AIX. Para conseguirlo, la aplicación debe enlazarse con la opción de enlace en tiempo de ejecución y las funciones deben ser exportadas explícitamente por la aplicación (`-Wl,-brtl,-bE:exportfile`).

- AIX en RS/6000 proporciona soporte (NLS) para entornos fuera de los Estados Unidos. Los compiladores y ensambladores utilizan NLS para admitir representaciones de diversos objetos específicas de la configuración regional, incluidos los números de coma flotante (`.` frente a `,` para separar las fracciones decimales). Se han comunicado problemas en los que la biblioteca enlazada con GCC no produce los mismos formatos de coma flotante que acepta el ensamblador. Si tiene este problema, establezca la variable de entorno `LANG` a `C` o `En_US`.

- Incluso si especifica `-fdollars-in-identifiers`, no puede utilizar correctamente `$` en los identificadores de RS/6000 debido a una restricción del ensamblador IBM. GAS admite estos identificadores.

<!-- Bloque 0360, trouble.texi 210–455 -->
<a id="bloque-0360"></a>

<!--
@node Incompatibilities
@section Incompatibilities of GCC
@cindex incompatibilities of GCC
@opindex traditional
@cindex string constants
@cindex read-only strings
@cindex shared strings
@cindex @code{mktemp}, and constant strings
@cindex @code{sscanf}, and constant strings
@cindex @code{fscanf}, and constant strings
@cindex @code{scanf}, and constant strings
@cindex @code{setjmp} incompatibilities
@cindex @code{longjmp} incompatibilities
@opindex W
@cindex external declaration scope
@cindex scope of external declarations
@cindex declaration scope
@cindex typedef names as function parameters
@cindex whitespace
@cindex apostrophes
@cindex @code{'}
@cindex @code{float} as function value type
@cindex structures
@cindex unions
@opindex fpcc-struct-return
@cindex preprocessing tokens
@cindex preprocessing numbers
-->

## 15.3. Incompatibilidades de GCC

Hay varias incompatibilidades dignas de mención entre GNU C y las versiones K&R (no ISO) de C.

- GCC normalmente hace que las constantes de cadena sean de solo lectura. Si se utilizan varias constantes de cadena de apariencia idéntica, GCC almacena una sola copia de la cadena.

  Una consecuencia es que no puede llamar a `mktemp` con una constante de cadena como argumento. La función `mktemp` siempre altera la cadena a la que apunta su argumento.

  Otra consecuencia es que `sscanf` no funciona en algunos sistemas muy antiguos cuando se le pasa una constante de cadena como cadena de control de formato o como entrada. Esto se debe a que `sscanf` intenta escribir incorrectamente en la constante de cadena. Lo mismo sucede con `fscanf` y `scanf`.

  La solución a estos problemas es modificar el programa para utilizar variables de matriz de `char` con cadenas de inicialización para estos fines, en lugar de constantes de cadena.

- `-2147483648` es positivo.

  Esto se debe a que 2147483648 no cabe en el tipo `int`, por lo que (siguiendo las reglas de ISO C) su tipo de datos es `unsigned long int`. Negar este valor produce de nuevo 2147483648.

- GCC no sustituye los argumentos de las macros cuando aparecen dentro de constantes de cadena. Por ejemplo, la siguiente macro en GCC:

~~~text
#define foo(a) "a"
~~~

  producirá la salida `"a"` independientemente del valor del argumento a.

- Cuando utiliza `setjmp` y `longjmp`, las únicas variables automáticas que se garantiza que permanecen válidas son las declaradas `volatile`. Esto es una consecuencia de la asignación automática de registros. Considere esta función:

~~~text
jmp_buf j;

foo ()
{
  int a, b;

  a = fun1 ();
  if (setjmp (j))
    return a;

  a = fun2 ();
  /* longjmp (j) may occur in fun3. */
  return a + fun3 ();
}
~~~

  Aquí, a puede recuperarse o no a su primer valor cuando ocurre el `longjmp`. Si a se asigna a un registro, se restaura su primer valor; en caso contrario, conserva el último valor almacenado en ella.

  Si utiliza la opción `-W` junto con `-O`, recibirá una advertencia cuando GCC considere que podría producirse un problema semejante.

- Los programas que utilizan directivas del preprocesador en mitad de argumentos de macros no funcionan con GCC. Por ejemplo, un programa como este no funcionará:

~~~text
foobar (
#define luser
        hack)
~~~

  ISO C no permite tal construcción.

- Los compiladores K&R permiten que los comentarios atraviesen un límite de inclusión (es decir, que comiencen en un archivo incluido y terminen en el archivo que lo incluye).

- Las declaraciones de variables y funciones externas dentro de un bloque se aplican únicamente al bloque que contiene la declaración. En otras palabras, tienen el mismo ámbito que cualquier otra declaración en ese lugar.

  En otros compiladores de C, una declaración `extern` afecta a todo el resto del archivo incluso si se encuentra dentro de un bloque.

- En C tradicional, se puede combinar `long`, etc., con un nombre typedef, como se muestra aquí:

~~~text
typedef int foo;
typedef long foo bar;
~~~

  En ISO C esto no está permitido: `long` y otros modificadores de tipo requieren un `int` explícito.

- PCC permite utilizar nombres typedef como parámetros de función.

- C tradicional permite que el siguiente par erróneo de declaraciones aparezca junto en un ámbito dado:

~~~text
typedef int foo;
typedef foo foo;
~~~

- GCC trata todos los caracteres de los identificadores como significativos. Según K&R-1 (2.2), «No son significativos más que los primeros ocho caracteres, aunque pueden utilizarse más». También según K&R-1 (2.2), «Un identificador es una secuencia de letras y dígitos; el primer carácter debe ser una letra. El guion bajo _ cuenta como una letra», pero GCC también permite signos de dólar en identificadores.

- PCC permite espacios en blanco en mitad de operadores de asignación compuesta como `+=`. GCC, de acuerdo con el estándar ISO, no lo permite.

- GCC se queja de las constantes de carácter sin terminar dentro de condicionales de preprocesamiento que fallan. Algunos programas tienen comentarios en inglés encerrados en condicionales que se garantiza que fallarán; si estos comentarios contienen apóstrofos, GCC probablemente notificará un error. Por ejemplo, este código produciría un error:

~~~text
#if 0
You can't expect this to work.
#endif
~~~

  La mejor solución a tal problema consiste en colocar el texto en un comentario real de C delimitado por `/*...*/`.

- Muchos programas de usuario contienen la declaración `long time ();`. En el pasado, los archivos de cabecera de muchos sistemas no declaraban realmente `time`, de modo que no importaba qué tipo declarase su programa como tipo de retorno. Pero en sistemas con cabeceras ISO C, `time` se declara con retorno `time_t`, y si este no es el mismo que `long`, entonces `long time ();` es erróneo.

  La solución es modificar su programa para utilizar las cabeceras de sistema apropiadas (`<time.h>` en sistemas con cabeceras ISO C) y no declarar `time` si los archivos de cabecera del sistema lo declaran, o, en su defecto, utilizar `time_t` como tipo de retorno de `time`.

- Al compilar funciones que devuelven `float`, PCC lo convierte en un double. GCC devuelve realmente un `float`. Si le preocupa la compatibilidad con PCC, debería declarar sus funciones para que devuelvan `double`; también puede expresar exactamente lo que quiere decir.

- Al compilar funciones que devuelven estructuras o uniones, el código de salida de GCC normalmente utiliza un método diferente del empleado en la mayoría de las versiones de Unix. Como resultado, el código compilado con GCC no puede llamar a una función que devuelve una estructura compilada con PCC, ni a la inversa.

  El método utilizado por GCC es el siguiente: una estructura o unión de 1, 2, 4 u 8 bytes de longitud se devuelve como un escalar. Una estructura o unión de cualquier otro tamaño se almacena en una dirección suministrada por quien llama (normalmente en un registro especial y fijo, pero en algunas máquinas se pasa en la pila). El hook del objetivo `TARGET_STRUCT_VALUE_RTX` indica a GCC dónde pasar esta dirección.

  Por el contrario, PCC en la mayoría de las máquinas objetivo devuelve estructuras y uniones de cualquier tamaño copiando los datos en un área de almacenamiento estático y devolviendo después la dirección de ese almacenamiento como si fuese un valor de puntero. Quien llama debe copiar los datos de esa área de memoria al lugar donde desea el valor. GCC no utiliza este método porque es más lento y no reentrante.

  En algunas máquinas más recientes, PCC utiliza una convención reentrante para toda devolución de estructuras y uniones. GCC en la mayoría de estas máquinas utiliza una convención compatible al devolver estructuras y uniones en memoria, pero sigue devolviendo las estructuras y uniones pequeñas en registros.

  Puede indicar a GCC que utilice una convención compatible para toda devolución de estructuras y uniones mediante la opción `-fpcc-struct-return`.

- GCC se queja de fragmentos de programa como `0x74ae-0x4000`, que parecen dos constantes hexadecimales separadas por el operador menos. En realidad, esta cadena es un único *token de preprocesamiento*. Cada token de este tipo debe corresponder a un token de C. Dado que este no lo hace, GCC imprime un mensaje de error. Aunque parezca obvio que se pretende expresar un operador y dos valores, el estándar ISO C exige específicamente que esto se trate como erróneo.

  Un *token de preprocesamiento* es un *número de preprocesamiento* si comienza por un dígito y va seguido de letras, guiones bajos, dígitos, puntos y las secuencias de caracteres `e+`, `e-`, `E+`, `E-`, `p+`, `p-`, `P+` o `P-`. (En modo C90 estricto, las secuencias `p+`, `p-`, `P+` y `P-` no pueden aparecer en números de preprocesamiento.)

  Para hacer válido el fragmento anterior, coloque un espacio en blanco delante del signo menos. Este espacio en blanco terminará el número de preprocesamiento.

**Nota editorial:** se conserva la afirmación histórica acerca de `-2147483648` y las directivas dentro de argumentos de macros tal como aparecen en el original; no son garantías universales de los dialectos y objetivos actuales. Contrastar las reglas aplicables antes de emplearlas en código.

<!-- Bloque 0361, trouble.texi 456–679 -->
<a id="bloque-0361"></a>

<!--
@node Fixed Headers
@section Fixed Header Files
@node Standard Libraries
@section Standard Libraries
@opindex Wall
@node Disappointments
@section Disappointments and Misunderstandings
@cindex conflicting types
@cindex scope of declaration
@cindex floating point precision
@opindex ffloat-store
@node C++ Misunderstandings
@section Common Misunderstandings with GNU C++
@cindex misunderstandings in C++
@cindex surprises in C++
@cindex C++ misunderstandings
@node Static Definitions
@subsection Declare @emph{and} Define Static Members
@cindex C++ static data, declaring and defining
@cindex static data in C++, declaring and defining
@cindex declaring static data in C++
@cindex defining static data in C++
@menu
* Static Definitions::  Static member declarations are not definitions
* Name lookup::         Name lookup, templates, and accessing members of base classes
* Temporaries::         Temporaries may vanish before you expect
* Copy Assignment::     Copy Assignment operators copy virtual bases twice
@end menu
-->

## 15.4. Archivos de cabecera corregidos

GCC necesita instalar versiones corregidas de algunos archivos de cabecera del sistema. Esto se debe a que la mayoría de los sistemas objetivo tienen algunos archivos de cabecera que no funcionan con GCC a menos que se modifiquen. Algunos contienen errores, otros son incompatibles con ISO C y otros dependen de características especiales de otros compiladores.

La instalación de GCC crea e instala automáticamente los archivos de cabecera corregidos, ejecutando un programa llamado `fixincludes`. Normalmente no es necesario prestar atención a esto. Pero hay casos en los que no hace automáticamente lo correcto.

- Si actualiza los archivos de cabecera del sistema, por ejemplo instalando una nueva versión del sistema, los archivos de cabecera corregidos de GCC no se actualizan automáticamente. Pueden actualizarse mediante el script `mkheaders` instalado en `libexecdir/gcc/target/version/install-tools/`.

- En algunos sistemas, los directorios de archivos de cabecera contienen enlaces simbólicos específicos de la máquina en ciertos lugares. Esto permite compartir la mayor parte de los archivos de cabecera entre anfitriones que ejecutan la misma versión del sistema en distintos modelos de máquina.

  Los programas que corrigen los archivos de cabecera no entienden esta forma especial de utilizar los enlaces simbólicos; por tanto, el directorio de archivos de cabecera corregidos es válido únicamente para el modelo de máquina utilizado para construirlo.

  Es posible crear conjuntos separados de archivos de cabecera corregidos para los diferentes modelos de máquina y disponer una estructura de enlaces simbólicos para utilizar el conjunto adecuado, pero tendrá que hacerlo manualmente.

## 15.5. Bibliotecas estándar

GCC por sí mismo intenta proporcionar la parte del compilador de una implementación conforme, pero solo un subconjunto limitado de la parte de biblioteca de dicha implementación. Véase [Estándares de lenguajes admitidos por GCC](02-estandares.md) para los detalles de lo que esto significa. Más allá de las funcionalidades limitadas de biblioteca allí descritas, el resto de la biblioteca C lo proporciona el proveedor del sistema operativo. Si esa biblioteca C no se ajusta a los estándares de C, sus programas podrían recibir advertencias (especialmente al utilizar `-Wall`) que no espera.

Por ejemplo, la función `sprintf` de SunOS 4.1.3 devuelve `char *`, mientras que el estándar de C dice que `sprintf` devuelve un `int`. El programa `fixincludes` podría hacer que el prototipo de esta función se ajustara al estándar, pero eso sería incorrecto, puesto que la función seguiría devolviendo `char *`.

Si necesita una biblioteca conforme al estándar, tendrá que encontrar una, ya que GCC no proporciona una. La biblioteca C de GNU (llamada `glibc`) proporciona compatibilidad con ISO C, POSIX, BSD, SystemV y X/Open para GNU/Linux y los sistemas GNU basados en HURD; ninguna versión reciente admite otros sistemas, aunque algunas versiones muy antiguas sí lo hacían. La versión 2.2 de la biblioteca C de GNU incluye soporte casi completo de C99. También podría preguntar al proveedor del sistema operativo si hay bibliotecas más recientes disponibles.

## 15.6. Decepciones y malentendidos

Estos problemas son quizá lamentables, pero no conocemos ninguna forma práctica de evitarlos.

- Ciertas variables locales no son reconocidas por los depuradores al compilar con optimización.

  Esto sucede porque en ocasiones GCC elimina la variable mediante la optimización. No hay forma de indicar al depurador cómo calcular el valor que dicha variable «habría tenido», y tampoco está claro que esto fuera deseable. Por ello, GCC simplemente no menciona la variable eliminada al escribir la información de depuración.

  Debe esperar cierto grado de discrepancia entre el ejecutable y su código fuente cuando utiliza optimización.

- Los usuarios a menudo creen que es un error cuando GCC comunica un error para código como este:

~~~text
int foo (struct mumble *);

struct mumble { ... };

int foo (struct mumble *x)
{ ... }
~~~

  Este código es realmente erróneo, porque el ámbito de `struct mumble` en el prototipo está limitado a la lista de argumentos que lo contiene. No se refiere a `struct mumble` definido con ámbito de archivo inmediatamente después: son dos tipos no relacionados con nombres semejantes en ámbitos diferentes.

  Pero en la definición de `foo` se utiliza el tipo de ámbito de archivo, porque está disponible para ser heredado. Por tanto, la definición y el prototipo no coinciden y se obtiene un error.

  Este comportamiento puede parecer absurdo, pero es lo que especifica el estándar ISO. Es bastante sencillo hacer que el código funcione moviendo la definición de `struct mumble` por encima del prototipo. No merece la pena ser incompatible con ISO C solo para evitar un error en el ejemplo anterior.

- Los accesos a campos de bits, incluso en objetos volatile, funcionan accediendo a objetos mayores, como un byte o una palabra. No puede confiar en el tamaño del objeto al que se accede para leer o escribir el campo de bits; puede incluso variar para un campo dado según su uso exacto.

  Si le importa controlar la cantidad de memoria a la que se accede, utilice volatile pero no campos de bits.

- GCC incluye scripts de shell para corregir ciertos problemas conocidos en los archivos de cabecera del sistema. Instalan copias corregidas de diversos archivos de cabecera en un directorio especial donde normalmente solo GCC buscará. Los scripts se adaptan a diversos sistemas buscando en todos los archivos de cabecera del sistema los casos problemáticos que conocemos.

  Si se instalan nuevos archivos de cabecera del sistema, nada dispone automáticamente que se actualicen los archivos corregidos. Pueden actualizarse mediante el script `mkheaders` instalado en `libexecdir/gcc/target/version/install-tools/`.

- En sistemas 68000 y x86, por ejemplo, puede obtener resultados paradójicos si comprueba los valores precisos de números de coma flotante. Por ejemplo, puede descubrir que un valor de coma flotante que no es NaN no es igual a sí mismo. Esto resulta del hecho de que los registros de coma flotante contienen algunos bits de precisión más de los que caben en un `double` en memoria. El código compilado mueve valores entre la memoria y los registros de coma flotante a su conveniencia, y moverlos a memoria los trunca.

  Puede evitar parcialmente este problema mediante la opción `-ffloat-store` (véase [Opciones de optimización](03-12-optimizacion.md)).

- En AIX y otras plataformas sin soporte de símbolos débiles, las plantillas deben instanciarse explícitamente y no se generarán símbolos para los miembros estáticos de plantillas.

- En AIX, GCC examina los archivos objeto y los archivos de biblioteca en busca de constructores y destructores estáticos al enlazar una aplicación, antes de que el enlazador elimine los símbolos no referenciados. Esto es necesario para evitar que el enlazador de AIX suponga erróneamente que los constructores o destructores estáticos no se utilizan y los elimine antes de que pueda realizarse el examen. Todos los constructores y destructores estáticos encontrados se referenciarán, aunque los módulos en los que aparezcan no sean utilizados por el programa. Esto puede provocar tanto un aumento del tamaño del ejecutable como referencias a símbolos inesperadas.

## 15.7. Malentendidos comunes con GNU C++

C++ es un lenguaje complejo y en evolución, y su definición estándar (el estándar ISO C++) se completó solo recientemente. Como resultado, su compilador de C++ puede sorprenderle ocasionalmente, incluso cuando su comportamiento es correcto. Esta sección trata algunos ámbitos que con frecuencia dan lugar a preguntas de este tipo.

### 15.7.1. Declarar y definir miembros estáticos

Cuando una clase tiene miembros de datos estáticos, no basta con *declarar* el miembro estático; también debe *definirlo*. Por ejemplo:

~~~text
class Foo
{
  ...
  void method();
  static int bar;
};
~~~

Esta declaración solo establece que la clase `Foo` tiene un `int` denominado `Foo::bar` y una función miembro denominada `Foo::method`. Pero todavía necesita definir *tanto* `method` como `bar` en otro lugar. Según el estándar ISO, debe proporcionar un inicializador en un (y solo un) archivo fuente, como:

~~~text
int Foo::bar = 0;
~~~

Otros compiladores de C++ pueden no implementar correctamente el comportamiento estándar. Como resultado, cuando cambia a `g++` desde uno de estos compiladores, puede descubrir que un programa que parecía funcionar correctamente en realidad no se ajusta al estándar: `g++` informa como símbolos indefinidos los miembros de datos estáticos que carecen de definiciones.

**Nota editorial:** se conservan referencias históricas, incluida la afirmación de reciente finalización del estándar C++, y las explicaciones sobre miembros estáticos; contrastar reglas del dialecto actual (incluidas las variables inline) antes de generalizar.

**Continuación:** bloque `0362-15-trouble.texi`, 15.7.2.

---

[Anterior: lto-dump](14-lto-dump.md) · [Índice](README.md)
