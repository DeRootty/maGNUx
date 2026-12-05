# 3.10. Opciones que controlan el análisis estático

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción de la sección completa según la cola Texinfo, bloques 0043–0048; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [gcc/doc/invoke.texi, líneas 11529–12778](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L11529-L12778) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- @node Static Analyzer Options
@table @gcctabopt
@opindex analyzer
@opindex fanalyzer
@opindex fno-analyzer
-->

### -fanalyzer

Esta opción habilita un análisis estático del flujo del programa que busca rutas interprocedimentales «interesantes» a través del código y emite advertencias sobre los problemas que encuentra en ellas.

Este análisis es mucho más costoso que otras advertencias de GCC.

En términos técnicos, realiza una ejecución simbólica del código que se está compilando, guiada por la cobertura. No es ni sólido ni completo: puede presentar falsos positivos y falsos negativos. Es una herramienta para encontrar defectos, no para demostrar la corrección del programa.

El analizador solo es adecuado para su uso con código C en esta versión.

Habilitar esta opción habilita efectivamente las siguientes advertencias:

~~~text
-Wanalyzer-allocation-size
-Wanalyzer-deref-before-check
-Wanalyzer-double-fclose
-Wanalyzer-double-free
-Wanalyzer-exposure-through-output-file
-Wanalyzer-exposure-through-uninit-copy
-Wanalyzer-fd-access-mode-mismatch
-Wanalyzer-fd-double-close
-Wanalyzer-fd-leak
-Wanalyzer-fd-phase-mismatch
-Wanalyzer-fd-type-mismatch
-Wanalyzer-fd-use-after-close
-Wanalyzer-fd-use-without-check
-Wanalyzer-file-leak
-Wanalyzer-free-of-non-heap
-Wanalyzer-imprecise-fp-arithmetic
-Wanalyzer-infinite-loop
-Wanalyzer-infinite-recursion
-Wanalyzer-jump-through-null
-Wanalyzer-malloc-leak
-Wanalyzer-mismatching-deallocation
-Wanalyzer-null-argument
-Wanalyzer-null-dereference
-Wanalyzer-out-of-bounds
-Wanalyzer-overlapping-buffers
-Wanalyzer-possible-null-argument
-Wanalyzer-possible-null-dereference
-Wanalyzer-putenv-of-auto-var
-Wanalyzer-shift-count-negative
-Wanalyzer-shift-count-overflow
-Wanalyzer-stale-setjmp-buffer
-Wanalyzer-tainted-allocation-size
-Wanalyzer-tainted-array-index
-Wanalyzer-tainted-assertion
-Wanalyzer-tainted-divisor
-Wanalyzer-tainted-offset
-Wanalyzer-tainted-size
-Wanalyzer-throw-of-unexpected-type
-Wanalyzer-undefined-behavior-ptrdiff
-Wanalyzer-undefined-behavior-strtok
-Wanalyzer-unsafe-call-within-signal-handler
-Wanalyzer-use-after-free
-Wanalyzer-use-of-pointer-in-stale-stack-frame
-Wanalyzer-use-of-uninitialized-value
-Wanalyzer-va-arg-type-mismatch
-Wanalyzer-va-list-exhausted
-Wanalyzer-va-list-leak
-Wanalyzer-va-list-use-after-va-end
-Wanalyzer-write-to-const
-Wanalyzer-write-to-string-literal
~~~

Esta opción solo está disponible si GCC se configuró con el soporte del analizador habilitado.

<!-- @opindex Wanalyzer-symbol-too-complex
@opindex Wno-analyzer-symbol-too-complex
-->

### -Wanalyzer-symbol-too-complex

Si se habilita `-fanalyzer`, el analizador utiliza diversas heurísticas para intentar seguir el estado de la memoria, pero un código suficientemente complicado puede superar sus posibilidades.

De manera predeterminada, el análisis deja de seguir silenciosamente los valores de las expresiones si superan un límite interno y recurre a una representación imprecisa de tales expresiones. La opción `-Wanalyzer-symbol-too-complex` advierte cuando esto ocurre.

<!-- @opindex Wanalyzer-too-complex
@opindex Wno-analyzer-too-complex
-->

### -Wanalyzer-too-complex

Si se habilita `-fanalyzer`, el analizador utiliza diversas heurísticas para intentar explorar el flujo de control y el flujo de datos del programa, pero un código suficientemente complicado puede superar sus posibilidades.

De manera predeterminada, el análisis se detiene silenciosamente si el código es demasiado complicado para que el analizador lo explore por completo y se alcanza un límite interno. La opción `-Wanalyzer-too-complex` advierte cuando esto ocurre.

<!-- @opindex Wanalyzer-allocation-size
@opindex Wno-analyzer-allocation-size
-->

### -Wno-analyzer-allocation-size

Esta advertencia requiere `-fanalyzer`, que la habilita; para deshabilitarla, utilícese `-Wno-analyzer-allocation-size`.

Este diagnóstico advierte sobre rutas a través del código en las que se asigna a un puntero a un búfer la dirección de un búfer cuyo tamaño no es múltiplo de `sizeof (*pointer)`.

