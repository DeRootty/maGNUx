# 3.8. Opciones para controlar el formato de los mensajes de diagnóstico

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** texto completo de la sección según los cuatro bloques 0017–0020; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.  
**Original:** [gcc/doc/invoke.texi, líneas 5613–6565](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L5613-L6565) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.  
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- @node Diagnostic Message Formatting Options
@cindex options to control diagnostics formatting
@cindex diagnostic messages
@cindex message formatting
-->

Tradicionalmente, los mensajes de diagnóstico se han formateado independientemente de las características del dispositivo de salida (por ejemplo, su anchura, etc.). Se pueden utilizarse las opciones descritas a continuación para controlar el algoritmo de formato de los mensajes de diagnóstico; por ejemplo, cuántos caracteres hay por línea o con qué frecuencia debe indicarse la información de ubicación en el código fuente. Debe tenerse en cuenta que algunos frontales de lenguajes pueden no respetar estas opciones.

<!-- @table @gcctabopt
@opindex fmessage-length
-->

### -fmessage-length=n

Intenta dar formato a los mensajes de error de modo que quepan en líneas de aproximadamente *n* caracteres. Si *n* es cero, no se realiza ningún ajuste de línea; cada mensaje de error aparece en una sola línea. Este es el comportamiento predeterminado para todos los frontales.

Nota: esta opción también afecta a la presentación de las directivas del preprocesador `#error` y `#warning`, y del atributo `deprecated` de funciones, tipos y variables. Sin embargo, no afecta a los pragmas `pragma GCC warning` y `pragma GCC error`.

<!-- @opindex fdiagnostics-plain-output -->

### -fdiagnostics-plain-output

Esta opción solicita que la salida de diagnóstico tenga una apariencia lo más sencilla posible, lo que puede resultar útil al ejecutar `dejagnu` u otras utilidades que necesitan analizar la salida de diagnóstico y prefieren que permanezca más estable con el tiempo. Actualmente, `-fdiagnostics-plain-output` equivale a las siguientes opciones:

~~~text
-fno-diagnostics-show-caret
-fno-diagnostics-show-line-numbers
-fdiagnostics-color=never
-fdiagnostics-urls=never
-fdiagnostics-path-format=separate-events
-fdiagnostics-text-art-charset=none
-fno-diagnostics-show-event-links
-fno-diagnostics-show-nesting
~~~

En el futuro, si GCC cambia la apariencia predeterminada de sus diagnósticos, se añadirá a esta lista la opción correspondiente para desactivar el nuevo comportamiento.

<!-- @opindex fdiagnostics-show-location -->

### -fdiagnostics-show-location=once

Solo tiene significado en el modo de ajuste de línea. Indica al emisor de mensajes de diagnóstico que muestre la información de ubicación en el código fuente *una sola vez*; es decir, si el mensaje es demasiado largo para caber en una sola línea física y hay que dividirlo, la ubicación en el código fuente no volverá a emitirse (como prefijo) una y otra vez en las líneas de continuación posteriores. Este es el comportamiento predeterminado.

### -fdiagnostics-show-location=every-line

Solo tiene significado en el modo de ajuste de línea. Indica al emisor de mensajes de diagnóstico que muestre la misma información de ubicación en el código fuente (como prefijo) en las líneas físicas resultantes de dividir un mensaje demasiado largo para caber en una sola línea.

<!-- @opindex fdiagnostics-color
@opindex fno-diagnostics-color
@cindex highlight, color
@vindex GCC_COLORS @r{environment variable}
-->

### -fdiagnostics-color[=WHEN]
### -fno-diagnostics-color

Utiliza color en los diagnósticos. *WHEN* es `never`, `always` o `auto`. El valor predeterminado depende de cómo se haya configurado el compilador; puede ser cualquiera de las opciones anteriores de *WHEN*, o también `never` si la variable de entorno `GCC_COLORS` no está presente en el entorno y `auto` en caso contrario.
`auto` hace que GCC utilice color únicamente cuando la salida de error estándar es un terminal y no se está ejecutando en un intérprete de órdenes de Emacs.
Las formas `-fdiagnostics-color` y `-fno-diagnostics-color` son alias de `-fdiagnostics-color=always` y `-fdiagnostics-color=never`, respectivamente.

Los colores se definen mediante la variable de entorno `GCC_COLORS`. Su valor es una lista, separada por dos puntos, de capacidades y subcadenas de Select Graphic Rendition (SGR, selección de presentación gráfica). Las órdenes SGR son interpretadas por el terminal o emulador de terminal. (Consúltese en la documentación del terminal de texto la sección relativa a los valores permitidos y sus significados como atributos de caracteres). Los valores de estas subcadenas son enteros en representación decimal y pueden concatenarse mediante puntos y coma.
Entre los valores comunes que pueden concatenarse se incluyen:
- `1` para negrita;
- `4` para subrayado;
- `5` para parpadeo;
- `7` para vídeo inverso;
- `39` para el color de primer plano predeterminado;
- `30` a `37` para los colores de primer plano;
- `90` a `97` para los colores de primer plano en el modo de 16 colores;
- `38;5;0` a `38;5;255` para los colores de primer plano de los modos de 88 y 256 colores;
- `49` para el color de fondo predeterminado;
- `40` a `47` para los colores de fondo;
- `100` a `107` para los colores de fondo en el modo de 16 colores;
- y `48;5;0` a `48;5;255` para los colores de fondo de los modos de 88 y 256 colores.

