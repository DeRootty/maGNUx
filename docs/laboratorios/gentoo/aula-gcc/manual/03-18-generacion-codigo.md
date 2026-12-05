# 3.18. Opciones para las convenciones de generación de código

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción completa según la cola Texinfo, bloques 0085–0088; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [gcc/doc/invoke.texi, líneas 18941–19713](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L18941-L19713) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

Estas opciones independientes de la máquina controlan las convenciones de interfaz utilizadas en la generación de código.

La mayoría tienen formas positiva y negativa; la forma negativa de `-ffoo` es `-fno-foo`. En la tabla siguiente solo se enumera una de las formas, la que no es la predeterminada. Puede deducirse la otra forma eliminando o añadiendo `no-`.

<!--
@node Code Gen Options
@cindex code generation conventions
@cindex options, code generation
@cindex run-time options
@table @gcctabopt
@opindex fstack-reuse
-->

### -fstack-reuse=reuse-level

Esta opción controla la reutilización del espacio de pila para variables locales/automáticas declaradas por el usuario y temporales generados por el compilador. *reuse_level* puede ser `all`, `named_vars` o `none`. `all` habilita la reutilización de pila para todas las variables locales y temporales; `named_vars` habilita la reutilización únicamente para variables locales con nombre definidas por el usuario, y `none` deshabilita completamente la reutilización de pila. El valor predeterminado es `all`. La opción es necesaria cuando el programa prolonga la vida útil de una variable local de ámbito delimitado o de un temporal generado por el compilador más allá del punto final definido por el lenguaje. Cuando termina la vida útil de una variable, si esta reside en memoria, el compilador optimizador tiene libertad para reutilizar su espacio de pila con otros temporales o variables locales de ámbito delimitado cuyos intervalos de vida no se solapen con el suyo. Es probable que el código antiguo que prolonga la vida útil de variables locales deje de funcionar con la optimización de reutilización de pila.

Por ejemplo:

~~~c
   int *p;
   {
     int local1;

     p = &local1;
     local1 = 10;
     ....
   }
   {
      int local2;
      local2 = 20;
      ...
   }

   if (*p == 10)  // out of scope use of local1
     {

     }
~~~

Otro ejemplo:

~~~cpp

   struct A
   {
       A(int k) : i(k), j(k) { }
       int i;
       int j;
   };

   A *ap;

   void foo(const A& ar)
   {
      ap = &ar;
   }

   void bar()
   {
      foo(A(10)); // temp object's lifetime ends when foo returns

      {
        A a(20);
        ....
      }
      ap->i+= 10;  // ap references out of scope temp whose space
                   // is reused with a. What is the value of ap->i?
   }

~~~

La vida útil de un temporal generado por el compilador está bien definida por el estándar C++. Cuando termina la vida útil de un temporal, si este reside en memoria, el compilador optimizador tiene libertad para reutilizar su espacio de pila con otros temporales o variables locales de ámbito delimitado cuyos intervalos de vida no se solapen con el suyo. Sin embargo, parte del código antiguo depende del comportamiento de compiladores anteriores, en los que no se reutilizaba el espacio de pila de los temporales; la reutilización agresiva de pila puede provocar errores en tiempo de ejecución. Esta opción se utiliza para controlar la optimización de reutilización de pila de los temporales.

<!--
@opindex ftrapv
@opindex fno-trapv
-->

### -ftrapv

Esta opción genera trampas (traps) para desbordamientos con signo en operaciones de suma, resta y multiplicación.

Las opciones `-ftrapv` y `-fwrapv` se anulan mutuamente, por lo que utilizar `-ftrapv -fwrapv` en la línea de órdenes hace que `-fwrapv` sea efectiva. Cabe señalar que solo las opciones activas anulan otras, de modo que utilizar `-ftrapv -fwrapv -fno-wrapv` en la línea de órdenes hace que `-ftrapv` sea efectiva.

<!--
@opindex fwrapv
@opindex fno-wrapv
-->

### -fwrapv

Esta opción indica al compilador que presuponga que el desbordamiento de la aritmética con signo en sumas, restas y multiplicaciones produce un retorno circular (wraparound) utilizando la representación en complemento a dos. Este indicador habilita algunas optimizaciones y deshabilita otras.

Las opciones `-ftrapv` y `-fwrapv` se anulan mutuamente, por lo que utilizar `-ftrapv -fwrapv` en la línea de órdenes hace que `-fwrapv` sea efectiva. Cabe señalar que solo las opciones activas anulan otras, de modo que utilizar `-ftrapv -fwrapv -fno-wrapv` en la línea de órdenes hace que `-ftrapv` sea efectiva.

