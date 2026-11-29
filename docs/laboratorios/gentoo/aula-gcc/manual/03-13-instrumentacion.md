# 3.13. Opciones de instrumentación de programas

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial, bloques 0067–0070; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [gcc/doc/invoke.texi, líneas 16819–17723](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L16819-L17723) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!--
@node Instrumentation Options
@cindex instrumentation options
@cindex program instrumentation options
@cindex run-time error checking options
@cindex profiling options
@cindex options, program instrumentation
@cindex options, run-time error checking
@cindex options, profiling
-->

GCC admite diversas opciones de línea de órdenes que controlan la adición de instrumentación en tiempo de ejecución al código que normalmente genera. Por ejemplo, una finalidad de la instrumentación es recopilar estadísticas de perfiles para localizar puntos calientes del programa, realizar análisis de cobertura de código u optimizaciones guiadas por perfiles. Otra clase de instrumentación de programas añade comprobaciones en tiempo de ejecución para detectar errores de programación como desreferenciaciones de punteros inválidos o accesos a arrays fuera de límites, así como ataques deliberadamente hostiles, como la corrupción de pila o el secuestro de tablas de funciones virtuales de C++. También existe un punto de enganche general que puede utilizarse para implementar otras formas de trazado o instrumentación a nivel de función con fines de depuración o análisis del programa.

<!--
@table @gcctabopt
@cindex @command{prof}
@cindex @command{gprof}
@opindex p
@opindex profile
@opindex fprofile
@opindex fno-profile
@opindex pg
-->

### -p / --profile / -fprofile / -pg

Genera código adicional para escribir información de perfiles adecuada para el programa de análisis `prof` (para `-p`, `--profile` y `-fprofile`) o `gprof` (para `-pg`). Debe utilizar esta opción al compilar los archivos fuente sobre los que desea obtener datos y también al enlazar.

Puede utilizar el atributo de función `no_instrument_function` para suprimir la generación de perfiles de funciones individuales al compilar con estas opciones. Véase «Atributos comunes».

<!--
@opindex fprofile-arcs
@opindex fno-profile-arcs
-->

### -fprofile-arcs

Añade código para instrumentar los *arcos* del flujo del programa. Durante la ejecución, el programa registra cuántas veces se ejecuta cada salto condicional y llamada y cuántas veces se toma el salto o retorna la llamada. En objetivos que admiten constructores con prioridad, la generación de perfiles maneja correctamente constructores, destructores y constructores (y destructores) de C++ de clases utilizadas como tipo de una variable global.

Cuando el programa compilado termina, guarda estos datos en un archivo llamado `auxname.gcda` por cada archivo fuente. Los datos pueden utilizarse para optimizaciones dirigidas por perfiles (`-fbranch-probabilities`) o para análisis de cobertura de pruebas (`-ftest-coverage`). El *auxname* de cada archivo objeto se genera a partir del nombre del archivo de salida, si se especifica explícitamente y no es el ejecutable final; en caso contrario, es el nombre base del archivo fuente. En ambos casos se elimina cualquier sufijo (por ejemplo, `foo.gcda` para el archivo de entrada `dir/foo.c`, o `dir/foo.gcda` para una salida especificada como `-o dir/foo.o`).

Téngase en cuenta que si una línea de órdenes enlaza directamente archivos fuente, los correspondientes archivos `.gcda` tendrán como prefijo el nombre sin sufijo del archivo de salida. Por ejemplo, `gcc a.c b.c -o binary` generaría los archivos `binary-a.gcda` y `binary-b.gcda`.

### -fcondition-coverage

Añade código para instrumentar las condiciones del programa. Durante la ejecución, el programa registra qué términos de una condición contribuyen a una decisión, lo que puede utilizarse para verificar que todos los términos de una función booleana se prueban y tienen un efecto independiente sobre el resultado de una decisión. El resultado puede leerse con `gcov --conditions`.

<!--
@opindex fcondition-coverage
@opindex fno-condition-coverage
-->

### -fpath-coverage

Añade código para realizar un seguimiento de las rutas tomadas. Durante la ejecución, el programa registra las rutas primas tomadas. El número de rutas crece muy rápidamente con la complejidad y, para evitar que se disparen los tiempos de compilación, GCC abandona la instrumentación si el número aproximado de rutas supera el límite controlado por `-fpath-coverage-limit`. El resultado puede leerse con `gcov --prime-paths --prime-paths-lines --prime-paths-source`; véase «Ejemplo de rutas primas de gcov».

<!--
@opindex fpath-coverage
@opindex fno-path-coverage
-->

### -fpath-coverage-limit=limit

Umbral a partir del cual `-fpath-coverage` abandona la instrumentación de una función. Este límite es aproximado y conservador, ya que GCC utiliza una heurística pesimista que sobreestima ligeramente el número acumulado de rutas y abandona si se alcanza el umbral antes de encontrar todas las rutas. Esta opción no está destinada a controlar con granularidad fina qué funciones instrumentar, sino a limitar el efecto de la explosión de rutas y mantener tiempos de compilación razonables. El valor predeterminado es 250000.

Véase «Generación de perfiles cruzada» (Cross-profiling).

<!--
@opindex fpath-coverage-limit
@cindex @command{gcov}
@opindex coverage
-->

### --coverage / -coverage

Esta opción se utiliza para compilar y enlazar código instrumentado para análisis de cobertura. Las opciones `-coverage` y `--coverage` son equivalentes; ambas son un sinónimo de `-fprofile-arcs` `-ftest-coverage` (al compilar) y `-lgcov` (al enlazar). Véase la documentación de esas opciones para más detalles.

