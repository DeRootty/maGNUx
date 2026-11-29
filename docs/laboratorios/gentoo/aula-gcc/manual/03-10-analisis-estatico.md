# 3.10. Opciones que controlan el análisis estático

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial, bloque 0043; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [gcc/doc/invoke.texi, líneas 11529–11772](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L11529-L11772) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.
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

Esta advertencia requiere `-fanalyzer`, que la habilita; para deshabilitarla, utilice `-Wno-analyzer-allocation-size`.

Este diagnóstico advierte sobre rutas a través del código en las que se asigna a un puntero a un búfer la dirección de un búfer cuyo tamaño no es múltiplo de `sizeof (*pointer)`.

Véase [CWE-131: Cálculo incorrecto del tamaño del búfer](https://cwe.mitre.org/data/definitions/131.html).

<!-- @opindex Wanalyzer-deref-before-check
@opindex Wno-analyzer-deref-before-check
-->

### -Wno-analyzer-deref-before-check

Esta advertencia requiere `-fanalyzer`, que la habilita; utilice `-Wno-analyzer-deref-before-check` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se comprueba si un puntero es `NULL` *después* de haberlo desreferenciado, lo que sugiere que el puntero podría haber sido NULL. Tales casos sugieren que la comprobación de NULL es redundante o que debe trasladarse a un punto anterior a la desreferenciación del puntero.

Este diagnóstico también considera que los valores pasados a un argumento de función marcado con `__attribute__((nonnull))` deben ser distintos de NULL y, por tanto, emitirá una advertencia si se comprueba si dichos valores son `NULL` después de retornar de tal llamada a función.

Es poco probable que se emita este diagnóstico cuando está habilitado cualquier nivel de optimización, ya que la lógica de optimización de GCC normalmente considerará redundantes tales comprobaciones de NULL y las eliminará mediante optimización antes de que el analizador las «vea». Por consiguiente, debe deshabilitarse la optimización al intentar provocar este diagnóstico.

<!-- @opindex Wanalyzer-double-fclose
@opindex Wno-analyzer-double-fclose
-->

### -Wno-analyzer-double-fclose

Esta advertencia requiere `-fanalyzer`, que la habilita; utilice `-Wno-analyzer-double-fclose` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se puede llamar a `fclose` más de una vez sobre un mismo `FILE *`.

Véase [CWE-1341: Liberaciones múltiples del mismo recurso o identificador](https://cwe.mitre.org/data/definitions/1341.html).

<!-- @opindex Wanalyzer-double-free
@opindex Wno-analyzer-double-free
-->

### -Wno-analyzer-double-free

Esta advertencia requiere `-fanalyzer`, que la habilita; utilice `-Wno-analyzer-double-free` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se puede llamar más de una vez a una función de liberación sobre un mismo puntero, ya sea `free` o una función de liberación referenciada por el atributo `malloc`.

Véase [CWE-415: Doble liberación](https://cwe.mitre.org/data/definitions/415.html).

<!-- @opindex Wanalyzer-exposure-through-output-file
@opindex Wno-analyzer-exposure-through-output-file
-->

### -Wno-analyzer-exposure-through-output-file

Esta advertencia requiere `-fanalyzer`, que la habilita; utilice `-Wno-analyzer-exposure-through-output-file` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se escribe un valor sensible desde el punto de vista de la seguridad en un archivo de salida (por ejemplo, al escribir una contraseña en un archivo de registro).

Véase [CWE-532: Exposición de información a través de archivos de registro](https://cwe.mitre.org/data/definitions/532.html).

<!-- @opindex Wanalyzer-exposure-through-uninit-copy
@opindex Wno-analyzer-exposure-through-uninit-copy
-->

### -Wanalyzer-exposure-through-uninit-copy

Esta advertencia requiere tanto `-fanalyzer` como el uso de un complemento para especificar una función que realiza copias a través de una «frontera de confianza». Utilice `-Wno-analyzer-exposure-through-uninit-copy` para deshabilitarla.

Este diagnóstico advierte sobre «fugas de información»: rutas a través del código en las que se copian valores no inicializados a través de una frontera de seguridad (como el código de un kernel de sistema operativo que copia al espacio de usuario una estructura de la pila parcialmente inicializada).

Véase [CWE-200: Exposición de información sensible a un actor no autorizado](https://cwe.mitre.org/data/definitions/200.html).

<!-- @opindex Wanalyzer-fd-access-mode-mismatch
@opindex Wno-analyzer-fd-access-mode-mismatch
-->

### -Wno-analyzer-fd-access-mode-mismatch

Esta advertencia requiere `-fanalyzer`, que la habilita; utilice `-Wno-analyzer-fd-access-mode-mismatch` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se intenta un `read` sobre un descriptor de archivo de solo escritura, o viceversa.

Este diagnóstico también advierte sobre rutas de código en las que se llama a una función con el atributo `fd_arg_read (N)` con un descriptor de archivo abierto con `O_WRONLY` en el argumento referenciado `N`, o a una función con el atributo `fd_arg_write (N)` con un descriptor de archivo abierto con `O_RDONLY` en el argumento referenciado *N*.

<!-- @opindex Wanalyzer-fd-double-close
@opindex Wno-analyzer-fd-double-close
-->

### -Wno-analyzer-fd-double-close

Esta advertencia requiere `-fanalyzer`, que la habilita; utilice `-Wno-analyzer-fd-double-close` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que un descriptor de archivo puede cerrarse más de una vez.

Véase [CWE-1341: Liberaciones múltiples del mismo recurso o identificador](https://cwe.mitre.org/data/definitions/1341.html).

<!-- @opindex Wanalyzer-fd-leak
@opindex Wno-analyzer-fd-leak
-->

### -Wno-analyzer-fd-leak

Esta advertencia requiere `-fanalyzer`, que la habilita; utilice `-Wno-analyzer-fd-leak` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se produce una fuga de un descriptor de archivo abierto.

Véase [CWE-775: Falta de liberación del descriptor de archivo o identificador tras su vida útil efectiva](https://cwe.mitre.org/data/definitions/775.html).

<!-- @opindex Wanalyzer-fd-phase-mismatch
@opindex Wno-analyzer-fd-phase-mismatch
-->

### -Wno-analyzer-fd-phase-mismatch

Esta advertencia requiere `-fanalyzer`, que la habilita; utilice `-Wno-analyzer-fd-phase-mismatch` para deshabilitarla.

Este diagnóstico advierte sobre rutas a través del código en las que se intenta una operación en una fase incorrecta del ciclo de vida de un descriptor de archivo. Por ejemplo, advertirá sobre los intentos de llamar a `accept` en un socket de flujo sobre el que todavía no se ha llamado satisfactoriamente a `listen`.

Véase [CWE-666: Operación sobre un recurso en una fase incorrecta de su ciclo de vida](https://cwe.mitre.org/data/definitions/666.html).

<!-- @opindex Wanalyzer-fd-type-mismatch
@opindex Wno-analyzer-fd-type-mismatch
-->

---

**Nota editorial:** se conserva la lista de opciones y los marcadores de índice de Texinfo; el bloque finaliza con los dos marcadores de la próxima entrada, cuyo texto empieza en 0044. Se ha traducido «sound» por «sólido» en el sentido técnico del análisis estático. El fragmento se ha recuperado directamente de la rama de exportación, blob `1e4d658a7e4116a5592187c82b3a4a4263c6c08d`. No se han ejecutado ejemplos, reconstruido los índices generales ni realizado el cotejo completo con el HTML oficial.

**Punto de continuación:** bloque `0044-03-10-invoke.texi`, líneas 11773–12009; entrada `-Wno-analyzer-fd-type-mismatch`.

[Anterior: 3.9](03-09-advertencias.md) · [Índice](README.md)