El valor predeterminado de `GCC_COLORS` es

~~~text
error=01;31:warning=01;35:note=01;36:range1=32:range2=34:locus=01:\
quote=01:path=01;36:fixit-insert=32:fixit-delete=31:\
diff-filename=01:diff-hunk=32:diff-delete=31:diff-insert=32:\
type-diff=01;32:fnname=01;32:targs=35:valid=01;31:invalid=01;32\
highlight-a=01;32:highlight-b=01;34
~~~

<!-- @noindent -->

donde `01;31` es rojo en negrita, `01;35` es magenta en negrita, `01;36` es cian en negrita, `32` es verde, `34` es azul, `01` es negrita y `31` es rojo.
Establecer `GCC_COLORS` a la cadena vacía desactiva los colores.
Las capacidades admitidas son las siguientes.

<!-- @table @code
@vindex error GCC_COLORS @r{capability}
-->

#### error=

Subcadena SGR para los marcadores `error:`.

<!-- @vindex warning GCC_COLORS @r{capability} -->

#### warning=

Subcadena SGR para los marcadores `warning:`.

<!-- @vindex note GCC_COLORS @r{capability} -->

#### note=

Subcadena SGR para los marcadores `note:`.

<!-- @vindex path GCC_COLORS @r{capability} -->

#### path=

Subcadena SGR para colorear las rutas de eventos de flujo de control tal como se imprimen mediante `-fdiagnostics-path-format=`, como los identificadores de eventos individuales y las líneas que indican llamadas y retornos interprocedimentales.

<!-- @vindex range1 GCC_COLORS @r{capability} -->

#### range1=

Subcadena SGR para el primer intervalo adicional.

<!-- @vindex range2 GCC_COLORS @r{capability} -->

#### range2=

Subcadena SGR para el segundo intervalo adicional.

<!-- @vindex locus GCC_COLORS @r{capability} -->

#### locus=

Subcadena SGR para la información de ubicación, `file:line` o `file:line:column`, etc.

<!-- @vindex quote GCC_COLORS @r{capability} -->

#### quote=

Subcadena SGR para la información impresa entre comillas.

<!-- @vindex fnname GCC_COLORS @r{capability} -->

#### fnname=

Subcadena SGR para los nombres de funciones C++.

<!-- @vindex targs GCC_COLORS @r{capability} -->

#### targs=

Subcadena SGR para las vinculaciones de parámetros de plantillas de función de C++.

<!-- @vindex fixit-insert GCC_COLORS @r{capability} -->

#### fixit-insert=

Subcadena SGR para las sugerencias de corrección (*fix-it*) que proponen texto que debe insertarse o sustituirse.

<!-- @vindex fixit-delete GCC_COLORS @r{capability} -->

#### fixit-delete=

Subcadena SGR para las sugerencias de corrección que proponen texto que debe eliminarse.

<!-- @vindex diff-filename GCC_COLORS @r{capability} -->

#### diff-filename=

Subcadena SGR para las cabeceras de nombres de archivo de los parches generados.

<!-- @vindex diff-hunk GCC_COLORS @r{capability} -->

#### diff-hunk=

Subcadena SGR para los comienzos de los bloques de cambios (*hunks*) de los parches generados.

<!-- @vindex diff-delete GCC_COLORS @r{capability} -->

#### diff-delete=

Subcadena SGR para las líneas eliminadas en los parches generados.

<!-- @vindex diff-insert GCC_COLORS @r{capability} -->

#### diff-insert=

Subcadena SGR para las líneas insertadas en los parches generados.

<!-- @vindex type-diff GCC_COLORS @r{capability} -->

#### type-diff=

Subcadena SGR para resaltar los tipos que no coinciden dentro de los argumentos de plantilla en el frontal de C++.

<!-- @vindex valid GCC_COLORS @r{capability} -->

#### valid=

Subcadena SGR para resaltar elementos válidos en diagramas de arte textual.

<!-- @vindex invalid GCC_COLORS @r{capability} -->

#### invalid=

Subcadena SGR para resaltar elementos no válidos en diagramas de arte textual.

<!-- @vindex highlight-a GCC_COLORS @r{capability}
@vindex highlight-b GCC_COLORS @r{capability}
-->

#### highlight-a=
#### highlight-b=

Subcadenas SGR para contrastar dos elementos diferentes dentro de los diagnósticos, como un par de tipos que no coinciden.
Véase `-fdiagnostics-show-highlight-colors`.

<!-- @end table
@opindex fdiagnostics-urls
@cindex urls
@vindex GCC_URLS @r{environment variable}
@vindex TERM_URLS @r{environment variable}
-->

### -fdiagnostics-urls[=WHEN]

Utiliza secuencias de escape para incrustar URL en los diagnósticos. Por ejemplo, cuando `-fdiagnostics-show-option` emite texto que muestra la opción de línea de órdenes que controla un diagnóstico, incrusta una URL de la documentación de esa opción.

*WHEN* es `never`, `always` o `auto`.
`auto` hace que GCC utilice secuencias de escape para URL únicamente cuando la salida de error estándar es un terminal y no se está ejecutando en un intérprete de órdenes de Emacs ni en ningún terminal gráfico del que se sepa que es incompatible con esta característica, como se indica más abajo.

El valor predeterminado depende de cómo se haya configurado el compilador.
Puede ser cualquiera de las opciones anteriores de *WHEN*.

