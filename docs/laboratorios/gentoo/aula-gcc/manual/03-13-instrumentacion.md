# 3.13. Opciones de instrumentación de programas

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial, bloques 0067–0068; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [gcc/doc/invoke.texi, líneas 16819–17290](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L16819-L17290) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.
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

---

**Nota editorial:** se conservan marcadores, opciones y ejemplos. El bloque 0068 termina dentro de -fsanitize=address; la entrada continúa en 0069. Los bloques 0067–0068 coinciden por SHA de blob con los adjuntos. Pendientes cotejo HTML y revisión humana; no se han ejecutado ensayos.

**Punto de continuación:** bloque `0069-03-13-invoke.texi`, líneas 17291–17502, continuación de `-fsanitize=address`.

[Anterior: 3.12](03-12-optimizacion.md) · [Índice](README.md)