<!--
@opindex fwrapv-pointer
@opindex fno-wrapv-pointer
-->

### -fwrapv-pointer

Esta opción indica al compilador que presuponga que el desbordamiento de la aritmética de punteros en sumas y restas produce un retorno circular utilizando la representación en complemento a dos. Este indicador deshabilita algunas optimizaciones que presuponen que el desbordamiento de punteros es inválido.

<!--
@opindex fstrict-overflow
@opindex fno-strict-overflow
-->

### -fstrict-overflow

Esta opción implica `-fno-wrapv -fno-wrapv-pointer` y, cuando se niega, implica `-fwrapv -fwrapv-pointer`.

<!--
@opindex fexceptions
@opindex fno-exceptions
-->

### -fexceptions

Habilita el manejo de excepciones. Genera el código adicional necesario para propagar excepciones. Para algunos objetivos, esto implica que GCC genera información de desenrollado de marcos de pila para todas las funciones, lo que puede producir una sobrecarga considerable de tamaño de datos, aunque no afecta a la ejecución. Si no especifica esta opción, GCC la habilita de manera predeterminada para lenguajes como C++ que normalmente requieren manejo de excepciones, y la deshabilita para lenguajes como C que normalmente no lo requieren. Sin embargo, puede que necesite habilitar esta opción al compilar código C que deba interoperar correctamente con manejadores de excepciones escritos en C++. También puede convenir deshabilitarla al compilar programas C++ antiguos que no utilizan manejo de excepciones.

<!--
@opindex fnon-call-exceptions
@opindex fno-non-call-exceptions
-->

### -fnon-call-exceptions

Genera código que permite que las instrucciones que pueden provocar trampas lancen excepciones. Téngase en cuenta que esto requiere soporte de ejecución específico de la plataforma, que no existe en todas partes. Además, solo permite lanzar excepciones desde instrucciones que *pueden provocar trampas*, es decir, referencias a memoria o instrucciones de coma flotante. No permite lanzar excepciones desde manejadores de señales arbitrarios como `SIGALRM`. Esto habilita `-fexceptions`.

<!--
@opindex fdelete-dead-exceptions
@opindex fno-delete-dead-exceptions
-->

### -fdelete-dead-exceptions

Considera que las instrucciones que pueden lanzar excepciones, pero que por lo demás no contribuyen a la ejecución del programa, pueden eliminarse mediante optimización. Esto no afecta a las llamadas a funciones, salvo aquellas con atributos `pure` o `const`. Esta opción está habilitada de manera predeterminada para los compiladores Ada y C++, tal como permiten las especificaciones de esos lenguajes. Las pasadas de optimización que provocan la eliminación de excepciones muertas se habilitan de manera independiente en distintos niveles de optimización.

<!--
@opindex funwind-tables
@opindex fno-unwind-tables
-->

### -funwind-tables

Similar a `-fexceptions`, salvo que únicamente genera los datos estáticos necesarios, sin afectar al código generado de ninguna otra manera. Normalmente no es necesario habilitar esta opción; en su lugar, el procesador de un lenguaje que necesita este manejo la habilita automáticamente.

<!--
@opindex fasynchronous-unwind-tables
@opindex fno-asynchronous-unwind-tables
-->

### -fasynchronous-unwind-tables

Genera una tabla de desenrollado en formato DWARF, si la máquina objetivo lo admite. La tabla es exacta en cada límite entre instrucciones, de modo que puede utilizarse para desenrollar la pila a partir de acontecimientos asíncronos (como un depurador o un recolector de basura).

<!--
@opindex fno-gnu-unique
@opindex fgnu-unique
-->

### -fno-gnu-unique

En sistemas con un ensamblador GNU y una biblioteca C recientes, el compilador C++ utiliza el enlace `STB_GNU_UNIQUE` para garantizar que las definiciones de miembros estáticos de datos de plantillas y variables locales estáticas de funciones inline sean únicas incluso en presencia de `RTLD_LOCAL`; esto es necesario para evitar problemas con una biblioteca utilizada por dos complementos `RTLD_LOCAL` distintos que dependan de una definición en uno de ellos y, por tanto, discrepen con el otro sobre el enlace del símbolo. Pero esto hace que se ignore `dlclose` para los DSO afectados; si el programa depende de la reinicialización de un DSO mediante `dlclose` y `dlopen`, puede utilizar `-fno-gnu-unique`.