GCC también puede configurarse (mediante la opción de configuración `--with-diagnostics-urls=auto-if-env`) de manera que el valor predeterminado dependa de las variables de entorno.
Con tal configuración, GCC utiliza de manera predeterminada `auto` si alguna de las variables de entorno `GCC_URLS` o `TERM_URLS` está presente y no está vacía en el entorno del compilador, o `never` si ninguna lo está.

Sin embargo, incluso con `-fdiagnostics-urls=always`, el comportamiento depende de esas variables de entorno:
si `GCC_URLS` está establecida a una cadena vacía o a `no`, no se incrustan URL en los diagnósticos. Si se establece a `st`, las URL utilizan secuencias de escape ST.
Si se establece a `bel`, el valor predeterminado, las URL utilizan secuencias de escape BEL.
Cualquier otro valor no vacío habilita la característica.
Si `GCC_URLS` no está establecida, se utiliza `TERM_URLS` como alternativa.
Nota: ST es una secuencia de escape ANSI, terminador de cadena `ESC \`; BEL es un carácter ASCII, CTRL-G, que normalmente suena como un pitido.

<!-- Fin del bloque 0017; la opción -fdiagnostics-urls continúa. -->

En este momento GCC intenta detectar también algunos terminales de los que se sabe que no implementan la característica de URL y que tienen errores, o al menos los tuvieron en algunas versiones que todavía están en uso, en los que es probable que las secuencias de escape para URL se comporten incorrectamente, es decir, que impriman caracteres sin sentido en la pantalla.
Actualmente esa lista incluye xfce4-terminal, determinadas versiones de gnome-terminal con errores conocidos, la consola de Linux y mingw.
Esta comprobación puede omitirse con `-fdiagnostics-urls=always`.

<!-- @opindex fno-diagnostics-show-option
@opindex fdiagnostics-show-option
-->

### -fno-diagnostics-show-option

De manera predeterminada, cada diagnóstico emitido incluye texto que indica la opción de línea de órdenes que controla directamente el diagnóstico (si el mecanismo de diagnóstico conoce dicha opción). Especificar el indicador `-fno-diagnostics-show-option` suprime ese comportamiento.

<!-- @opindex fno-diagnostics-show-caret
@opindex fdiagnostics-show-caret
-->

### -fno-diagnostics-show-caret

De manera predeterminada, cada diagnóstico emitido incluye la línea de código fuente original y un acento circunflejo `^` que indica la columna. Esta opción suprime esa información. La línea de código fuente se trunca a *n* caracteres si se proporciona la opción `-fmessage-length=n`. Cuando la salida se realiza al terminal, la anchura se limita a la indicada por la variable de entorno `COLUMNS` o, si no está establecida, a la anchura del terminal.

<!-- @opindex fno-diagnostics-show-labels
@opindex fdiagnostics-show-labels
-->

### -fno-diagnostics-show-labels

De manera predeterminada, al imprimir código fuente (mediante `-fdiagnostics-show-caret`), los diagnósticos pueden etiquetar intervalos del código fuente con información pertinente, como los tipos de las expresiones:

~~~text
    printf ("foo %s bar", long_i + long_j);
                 ~^       ~~~~~~~~~~~~~~~
                  |              |
                  char *         long int
~~~

Esta opción suprime la impresión de esas etiquetas (en el ejemplo anterior, las barras verticales y los textos «char *» y «long int»).

<!-- @opindex fno-diagnostics-show-event-links
@opindex fdiagnostics-show-event-links
-->

### -fno-diagnostics-show-event-links

De manera predeterminada, al imprimir rutas de ejecución (mediante `-fdiagnostics-path-format=inline-events`), GCC imprime líneas que conectan eventos relacionados, como la línea que conecta los eventos 1 y 2 en:

~~~text
    3 |   if (p)
      |       ^
      |       |
      |       (1) following `false' branch (when `p' is NULL)... ->-+
      |                                                             |
      |                                                             |
      |+------------------------------------------------------------+
    4 ||    return 0;
    5 ||  return *p;
      ||         ~
      ||         |
      |+-------->(2) ...to here
      |          (3) dereference of NULL `p'
~~~

Esta opción suprime la impresión de tales líneas de conexión.

<!-- @opindex fno-diagnostics-show-cwe
@opindex fdiagnostics-show-cwe
-->

### -fno-diagnostics-show-cwe

Los mensajes de diagnóstico pueden tener opcionalmente un identificador [CWE](https://cwe.mitre.org/index.html) asociado.
GCC por sí mismo solo proporciona tales metadatos para algunos de los diagnósticos de `-fanalyzer`. Los plugins de GCC también pueden proporcionar diagnósticos con tales metadatos.
De manera predeterminada, si esta información está presente, se imprime con el diagnóstico. Esta opción suprime la impresión de esos metadatos.

<!-- @opindex fno-diagnostics-show-rules
@opindex fdiagnostics-show-rules
-->

### -fno-diagnostics-show-rules

Los mensajes de diagnóstico pueden tener opcionalmente reglas asociadas, como las de un estándar de codificación o de una especificación.
GCC por sí mismo no lo hace para ninguno de sus diagnósticos, pero los plugins pueden hacerlo.
De manera predeterminada, si esta información está presente, se imprime con el diagnóstico. Esta opción suprime la impresión de esos metadatos.

<!-- @opindex fno-diagnostics-show-highlight-colors
@opindex fdiagnostics-show-highlight-colors
-->

### -fno-diagnostics-show-highlight-colors

GCC puede utilizar color para dar énfasis y contraste al imprimir mensajes de diagnóstico y citar el código fuente del usuario.

Por ejemplo, en

~~~text
demo.c: In function `test_bad_format_string_args':
../../src/demo.c:25:18: warning: format `%i' expects argument of type `int', but argument 2 has type `const char *' [-Wformat=]
   25 |   printf("hello %i", msg);
      |                 ~^   ~~~
      |                  |   |
      |                  int const char *
      |                 %s