- Compile los archivos fuente con `-fprofile-arcs` más las opciones de optimización y generación de código. Para análisis de cobertura de pruebas, utilice además `-ftest-coverage`. No necesita generar perfiles de todos los archivos fuente de un programa.
- Compile adicionalmente los archivos fuente con `-fprofile-abs-path` para crear nombres de ruta absolutos en los archivos `.gcno`. Esto permite a `gcov` encontrar las fuentes correctas en proyectos cuyas compilaciones se realizan con distintos directorios de trabajo.
- Enlace sus archivos objeto con `-lgcov` o `-fprofile-arcs` (la segunda implica la primera).
- Ejecute el programa con una carga de trabajo representativa para generar la información de perfiles de arcos. Esto puede repetirse cualquier número de veces. Puede ejecutar instancias concurrentes de su programa y, siempre que el sistema de archivos admita bloqueos, los archivos de datos se actualizarán correctamente. A menos que esté en vigor una opción de dialecto ISO C estricto, se detectan las llamadas a `fork` y se manejan correctamente sin contar dos veces. Además, un archivo objeto puede recompilarse múltiples veces y el archivo `.gcda` correspondiente se fusiona mientras el archivo fuente y las opciones del compilador no cambien.
- Para optimizaciones dirigidas por perfiles, compile de nuevo los archivos fuente con las mismas opciones de optimización y generación de código más `-fbranch-probabilities` (véase la sección 3.12).
- Para análisis de cobertura de pruebas, utilice `gcov` para producir información legible por personas a partir de los archivos `.gcno` y `.gcda`. Consulte la documentación de `gcov` para más información.

Con `-fprofile-arcs`, para cada función de su programa GCC crea un grafo de flujo del programa y encuentra un árbol de expansión del grafo. Solo es necesario instrumentar los arcos que no están en el árbol de expansión: el compilador añade código para contar el número de veces que se ejecutan estos arcos. Cuando un arco es la única salida o la única entrada de un bloque, el código de instrumentación puede añadirse al bloque; en caso contrario, debe crearse un nuevo bloque básico para contenerlo.

Con `-fcondition-coverage`, para cada condición de su programa GCC crea un conjunto de bits y registra los valores booleanos ejercitados que tienen un efecto independiente sobre el resultado de esa expresión.

Con `-fpath-coverage`, GCC encuentra y enumera y registra las rutas primas tomadas de cada función, a menos que el número de rutas vaya a superar el límite controlado por `-fpath-coverage-limit`. Si se supera el límite, la función no se instrumenta, como si no se hubiera utilizado `-fpath-coverage`. Una ruta prima es la secuencia más larga de bloques únicos, excepto posiblemente el primero y el último, que no es una subruta de ninguna otra ruta.

<!--
@opindex ftest-coverage
@opindex fno-test-coverage
-->

### -ftest-coverage

Produce un archivo de notas que la utilidad de cobertura de código `gcov` (véase «gcov: un programa de cobertura de pruebas») puede utilizar para mostrar la cobertura del programa. El archivo de notas de cada archivo fuente se llama `auxname.gcno`. Consulte la opción `-fprofile-arcs` anterior para una descripción de *auxname* y las instrucciones sobre cómo generar datos de cobertura de pruebas. Los datos de cobertura se corresponden más estrechamente con los archivos fuente si no se optimiza.

<!--
@opindex fprofile-abs-path
@opindex fno-profile-abs-path
-->

### -fprofile-abs-path

Convierte automáticamente los nombres relativos de archivos fuente en nombres de ruta absolutos en los archivos `.gcno`. Esto permite a `gcov` encontrar las fuentes correctas en proyectos cuyas compilaciones se realizan con distintos directorios de trabajo.

<!--
@opindex fprofile-dir
-->

### -fprofile-dir=path

Establece en *path* el directorio en el que buscar los archivos de datos de perfiles. Esta opción solo afecta a los datos de perfiles generados por `-fprofile-generate`, `-ftest-coverage`, `-fprofile-arcs` y utilizados por `-fprofile-use` y `-fbranch-probabilities` y sus opciones relacionadas. Pueden utilizarse rutas absolutas y relativas. De manera predeterminada, GCC utiliza el directorio actual como *path*, por lo que el archivo de datos de perfiles aparece en el mismo directorio que el archivo objeto. Para evitar colisiones de nombres de archivo, si el nombre del archivo objeto no es una ruta absoluta, transformamos la ruta absoluta del archivo `sourcename.gcda` y la utilizamos como nombre de un archivo `.gcda`. Véanse los detalles de la denominación de archivos en `-fprofile-arcs`. Véase la opción similar `-fprofile-note`.

Cuando se ejecuta un ejecutable en un entorno masivamente paralelo, se recomienda guardar los perfiles en directorios distintos. Esto puede hacerse con variables en *path* que se exportan durante la ejecución:

<!--
@table @gcctabopt
-->

#### %p

ID del proceso.

#### %q{VAR}

Valor de la variable de entorno *VAR*.

<!--
@end table
@opindex fprofile-generate
@opindex fno-profile-generate
-->

### -fprofile-generate / -fprofile-generate=path

Habilita las opciones utilizadas habitualmente para instrumentar una aplicación con el fin de producir un perfil útil para la recompilación posterior con optimización basada en realimentación de perfiles. Debe utilizar `-fprofile-generate` tanto al compilar como al enlazar su programa.

Se habilitan las siguientes opciones: `-fprofile-arcs`, `-fprofile-values`, `-finline-functions` y `-fipa-bit-cp`.

Si se especifica *path*, GCC busca en *path* los archivos de datos de realimentación de perfiles. Véase `-fprofile-dir`.

