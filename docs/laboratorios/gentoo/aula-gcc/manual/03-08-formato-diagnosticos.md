# 3.8. Opciones para controlar el formato de los mensajes de diagnóstico

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial; bloques 0017–0018, dos de los cuatro de la sección 3.8; pendiente de revisión humana.  
**Original:** [gcc/doc/invoke.texi, líneas 5613–6105](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L5613-L6105) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.  
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- @node Diagnostic Message Formatting Options
@cindex options to control diagnostics formatting
@cindex diagnostic messages
@cindex message formatting
-->

Tradicionalmente, los mensajes de diagnóstico se han formateado independientemente de las características del dispositivo de salida (por ejemplo, su anchura, etc.). Puede utilizar las opciones descritas a continuación para controlar el algoritmo de formato de los mensajes de diagnóstico; por ejemplo, cuántos caracteres hay por línea o con qué frecuencia debe indicarse la información de ubicación en el código fuente. Tenga en cuenta que algunos frontales de lenguajes pueden no respetar estas opciones.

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

Los colores se definen mediante la variable de entorno `GCC_COLORS`. Su valor es una lista, separada por dos puntos, de capacidades y subcadenas de Select Graphic Rendition (SGR, selección de presentación gráfica). Las órdenes SGR son interpretadas por el terminal o emulador de terminal. (Consulte en la documentación de su terminal de texto la sección relativa a los valores permitidos y sus significados como atributos de caracteres). Los valores de estas subcadenas son enteros en representación decimal y pueden concatenarse mediante puntos y coma.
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

---

**Nota editorial (fuera de la traducción):** los bloques 0017–0018 se han unido sin duplicar la descripción de `-fdiagnostics-urls`. Se mantienen los ejemplos de diagnóstico en su idioma y formato originales. Se conserva literalmente la ausencia de dos puntos antes de `highlight-a` en el ejemplo del valor predeterminado de GCC_COLORS y la comilla final ausente en los ejemplos de tipos de plantilla. En el ejemplo diff se conservan los delimitadores literales `@@` del archivo fuente para representar el encabezado habitual de un diff unificado, en vez de decodificarlos como un único signo de arroba; el cotejo con el HTML oficial queda pendiente. Se han preservado las marcas de índice en comentarios Markdown; no se han reconstruido los índices generales ni ejecutado los ejemplos.

**Punto de continuación:** bloque `0019-03-08-invoke.texi`, líneas 6106–6335. Comienza con `@item -fdiagnostics-path-format=@var{KIND}`.

[Anterior: 3.7](03-07-openmp-openacc.md) · [Índice](README.md) · 3.9 pendiente.