~~~

- `%i` e `int` en el mensaje e `int` en el código fuente citado se colorean utilizando `highlight-a` (verde en negrita de manera predeterminada), y
- `const char *` en el mensaje y en el código fuente citado se colorean ambos utilizando `highlight-b` (azul en negrita de manera predeterminada).

La intención es dirigir la mirada del lector hacia las relaciones entre los distintos aspectos del mensaje de diagnóstico y el código fuente, utilizando el color para agrupar los elementos relacionados y distinguir aquellos que no coinciden.

Esta coloración adicional está habilitada de manera predeterminada si está habilitada la impresión en color (según `-fdiagnostics-color=`), pero puede desactivarse por separado mediante `-fno-diagnostics-show-highlight-colors`.

<!-- @opindex fno-diagnostics-show-line-numbers
@opindex fdiagnostics-show-line-numbers
-->

### -fno-diagnostics-show-line-numbers

De manera predeterminada, al imprimir código fuente (mediante `-fdiagnostics-show-caret`), se imprime un margen izquierdo que muestra los números de línea. Esta opción suprime dicho margen izquierdo.

<!-- @opindex fdiagnostics-minimum-margin-width -->

### -fdiagnostics-minimum-margin-width=width

Esta opción controla la anchura mínima del margen izquierdo impreso por `-fdiagnostics-show-line-numbers`. Su valor predeterminado es 6.

<!-- @opindex fdiagnostics-show-context
@opindex fno-diagnostics-show-context
-->

### -fdiagnostics-show-context[=depth]
### -fno-diagnostics-show-context

Con esta opción, el compilador puede imprimir la cadena de flujo de control pertinente que protege el bloque básico de la sentencia que tiene la advertencia.
*depth* es la profundidad máxima de la cadena de flujo de control.
Actualmente, la lista de opciones de advertencia afectadas incluye:
`-Warray-bounds`, `-Wstringop-overflow`, `-Wstringop-overread`, `-Wstringop-truncation` y `-Wrestrict`.
En versiones futuras pueden añadirse más opciones de advertencia a esta lista.
Las formas `-fdiagnostics-show-context` y `-fno-diagnostics-show-context` son alias de `-fdiagnostics-show-context=1` y `-fdiagnostics-show-context=0`, respectivamente.

<!-- @opindex fdiagnostics-parseable-fixits
@opindex fno-diagnostics-parseable-fixits
-->

### -fdiagnostics-parseable-fixits

Emite sugerencias de corrección en un formato analizable por máquina, adecuado para su consumo por IDE. Por cada sugerencia de corrección se imprimirá una línea después del diagnóstico pertinente, comenzando con la cadena «fix-it:». Por ejemplo:

~~~text
fix-it:"test.c":{45:3-45:21}:"gtk_widget_show_all"
~~~

La ubicación se expresa como un intervalo semiabierto, expresado como un recuento de bytes, comenzando en el byte 1 para la columna inicial. En el ejemplo anterior, los bytes 3 a 20 de la línea 45 de «test.c» deben sustituirse por la cadena indicada:

~~~text
00000000011111111112222222222
12345678901234567890123456789
  gtk_widget_showall (dlg);
  ^^^^^^^^^^^^^^^^^^
  gtk_widget_show_all
~~~

El nombre de archivo y la cadena de sustitución escapan la barra inversa como `\\`, el tabulador como `\t`, el salto de línea como `\n`, las comillas dobles como `\"` y los caracteres no imprimibles en octal (por ejemplo, el tabulador vertical como `\013`).

Una cadena de sustitución vacía indica que el intervalo especificado debe eliminarse.
Un intervalo vacío (por ejemplo, «45:3-45:3») indica que la cadena debe insertarse en la posición indicada.

<!-- @opindex fdiagnostics-generate-patch
@opindex fno-diagnostics-generate-patch
-->

### -fdiagnostics-generate-patch

Imprime las sugerencias de corrección en stderr en formato diff unificado, después de imprimir cualquier diagnóstico. Por ejemplo:

~~~diff
--- test.c
+++ test.c
@@ -42,5 +42,5 @@

 void show_cb(GtkDialog *dlg)
 {
-  gtk_widget_showall(dlg);
+  gtk_widget_show_all(dlg);
 }

~~~

El diff puede estar coloreado o no, siguiendo las mismas reglas que los diagnósticos (véase `-fdiagnostics-color`).

<!-- @opindex fdiagnostics-show-template-tree
@opindex fno-diagnostics-show-template-tree
-->

### -fdiagnostics-show-template-tree

En el frontal de C++, al imprimir diagnósticos que muestran tipos de plantilla que no coinciden, como:

~~~text
  could not convert 'std::map<int, std::vector<double> >()'
    from 'map<[...],vector<double>>' to 'map<[...],vector<float>>
~~~

el indicador `-fdiagnostics-show-template-tree` habilita la impresión de una estructura en forma de árbol que muestra las partes comunes y diferentes de los tipos, como:

~~~text
  map<
    [...],
    vector<
      [double != float]>>
~~~

Las partes que difieren se resaltan con color («double» y «float» en este caso).