Para optimizar el programa basándose en la información de perfiles recopilada, utilice `-fprofile-use`. Véase la sección 3.12 para más información.

<!--
@opindex fprofile-info-section
-->

### -fprofile-info-section / -fprofile-info-section=name

Registra la información de perfiles en la sección especificada en lugar de utilizar un constructor/destructor. El nombre de la sección es *name* si se especifica; en caso contrario, el nombre predeterminado es `.gcov_info`. Se coloca un puntero a la información de perfiles generada por `-fprofile-arcs` en la sección especificada para cada unidad de traducción. Esta opción deshabilita el registro de información de perfiles mediante un constructor y deshabilita su procesamiento mediante un destructor. Esta opción no está destinada a utilizarse en entornos hospedados como GNU/Linux. Está orientada a entornos autónomos (freestanding, por ejemplo, sistemas embebidos) con recursos limitados que no admiten constructores/destructores ni la E/S de archivos de la biblioteca C.

El enlazador podría recopilar las secciones de entrada en un bloque de memoria continuo y definir símbolos de inicio y fin. A continuación se muestra un ejemplo de script del enlazador GNU que define una sección de salida del enlazador:

~~~ld
  .gcov_info      :
  {
    PROVIDE (__gcov_info_start = .);
    KEEP (*(.gcov_info))
    PROVIDE (__gcov_info_end = .);
  }
~~~

El programa podría volcar la información de perfiles registrada en este conjunto del enlazador, por ejemplo, de la siguiente manera:

~~~c
#include <gcov.h>
#include <stdio.h>
#include <stdlib.h>

extern const struct gcov_info *const __gcov_info_start[];
extern const struct gcov_info *const __gcov_info_end[];

static void
dump (const void *d, unsigned n, void *arg)
{
  const unsigned char *c = d;

  for (unsigned i = 0; i < n; ++i)
    printf ("%02x", c[i]);
}

static void
filename (const char *f, void *arg)
{
  __gcov_filename_to_gcfn (f, dump, arg );
}

static void *
allocate (unsigned length, void *arg)
{
  return malloc (length);
}

static void
dump_gcov_info (void)
{
  const struct gcov_info *const *info = __gcov_info_start;
  const struct gcov_info *const *end = __gcov_info_end;

  /* Obfuscate variable to prevent compiler optimizations.  */
  __asm__ ("" : "+r" (info));

  while (info != end)
  {
    void *arg = NULL;
    __gcov_info_to_gcda (*info, filename, dump, allocate, arg);
    putchar ('\n');
    ++info;
  }
}

int
main (void)
{
  dump_gcov_info ();
  return 0;
}
~~~

La suborden `merge-stream` de `gcov-tool` puede utilizarse para deserializar el flujo de datos generado por las funciones `__gcov_filename_to_gcfn` y `__gcov_info_to_gcda` y fusionar la información de perfiles en archivos `.gcda` del sistema de archivos del anfitrión.

<!--
@opindex fprofile-note
-->

### -fprofile-note=path

Si se especifica *path*, GCC guarda el archivo `.gcno` en la ubicación *path*. Si combina la opción con múltiples archivos fuente, el archivo `.gcno` se sobrescribirá.

<!--
@opindex fprofile-prefix-path
-->

### -fprofile-prefix-path=path

Esta opción puede utilizarse en combinación con `profile-generate=`*profile_dir* y `profile-use=`*profile_dir* para informar a GCC de dónde está el directorio base del árbol fuente construido. De manera predeterminada, *profile_dir* contendrá archivos con rutas absolutas transformadas de todos los archivos objeto del proyecto construido. Esto no es deseable cuando el directorio utilizado para construir el binario instrumentado difiere del directorio utilizado para construir el binario optimizado con realimentación de perfiles, porque los datos de perfiles no se encontrarán durante la construcción optimizada. En tales configuraciones puede utilizarse `-fprofile-prefix-path=`*path*, con *path* apuntando al directorio base de la construcción, para eliminar la parte irrelevante de la ruta y mantener todos los nombres de archivo relativos al directorio principal de construcción.

<!--
@opindex fprofile-prefix-map
-->

### -fprofile-prefix-map=old=new

Al compilar archivos que residen en el directorio *old*, registra información de perfiles (con `--coverage`) que los describe como si residieran en el directorio *new*. Véanse también `-ffile-prefix-map` y `-fcanon-prefix-map`.

<!--
@opindex fprofile-update
-->

### -fprofile-update=method

Modifica el método de actualización de una aplicación instrumentada para optimización basada en realimentación de perfiles. El argumento *method* debe ser uno de `single`, `atomic` o `prefer-atomic`. El primero es útil para aplicaciones monohilo, mientras que el segundo evita la corrupción del perfil emitiendo código seguro para hilos.

**Advertencia:** cuando una aplicación no espera correctamente a todos los hilos mediante join (o crea un hilo separado, detached), un archivo de perfiles todavía puede corromperse.

`prefer-atomic` se transformaría en `atomic`, cuando el objetivo lo admita, o en `single` en caso contrario. El controlador de GCC selecciona automáticamente `prefer-atomic` cuando `-pthread` está presente en la línea de órdenes; en caso contrario, el método predeterminado es `single`.

Si se selecciona `atomic`, la información de perfiles se actualiza mediante operaciones atómicas en la medida de lo posible. Idealmente se actualiza mediante operaciones atómicas en hardware. Si la plataforma objetivo no admite las operaciones atómicas requeridas en hardware, pero está disponible `libatomic`, la información de perfiles se actualiza mediante llamadas a `libatomic`. Si la plataforma objetivo no admite las operaciones atómicas necesarias en hardware ni `libatomic`, la información de perfiles no se actualiza atómicamente y se emite una advertencia. En este caso, la información obtenida puede estar corrupta para aplicaciones multihilo.