<!--
@opindex fpcc-struct-return
@opindex fno-pcc-struct-return
-->

### -fpcc-struct-return

Retorna valores «cortos» de `struct` y `union` en memoria, como los más largos, en lugar de hacerlo en registros. Esta convención es menos eficiente, pero tiene la ventaja de permitir llamadas mutuas entre archivos compilados con GCC y archivos compilados con otros compiladores, en particular Portable C Compiler (pcc).

La convención precisa para retornar estructuras en memoria depende de las macros de configuración del objetivo.

Las estructuras y uniones cortas son aquellas cuyo tamaño y alineación coinciden con los de algún tipo entero.

**Advertencia:** el código compilado con `-fpcc-struct-return` no es compatible binariamente con el compilado con `-freg-struct-return`. Utilícelo para ajustarse a una interfaz binaria de aplicación no predeterminada.

<!--
@opindex freg-struct-return
@opindex fno-reg-struct-return
-->

### -freg-struct-return

Retorna valores de `struct` y `union` en registros cuando es posible. Esto es más eficiente para estructuras pequeñas que `-fpcc-struct-return`.

Si no especifica `-fpcc-struct-return` ni `-freg-struct-return`, GCC utiliza de manera predeterminada la convención estándar del objetivo. Si no hay una convención estándar, GCC utiliza `-fpcc-struct-return` de manera predeterminada, excepto en objetivos donde GCC es el compilador principal. En esos casos podemos elegir el estándar, y elegimos la alternativa más eficiente de retorno en registros.

**Advertencia:** el código compilado con `-freg-struct-return` no es compatible binariamente con el compilado con `-fpcc-struct-return`. Utilícelo para ajustarse a una interfaz binaria de aplicación no predeterminada.

<!--
@opindex fshort-enums
@opindex fno-short-enums
-->

### -fshort-enums

Asigna a un tipo `enum` únicamente los bytes que necesita para el rango declarado de valores posibles. En concreto, el tipo `enum` equivale al tipo entero más pequeño que dispone de espacio suficiente. Esta opción no tiene efecto para un tipo enumerado con tipo subyacente fijo.

**Advertencia:** `-fshort-enums` hace que GCC genere código que no es compatible binariamente con el generado sin esta opción. Utilícela para ajustarse a una interfaz binaria de aplicación no predeterminada.

<!--
@opindex fshort-wchar
@opindex fno-short-wchar
-->

### -fshort-wchar

Anula el tipo subyacente de `wchar_t` para que sea `short unsigned int` en lugar del predeterminado del objetivo. Esta opción resulta útil al construir programas destinados a ejecutarse bajo WINE.

**Advertencia:** `-fshort-wchar` hace que GCC genere código que no es compatible binariamente con el generado sin esta opción. Utilícela para ajustarse a una interfaz binaria de aplicación no predeterminada.

<!--
@opindex fcommon
@opindex fno-common
@cindex tentative definitions
-->

### -fcommon

En código C, esta opción controla la ubicación de variables globales definidas sin inicializador, conocidas como *definiciones tentativas* en el estándar C. Las definiciones tentativas son distintas de las declaraciones de una variable con la palabra clave `extern`, que no asignan almacenamiento.

El valor predeterminado es `-fno-common`, que especifica que el compilador coloca las variables globales no inicializadas en la sección BSS del archivo objeto. Esto impide la fusión de definiciones tentativas por parte del enlazador, de modo que obtiene un error de definición múltiple si se define accidentalmente la misma variable en más de una unidad de compilación.

`-fcommon` coloca las variables globales no inicializadas en un bloque común. Esto permite al enlazador resolver todas las definiciones tentativas de la misma variable en distintas unidades de compilación al mismo objeto, o a una definición no tentativa. Este comportamiento es incompatible con C++ y en muchos objetivos implica una penalización de velocidad y tamaño del código en las referencias a variables globales. Resulta útil principalmente para permitir que código antiguo se enlace sin errores.

<!--
@opindex fno-ident
@opindex fident
@opindex Qy
@opindex Qn
-->

### -fno-ident / -Qy / -Qn

`-fno-ident` suprime la emisión de directivas `.ident` del ensamblador y hace que se ignore la directiva `#ident` del preprocesador. `-Qy` y `-Qn` son sinónimos obsoletos de `-fident` y `-fno-ident`, respectivamente.

<!--
@opindex finhibit-size-directive
@opindex fno-inhibit-size-directive
-->

### -finhibit-size-directive