<!-- @opindex fno-elide-type
@opindex felide-type
-->

### -fno-elide-type

De manera predeterminada, cuando el frontal de C++ imprime diagnósticos que muestran tipos de plantilla que no coinciden, las partes comunes de los tipos se imprimen como «[...]» para simplificar el mensaje de error. Por ejemplo:

~~~text
  could not convert 'std::map<int, std::vector<double> >()'
    from 'map<[...],vector<double>>' to 'map<[...],vector<float>>
~~~

Especificar el indicador `-fno-elide-type` suprime ese comportamiento.
Este indicador también afecta a la salida del indicador `-fdiagnostics-show-template-tree`.

<!-- @opindex fdiagnostics-path-format -->

### -fdiagnostics-path-format=KIND

Especifica cómo imprimir las rutas de eventos de flujo de control en los diagnósticos que tienen una ruta de este tipo asociada.

*KIND* es `none`, `separate-events` o `inline-events`, que es el valor predeterminado.

`none` significa que no se imprimen las rutas de diagnóstico.

`separate-events` significa que se imprime un diagnóstico «note» separado por cada evento del diagnóstico. Por ejemplo:

~~~text
test.c:29:5: error: passing NULL as argument 1 to 'PyList_Append' which requires a non-NULL parameter
test.c:25:10: note: (1) when 'PyList_New' fails, returning NULL
test.c:27:3: note: (2) when 'i < count'
test.c:29:5: note: (3) when calling 'PyList_Append', passing NULL from (1) as argument 1
~~~

`inline-events` significa que se imprimen los eventos «en línea» dentro del código fuente.
Esta vista intenta consolidar los eventos en secuencias de eventos suficientemente próximos, imprimiéndolos como intervalos etiquetados dentro del código fuente.

Por ejemplo, los mismos eventos anteriores podrían imprimirse así:

~~~text
  'test': events 1-3
   25 |   list = PyList_New(0);
      |          ^~~~~~~~~~~~~
      |          |
      |          (1) when 'PyList_New' fails, returning NULL
   26 |
   27 |   for (i = 0; i < count; i++) {
      |   ~~~
      |   |
      |   (2) when 'i < count'
   28 |     item = PyLong_FromLong(random());
   29 |     PyList_Append(list, item);
      |     ~~~~~~~~~~~~~~~~~~~~~~~~~
      |     |
      |     (3) when calling 'PyList_Append', passing NULL from (1) as argument 1
~~~

El flujo de control interprocedimental se muestra agrupando los eventos por marco de pila (*stack frame*) y utilizando el sangrado para mostrar cómo se anidan, se apilan y se desapilan los marcos de pila.

Por ejemplo:

~~~text
  'test': events 1-2
    |
    |  133 | {
    |      | ^
    |      | |
    |      | (1) entering 'test'
    |  134 |   boxed_int *obj = make_boxed_int (i);
    |      |                    ~~~~~~~~~~~~~~~~~~
    |      |                    |
    |      |                    (2) calling 'make_boxed_int'
    |
    +--> 'make_boxed_int': events 3-4
           |
           |  120 | {
           |      | ^
           |      | |
           |      | (3) entering 'make_boxed_int'
           |  121 |   boxed_int *result = (boxed_int *)wrapped_malloc (sizeof (boxed_int));
           |      |                                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
           |      |                                    |
           |      |                                    (4) calling 'wrapped_malloc'
           |
           +--> 'wrapped_malloc': events 5-6
                  |
                  |    7 | {
                  |      | ^
                  |      | |
                  |      | (5) entering 'wrapped_malloc'
                  |    8 |   return malloc (size);
                  |      |          ~~~~~~~~~~~~~
                  |      |          |
                  |      |          (6) calling 'malloc'
                  |
    <-------------+
    |
 'test': event 7
    |
    |  138 |   free_boxed_int (obj);
    |      |   ^~~~~~~~~~~~~~~~~~~~
    |      |   |
    |      |   (7) calling 'free_boxed_int'
    |
(etc)
~~~

<!-- @opindex fdiagnostics-show-path-depths
@opindex fno-diagnostics-show-path-depths
-->

### -fdiagnostics-show-path-depths

Esta opción proporciona información adicional al imprimir las rutas de flujo de control asociadas a un diagnóstico.

Si se proporciona esta opción, se imprimirá la profundidad de pila de cada secuencia de eventos con `-fdiagnostics-path-format=inline-events`.
Si se proporciona junto con `-fdiagnostics-path-format=separate-events`, se añadirán la profundidad de pila y la declaración de la función al imprimir cada evento.

Está destinada a los desarrolladores de GCC y de plugins para depurar diagnósticos que informan sobre el flujo de control interprocedimental.

<!-- @opindex fno-show-column
@opindex fshow-column
-->

### -fno-show-column

No imprime los números de columna en los diagnósticos. Esto puede ser necesario si los diagnósticos son examinados por un programa que no entiende los números de columna, como `dejagnu`.

<!-- @opindex fdiagnostics-column-unit -->

### -fdiagnostics-column-unit=UNIT

Selecciona las unidades del número de columna. Esto afecta a los diagnósticos tradicionales (en ausencia de `-fno-show-column`).

El valor predeterminado de *UNIT*, `display`, tiene en cuenta el número de columnas de visualización que ocupa cada carácter. Este número puede ser mayor que el número de bytes necesarios para codificar el carácter, en el caso de los tabuladores, o puede ser menor, en el caso de los caracteres multibyte.
Por ejemplo, el carácter «GREEK SMALL LETTER PI (U+03C0)» ocupa una columna de visualización y su codificación UTF-8 requiere dos bytes; el carácter «SLIGHTLY SMILING FACE (U+1F642)» ocupa dos columnas de visualización y su codificación UTF-8 requiere cuatro bytes.

Establecer *UNIT* a `byte` cambia el número de columna al recuento bruto de bytes en todos los casos, tal como se emitía tradicionalmente en GCC antes de la versión 11.1.0.

<!-- @opindex fdiagnostics-column-origin -->

### -fdiagnostics-column-origin=ORIGIN

Selecciona el origen de los números de columna, es decir, el número de columna asignado a la primera columna. El valor predeterminado de 1 corresponde al comportamiento tradicional de GCC y a la guía de estilo de GNU. Algunas utilidades pueden funcionar mejor con un origen de 0; puede especificarse cualquier valor no negativo.

<!-- @opindex fdiagnostics-escape-format -->

### -fdiagnostics-escape-format=FORMAT

Cuando GCC imprime las líneas de código fuente pertinentes para un diagnóstico, normalmente intenta imprimir directamente los bytes del código fuente. Sin embargo, algunos diagnósticos están relacionados con problemas de codificación en el archivo fuente, como UTF-8 mal formado o problemas con la normalización Unicode. Estos diagnósticos se marcan de modo que GCC represente mediante secuencias de escape los bytes que no son ASCII imprimibles al imprimir sus líneas de código fuente pertinentes.

Esta opción controla cómo deben representarse mediante secuencias de escape dichos bytes.

El valor predeterminado de *FORMAT*, `unicode`, muestra los caracteres Unicode que no son ASCII imprimibles con la forma `<U+XXXX>`, y los bytes que no corresponden a un carácter Unicode codificado válidamente en UTF-8 se muestran en hexadecimal con la forma `<XX>`.

Por ejemplo, una línea de código fuente que contiene la cadena `before` seguida del carácter Unicode U+03C0 («GREEK SMALL LETTER PI», con la codificación UTF-8 0xCF 0x80), seguido del byte 0xBF (un byte de continuación UTF-8 aislado), seguido de la cadena `after`, se imprimirá para un diagnóstico de este tipo así:

~~~text
 before<U+03C0><BF>after
~~~

Establecer *FORMAT* a `bytes` mostrará todos los bytes que no sean ASCII imprimibles con la forma `<XX>`, mostrando así la codificación subyacente de los caracteres Unicode que no son ASCII. Para el ejemplo anterior, se imprimirá lo siguiente:

~~~text
 before<CF><80><BF>after
~~~

<!-- @opindex fdiagnostics-text-art-charset -->

### -fdiagnostics-text-art-charset=CHARSET

Algunos diagnósticos pueden contener diagramas de «arte textual»: visualizaciones creadas a partir de texto, destinadas a verse con una fuente monoespaciada.

Esta opción selecciona los caracteres que deben utilizarse para imprimir tales diagramas, si se imprime alguno. *CHARSET* es `none`, `ascii`, `unicode` o `emoji`.

El valor `none` suprime la impresión de tales diagramas.
El valor `ascii` garantiza que tales diagramas sean ASCII puro («arte ASCII»). El valor `unicode` permite un uso conservador de caracteres Unicode de dibujo (como los caracteres de dibujo de recuadros). El valor `emoji` añade además la posibilidad de utilizar emoji en la salida (por ejemplo, emitir U+26A0 WARNING SIGN seguido de U+FE0F VARIATION SELECTOR-16 para seleccionar la variante emoji del carácter).

El valor predeterminado es `emoji`, salvo cuando la variable de entorno `LANG` está establecida a `C`, en cuyo caso el valor predeterminado es `ascii`.

<!-- @opindex fno-diagnostics-show-nesting
@opindex fdiagnostics-show-nesting
-->

### -fno-diagnostics-show-nesting

Algunos diagnósticos de GCC tienen una estructura interna en forma de árbol de subdiagnósticos anidados, como ocurre con los problemas al instanciar plantillas de C++.

De manera predeterminada, GCC utiliza sangrado y viñetas en su salida de texto para mostrar la estructura de anidamiento de estos diagnósticos, traslada la información de ubicación a líneas separadas para que la estructura sea más clara y elimina la información redundante repetida.

Seleccionar `-fno-diagnostics-show-nesting` suprime este sangrado, reformateo y elisión, restaurando una apariencia anterior de los diagnósticos.

<!-- @opindex fno-diagnostics-show-nesting-locations
@opindex fdiagnostics-show-nesting-locations
-->

### -fno-diagnostics-show-nesting-locations

Cuando `fdiagnostics-show-nesting` está habilitada, los nombres de archivo y los números de línea y columna se muestran en líneas separadas de los mensajes. Esta información de ubicación puede desactivarse por completo con `-fno-diagnostics-show-nesting-locations`.
Esta opción existe para uso de los desarrolladores de GCC al escribir casos de prueba de DejaGnu.

<!-- @opindex fdiagnostics-show-nesting-levels
@opindex fno-diagnostics-show-nesting-levels
-->

### -fdiagnostics-show-nesting-levels

Cuando `fdiagnostics-show-nesting` está habilitada, utilícese `fdiagnostics-show-nesting-levels` para mostrar también números que indiquen la profundidad del anidamiento.
Esta opción existe para uso de los desarrolladores de GCC al depurar diagnósticos anidados, pero puede ser útil para los autores de plugins.

<!-- @opindex fdiagnostics-format
@opindex fdiagnostics-format=text
@opindex fdiagnostics-format=sarif-stderr
@opindex fdiagnostics-format=sarif-file
-->

<!-- Fin del bloque 0019. -->

### -fdiagnostics-format=FORMAT

Selecciona un formato diferente para imprimir los diagnósticos.
*FORMAT* es `text`, `sarif-stderr` o `sarif-file`.

El uso de esta opción sustituye cualquier «destino de salida» (*output sink*) adicional añadido mediante `-fdiagnostics-add-output=`, o el establecido mediante `-fdiagnostics-set-output=`.

El valor predeterminado es `text`.

<!-- @cindex diagnostic output formats, sarif-stderr
@cindex diagnostic output formats, sarif-file
-->

Los formatos `sarif-stderr` y `sarif-file` emiten ambos los diagnósticos en el formato SARIF versión 2.1.0, bien a stderr, bien a un archivo denominado `source.sarif`, respectivamente.

<!-- @opindex fdiagnostics-add-output -->

### -fdiagnostics-add-output=DIAGNOSTICS-OUTPUT-SPEC

Añade un «destino de salida» adicional para emitir diagnósticos.

*DIAGNOSTICS-OUTPUT-SPEC* debe especificar un esquema, seguido opcionalmente de `:` y uno o más pares *KEY*=*VALUE*, de esta forma:

~~~text
SCHEME
SCHEME:KEY=VALUE
SCHEME:KEY=VALUE,KEY2=VALUE2
~~~

etc.

Los esquemas, las claves o los valores con un nombre prefijado por «experimental» pueden cambiar o eliminarse sin previo aviso. Las claves pueden ser específicas de un esquema o estar relacionadas con GCC en su conjunto.

*SCHEME* puede ser

<!-- @table @gcctabopt
@opindex fdiagnostics-add-output=text
-->

#### text

Emite los diagnósticos a stderr utilizando el formato de salida de texto clásico de GCC.

Las claves admitidas para el esquema `text` son:

<!-- @table @gcctabopt -->

##### color=[yes|no]

Anula los ajustes de coloración de `-fdiagnostics-color` para esta salida de texto.

##### show-nesting=[yes|no]

Habilita un modo que enfatiza las relaciones jerárquicas dentro de los mensajes de diagnóstico, de acuerdo con `-fdiagnostics-show-nesting`.
El valor predeterminado es `yes`.

##### show-nesting-locations=[yes|no]

Si `show-nesting=yes`, las ubicaciones se muestran de manera predeterminada; establézcase esta clave a `no` para desactivar la impresión de tales ubicaciones.
Esto existe para uso de los desarrolladores de GCC al escribir casos de prueba de DejaGnu.

##### show-nesting-levels=[yes|no]

Esta es una opción de depuración para utilizar con `show-nesting=yes`.
Establézcase esta clave a `yes` para imprimir niveles de anidamiento explícitos en la salida.
Esto existe para uso de los desarrolladores de GCC.

<!-- @end table
@cindex SARIF file output sink
@opindex fdiagnostics-add-output=sarif
-->

#### sarif

Emite los diagnósticos a un archivo en formato SARIF.

Las claves admitidas para el esquema `sarif` son:

<!-- @table @gcctabopt -->

##### file=FILENAME

Especifica el nombre del archivo en el que se escribirá la salida SARIF, posiblemente precedido de una ruta absoluta o relativa. Si no se especifica, el valor predeterminado es `source.sarif`.

##### serialization=[json]

Especifica el formato de serialización que se utilizará al escribir SARIF.
Actualmente solo puede ser `json`, pero está presente como punto de extensión para experimentar con otras serializaciones.

##### version=[2.1|2.2-prerelease]

Especifica la versión de SARIF que se utilizará para la salida. Si no se especifica, el valor predeterminado es 2.1. `2.2-prerelease` utiliza un borrador no oficial de la futura especificación SARIF 2.2 y solo debe utilizarse para experimentación en esta versión.

<!-- @end table -->

También existe esta clave destinada a los desarrolladores de GCC, en lugar de a los usuarios finales, y sujeta a cambios o eliminación sin previo aviso:

<!-- @table @gcctabopt -->

##### state-graphs=[yes|no]

Esta es una característica de depuración y su valor predeterminado es `no`.
Si `state-graphs=yes`, se intenta capturar información detallada de estado de `-fanalyzer` en el SARIF generado.

<!-- @end table
@opindex fdiagnostics-add-output=experimental-html
-->

#### experimental-html

Emite los diagnósticos a un archivo en formato HTML. Este esquema es experimental y podría desaparecer en futuras versiones de GCC. Las claves y los detalles de la salida también están sujetos a cambios.

Las claves admitidas para el esquema `experimental-html` son:

<!-- @table @gcctabopt -->

##### css=[yes|no]

Añade un elemento `<style>` incrustado al HTML generado. El valor predeterminado es yes.

##### file=FILENAME

Especifica el nombre del archivo en el que se escribirá la salida HTML, posiblemente precedido de una ruta absoluta o relativa. Si no se especifica, el valor predeterminado es `source.html`.

##### javascript=[yes|no]

Añade un elemento `<script>` incrustado al HTML generado que proporciona una interfaz de usuario básica para ver los resultados. El valor predeterminado es yes.

<!-- @end table -->

También existen estas claves destinadas a los desarrolladores de GCC, en lugar de a los usuarios finales, y sujetas a cambios o eliminación sin previo aviso:

<!-- @table @gcctabopt -->

##### show-state-diagrams=[yes|no]

Esta es una característica de depuración y su valor predeterminado es `no`.
Si `show-state-diagrams=yes`, se intenta utilizar `dot` para generar diagramas SVG en el HTML generado, visualizando el estado en cada evento de una ruta de diagnóstico.
Estos diagramas son visibles al pulsar «j» y «k» para avanzar y retroceder paso a paso por los eventos. Habilitar esta opción ralentizará la generación del HTML.

##### show-graph-dot-src=[yes|no]

Esta es una característica de depuración y su valor predeterminado es `no`.
Si `show-graph-dot-src=yes` y además `show-state-diagrams=yes`, los diagramas de estado generados mostrarán también el código fuente .dot suministrado a GraphViz que se utilizó para el diagrama.

##### show-graph-sarif=[yes|no]

Esta es una característica de depuración y su valor predeterminado es `no`.
Si `show-graph-sarif=yes` y además `show-state-diagrams=yes`, los diagramas de estado generados mostrarán también una representación SARIF del estado.

<!-- @end table
@end table
-->

Además de las claves específicas de los esquemas, la siguiente clave relacionada con GCC puede utilizarse en destinos de salida de cualquier esquema:

<!-- @table @gcctabopt -->

#### cfgs=[yes|no]

Si `cfgs=yes` para un destino de salida, GCC intentará enviar a ese destino información sobre los grafos de flujo de control de las funciones que está compilando.
Los destinos de texto ignoran la información. Los destinos SARIF añadirán los grafos dentro de `theRun.graphs`. Los destinos HTML generarán SVG que muestran los grafos.
La forma precisa de la información está sujeta a cambios sin previo aviso.

<!-- @end table -->

Por ejemplo,

~~~text
-fdiagnostics-add-output=sarif:version=2.1,file=foo.2.1.sarif
-fdiagnostics-add-output=sarif:version=2.2-prerelease,file=foo.2.2.sarif
~~~

añadiría un par de salidas, cada una de las cuales escribiría en un archivo diferente, utilizando las versiones 2.1 y 2.2 del estándar SARIF, respectivamente.

En EBNF:

~~~ebnf

diagnostics-output-specifier = diagnostics-output-name
                                   | diagnostics-output-name, ":", key-value-pairs;

diagnostics-output-name = "text" | "sarif" | "experimental-html";

key-value-pairs = key-value-pair
                      | key-value-pair "," key-value-pairs;

key-value-pair = key "=" value;

key = ? string without a '=' ? ;
value = ? string without a ',' ? ;

~~~

<!-- @opindex fdiagnostics-set-output -->

### -fdiagnostics-set-output=DIAGNOSTICS-OUTPUT-SPEC

Funciona de manera similar a `-fdiagnostics-add-output=`, excepto que, en lugar de añadir un «destino de salida» adicional para los diagnósticos, sustituye todos los destinos de salida existentes, como los procedentes de `-fdiagnostics-format=`, `-fdiagnostics-add-output=` o de una llamada anterior a `-fdiagnostics-set-output=`.

<!-- @opindex fno-diagnostics-json-formatting
@opindex fdiagnostics-json-formatting
-->

### -fno-diagnostics-json-formatting

De manera predeterminada, cuando se emite JSON para los diagnósticos (mediante `-fdiagnostics-format=sarif-stderr` o `-fdiagnostics-format=sarif-file`), GCC añade saltos de línea y sangrado para enfatizar visualmente la estructura jerárquica de JSON.

Utilícese `-fno-diagnostics-json-formatting` para suprimir estos espacios en blanco.
Debe pasarse antes de la opción a la que ha de afectar.

Esto está destinado a la compatibilidad con herramientas que no esperan que la salida contenga saltos de línea, como la emitida por versiones anteriores de GCC.

<!-- @end table -->

---

**Nota editorial (fuera de la traducción):** los bloques 0017–0018 se han unido sin duplicar la descripción de `-fdiagnostics-urls`. Se mantienen los ejemplos de diagnóstico en su idioma y formato originales. Se conserva literalmente la ausencia de dos puntos antes de `highlight-a` en el ejemplo del valor predeterminado de GCC_COLORS y la comilla final ausente en los ejemplos de tipos de plantilla. En el ejemplo diff se conservan los delimitadores literales `@@` del archivo fuente para representar el encabezado habitual de un diff unificado, en vez de decodificarlos como un único signo de arroba; el cotejo con el HTML oficial queda pendiente. Se han preservado las marcas de índice en comentarios Markdown; no se han reconstruido los índices generales ni ejecutado los ejemplos. Se conservan las grafías sin guion inicial de las opciones `fdiagnostics-show-nesting` y `fdiagnostics-show-nesting-levels` en los pasajes correspondientes del bloque 0019. Se adopta «destino de salida» para *output sink*. Los cuatro bloques de la sección cubren consecutivamente las líneas 5613–6565; la cobertura de intervalos no sustituye la revisión de fidelidad de la traducción.

**Continuación:** [3.9 — Solicitar o suprimir advertencias](03-09-advertencias.md), bloques 0021–0042. Véase el [registro de entregas](registro-bloques.md) para el punto actual de la cola.

[Anterior: 3.7](03-07-openmp-openacc.md) · [Índice](README.md) · [Siguiente: 3.9 (parcial)](03-09-advertencias.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