Por razones de rendimiento, si se utilizan contadores de 64 bits para la información de perfiles y la plataforma objetivo solo admite operaciones atómicas de 32 bits en hardware, las actualizaciones de perfiles críticas para el rendimiento se realizan mediante dos operaciones atómicas de 32 bits por cada actualización de contador. Si una señal interrumpe estas dos operaciones que actualizan un contador, la información de perfiles puede quedar en un estado incoherente.

<!--
@opindex fprofile-filter-files
-->

### -fprofile-filter-files=regex

Instrumenta únicamente las funciones de archivos cuyo nombre coincida con cualquiera de las expresiones regulares (separadas por punto y coma).

Por ejemplo, `-fprofile-filter-files=main\.c;module.*\.c` instrumentará únicamente `main.c` y todos los archivos C que comiencen por 'module'.

<!--
@opindex fprofile-exclude-files
-->

### -fprofile-exclude-files=regex

Instrumenta únicamente las funciones de archivos cuyo nombre no coincida con ninguna de las expresiones regulares (separadas por punto y coma).

Por ejemplo, `-fprofile-exclude-files=/usr/.*` impedirá la instrumentación de todos los archivos situados en el directorio `/usr/`.

<!--
@opindex fprofile-reproducible
-->

### -fprofile-reproducible=[multithreaded|parallel-runs|serial]

Controla el nivel de reproducibilidad del perfil recopilado mediante `-fprofile-generate`. Esto permite reconstruir el programa con el mismo resultado, lo que resulta útil, por ejemplo, para paquetes de distribución.

Con `-fprofile-reproducible=serial`, el perfil recopilado mediante `-fprofile-generate` es reproducible siempre que el programa entrenado se comporte del mismo modo en cada invocación de la ejecución de entrenamiento, no sea multihilo y la transmisión de datos de perfiles se realice siempre en el mismo orden. Téngase en cuenta que la transmisión de perfiles ocurre al final de la ejecución del programa, pero también antes de invocar la función `fork`.

Obsérvese que es bastante habitual que los recuentos de ejecución de algunas partes de programas dependan, por ejemplo, de la longitud de los nombres de archivos temporales o de la aleatorización del espacio de memoria (que puede afectar a la tasa de colisiones de tablas hash). Tales partes no reproducibles de programas pueden anotarse con el atributo de función `no_instrument_function`. Puede utilizarse `gcov-dump` con `-l` para volcar los datos recopilados y verificar que sean efectivamente reproducibles.

Con `-fprofile-reproducible=parallel-runs`, el perfil recopilado sigue siendo reproducible independientemente del orden de transmisión de los datos a los archivos gcda. Este ajuste permite ejecutar múltiples instancias del programa instrumentado en paralelo (como con `make -j`). Esto reduce la calidad de los datos recopilados, en particular de la generación de perfiles de llamadas indirectas.

<!--
@opindex fsanitize=address
-->

### -fsanitize=address