No emite una directiva `.size` del ensamblador, ni nada que pueda causar problemas si se divide la función por la mitad y se colocan las dos mitades en ubicaciones muy alejadas en memoria. Esta opción se utiliza al compilar `crtstuff.c`; no se debería necesitar utilizarla para ninguna otra cosa.

<!--
@opindex fverbose-asm
@opindex fno-verbose-asm
-->

### -fverbose-asm

Añade información adicional en forma de comentarios al código ensamblador generado para hacerlo más legible. Esta opción generalmente solo resulta útil a quienes necesitan leer el código ensamblador generado (quizá al depurar el propio compilador).

`-fno-verbose-asm`, el valor predeterminado, hace que se omita la información adicional y resulta útil al comparar dos archivos ensamblador.

Los comentarios añadidos incluyen:

- Información sobre la versión del compilador y las opciones de línea de órdenes.
- Las líneas de código fuente asociadas a las instrucciones ensamblador, en la forma FILENAME:LINENUMBER:CONTENT OF LINE.
- Indicaciones sobre qué expresiones de alto nivel corresponden a los distintos operandos de instrucciones ensamblador.

Por ejemplo, dado este archivo fuente C:

~~~c
int test (int n)
{
  int i;
  int total = 0;

  for (i = 0; i < n; i++)
    total += i * i;

  return total;
}
~~~

al compilar a ensamblador (x86_64) mediante `-S` y emitir el resultado directamente a stdout mediante `-o -`:

~~~bash
gcc -S test.c -fverbose-asm -Os -o -
~~~

se obtiene una salida similar a esta:

~~~asm
	.file	"test.c"
# GNU C11 (GCC) version 7.0.0 20160809 (experimental) (x86_64-pc-linux-gnu)
  [...snip...]
# options passed:
  [...snip...]

	.text
	.globl	test
	.type	test, @function
test:
.LFB0:
	.cfi_startproc
# test.c:4:   int total = 0;
	xorl	%eax, %eax	# <retval>
# test.c:6:   for (i = 0; i < n; i++)
	xorl	%edx, %edx	# i
.L2:
# test.c:6:   for (i = 0; i < n; i++)
	cmpl	%edi, %edx	# n, i
	jge	.L5	#,
# test.c:7:     total += i * i;
	movl	%edx, %ecx	# i, tmp92
	imull	%edx, %ecx	# i, tmp92
# test.c:6:   for (i = 0; i < n; i++)
	incl	%edx	# i
# test.c:7:     total += i * i;
	addl	%ecx, %eax	# tmp92, <retval>
	jmp	.L2	#
.L5:
# test.c:10: }
	ret
	.cfi_endproc
.LFE0:
	.size	test, .-test
	.ident	"GCC: (GNU) 7.0.0 20160809 (experimental)"
	.section	.note.GNU-stack,"",@progbits
~~~

Los comentarios están destinados a personas, no a máquinas, y por ello su formato preciso está sujeto a cambios.

<!--
@opindex frecord-gcc-switches
@opindex fno-record-gcc-switches
-->

### -frecord-gcc-switches

Esta opción hace que la línea de órdenes utilizada para invocar el compilador se registre en el archivo objeto que se está creando. Solo está implementada en algunos objetivos y el formato exacto del registro depende del objetivo y del formato de archivo binario, pero normalmente adopta la forma de una sección que contiene texto ASCII. Esta opción está relacionada con `-fverbose-asm`, pero esa opción solo registra información en el archivo de salida ensamblador como comentarios, de modo que nunca llega al archivo objeto. Véase también `-grecord-gcc-switches` para otra manera de almacenar opciones del compilador en el archivo objeto.

<!--
@opindex fpic
@opindex fno-pic
@cindex global offset table
@cindex PIC
-->

### -fpic

Genera código independiente de posición (PIC) adecuado para utilizarlo en una biblioteca compartida, si la máquina objetivo lo admite. Dicho código accede a todas las direcciones constantes a través de una tabla global de desplazamientos (GOT). El cargador dinámico resuelve las entradas de la GOT cuando se inicia el programa (el cargador dinámico no forma parte de GCC; forma parte del sistema operativo). Si el tamaño de la GOT del ejecutable enlazado supera un tamaño máximo específico de la máquina, recibe un mensaje de error del enlazador indicando que `-fpic` no funciona; en ese caso, recompile con `-fPIC`. (Estos máximos son 8k en SPARC, 28k en AArch64 y 32k en m68k y RS/6000. x86 no tiene ese límite).

El código independiente de posición requiere soporte especial y, por tanto, solo funciona en determinadas máquinas. Para x86, GCC admite PIC para System V, pero no para Sun 386i. El código generado para IBM RS/6000 es siempre independiente de posición.