Véase [CWE-131: Cálculo incorrecto del tamaño del búfer](https://cwe.mitre.org/data/definitions/131.html).

<!-- @opindex Wanalyzer-deref-before-check
@opindex Wno-analyzer-deref-before-check
-->

### -Wno-analyzer-deref-before-check

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-deref-before-check` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se comprueba si un puntero es `NULL` *después* de haberlo desreferenciado, lo que sugiere que el puntero podría haber sido NULL. Tales casos sugieren que la comprobación de NULL es redundante o que debe trasladarse a un punto anterior a la desreferenciación del puntero.

Este diagnóstico también considera que los valores pasados a un argumento de función marcado con `__attribute__((nonnull))` deben ser distintos de NULL y, por tanto, emitirá una advertencia si se comprueba si dichos valores son `NULL` después de retornar de tal llamada a función.

Es poco probable que se emita este diagnóstico cuando está habilitado cualquier nivel de optimización, ya que la lógica de optimización de GCC normalmente considerará redundantes tales comprobaciones de NULL y las eliminará mediante optimización antes de que el analizador las «vea». Por consiguiente, debe deshabilitarse la optimización al intentar provocar este diagnóstico.

<!-- @opindex Wanalyzer-double-fclose
@opindex Wno-analyzer-double-fclose
-->

### -Wno-analyzer-double-fclose

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-double-fclose` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se puede llamar a `fclose` más de una vez sobre un mismo `FILE *`.

Véase [CWE-1341: Liberaciones múltiples del mismo recurso o identificador](https://cwe.mitre.org/data/definitions/1341.html).

<!-- @opindex Wanalyzer-double-free
@opindex Wno-analyzer-double-free
-->

### -Wno-analyzer-double-free

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-double-free` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se puede llamar más de una vez a una función de liberación sobre un mismo puntero, ya sea `free` o una función de liberación referenciada por el atributo `malloc`.

Véase [CWE-415: Doble liberación](https://cwe.mitre.org/data/definitions/415.html).

<!-- @opindex Wanalyzer-exposure-through-output-file
@opindex Wno-analyzer-exposure-through-output-file
-->

### -Wno-analyzer-exposure-through-output-file

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-exposure-through-output-file` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se escribe un valor sensible desde el punto de vista de la seguridad en un archivo de salida (por ejemplo, al escribir una contraseña en un archivo de registro).

Véase [CWE-532: Exposición de información a través de archivos de registro](https://cwe.mitre.org/data/definitions/532.html).

<!-- @opindex Wanalyzer-exposure-through-uninit-copy
@opindex Wno-analyzer-exposure-through-uninit-copy
-->

### -Wanalyzer-exposure-through-uninit-copy

Esta advertencia requiere tanto `-fanalyzer` como el uso de un complemento para especificar una función que realiza copias a través de una «frontera de confianza». Utilícese `-Wno-analyzer-exposure-through-uninit-copy` para deshabilitarla.

Este diagnóstico advierte sobre «fugas de información»: rutas a través del código en las que se copian valores no inicializados a través de una frontera de seguridad (como el código de un kernel de sistema operativo que copia al espacio de usuario una estructura de la pila parcialmente inicializada).

Véase [CWE-200: Exposición de información sensible a un actor no autorizado](https://cwe.mitre.org/data/definitions/200.html).

<!-- @opindex Wanalyzer-fd-access-mode-mismatch
@opindex Wno-analyzer-fd-access-mode-mismatch
-->

### -Wno-analyzer-fd-access-mode-mismatch

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-fd-access-mode-mismatch` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se intenta un `read` sobre un descriptor de archivo de solo escritura, o viceversa.

Este diagnóstico también advierte sobre rutas de código en las que se llama a una función con el atributo `fd_arg_read (N)` con un descriptor de archivo abierto con `O_WRONLY` en el argumento referenciado `N`, o a una función con el atributo `fd_arg_write (N)` con un descriptor de archivo abierto con `O_RDONLY` en el argumento referenciado *N*.

<!-- @opindex Wanalyzer-fd-double-close
@opindex Wno-analyzer-fd-double-close
-->

### -Wno-analyzer-fd-double-close

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-fd-double-close` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que un descriptor de archivo puede cerrarse más de una vez.

Véase [CWE-1341: Liberaciones múltiples del mismo recurso o identificador](https://cwe.mitre.org/data/definitions/1341.html).

<!-- @opindex Wanalyzer-fd-leak
@opindex Wno-analyzer-fd-leak
-->

### -Wno-analyzer-fd-leak

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-fd-leak` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se produce una fuga de un descriptor de archivo abierto.

Véase [CWE-775: Falta de liberación del descriptor de archivo o identificador tras su vida útil efectiva](https://cwe.mitre.org/data/definitions/775.html).

<!-- @opindex Wanalyzer-fd-phase-mismatch
@opindex Wno-analyzer-fd-phase-mismatch
-->

### -Wno-analyzer-fd-phase-mismatch

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-fd-phase-mismatch` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se intenta una operación en una fase incorrecta del ciclo de vida de un descriptor de archivo. Por ejemplo, advertirá sobre los intentos de llamar a `accept` en un socket de flujo sobre el que todavía no se ha llamado satisfactoriamente a `listen`.

Véase [CWE-666: Operación sobre un recurso en una fase incorrecta de su ciclo de vida](https://cwe.mitre.org/data/definitions/666.html).

<!-- @opindex Wanalyzer-fd-type-mismatch
@opindex Wno-analyzer-fd-type-mismatch
-->

### -Wno-analyzer-fd-type-mismatch

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-fd-type-mismatch` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se intenta una operación sobre un tipo incorrecto de descriptor de archivo. Por ejemplo, advierte al intentar utilizar operaciones de socket sobre un descriptor de archivo obtenido mediante `open`, o al intentar una operación de socket de flujo sobre un socket de datagramas.

<!-- @opindex Wanalyzer-fd-use-after-close
@opindex Wno-analyzer-fd-use-after-close
-->

### -Wno-analyzer-fd-use-after-close

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-fd-use-after-close` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se llama a una operación de lectura o escritura sobre un descriptor de archivo cerrado.

También advierte sobre rutas en las que se llama a una función con el atributo `fd_arg (N)`, `fd_arg_read (N)` o `fd_arg_write (N)` con un descriptor cerrado en el argumento referenciado `N`.

<!-- @opindex Wanalyzer-fd-use-without-check
@opindex Wno-analyzer-fd-use-without-check
-->

### -Wno-analyzer-fd-use-without-check

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-fd-use-without-check` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se utiliza un descriptor de archivo sin comprobar su validez.

También advierte sobre rutas en las que se llama a una función con el atributo `fd_arg (N)`, `fd_arg_read (N)` o `fd_arg_write (N)` con un descriptor de archivo en el argumento referenciado `N`, sin comprobar su validez.

<!-- @opindex Wanalyzer-file-leak
@opindex Wno-analyzer-file-leak
-->

### -Wno-analyzer-file-leak

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-file-leak` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se produce una fuga de un objeto de flujo `FILE *` de `<stdio.h>`.

Véase [CWE-775: Falta de liberación del descriptor de archivo o identificador tras su vida útil efectiva](https://cwe.mitre.org/data/definitions/775.html).

<!-- @opindex Wanalyzer-free-of-non-heap
@opindex Wno-analyzer-free-of-non-heap
-->

### -Wno-analyzer-free-of-non-heap

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-free-of-non-heap` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se llama a `free` sobre un puntero a memoria que no pertenece al montículo (por ejemplo, un búfer en la pila o una variable global).

Véase [CWE-590: Liberación de memoria que no está en el montículo](https://cwe.mitre.org/data/definitions/590.html).

<!-- @opindex Wanalyzer-imprecise-fp-arithmetic
@opindex Wno-analyzer-imprecise-fp-arithmetic
-->

### -Wno-analyzer-imprecise-fp-arithmetic

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-imprecise-fp-arithmetic` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se utiliza aritmética de coma flotante en lugares donde se necesita un cálculo preciso. Por el momento, solo advierte del uso de operandos de coma flotante dentro del cálculo del tamaño de una asignación.

<!-- @opindex Wanalyzer-infinite-loop
@opindex Wno-analyzer-infinite-loop
-->

### -Wno-analyzer-infinite-loop

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-infinite-loop` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código que parecen conducir a un bucle infinito.

En concreto, el analizador emitirá esta advertencia cuando «vea» un bucle en el que:

- No pueda estar realizándose ningún trabajo visible externamente dentro del bucle.
- No haya ninguna forma de salir del bucle.
- El analizador tenga suficiente confianza en el estado del programa a lo largo del bucle para saber que lo anterior es cierto.

Una forma en que puede emitirse esta advertencia es cuando existe una ruta de ejecución a través de un bucle tal que tomarla en una iteración implica que se tomará la misma ruta en todas las iteraciones posteriores.

Por ejemplo, considérese:

~~~c
  while (1)
    {
      char opcode = *cpu_state.pc;
      switch (opcode)
       {
       case OPCODE_FOO:
         handle_opcode_foo (&cpu_state);
         break;
       case OPCODE_BAR:
         handle_opcode_bar (&cpu_state);
         break;
       }
    }
~~~

El analizador emitirá una advertencia en el caso anterior porque, si `opcode` no coincide en algún momento con ninguno de los casos, el `switch` seguirá el caso `default` implícito, haciendo que el cuerpo del bucle sea una «operación nula», sin modificar `cpu_state.pc`, y utilizando así el mismo valor de `opcode` en todas las iteraciones posteriores, lo que conduce a un bucle infinito.

Véase [CWE-835: Bucle con condición de salida inalcanzable («bucle infinito»)](https://cwe.mitre.org/data/definitions/835.html).

<!-- @opindex Wanalyzer-infinite-recursion
@opindex Wno-analyzer-infinite-recursion
-->

### -Wno-analyzer-infinite-recursion

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-infinite-recursion` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código que parecen conducir a una recursión infinita.

En concreto, cuando el analizador «ve» una llamada recursiva, compara el estado de la memoria al entrar en el nuevo marco con el estado al entrar en el marco anterior de esa función en la pila. Se emite la advertencia si nada en memoria parece cambiar; se supone que cualquier cambio observado en parámetros o variables globales conducirá a la terminación de la recursión y, por tanto, se suprime la advertencia.

Es probable que este diagnóstico omita casos de recursión infinita que el optimizador convierte en iteración antes de que el analizador los «vea». Por consiguiente, debe deshabilitarse la optimización al intentar provocar este diagnóstico.

Compárese con `-Winfinite-recursion`, que proporciona un diagnóstico similar, pero está implementado de otra forma.

Véase [CWE-674: Recursión no controlada](https://cwe.mitre.org/data/definitions/674.html).

<!-- @opindex Wanalyzer-jump-through-null
@opindex Wno-analyzer-jump-through-null
-->

### -Wno-analyzer-jump-through-null

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-jump-through-null` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se llama a través de un puntero a función `NULL`.

<!-- @opindex Wanalyzer-malloc-leak
@opindex Wno-analyzer-malloc-leak
-->

### -Wno-analyzer-malloc-leak

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-malloc-leak` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se produce una fuga de un puntero asignado mediante un asignador: ya sea `malloc` o una función marcada con el atributo `malloc`.

Véase [CWE-401: Falta de liberación de memoria tras su vida útil efectiva](https://cwe.mitre.org/data/definitions/401.html).

<!-- @opindex Wanalyzer-mismatching-deallocation
@opindex Wno-analyzer-mismatching-deallocation
-->

### -Wno-analyzer-mismatching-deallocation

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-mismatching-deallocation` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se llama a una función de liberación incorrecta sobre un valor de puntero, según la función que se utilizó para asignarlo. El diagnóstico advierte de discordancias entre `free`, `delete` escalar y `delete[]` vectorial, y entre los pares de asignador/liberador marcados mediante el atributo `malloc`.

Véase [CWE-762: Rutinas de gestión de memoria no concordantes](https://cwe.mitre.org/data/definitions/762.html).

<!-- @opindex Wanalyzer-out-of-bounds
@opindex Wno-analyzer-out-of-bounds
-->

### -Wno-analyzer-out-of-bounds

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-out-of-bounds` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que definitivamente se lee o escribe fuera de los límites de un búfer. Se aplica a casos en los que el analizador puede determinar un desplazamiento constante y, para accesos más allá del final del búfer, también una capacidad constante. Además, realiza comprobaciones limitadas de accesos más allá del final cuando tanto el desplazamiento como la capacidad son simbólicos.

Véase [CWE-119: Restricción incorrecta de operaciones dentro de los límites de un búfer de memoria](https://cwe.mitre.org/data/definitions/119.html).

En los casos en que el analizador sea capaz, emitirá un diagrama de arte textual que visualiza la relación espacial entre la región de memoria a la que predice que se accedería y el rango de memoria al que es válido acceder: si se solapan, se tocan, están cerca o lejos; cuál está antes o después en memoria, los tamaños relativos implicados, la dirección del acceso (lectura frente a escritura) y, en algunos casos, los valores de los datos implicados. Este diagrama puede suprimirse mediante `-fdiagnostics-text-art-charset=none`.

<!-- @opindex Wanalyzer-overlapping-buffers
@opindex Wno-analyzer-overlapping-buffers
-->

### -Wno-analyzer-overlapping-buffers

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-overlapping-buffers` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se pasan búferes solapados a una API cuyo comportamiento con tales búferes no está definido.

En concreto, el diagnóstico se produce en llamadas a las siguientes funciones:

- `memcpy`
- `strcat`
- `strcpy`

en los casos en los que se sabe que los búferes se solapan.

<!-- @opindex Wanalyzer-possible-null-argument
@opindex Wno-analyzer-possible-null-argument
-->

### -Wno-analyzer-possible-null-argument

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-possible-null-argument` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se pasa un valor posiblemente NULL a un argumento de función marcado con `__attribute__((nonnull))` como requiriendo un valor distinto de NULL.

Véase [CWE-690: Valor de retorno no comprobado que conduce a la desreferenciación de un puntero NULL](https://cwe.mitre.org/data/definitions/690.html).

<!-- @opindex Wanalyzer-possible-null-dereference
@opindex Wno-analyzer-possible-null-dereference
-->

### -Wno-analyzer-possible-null-dereference

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-possible-null-dereference` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se desreferencia un valor posiblemente NULL.

Véase [CWE-690: Valor de retorno no comprobado que conduce a la desreferenciación de un puntero NULL](https://cwe.mitre.org/data/definitions/690.html).

<!-- @opindex Wanalyzer-null-argument
@opindex Wno-analyzer-null-argument
-->

### -Wno-analyzer-null-argument

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-null-argument` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se pasa un valor que se sabe que es NULL a un argumento de función marcado con `__attribute__((nonnull))` como requiriendo un valor distinto de NULL.

Véase [CWE-476: Desreferenciación de puntero NULL](https://cwe.mitre.org/data/definitions/476.html).

<!-- @opindex Wanalyzer-null-dereference
@opindex Wno-analyzer-null-dereference
-->

### -Wno-analyzer-null-dereference

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-null-dereference` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se desreferencia un valor que se sabe que es NULL.

Véase [CWE-476: Desreferenciación de puntero NULL](https://cwe.mitre.org/data/definitions/476.html).

<!-- @opindex Wanalyzer-putenv-of-auto-var
@opindex Wno-analyzer-putenv-of-auto-var
-->

### -Wno-analyzer-putenv-of-auto-var

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-putenv-of-auto-var` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se pasa a una llamada a `putenv` un puntero a una variable automática o a un búfer en la pila.

Véase [POS34-C. No llamar a putenv() con un puntero a una variable automática como argumento](https://wiki.sei.cmu.edu/confluence/x/6NYxBQ).

<!-- @opindex Wanalyzer-shift-count-negative
@opindex Wno-analyzer-shift-count-negative
-->

### -Wno-analyzer-shift-count-negative

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-shift-count-negative` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se intenta un desplazamiento con una cuenta negativa. Es análogo al diagnóstico `-Wshift-count-negative` implementado en los frontales C/C++, pero se implementa analizando rutas interprocedimentales, en lugar de limitarse a analizar sintácticamente el árbol de sintaxis. Sin embargo, el analizador no da prioridad a la detección de tales rutas, por lo que los falsos negativos son más probables que con otras advertencias.

<!-- @opindex Wanalyzer-shift-count-overflow
@opindex Wno-analyzer-shift-count-overflow
-->

### -Wno-analyzer-shift-count-overflow

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-shift-count-overflow` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se intenta un desplazamiento con una cuenta mayor o igual que la precisión del tipo del operando. Es análogo al diagnóstico `-Wshift-count-overflow` implementado en los frontales C/C++, pero se implementa analizando rutas interprocedimentales, en lugar de limitarse a analizar sintácticamente el árbol de sintaxis. Sin embargo, el analizador no da prioridad a la detección de tales rutas, por lo que los falsos negativos son más probables que con otras advertencias.

<!-- @opindex Wanalyzer-stale-setjmp-buffer
@opindex Wno-analyzer-stale-setjmp-buffer
-->

### -Wno-analyzer-stale-setjmp-buffer

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-stale-setjmp-buffer` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se llama a `longjmp` para retroceder a un `jmp_buf` relacionado con una llamada a `setjmp` en una función que ya ha retornado.

Cuando se llama a `setjmp` sobre un `jmp_buf` para registrar una ubicación a la que retroceder, registra el marco de pila. El marco de pila deja de ser válido cuando retorna la función que contiene la llamada a `setjmp`. Intentar retroceder a él mediante `longjmp` haría referencia a un marco de pila que ya no existe y probablemente provocaría un fallo (o algo peor).

<!-- @opindex Wanalyzer-tainted-allocation-size
@opindex Wno-analyzer-tainted-allocation-size
-->

### -Wno-analyzer-tainted-allocation-size

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-tainted-allocation-size` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que un valor que podría estar bajo el control de un atacante se utiliza como tamaño de una asignación sin sanearlo, de modo que un atacante podría introducir una asignación excesivamente grande y provocar potencialmente un ataque de denegación de servicio.

Véase [CWE-789: Asignación de memoria con valor de tamaño excesivo](https://cwe.mitre.org/data/definitions/789.html).

<!-- @opindex Wanalyzer-tainted-assertion
@opindex Wno-analyzer-tainted-assertion
-->

### -Wno-analyzer-tainted-assertion

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-tainted-assertion` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que un valor que podría estar bajo el control de un atacante se utiliza como parte de una condición sin sanearlo previamente, y dicha condición protege una llamada a una función marcada con el atributo `noreturn` (como la función `__builtin_unreachable`). Tales funciones normalmente indican una terminación anómala del programa, como los manejadores de fallos de aserción. Por ejemplo:

~~~c
assert (some_tainted_value < SOME_LIMIT);
~~~

En tales casos:

- Cuando está habilitada la comprobación de aserciones: un atacante podría provocar una denegación de servicio introduciendo un fallo de aserción.
- Cuando está deshabilitada la comprobación de aserciones, por ejemplo definiendo `NDEBUG`, un atacante podría introducir datos que subviertan el proceso, puesto que presumiblemente infringen una precondición que el código da por supuesta.

Téngase en cuenta que, cuando está deshabilitada la comprobación de aserciones, normalmente el preprocesador elimina las aserciones antes de que el analizador tenga ocasión de «verlas», por lo que este diagnóstico solo puede generar advertencias en construcciones en las que está habilitada la comprobación de aserciones.

A efectos de esta advertencia, toda función marcada con el atributo `noreturn` se considera un posible manejador de fallos de aserción, incluida `__builtin_unreachable`. Téngase en cuenta que en ocasiones el optimizador elimina estas funciones antes de que el analizador las «véase». Por consiguiente, debe deshabilitarse la optimización al intentar provocar este diagnóstico.

Véase [CWE-617: Aserción alcanzable](https://cwe.mitre.org/data/definitions/617.html).

La advertencia también puede informar de construcciones problemáticas como:

~~~c
switch (some_tainted_value) {
case 0:
  /* [...etc; various valid cases omitted...] */
  break;

default:
  __builtin_unreachable (); /* BUG: attacker can trigger this  */
}
~~~

aunque lo anterior no sea, estrictamente hablando, un fallo de aserción.

<!-- @opindex Wanalyzer-tainted-array-index
@opindex Wno-analyzer-tainted-array-index
-->

### -Wno-analyzer-tainted-array-index

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-tainted-array-index` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que un valor que podría estar bajo el control de un atacante se utiliza como índice de un acceso a un array sin sanearlo, de modo que un atacante podría introducir un acceso fuera de límites.

Véase [CWE-129: Validación incorrecta del índice de un array](https://cwe.mitre.org/data/definitions/129.html).

<!-- @opindex Wanalyzer-tainted-divisor
@opindex Wno-analyzer-tainted-divisor
-->

### -Wno-analyzer-tainted-divisor

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-tainted-divisor` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que un valor que podría estar bajo el control de un atacante se utiliza como divisor en una operación de división o módulo sin sanearlo, de modo que un atacante podría introducir una división por cero.

Véase [CWE-369: División por cero](https://cwe.mitre.org/data/definitions/369.html).

<!-- @opindex Wanalyzer-tainted-offset
@opindex Wno-analyzer-tainted-offset
-->

### -Wno-analyzer-tainted-offset

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-tainted-offset` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que un valor que podría estar bajo el control de un atacante se utiliza como desplazamiento de puntero sin sanearlo, de modo que un atacante podría introducir un acceso fuera de límites.

Véase [CWE-823: Uso de desplazamiento de puntero fuera de rango](https://cwe.mitre.org/data/definitions/823.html).

<!-- @opindex Wanalyzer-tainted-size
@opindex Wno-analyzer-tainted-size
-->

### -Wno-analyzer-tainted-size

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-tainted-size` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que un valor que podría estar bajo el control de un atacante se utiliza como tamaño de una operación como `memset` sin sanearlo, de modo que un atacante podría introducir un acceso fuera de límites.

Véase [CWE-129: Validación incorrecta del índice de un array](https://cwe.mitre.org/data/definitions/129.html).

<!-- @opindex Wanalyzer-throw-of-unexpected-type
@opindex Wno-analyzer-throw-of-unexpected-type
-->

### -Wno-analyzer-throw-of-unexpected-type

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-throw-of-unexpected-type` para deshabilitarla.

Las especificaciones dinámicas de excepciones solo están disponibles en C++14 y versiones anteriores.

Este diagnóstico advierte sobre rutas a través del código en las que se lanza una excepción desde una función con una especificación dinámica de excepciones y la excepción no se ajusta a la especificación.

<!-- @opindex Wanalyzer-undefined-behavior-ptrdiff
@opindex Wno-analyzer-undefined-behavior-ptrdiff
-->

### -Wno-analyzer-undefined-behavior-ptrdiff

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-undefined-behavior-ptrdiff` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se produce una resta de punteros cuyos punteros hacen referencia a fragmentos distintos de memoria. Tal código depende de un comportamiento indefinido, pues la resta de punteros solo está definida para los casos en los que ambos apuntan a elementos del mismo array (o justo después de él).

Véase [CWE-469: Uso de la resta de punteros para determinar el tamaño](https://cwe.mitre.org/data/definitions/469.html).

<!-- @opindex Wanalyzer-undefined-behavior-strtok
@opindex Wno-analyzer-undefined-behavior-strtok
-->

### -Wno-analyzer-undefined-behavior-strtok

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-undefined-behavior-strtok` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se realiza una llamada a `strtok` con comportamiento indefinido.

En concreto, pasar NULL como primer parámetro de la llamada inicial a `strtok` dentro de un proceso tiene comportamiento indefinido.

<!-- @opindex Wanalyzer-unsafe-call-within-signal-handler
@opindex Wno-analyzer-unsafe-call-within-signal-handler
-->

### -Wno-analyzer-unsafe-call-within-signal-handler

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-unsafe-call-within-signal-handler` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se llama, desde un manejador de señales, a una función que se sabe que no es segura respecto a señales asíncronas (como `fprintf`).

Véase [CWE-479: Uso de una función no reentrante en un manejador de señales](https://cwe.mitre.org/data/definitions/479.html).

<!-- @opindex Wanalyzer-use-after-free
@opindex Wno-analyzer-use-after-free
-->

### -Wno-analyzer-use-after-free

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-use-after-free` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se utiliza un puntero después de llamar a un liberador sobre él: ya sea `free` o un liberador referenciado por el atributo `malloc`.

Véase [CWE-416: Uso después de liberar](https://cwe.mitre.org/data/definitions/416.html).

<!-- @opindex Wanalyzer-use-of-pointer-in-stale-stack-frame
@opindex Wno-analyzer-use-of-pointer-in-stale-stack-frame
-->

### -Wno-analyzer-use-of-pointer-in-stale-stack-frame

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-use-of-pointer-in-stale-stack-frame` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se desreferencia un puntero que apunta a una variable en un marco de pila caducado.

<!-- @opindex Wanalyzer-va-arg-type-mismatch
@opindex Wno-analyzer-va-arg-type-mismatch
-->

### -Wno-analyzer-va-arg-type-mismatch

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-va-arg-type-mismatch` para deshabilitarla.

Este diagnóstico advierte sobre rutas interprocedimentales a través del código en las que el analizador detecta un intento de utilizar `va_arg` para extraer un valor pasado a una llamada variádica, pero se utiliza un tipo que no coincide con el de la expresión pasada a la llamada.

Véase [CWE-686: Llamada a función con tipo de argumento incorrecto](https://cwe.mitre.org/data/definitions/686.html).

<!-- @opindex Wanalyzer-va-list-exhausted
@opindex Wno-analyzer-va-list-exhausted
-->

### -Wno-analyzer-va-list-exhausted

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-va-list-exhausted` para deshabilitarla.

Este diagnóstico advierte sobre rutas interprocedimentales a través del código en las que el analizador detecta un intento de utilizar `va_arg` para acceder al siguiente valor pasado a una llamada variádica, pero ya se han consumido todos los valores de `va_list`.

Véase [CWE-685: Llamada a función con número incorrecto de argumentos](https://cwe.mitre.org/data/definitions/685.html).

<!-- @opindex Wanalyzer-va-list-leak
@opindex Wno-analyzer-va-list-leak
-->

### -Wno-analyzer-va-list-leak

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-va-list-leak` para deshabilitarla.

Este diagnóstico advierte sobre rutas interprocedimentales a través del código en las que el analizador detecta que se ha llamado a `va_start` o `va_copy` sobre un `va_list` sin la correspondiente llamada a `va_end`.

<!-- @opindex Wanalyzer-va-list-use-after-va-end
@opindex Wno-analyzer-va-list-use-after-va-end
-->

### -Wno-analyzer-va-list-use-after-va-end

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-va-list-use-after-va-end` para deshabilitarla.

Este diagnóstico advierte sobre rutas interprocedimentales a través del código en las que el analizador detecta un intento de utilizar un `va_list` después de que se haya llamado a `va_end` sobre él.
`va_list`.

<!-- @opindex Wanalyzer-write-to-const
@opindex Wno-analyzer-write-to-const
-->

### -Wno-analyzer-write-to-const

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-write-to-const` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que el analizador detecta un intento de escribir a través de un puntero a un objeto `const`. Sin embargo, el analizador no da prioridad a la detección de tales rutas, por lo que los falsos negativos son más probables que con otras advertencias.

<!-- @opindex Wanalyzer-write-to-string-literal
@opindex Wno-analyzer-write-to-string-literal
-->

### -Wno-analyzer-write-to-string-literal

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-write-to-string-literal` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que el analizador detecta un intento de escribir a través de un puntero a un literal de cadena. Sin embargo, el analizador no da prioridad a la detección de tales rutas, por lo que los falsos negativos son más probables que con otras advertencias.

<!-- @opindex Wanalyzer-use-of-uninitialized-value
@opindex Wno-analyzer-use-of-uninitialized-value
-->

### -Wno-analyzer-use-of-uninitialized-value

Esta advertencia requiere `-fanalyzer`, que la habilita; utilícese `-Wno-analyzer-use-of-uninitialized-value` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se utiliza un valor no inicializado.

Véase [CWE-457: Uso de variable no inicializada](https://cwe.mitre.org/data/definitions/457.html).

<!-- @end table -->

El analizador tiene incorporado en su código conocimiento del comportamiento de las siguientes funciones de gestión de memoria:

- `alloca`
- Las funciones incorporadas `__builtin_alloc`, `__builtin_alloc_with_align`, `__builtin_calloc`, `__builtin_free`, `__builtin_malloc`, `__builtin_memcpy`, `__builtin_memcpy_chk`, `__builtin_memset`, `__builtin_memset_chk`, `__builtin_realloc`, `__builtin_stack_restore` y `__builtin_stack_save`
- `calloc`
- `free`
- `malloc`
- `memset`
- `operator delete`
- `operator delete []`
- `operator new`
- `operator new []`
- `realloc`
- `strdup`
- `strndup`

de las siguientes funciones para trabajar con descriptores de archivo:

- `open`
- `close`
- `creat`
- `dup`, `dup2` y `dup3`
- `isatty`
- `pipe` y `pipe2`
- `read`
- `write`
- `socket`, `bind`, `listen`, `accept` y `connect`

de las siguientes funciones para trabajar con flujos de `<stdio.h>`:

- Las funciones incorporadas `__builtin_fprintf`, `__builtin_fprintf_unlocked`, `__builtin_fputc`, `__builtin_fputc_unlocked`, `__builtin_fputs`, `__builtin_fputs_unlocked`, `__builtin_fwrite`, `__builtin_fwrite_unlocked`, `__builtin_printf`, `__builtin_printf_unlocked`, `__builtin_putc`, `__builtin_putchar`, `__builtin_putchar_unlocked`, `__builtin_putc_unlocked`, `__builtin_puts`, `__builtin_puts_unlocked`, `__builtin_vfprintf` y `__builtin_vprintf`
- `fopen`
- `fclose`
- `ferror`
- `fgets`
- `fgets_unlocked`
- `fileno`
- `fread`
- `getc`
- `getchar`
- `fprintf`
- `printf`
- `fwrite`

y de las siguientes funciones:

- Las funciones incorporadas `__builtin_expect`, `__builtin_expect_with_probability`, `__builtin_strchr`, `__builtin_strcpy`, `__builtin_strcpy_chk`, `__builtin_strlen`, `__builtin_va_copy` y `__builtin_va_start`
- Las extensiones GNU `error` y `error_at_line`
- `getpass`
- `longjmp`
- `putenv`
- `setjmp`
- `siglongjmp`
- `signal`
- `sigsetjmp`
- `strcat`
- `strchr`
- `strlen`

Además, diversas funciones con el prefijo `__analyzer_` tienen un significado especial para el analizador, descrito en el manual GCC Internals. Se utilizan diversos parámetros internos, configurables mediante `--param`, para controlar la exploración; también están documentados en el manual GCC Internals.

Las opciones siguientes controlan el analizador.

<!-- @table @gcctabopt
@opindex fanalyzer-assume-nothrow
@opindex fno-analyzer-assume-nothrow
-->

### -fanalyzer-assume-nothrow

De manera predeterminada, si se habilita `-fexceptions`, el analizador supondrá que una llamada a cualquier función sin el atributo `nothrow` podría lanzar una excepción. Esto puede ayudar a detectar rutas de ejecución en las que se producen fugas porque las excepciones eluden el código de limpieza, pero podría ocasionar falsos positivos cuando se utilizan cabeceras a las que el autor no ha añadido el atributo `nothrow`.

Si se habilita `-fanalyzer-assume-nothrow`, el analizador supondrá que las funciones externas no lanzan excepciones. Esto puede ser útil para reducir el «ruido» del analizador al habilitar `-fexceptions` en código C, pero podría ocultar problemas reales si algo a lo que llama el código C pudiera lanzar una excepción.

<!-- @opindex fanalyzer-call-summaries
@opindex fno-analyzer-call-summaries
-->

### -fanalyzer-call-summaries

Simplifica el análisis interprocedimental calculando el efecto de determinadas llamadas, en lugar de explorar todas las rutas a través de la función desde el lugar de llamada hasta cada retorno posible.

Si se habilita, los resúmenes de llamadas solo se utilizan para funciones que tienen más de un lugar de llamada y que son suficientemente complicadas.

<!-- @opindex fanalyzer-checker
-->

### -fanalyzer-checker=name

Restringe el analizador a ejecutar únicamente el comprobador indicado por su nombre y lo habilita.

<!-- @opindex fanalyzer-debug-text-art
@opindex fno-analyzer-debug-text-art
-->

### -fanalyzer-debug-text-art-headings

Esta opción está destinada a desarrolladores del analizador. Si se habilita, el analizador añadirá anotaciones adicionales a los diagramas que genere.

<!-- @opindex fanalyzer-feasibility
@opindex fno-analyzer-feasibility
-->

### -fno-analyzer-feasibility

Esta opción está destinada a desarrolladores del analizador.

De manera predeterminada, el analizador verifica que existe una ruta de flujo de control factible para cada diagnóstico que emite: que las condiciones que se cumplen no son mutuamente excluyentes. Se rechazan los diagnósticos para los que no se encuentra ninguna ruta factible. Este filtrado puede suprimirse mediante `-fno-analyzer-feasibility`, para depurar problemas en este código.

<!-- @opindex fanalyzer-fine-grained
@opindex fno-analyzer-fine-grained
-->

### -fanalyzer-fine-grained

No hace nada. Se conserva por compatibilidad con versiones anteriores.

<!-- @opindex fanalyzer-show-duplicate-count
@opindex fno-analyzer-show-duplicate-count
-->

### -fanalyzer-show-duplicate-count

Esta opción está destinada a desarrolladores del analizador: si se ha detectado que varios diagnósticos son duplicados entre sí, emite una nota al comunicar el mejor diagnóstico, indicando el número de diagnósticos adicionales suprimidos por la lógica de eliminación de duplicados.

<!-- @opindex fanalyzer-show-events-in-system-headers
@opindex fno-analyzer-show-events-in-system-headers
-->

### -fanalyzer-show-events-in-system-headers

De manera predeterminada, el analizador emite rutas de diagnóstico simplificadas ocultando los eventos situados íntegramente dentro de una cabecera del sistema. Con `-fanalyzer-show-events-in-system-headers` ya no se suprimen tales eventos.

<!-- @opindex fanalyzer-simplify-supergraph
@opindex fno-analyzer-simplify-supergraph
-->

### -fno-analyzer-simplify-supergraph

Esta opción está destinada a desarrolladores del analizador.

De manera predeterminada, el analizador realiza diversas simplificaciones del supergrafo del programa antes de analizarlo. Con `-fno-analyzer-simplify-supergraph` puede suprimirse esta simplificación, para depurar problemas relacionados con ella.

<!-- @opindex fanalyzer-state-merge
@opindex fno-analyzer-state-merge
-->

### -fno-analyzer-state-merge

Esta opción está destinada a desarrolladores del analizador.

De manera predeterminada, el analizador intenta simplificar el análisis fusionando estados suficientemente similares en cada punto del programa mientras construye su «grafo expandido». Con `-fno-analyzer-state-merge` puede suprimirse esta fusión, para depurar problemas de gestión de estados.

<!-- @opindex fanalyzer-state-purge
@opindex fno-analyzer-state-purge
-->

### -fno-analyzer-state-purge

Esta opción está destinada a desarrolladores del analizador.

De manera predeterminada, el analizador intenta simplificar el análisis eliminando aspectos del estado en un punto del programa que parecen haber dejado de ser pertinentes; por ejemplo, los valores de variables locales a los que no se accede más adelante en la función y que no son pertinentes para el análisis de fugas.

Con `-fno-analyzer-state-purge` puede suprimirse esta eliminación de estado, para depurar problemas de gestión de estados.

<!-- @opindex fanalyzer-suppress-followups
@opindex fno-analyzer-suppress-followups
-->

### -fno-analyzer-suppress-followups

Esta opción está destinada a desarrolladores del analizador.

De manera predeterminada, el analizador dejará de explorar una ruta de ejecución tras encontrar determinados diagnósticos, para evitar emitir potencialmente una cascada de diagnósticos posteriores.

Los diagnósticos que ponen fin al análisis a lo largo de una ruta son:

- `-Wanalyzer-null-argument`
- `-Wanalyzer-null-dereference`
- `-Wanalyzer-use-after-free`
- `-Wanalyzer-use-of-pointer-in-stale-stack-frame`
- `-Wanalyzer-use-of-uninitialized-value`

Con `-fno-analyzer-suppress-followups` el analizador seguirá explorando tales rutas incluso después de esos diagnósticos, lo que puede resultar útil para depurar problemas del analizador o para micropruebas de rendimiento destinadas a detectar comportamiento indefinido.

<!-- @opindex fanalyzer-transitivity
@opindex fno-analyzer-transitivity
-->

### -fanalyzer-transitivity

Esta opción habilita la transitividad de las restricciones dentro del analizador.

<!-- @opindex fanalyzer-undo-inlining
@opindex fno-analyzer-undo-inlining
-->

### -fno-analyzer-undo-inlining

Esta opción está destinada a desarrolladores del analizador.

`-fanalyzer` se ejecuta relativamente tarde en comparación con otras herramientas de análisis de código y ya se han aplicado algunas optimizaciones al código. En particular, puede haberse producido expansión en línea de funciones, haciendo que las rutas de ejecución interprocedimentales emitidas por el analizador contengan marcos de función que no corresponden a los del código fuente original.

De manera predeterminada, el analizador intenta reconstruir los marcos de función originales y emitir eventos que muestran las llamadas expandidas en línea.

Con `-fno-analyzer-undo-inlining` puede deshabilitarse este intento de reconstruir la información de los marcos originales, lo que puede ayudar al depurar problemas del analizador.

<!-- @opindex fanalyzer-verbose-edges
@opindex fno-analyzer-verbose-edges
-->

### -fanalyzer-verbose-edges

Esta opción está destinada a desarrolladores del analizador. Habilita detalles más prolijos y de menor nivel en las descripciones del flujo de control dentro de las rutas de diagnóstico.

<!-- @opindex fanalyzer-verbose-state-changes
@opindex fno-analyzer-verbose-state-changes
-->

### -fanalyzer-verbose-state-changes

Esta opción está destinada a desarrolladores del analizador. Habilita detalles más prolijos y de menor nivel en las descripciones de eventos relacionados con máquinas de estados dentro de las rutas de diagnóstico.

<!-- @opindex fanalyzer-verbosity
-->

### -fanalyzer-verbosity=level

Esta opción controla la complejidad de las rutas de flujo de control que se emiten para los diagnósticos del analizador.

El *nivel* puede ser uno de los siguientes:

#### 0

En este nivel se muestran los eventos de llamada y retorno interprocedimentales, junto con los eventos de cambio de estado más pertinentes para un diagnóstico. Por ejemplo, para un diagnóstico de doble `free` se mostrarán ambas llamadas a `free`.

#### 1

Como en el nivel anterior, pero se muestran también los eventos de entrada a cada función.

#### 2

Como en el nivel anterior, pero se muestran también los eventos relativos al flujo de control que son significativos para desencadenar el problema (por ejemplo, «se tomó la ruta verdadera» en una condición).

Este nivel es el predeterminado.

#### 3

Como en el nivel anterior, pero se muestran todos los eventos de flujo de control, no solo los significativos.

#### 4

Este nivel está destinado a desarrolladores del analizador; añade diversos otros eventos destinados a depurarlo.

<!-- @opindex fdump-analyzer
-->

### -fdump-analyzer

Vuelca detalles internos sobre lo que está haciendo el analizador en `file.analyzer.txt`. `-fdump-analyzer-stderr` tiene prioridad sobre esta opción.

<!-- @opindex fdump-analyzer-stderr
-->

### -fdump-analyzer-stderr

Vuelca detalles internos sobre lo que está haciendo el analizador en stderr. Esta opción tiene prioridad sobre `-fdump-analyzer`.

<!-- @opindex fdump-analyzer-callgraph
-->

### -fdump-analyzer-callgraph

Vuelca una representación del grafo de llamadas adecuada para visualizarla con GraphViz en `file.callgraph.dot`.

<!-- @opindex fdump-analyzer-exploded-graph
-->

### -fdump-analyzer-exploded-graph

Vuelca una representación del «grafo expandido» adecuada para visualizarla con GraphViz en `file.eg.dot`. Los nodos se codifican por colores según los estados de las máquinas de estados para resaltar los cambios de estado.

<!-- @opindex fdump-analyzer-exploded-nodes
-->

### -fdump-analyzer-exploded-nodes

Emite diagnósticos que muestran dónde se encuentran los nodos del «grafo expandido» en relación con el código fuente del programa.

<!-- @opindex fdump-analyzer-exploded-nodes-2
-->

### -fdump-analyzer-exploded-nodes-2

Vuelca una representación textual del «grafo expandido» en `file.eg.txt`.

<!-- @opindex fdump-analyzer-exploded-nodes-3
-->

### -fdump-analyzer-exploded-nodes-3

Vuelca una representación textual del «grafo expandido» en un archivo de volcado por nodo, en `file.eg-id.txt`. Normalmente se genera una gran cantidad de archivos de volcado.

<!-- @opindex fdump-analyzer-exploded-paths
-->

### -fdump-analyzer-exploded-paths

Vuelca una representación textual de la «ruta expandida» de cada diagnóstico en `file.idx.kind.epath.txt`.

<!-- @opindex fdump-analyzer-feasibility
-->

### -fdump-analyzer-feasibility

Vuelca detalles internos sobre la búsqueda de rutas factibles por el analizador. Los detalles se escriben en un formato adecuado para visualizarlos con GraphViz, en nombres de archivo de la forma `file.*.fg.dot`, `file.*.tg.dot` y `file.*.fpath.txt`.

<!-- @opindex fdump-analyzer-infinite-loop
-->

### -fdump-analyzer-infinite-loop

Vuelca detalles internos sobre la búsqueda de bucles infinitos por el analizador. Los detalles se escriben en un formato adecuado para visualizarlos con GraphViz, en nombres de archivo de la forma `file.*.infinite-loop.dot`.

<!-- @opindex fdump-analyzer-json
-->

### -fdump-analyzer-json

Vuelca una representación JSON comprimida de los componentes internos del analizador en `file.analyzer.json.gz`. El formato exacto está sujeto a cambios.

<!-- @opindex fdump-analyzer-state-purge -->

### -fdump-analyzer-state-purge

Al igual que `-fdump-analyzer-supergraph`, vuelca una representación del «supergrafo» adecuada para visualizarla con GraphViz, pero anota el grafo con información sobre qué estado se purgará en cada nodo. El grafo se escribe en `file.state-purge.dot`.

<!-- @opindex fdump-analyzer-supergraph -->

### -fdump-analyzer-supergraph

Vuelca representaciones del «supergrafo» adecuadas para visualizarlas con GraphViz en `file.supergraph.index.kind.dot`. Estas muestran todos los grafos de flujo de control del programa en diversas etapas del análisis. El conjunto exacto de volcados y lo que muestran está sujeto a cambios.

<!-- @opindex fdump-analyzer-untracked -->

### -fdump-analyzer-untracked

Emite advertencias personalizadas con detalles internos destinados a los desarrolladores del analizador.

<!-- @end table -->

---

**Nota editorial:** se conserva la lista de opciones y los marcadores de índice de Texinfo; los bloques 0043–0048 completan la sección según la cola, incluido el cierre de la tabla. El bloque 0048 aportado coincide por SHA de blob con la rama de exportación (`51a40f1ea816d53f6cec3e6b4bcb17cdfd2829f1`). Se conservan las grafías de las funciones incorporadas del original (incluidas __builtin_alloc y __builtin_alloc_with_align), la repetición final de va_list y la advertencia sobre strtok tal como figura en la fuente; pendientes de cotejo editorial. Los archivos 0044–0047 aportados coinciden por SHA de blob con la rama de exportación. Los ejemplos se han trasladado con sus comentarios originales y escapes Texinfo decodificados. Se ha traducido «sound» por «sólido» en el sentido técnico del análisis estático. El fragmento se ha recuperado directamente de la rama de exportación, blob `1e4d658a7e4116a5592187c82b3a4a4263c6c08d`. No se han ejecutado ejemplos, reconstruido los índices generales ni realizado el cotejo completo con el HTML oficial.

**Continuación:** [3.11 — Opciones para depurar programas](03-11-depuracion.md), bloques 0049–0051.

[Anterior: 3.9](03-09-advertencias.md) · [Índice](README.md) · [Siguiente: 3.11](03-11-depuracion.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