Habilita AddressSanitizer, un detector rápido de errores de memoria. Las instrucciones de acceso a memoria se instrumentan para detectar errores de acceso fuera de límites y de uso después de liberación. La opción habilita `-fsanitize-address-use-after-scope`. Véase [AddressSanitizer](https://github.com/google/sanitizers/wiki/AddressSanitizer) para más detalles. El comportamiento en tiempo de ejecución puede modificarse mediante la variable de entorno `ASAN_OPTIONS`. Cuando se establece en `help=1`, las opciones disponibles se muestran al iniciar el programa instrumentado. Véase [la lista de opciones admitidas](https://github.com/google/sanitizers/wiki/AddressSanitizerFlags#run-time-flags).

La opción no puede combinarse con `-fsanitize=thread` ni `-fsanitize=hwaddress`. Téngase en cuenta que los únicos objetivos en los que actualmente se admite `-fsanitize=hwaddress` son x86-64 (solo con las opciones `-mlam=u48` o `-mlam=u57`) y AArch64, en ambos casos únicamente en ABI con punteros de 64 bits. De manera similar, `-fsanitize=memtag-stack` actualmente solo se admite en ABI AArch64 con punteros de 64 bits.

Al compilar con `-fsanitize=address`, también debería utilizar `-g` para producir una salida más significativa. Para obtener trazas de pila más precisas es posible utilizar opciones como `-O0`, `-O1` o `-Og` (que, por ejemplo, impiden la mayor parte de la expansión en línea de funciones), `-fno-optimize-sibling-calls` (que impide optimizar llamadas a funciones hermanas y recursivas de cola; esta opción es implícita para `-O0`, `-O1` o `-Og`), o `-fno-ipa-icf` (que deshabilita el plegado de código idéntico para funciones). Utilizar `-fno-omit-frame-pointer` también mejora las trazas de pila. Dado que múltiples ejecuciones del programa pueden producir trazas de retorno con direcciones diferentes debido a ASLR (aleatorización de la disposición del espacio de direcciones), puede ser deseable desactivar ASLR. En Linux, esto puede lograrse con:

~~~bash
setarch `uname -m` -R ./prog
~~~

<!--
@opindex fsanitize=kernel-address
-->

### -fsanitize=kernel-address

Habilita AddressSanitizer para el kernel Linux. Véase [kernel-sanitizers](https://github.com/google/kernel-sanitizers) para más detalles.

<!--
@opindex fsanitize=hwaddress
-->

### -fsanitize=hwaddress

Habilita AddressSanitizer asistido por hardware, que utiliza una capacidad del hardware para ignorar el byte superior de un puntero y permitir la detección de errores de memoria con una sobrecarga de memoria reducida.

Las instrucciones de acceso a memoria se instrumentan para detectar errores de acceso fuera de límites y de uso después de liberación. La opción habilita `-fsanitize-address-use-after-scope`. Véase [el diseño de Hardware-assisted AddressSanitizer](https://clang.llvm.org/docs/HardwareAssistedAddressSanitizerDesign.html) para más detalles. El comportamiento en tiempo de ejecución puede modificarse mediante la variable de entorno `HWASAN_OPTIONS`. Cuando se establece en `help=1`, las opciones disponibles se muestran al iniciar el programa instrumentado. La opción no puede combinarse con `-fsanitize=thread` ni `-fsanitize=address`, y actualmente solo está disponible en AArch64.

<!--
@opindex fsanitize=kernel-hwaddress
-->

### -fsanitize=kernel-hwaddress

Habilita AddressSanitizer asistido por hardware para la compilación del kernel Linux. Es similar a `-fsanitize=kernel-address`, pero utiliza un método alternativo de instrumentación, y similar a `-fsanitize=hwaddress`, pero con las diferencias de instrumentación necesarias para compilar el kernel Linux. Estas diferencias tienen por objeto evitar llamadas de inicialización de la biblioteca hwasan y tener en cuenta que el puntero de pila tiene un valor diferente en su byte superior.

**Nota:** esta opción tiene valores predeterminados diferentes de `-fsanitize=hwaddress`. La instrumentación de la pila y de las llamadas a alloca no está habilitada de manera predeterminada. El uso de una etiqueta aleatoria de marco no está implementado para la instrumentación del kernel.

<!--
@opindex fsanitize=memtag-stack
-->

### -fsanitize=memtag-stack

Utiliza instrucciones de Memory Tagging Extension en lugar de instrumentación para permitir la detección de errores de memoria. Al igual que HWASAN, también es un método probabilístico. Esta opción solo está disponible en aquellas arquitecturas AArch64 que admiten Memory Tagging Extensions.

<!--
@opindex fsanitize=pointer-compare
-->

### -fsanitize=pointer-compare

Instrumenta operaciones de comparación (<, <=, >, >=) con operandos de tipo puntero. La opción debe combinarse con `-fsanitize=kernel-address` o `-fsanitize=address`. No puede combinarse con `-fsanitize=thread`. Nota: de manera predeterminada, la comprobación está deshabilitada en tiempo de ejecución. Para habilitarla, añada `detect_invalid_pointer_pairs=2` a la variable de entorno `ASAN_OPTIONS`. Utilizar `detect_invalid_pointer_pairs=1` detecta operaciones inválidas únicamente cuando ambos punteros son distintos de NULL.

<!--
@opindex fsanitize=pointer-subtract
-->

### -fsanitize=pointer-subtract

Instrumenta la resta con operandos de tipo puntero. La opción debe combinarse con `-fsanitize=kernel-address` o `-fsanitize=address`. No puede combinarse con `-fsanitize=thread`. Nota: de manera predeterminada, la comprobación está deshabilitada en tiempo de ejecución. Para habilitarla, añada `detect_invalid_pointer_pairs=2` a la variable de entorno `ASAN_OPTIONS`. Utilizar `detect_invalid_pointer_pairs=1` detecta operaciones inválidas únicamente cuando ambos punteros son distintos de NULL.

<!--
@opindex fsanitize=shadow-call-stack
-->

### -fsanitize=shadow-call-stack

Habilita ShadowCallStack, un mecanismo de mejora de la seguridad utilizado para proteger programas frente a la sobrescritura de direcciones de retorno (por ejemplo, desbordamientos de búfer en la pila). Funciona guardando la dirección de retorno de una función en una pila de llamadas sombra asignada por separado en el prólogo de la función y restaurando la dirección de retorno desde dicha pila en el epílogo. La instrumentación solo se realiza en funciones que necesitan guardar la dirección de retorno en la pila.

Actualmente solo admite la plataforma aarch64. Está diseñado específicamente para kernels Linux que habilitan la opción CONFIG_SHADOW_CALL_STACK. Para programas en espacio de usuario, actualmente libc y libgcc no proporcionan soporte de ejecución. Los usuarios que quieran utilizar esta característica en espacio de usuario deben proporcionar su propio soporte de ejecución. Debe tenerse en cuenta que esto puede infringir las reglas de la ABI.

En aarch64, la instrumentación utiliza el registro de plataforma `x18`. Esto significa, por lo general, que cualquier código que pueda ejecutarse en el mismo hilo que código compilado con ShadowCallStack debe compilarse con `-ffixed-x18`; de lo contrario, las funciones compiladas sin `-ffixed-x18` podrían sobrescribir `x18` y corromper así el puntero de la pila sombra.

Además, como no hay soporte de ejecución en espacio de usuario, el código compilado con ShadowCallStack no puede utilizar manejo de excepciones. Utilice `-fno-exceptions` para desactivar las excepciones.

Véase [ShadowCallStack](https://clang.llvm.org/docs/ShadowCallStack.html) para más detalles.

<!--
@opindex fsanitize=thread
-->

### -fsanitize=thread

Habilita ThreadSanitizer, un detector rápido de carreras de datos. Las instrucciones de acceso a memoria se instrumentan para detectar errores de carreras de datos. Véase [ThreadSanitizer](https://github.com/google/sanitizers/wiki#threadsanitizer) para más detalles. El comportamiento en tiempo de ejecución puede modificarse mediante la variable de entorno `TSAN_OPTIONS`; véase [la lista de opciones admitidas](https://github.com/google/sanitizers/wiki/ThreadSanitizerFlags). La opción no puede combinarse con `-fsanitize=address` ni `-fsanitize=leak`.

Al compilar con `-fsanitize=thread`, también debería utilizar `-g` para producir una salida más significativa.

Téngase en cuenta que las funciones incorporadas atómicas sanitizadas no pueden lanzar excepciones al operar sobre direcciones de memoria inválidas con excepciones no originadas por llamadas (`-fnon-call-exceptions`).

<!--
@opindex fsanitize=leak
-->

### -fsanitize=leak

Habilita LeakSanitizer, un detector de fugas de memoria. Esta opción solo es relevante al enlazar ejecutables. El ejecutable se enlaza con una biblioteca que sustituye `malloc` y otras funciones de asignación. Véase [LeakSanitizer](https://github.com/google/sanitizers/wiki/AddressSanitizerLeakSanitizer) para más detalles. El comportamiento en tiempo de ejecución puede modificarse mediante la variable de entorno `LSAN_OPTIONS`. La opción no puede combinarse con `-fsanitize=thread`.

<!--
@opindex fsanitize=undefined
-->

### -fsanitize=undefined

Habilita UndefinedBehaviorSanitizer, un detector rápido de comportamiento indefinido. Se instrumentan diversos cálculos para detectar comportamiento indefinido en tiempo de ejecución. Véase [UndefinedBehaviorSanitizer](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html) para más detalles. El comportamiento en tiempo de ejecución puede modificarse mediante la variable de entorno `UBSAN_OPTIONS`. Las subopciones actuales son:

<!--
@table @gcctabopt
@opindex fsanitize=shift
-->

### -fsanitize=shift

Esta opción habilita la comprobación de que el resultado de una operación de desplazamiento no sea indefinido. Téngase en cuenta que lo que se considera exactamente indefinido difiere ligeramente entre C y C++, así como entre ISO C90 y C99, etc. Esta opción tiene dos subopciones, `-fsanitize=shift-base` y `-fsanitize=shift-exponent`.

<!--
@opindex fsanitize=shift-exponent
-->

### -fsanitize=shift-exponent

Esta opción habilita la comprobación de que el segundo argumento de una operación de desplazamiento no sea negativo y sea menor que la precisión del primer argumento tras su promoción.

<!--
@opindex fsanitize=shift-base
-->

### -fsanitize=shift-base

Si el segundo argumento de una operación de desplazamiento está dentro del rango, comprueba que el resultado de la operación no sea indefinido. Téngase en cuenta que lo que se considera exactamente indefinido difiere ligeramente entre C y C++, así como entre ISO C90 y C99, etc.

<!--
@opindex fsanitize=integer-divide-by-zero
-->

### -fsanitize=integer-divide-by-zero

Detecta la división entera por cero.

<!--
@opindex fsanitize=unreachable
-->

### -fsanitize=unreachable

Con esta opción, el compilador transforma la llamada a `__builtin_unreachable` en una llamada que emite un mensaje de diagnóstico. Al alcanzarse la llamada a `__builtin_unreachable`, el comportamiento es indefinido.

<!--
@opindex fsanitize=vla-bound
-->

### -fsanitize=vla-bound

Esta opción indica al compilador que compruebe que el tamaño de un array de longitud variable sea positivo.

<!--
@opindex fsanitize=null
-->

### -fsanitize=null

Esta opción habilita la comprobación de punteros. En particular, la aplicación construida con esta opción activada emitirá un mensaje de error cuando intente desreferenciar un puntero NULL, cuando se vincule una referencia (posiblemente una referencia a rvalue) a un puntero NULL o cuando se invoque un método sobre un objeto apuntado por un puntero NULL.

<!--
@opindex fsanitize=return
-->

### -fsanitize=return

Esta opción habilita la comprobación de sentencias de retorno. Los programas construidos con esta opción activada emitirán un mensaje de error cuando se alcance el final de una función no void sin retornar realmente un valor. Esta opción solo funciona en C++.

<!--
@opindex fsanitize=signed-integer-overflow
-->

### -fsanitize=signed-integer-overflow

Esta opción habilita la comprobación de desbordamiento de enteros con signo. Comprobamos que el resultado de `+`, `*` y tanto el `-` unario como el binario no desborde en la aritmética con signo. También detecta la división con signo `INT_MIN / -1`. Obsérvese que deben tenerse en cuenta las reglas de promoción de enteros. Es decir, lo siguiente no constituye un desbordamiento:

~~~c
signed char a = SCHAR_MAX;
a++;
~~~

<!--
@opindex fsanitize=bounds
-->

### -fsanitize=bounds

Esta opción habilita la instrumentación de los límites de arrays. Se detectan diversos accesos fuera de límites. No se instrumentan los miembros de array flexible, los arrays similares a miembros de array flexible ni los inicializadores de variables con almacenamiento estático, excepto los arrays similares a miembros de array flexible para los cuales las opciones `-fstrict-flex-arrays` o `-fstrict-flex-arrays=` o los atributos `strict_flex_array` indiquen que no deben tratarse como tales.

<!--
@opindex fsanitize=bounds-strict
-->

### -fsanitize=bounds-strict

Esta opción habilita la instrumentación estricta de límites de arrays. Se detecta la mayoría de los accesos fuera de límites, incluidos los de arrays similares a miembros de array flexible. No se instrumentan los inicializadores de variables con almacenamiento estático.

<!--
@opindex fsanitize=alignment
-->

### -fsanitize=alignment

Esta opción habilita la comprobación de alineación de punteros al desreferenciarlos, al vincular una referencia a un destino insuficientemente alineado o al invocar un método o constructor sobre un objeto insuficientemente alineado.

<!--
@opindex fsanitize=object-size
-->

### -fsanitize=object-size

Esta opción habilita la instrumentación de referencias a memoria mediante la función `__builtin_dynamic_object_size`. Se detectan diversos accesos de punteros fuera de límites.

<!--
@opindex fsanitize=float-divide-by-zero
-->

### -fsanitize=float-divide-by-zero

Detecta la división de coma flotante por cero. A diferencia de otras opciones similares, `-fsanitize=float-divide-by-zero` no está habilitada por `-fsanitize=undefined`, ya que la división de coma flotante por cero puede ser una forma legítima de obtener infinitos y NaN.

<!--
@opindex fsanitize=float-cast-overflow
-->

### -fsanitize=float-cast-overflow

Esta opción habilita la comprobación de conversiones de tipos de coma flotante a enteros. Comprobamos que el resultado de la conversión no desborde. A diferencia de otras opciones similares, `-fsanitize=float-cast-overflow` no está habilitada por `-fsanitize=undefined`. Esta opción no funciona bien con las excepciones `FE_INVALID` habilitadas.

<!--
@opindex fsanitize=nonnull-attribute
-->

### -fsanitize=nonnull-attribute

Esta opción habilita la instrumentación de llamadas, comprobando que no se pasen valores nulos a argumentos marcados como requiriendo un valor no nulo mediante el atributo de función `nonnull`.

<!--
@opindex fsanitize=returns-nonnull-attribute
-->

### -fsanitize=returns-nonnull-attribute

Esta opción habilita la instrumentación de sentencias de retorno en funciones marcadas con el atributo `returns_nonnull`, para detectar retornos de valores nulos de dichas funciones.

<!--
@opindex fsanitize=bool
-->

### -fsanitize=bool

Esta opción habilita la instrumentación de cargas de bool. Si se carga un valor distinto de 0/1, se emite un error en tiempo de ejecución.

<!--
@opindex fsanitize=enum
-->

### -fsanitize=enum

Esta opción habilita la instrumentación de cargas de un tipo enum. Si se carga un valor fuera del rango de valores del tipo enum, se emite un error en tiempo de ejecución.

<!--
@opindex fsanitize=vptr
-->

### -fsanitize=vptr

Esta opción habilita la instrumentación de llamadas a funciones miembro de C++, accesos a miembros y algunas conversiones entre punteros a clases base y derivadas, para verificar que el objeto referenciado tenga el tipo dinámico correcto.

<!--
@opindex fsanitize=pointer-overflow
-->

### -fsanitize=pointer-overflow

Esta opción habilita la instrumentación de la aritmética de punteros. Si la aritmética de punteros desborda, se emite un error en tiempo de ejecución.

<!--
@opindex fsanitize=builtin
-->

### -fsanitize=builtin

Esta opción habilita la instrumentación de argumentos de determinadas funciones incorporadas. Si se pasa un valor inválido a dichos argumentos, se emite un error en tiempo de ejecución. Por ejemplo, pasar 0 como argumento a `__builtin_ctz` o `__builtin_clz` provoca comportamiento indefinido y esta opción lo diagnostica.

<!-- @end table -->

Téngase en cuenta que los sanitizadores tienden a aumentar la tasa de advertencias de falsos positivos, especialmente las relacionadas con `-Wmaybe-uninitialized`. Desaconsejamos combinar `-Werror` y [el uso de] sanitizadores.

Mientras que `-ftrapv` hace que se emitan trampas para desbordamientos con signo, `-fsanitize=undefined` proporciona un mensaje de diagnóstico. Actualmente esto solo funciona para la familia de lenguajes C.

<!--
@opindex fno-sanitize=all
-->

### -fno-sanitize=all

Esta opción deshabilita todos los sanitizadores habilitados previamente. `-fsanitize=all` no está permitido, ya que algunos sanitizadores no pueden utilizarse conjuntamente.

<!--
@opindex fasan-shadow-offset
-->

### -fasan-shadow-offset=number

Esta opción fuerza a GCC a utilizar un desplazamiento sombra personalizado en las comprobaciones de AddressSanitizer. Resulta útil para experimentar con distintas disposiciones de memoria sombra en Kernel AddressSanitizer.

<!--
@opindex fsanitize-sections
-->

### -fsanitize-sections=s1,s2,...

Sanitiza variables globales en secciones seleccionadas definidas por el usuario. *si* puede contener comodines.

<!--
@opindex fsanitize-recover
@opindex fno-sanitize-recover
-->

### -fsanitize-recover[=opts]

`-fsanitize-recover=` controla el modo de recuperación de errores de los sanitizadores mencionados en la lista de *opts* separados por comas. Habilitar esta opción para un componente del sanitizador hace que intente continuar ejecutando el programa como si no hubiera ocurrido ningún error. Esto significa que pueden notificarse múltiples errores en tiempo de ejecución durante una sola ejecución del programa, y el código de salida puede indicar éxito incluso cuando se han notificado errores. La opción `-fno-sanitize-recover=` puede utilizarse para modificar este comportamiento: solo se notifica el primer error detectado y el programa termina entonces con un código de salida distinto de cero.

Actualmente esta característica solo funciona para `-fsanitize=undefined` (y sus subopciones excepto `-fsanitize=unreachable` y `-fsanitize=return`), `-fsanitize=float-cast-overflow`, `-fsanitize=float-divide-by-zero`, `-fsanitize=bounds-strict`, `-fsanitize=kernel-address` y `-fsanitize=address`. Para estos sanitizadores, la recuperación de errores está activada de manera predeterminada, excepto `-fsanitize=address`, para el cual esta característica es experimental. También se aceptan `-fsanitize-recover=all` y `-fno-sanitize-recover=all`: la primera habilita la recuperación para todos los sanitizadores que la admiten; la segunda la deshabilita para todos ellos.

Incluso si un modo de recuperación está activado del lado del compilador, también necesita estar habilitado del lado de la biblioteca de ejecución; de lo contrario, los fallos siguen siendo fatales. La biblioteca de ejecución utiliza de manera predeterminada `halt_on_error=0` para ThreadSanitizer y UndefinedBehaviorSanitizer, mientras que el valor predeterminado para AddressSanitizer es `halt_on_error=1`. Esto puede anularse estableciendo el indicador `halt_on_error` en la variable de entorno correspondiente.

La sintaxis sin parámetro *opts* explícito está obsoleta. Equivale a especificar una lista de *opts* de:

~~~text
undefined,float-cast-overflow,float-divide-by-zero,bounds-strict
~~~

<!--
@opindex fsanitize-address-use-after-scope
@opindex fno-sanitize-address-use-after-scope
-->

### -fsanitize-address-use-after-scope

Habilita la sanitización de variables locales para detectar errores de uso después de abandonar su ámbito. La opción establece `-fstack-reuse` en `none`.

<!--
@opindex fsanitize-trap
@opindex fno-sanitize-trap
-->

### -fsanitize-trap[=opts]

La opción `-fsanitize-trap=` indica al compilador que notifique el comportamiento indefinido de los sanitizadores mencionados en la lista de *opts* separados por comas utilizando `__builtin_trap` en lugar de una rutina de la biblioteca `libubsan`. Si esta opción se habilita para determinado sanitizador, tiene prioridad sobre `-fsanitizer-recover=` para dicho sanitizador; se emitirá `__builtin_trap` y será fatal independientemente de que la recuperación esté habilitada o deshabilitada mediante `-fsanitize-recover=`.

La ventaja es que la biblioteca `libubsan` no es necesaria ni se enlaza, de modo que puede utilizarse incluso en entornos autónomos (freestanding).

Actualmente esta característica funciona con `-fsanitize=undefined` (y sus subopciones excepto `-fsanitize=vptr`), `-fsanitize=float-cast-overflow`, `-fsanitize=float-divide-by-zero` y `-fsanitize=bounds-strict`. También puede especificarse `-fsanitize-trap=all`, que la habilita para las subopciones de `undefined`, `-fsanitize=float-cast-overflow`, `-fsanitize=float-divide-by-zero` y `-fsanitize=bounds-strict`. Si se utiliza `-fsanitize-trap=undefined` o `-fsanitize-trap=all` y está habilitada `-fsanitize=vptr` en la línea de órdenes, se ignora silenciosamente la instrumentación, ya que esta siempre necesita soporte de `libubsan`. `-fsanitize-trap=vptr` no está permitido.

<!--
@opindex fsanitize-undefined-trap-on-error
@opindex fno-sanitize-undefined-trap-on-error
-->

### -fsanitize-undefined-trap-on-error

La opción `-fsanitize-undefined-trap-on-error` es el equivalente obsoleto de `-fsanitize-trap=all`.

<!--
@opindex fsanitize-coverage=trace-pc
@opindex fno-sanitize-coverage=trace-pc
-->

### -fsanitize-coverage=trace-pc

Habilita la instrumentación de código para fuzzing guiado por cobertura. Inserta una llamada a `__sanitizer_cov_trace_pc` en cada bloque básico.

<!--
@opindex fsanitize-coverage=trace-cmp
@opindex fno-sanitize-coverage=trace-cmp
-->

### -fsanitize-coverage=trace-cmp

Habilita la instrumentación de código para fuzzing guiado por flujo de datos. Inserta una llamada a `__sanitizer_cov_trace_cmp1`, `__sanitizer_cov_trace_cmp2`, `__sanitizer_cov_trace_cmp4` o `__sanitizer_cov_trace_cmp8` para comparaciones enteras con ambos operandos variables, o a `__sanitizer_cov_trace_const_cmp1`, `__sanitizer_cov_trace_const_cmp2`, `__sanitizer_cov_trace_const_cmp4` o `__sanitizer_cov_trace_const_cmp8` para comparaciones enteras con un operando constante, a `__sanitizer_cov_trace_cmpf` o `__sanitizer_cov_trace_cmpd` para comparaciones float o double y a `__sanitizer_cov_trace_switch` para sentencias switch.

<!--
@opindex fcf-protection
-->

---

**Nota editorial:** se conservan marcadores, opciones y ejemplos. La entrada -fsanitize=address se reúne entre 0068 y 0069. Los cuatro adjuntos coinciden por SHA de blob calculado directamente con git hash-object y cotejado con la rama de exportación. Se conserva la aparente discrepancia sobre objetivos compatibles con HWASAN (x86-64 y AArch64 en la entrada address, solo AArch64 en la entrada hwaddress), la grafía -fsanitizer-recover= y la lista de reproducibilidad del original, pendiente de cotejo editorial. El ejemplo de desactivación de ASLR se conserva como documentación, no como recomendación para un sistema activo. Pendientes cotejo HTML y revisión humana; no se han ejecutado ensayos.

**Punto de continuación:** bloque `0071-03-13-invoke.texi`, líneas 17724–17936, entrada `-fcf-protection`.

[Anterior: 3.12](03-12-optimizacion.md) · [Índice](README.md)