Cuando se establece este indicador, las macros `__pic__` y `__PIC__` se definen con valor 1.

<!--
@opindex fPIC
@opindex fno-PIC
-->

### -fPIC

Si la máquina objetivo lo admite, emite código independiente de posición, adecuado para enlace dinámico y que evita cualquier límite de tamaño de la tabla global de desplazamientos. Esta opción marca una diferencia en AArch64, m68k, PowerPC y SPARC.

El código independiente de posición requiere soporte especial y, por tanto, solo funciona en determinadas máquinas.

Cuando se establece este indicador, las macros `__pic__` y `__PIC__` se definen con valor 2.

<!--
@opindex fpie
@opindex fno-pie
@opindex fPIE
@opindex fno-PIE
-->

### -fpie / -fPIE

Estas opciones son similares a `-fpic` y `-fPIC`, pero el código independiente de posición generado solo puede enlazarse en ejecutables. Normalmente estas opciones se utilizan para compilar código que se enlazará con la opción `-pie` de GCC.

`-fpie` y `-fPIE` definen ambas las macros `__pie__` y `__PIE__`. Las macros tienen valor 1 para `-fpie` y 2 para `-fPIE`.

<!--
@opindex fno-plt
@opindex fplt
-->

### -fno-plt

No utiliza la PLT para llamadas a funciones externas en código independiente de posición. En su lugar, carga la dirección de la función llamada desde la GOT en los lugares de llamada y salta a ella. Esto produce código más eficiente al eliminar los stubs de PLT y exponer las cargas de la GOT a las optimizaciones. En arquitecturas como x86 de 32 bits, donde los stubs de PLT esperan el puntero a la GOT en un registro determinado, esto proporciona al compilador mayor libertad de asignación de registros. El enlace diferido requiere utilizar la PLT; con `-fno-plt` todos los símbolos externos se resuelven en tiempo de carga.

Como alternativa, puede utilizarse el atributo de función `noplt` para evitar llamadas a través de la PLT para funciones externas específicas.

En código dependiente de posición, unos pocos objetivos también convierten las llamadas a funciones marcadas para no utilizar la PLT en llamadas que utilizan la GOT.

<!--
@opindex fno-jump-tables
@opindex fjump-tables
-->

### -fno-jump-tables

No utiliza tablas de saltos para sentencias switch, incluso cuando sería más eficiente que otras estrategias de generación de código. Esta opción resulta útil junto con `-fpic` o `-fPIC` para construir código que forma parte de un enlazador dinámico y no puede referenciar la dirección de una tabla de saltos. En algunos objetivos las tablas de saltos no requieren una GOT y esta opción no es necesaria.

<!--
@opindex fno-bit-tests
@opindex fbit-tests
-->

### -fno-bit-tests

No utiliza comprobaciones de bits para sentencias switch, incluso cuando serían más eficientes que otras estrategias de generación de código.

<!--
@opindex ffixed
-->

### -ffixed-reg

Trata el registro denominado *reg* como un registro fijo; el código generado nunca debería referirse a él (excepto quizá como puntero de pila, puntero de marco o en alguna otra función fija).

*reg* debe ser el nombre de un registro. Los nombres de registros aceptados son específicos de la máquina y se definen en la macro `REGISTER_NAMES` del archivo de macros de descripción de máquina.

Este indicador no tiene forma negativa, porque especifica una elección entre tres posibilidades.

<!--
@opindex fcall-used
-->

### -fcall-used-reg

Trata el registro denominado *reg* como un registro asignable cuyo contenido queda destruido por llamadas a funciones. Puede asignarse a temporales o variables que no permanecen vivos a través de una llamada. Las funciones compiladas de este modo no guardan ni restauran el registro *reg*.

Es un error utilizar este indicador con el puntero de marco o el puntero de pila. Utilizarlo para otros registros que tienen funciones fijas generalizadas en el modelo de ejecución de la máquina produce resultados desastrosos.

Este indicador no tiene forma negativa, porque especifica una elección entre tres posibilidades.

<!--
@opindex fcall-saved
-->

### -fcall-saved-reg

Trata el registro denominado *reg* como un registro asignable preservado por las funciones. Puede asignarse incluso a temporales o variables que permanecen vivos a través de una llamada. Las funciones compiladas de este modo guardan y restauran el registro *reg* si lo utilizan.

Es un error utilizar este indicador con el puntero de marco o el puntero de pila. Utilizarlo para otros registros que tienen funciones fijas generalizadas en el modelo de ejecución de la máquina produce resultados desastrosos.

Se produce otro tipo de desastre al utilizar este indicador para un registro en el que pueden retornarse valores de funciones.

Este indicador no tiene forma negativa, porque especifica una elección entre tres posibilidades.

<!--
@opindex fpack-struct
@opindex fno-pack-struct
-->

### -fpack-struct[=n]

Sin especificar un valor, empaqueta todos los miembros de estructuras sin huecos. Cuando se especifica un valor (que debe ser una potencia de dos pequeña), empaqueta los miembros de estructuras conforme a ese valor, que representa la alineación máxima (es decir, los objetos con requisitos de alineación predeterminados mayores que este valor se emiten potencialmente desalineados en la siguiente ubicación en que quepan.

**Advertencia:** `-fpack-struct` hace que GCC genere código que no es compatible binariamente con el generado sin esta opción. Además, hace que el código sea subóptimo. Utilícela para ajustarse a una interfaz binaria de aplicación no predeterminada.

<!--
@opindex fleading-underscore
@opindex fno-leading-underscore
-->

### -fleading-underscore

Esta opción y su contraparte, `-fno-leading-underscore`, cambian de manera forzada la forma en que se representan los símbolos C en el archivo objeto. Uno de sus usos es facilitar el enlace con código ensamblador antiguo.

**Advertencia:** `-fleading-underscore` hace que GCC genere código que no es compatible binariamente con el generado sin esta opción. Utilícela para ajustarse a una interfaz binaria de aplicación no predeterminada. No todos los objetivos proporcionan soporte completo para esta opción.

<!--
@opindex ftls-model
-->

### -ftls-model=model

Modifica el modelo de almacenamiento local al hilo que se utilizará (véase «Almacenamiento local al hilo»). El argumento *model* debe ser uno de `global-dynamic`, `local-dynamic`, `initial-exec` o `local-exec`. Téngase en cuenta que la elección está sujeta a optimización: el compilador puede utilizar un modelo más eficiente para símbolos que no sean visibles fuera de la unidad de traducción o si no se proporciona `-fpic` en la línea de órdenes.

El valor predeterminado sin `-fpic` es `initial-exec`; con `-fpic` el valor predeterminado es `global-dynamic`.

<!--
@opindex ftrampolines
@opindex fno-trampolines
-->

### -ftrampolines

Para objetivos que normalmente necesitan trampolines para funciones anidadas, genéralos siempre en lugar de utilizar descriptores. Para objetivos que no los necesitan, como por ejemplo HP-PA o IA-64, no hace nada.

Un trampolín es un pequeño fragmento de código que se crea en tiempo de ejecución en la pila cuando se toma la dirección de una función anidada, y se utiliza para llamar indirectamente a dicha función. Por tanto, requiere que la pila se haga ejecutable para que el programa funcione correctamente.

`-fno-trampolines` está habilitada de manera predeterminada según el lenguaje, para permitir al compilador evitar generarlos si calcula que hacerlo es seguro y sustituirlos por descriptores. Los descriptores se componen únicamente de datos, pero el código generado debe estar preparado para manejarlos. En el momento de redactar este texto, `-fno-trampolines` solo está habilitada de manera predeterminada para Ada.

Además, el código compilado con `-ftrampolines` y el código compilado con `-fno-trampolines` no son compatibles binariamente si hay funciones anidadas. Por tanto, esta opción debe utilizarse para todo el programa y manipularse con extremo cuidado.

Para lenguajes distintos de Ada, las opciones `-ftrampolines` y `-fno-trampolines` actualmente no tienen efecto, y siempre se generan trampolines en las plataformas que los necesitan para funciones anidadas.

<!--
@opindex ftrampoline-impl
-->

### -ftrampoline-impl=[stack|heap]

De manera predeterminada, los trampolines se generan en la pila. Sin embargo, determinadas plataformas (como Apple M1) no permiten una pila ejecutable. Compilar con `-ftrampoline-impl=heap` genera llamadas a `__gcc_nested_func_ptr_created` y `__gcc_nested_func_ptr_deleted` para asignar y liberar espacio de trampolines en el heap ejecutable. Estas funciones se implementan en libgcc y solo se proporcionarán en objetivos específicos: x86_64 Darwin, x86_64 y aarch64 Linux. **TÉNGASE EN CUENTA:** no se garantiza que los trampolines del heap se liberen correctamente si se utiliza `setjmp`, se instancian funciones anidadas y después se utiliza `longjmp` para regresar a un estado anterior a la asignación de dichas funciones anidadas.

<!--
@opindex fvisibility
-->

### -fvisibility=[default|internal|hidden|protected]

Establece la visibilidad predeterminada de símbolos de la imagen ELF en la opción especificada: todos los símbolos se marcan así salvo que se anule dentro del código. Utilizar esta característica puede mejorar muy considerablemente los tiempos de enlace y carga de bibliotecas de objetos compartidos, producir código más optimizado, proporcionar una exportación de API casi perfecta e impedir colisiones de símbolos. Se recomienda **encarecidamente** utilizarla en cualquier objeto compartido que distribuya.

A pesar de la nomenclatura, `default` siempre significa público, es decir, disponible para enlazar desde fuera del objeto compartido. `protected` e `internal` son bastante poco útiles en el uso real, de modo que la única otra opción utilizada habitualmente es `hidden`. El valor predeterminado si no se especifica `-fvisibility` es `default`, es decir, hacer públicos todos los símbolos.

Una buena explicación de las ventajas de garantizar que los símbolos ELF tengan la visibilidad correcta aparece en «How To Write Shared Libraries», de Ulrich Drepper (disponible en https://www.akkadia.org/drepper/); sin embargo, una solución superior que permite esta opción, frente a marcar elementos como ocultos cuando el valor predeterminado es público, consiste en establecer hidden de manera predeterminada y marcar elementos como públicos. Esta es la norma con las DLL de Windows, y con `-fvisibility=hidden` y `__attribute__ ((visibility("default")))` en lugar de `__declspec(dllexport)` se obtiene una semántica casi idéntica con sintaxis idéntica. Esto supone una gran ventaja para quienes trabajan en proyectos multiplataforma.

Para quienes añaden soporte de visibilidad a código existente, puede resultar útil `#pragma GCC visibility`. Funciona encerrando las declaraciones cuya visibilidad se desea establecer entre, por ejemplo, `#pragma GCC visibility push(hidden)` y `#pragma GCC visibility pop`. Debe tenerse presente que la visibilidad de símbolos debería considerarse **parte del contrato de interfaz de la API**, por lo que todo código nuevo debería especificar siempre la visibilidad cuando no sea la predeterminada; es decir, las declaraciones destinadas únicamente al uso dentro del DSO local deberían marcarse **siempre** explícitamente como hidden para evitar la sobrecarga de indirección de la PLT. Dejar esto muy claro también favorece la legibilidad y la autodocumentación del código. Téngase en cuenta que, debido a los requisitos de la especificación ISO C++, `operator new` y `operator delete` deben tener siempre visibilidad default.

Debe tenerse presente que las cabeceras externas al proyecto, en particular las cabeceras del sistema y las de cualquier otra biblioteca que utilice, pueden no esperar ser compiladas con una visibilidad distinta de la predeterminada. Puede ser necesario indicar explícitamente `#pragma GCC visibility push(default)` antes de incluir dichas cabeceras.

Las declaraciones `extern` no se ven afectadas por `-fvisibility`, de modo que mucho código puede recompilarse con `-fvisibility=hidden` sin modificaciones. Sin embargo, esto significa que las llamadas a funciones `extern` sin visibilidad explícita utilizan la PLT, por lo que es más efectivo utilizar `__attribute ((visibility))` y/o `#pragma GCC visibility` para indicar al compilador qué declaraciones `extern` deben tratarse como hidden.

Téngase en cuenta que `-fvisibility` sí afecta a entidades de C++ con enlace vago (vague linkage). Esto significa, por ejemplo, que una clase de excepción que vaya a lanzarse entre DSO debe marcarse explícitamente con visibilidad default para que los nodos `type_info` se unifiquen entre los DSO.

Puede encontrarse una descripción general de estas técnicas, sus ventajas y cómo utilizarlas en https://gcc.gnu.org/wiki/Visibility.

<!--
@opindex fstrict-volatile-bitfields
@opindex fno-strict-volatile-bitfields
-->

### -fstrict-volatile-bitfields

Esta opción debería utilizarse si los accesos a campos de bits volatile (u otros campos de estructuras, aunque el compilador normalmente respeta esos tipos de todos modos) deben utilizar un único acceso de la anchura del tipo del campo, con alineación natural si es posible. Por ejemplo, objetivos con registros de periféricos mapeados en memoria podrían exigir que todos esos accesos fueran de 16 bits de anchura; con este indicador puede declarar todos los campos de bits de periféricos como `unsigned short` (suponiendo que short sea de 16 bits en estos objetivos) para obligar a GCC a utilizar accesos de 16 bits en lugar de, quizá, un acceso más eficiente de 32 bits.

Si esta opción está deshabilitada, el compilador utiliza la instrucción más eficiente. En el ejemplo anterior podría ser una instrucción de carga de 32 bits, aunque acceda a bytes que no contienen ninguna parte del campo de bits, o a registros mapeados en memoria no relacionados con el que se está actualizando.

En algunos casos, como cuando se aplica el atributo `packed` a un campo de estructura, quizá no sea posible acceder al campo mediante una única lectura o escritura correctamente alineada para la máquina objetivo. En este caso GCC recurre a generar múltiples accesos en lugar de código que provocará un fallo o truncará el resultado en tiempo de ejecución.

Nota: debido a las restricciones del modelo de memoria C/C++11, los accesos de escritura no pueden tocar miembros que no sean campos de bits. Por tanto, se recomienda definir todos los bits del tipo del campo como miembros de campos de bits.

El valor predeterminado de esta opción viene determinado por la interfaz binaria de aplicación del procesador objetivo.

<!--
@opindex fsync-libcalls
@opindex fno-sync-libcalls
-->

### -fsync-libcalls

Esta opción controla si puede utilizarse alguna instancia fuera de línea de la familia de funciones `__sync` para implementar la familia de funciones `__atomic` de C++11.

El valor predeterminado de esta opción es habilitado, por lo que la única forma útil es `-fno-sync-libcalls`. Esta opción se utiliza en la implementación de la biblioteca de ejecución `libatomic`.

<!--
@opindex fzero-init-padding-bits=@var{value}
-->

### -fzero-init-padding-bits=value

Garantiza la inicialización a cero de los bits de relleno en inicializadores de variables automáticas.

Determinados lenguajes garantizan la inicialización a cero de bits de relleno en ciertos casos; por ejemplo, C23 cuando se utilizan inicializadores vacíos (`{}`), o C++ cuando se utiliza la inicialización a cero, o C garantiza que los campos no especificados en un inicializador tengan sus bits de relleno inicializados a cero. Esta opción permite cambiar cuándo se garantiza la inicialización a cero de los bits de relleno en inicializadores.

El valor predeterminado es `-fzero-init-padding-bits=standard`, que no proporciona más garantías que el estándar correspondiente. Por ejemplo:

~~~c
  struct A { char a; unsigned long long b; char c; };
  union B { char a; unsigned long long b; };
  struct A a = {}; // C23 guarantees padding bits are zero.
  struct A b = { 1, 2, 3 }; // No guarantees.
  union B c = {}; // C23 guarantees padding bits are zero.
  union B d = { 1 }; // No guarantees.
~~~

`-fzero-init-padding-bits=unions` garantiza la inicialización a cero de los bits de relleno en uniones, además de lo garantizado por los estándares, si el inicializador de una unión está vacío (entonces todos los bits de la unión se inicializan a cero) o si el miembro inicializado de la unión es menor que el tamaño de la unión (en ese caso garantiza que los bits de relleno externos al miembro inicializado se inicialicen a cero). Este era el comportamiento de GCC antes de GCC 15 y en el ejemplo anterior garantiza la inicialización a cero de los últimos `sizeof (unsigned long long) - 1` bytes de la unión.

`-fzero-init-padding-bits=all` garantiza adicionalmente la inicialización a cero de los bits de relleno de otros agregados, es decir, el relleno entre `b.a` y `b.b` (si lo hay) y el relleno final de la estructura (si lo hay).

<!--
@end table
-->

---

**Nota editorial:** los cuatro adjuntos coinciden por SHA de blob con la rama de exportación, comprobados mediante git hash-object. Se conservan las variantes, marcas de índice, seis ejemplos originales (incluidos sus comentarios, escapes Texinfo decodificados y la versión histórica de GCC 7.0.0 del ejemplo ensamblador) y advertencias ABI. Se mantiene el paréntesis sin cerrar de -fpack-struct y la redacción del original sobre la vida del temporal y visibilidad, pendientes de cotejo editorial. Los ejemplos de uso fuera de ámbito son ilustraciones del original, no recomendaciones de ejecución. No se han ejecutado ensayos. Pendientes revisión humana y cotejo HTML.

**Continuación:** [3.19 — Opciones para desarrolladores de GCC](03-19-desarrolladores.md), iniciada con el bloque 0089.

[Anterior: 3.17](03-17-directorios.md) · [Índice](README.md) · [Siguiente: 3.19](03-19-desarrolladores.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
