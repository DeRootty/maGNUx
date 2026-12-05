# 3.23. Módulos de C++

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción completa según la cola Texinfo, bloques 0169–0170; cotejada con el [HTML oficial de GCC 16.1.0](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/C_002b_002b-Modules.html), pendiente de revisión humana. Traducción no oficial asistida por IA.
**Original:** [invoke.texi, líneas 37760–38116](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L37760-L38116), blob `9207a021e64224b74d5019719c3d7e39a2663807`.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0169, invoke.texi 37760–37951 -->

<!-- @node C++ Modules -->
<!-- @section C++ Modules -->
<!-- @cindex speed of compilation -->

Los módulos son una característica de C++20. Como su nombre indica, proporcionan un sistema de compilación modular con el que se pretende acelerar la construcción y mejorar el aislamiento entre bibliotecas. El documento [«Merging Modules»](https://wg21.link/p1103) recoge los cambios en el estándar de la manera más fácil de leer, aunque no cubre los cambios posteriores.

*La compatibilidad de G++ con los módulos no está completa.* Además de los errores, se conocen las siguientes carencias:

<!-- @table @emph -->

- **Fragmento privado de módulo.** Se reconoce el fragmento privado de módulo, pero se emite un error.
- **Reglas de visibilidad de las definiciones en particiones.** Las entidades pueden definirse en particiones de implementación y esas definiciones no deben estar disponibles fuera del módulo. Esto no está implementado: es posible usar las definiciones desde fuera del módulo.
- **Fusión textual de entidades alcanzables del módulo global (GM).** Una entidad se puede definir más de una vez en distintas unidades de cabecera. Es necesario eliminar los duplicados. Esto se aplica entre importaciones y cuando una importación vuelve a definir una entidad ya definida textualmente. No se implementa el caso inverso: al volver a definir textualmente una entidad definida en una unidad de cabecera importada, se emite un error de redefinición.

<!-- @end table -->

La compilación modular *no* se activa solo con `-std=c++20`. Es necesario activarla explícitamente con `-fmodules`. Es independiente de la versión del lenguaje seleccionada, aunque en versiones anteriores a C++20 constituye una extensión.

No se requieren sufijos nuevos para los archivos fuente. Se admiten algunos de los que otros compiladores prefieren para las unidades de interfaz de módulo, como `.ixx` y `.cppm`, pero los archivos con esos sufijos se tratan como cualquier otro archivo fuente de C++.

Al compilar una unidad de interfaz de módulo se obtiene, además del archivo ensamblador u objeto, una **interfaz de módulo compilada** (CMI). La CMI codifica las declaraciones que exporta el módulo y se lee al importarlo. El grafo de importaciones es un grafo acíclico dirigido (DAG). Es necesario construir las importaciones antes de construir la unidad que las importa.

Las cabeceras también pueden compilarse como unidades de cabecera, una función de transición orientada a acelerar la compilación. Se activa con `-fmodule-header`, que implica `-fmodules`. El nombre de cada CMI se deriva del nombre de la cabecera subyacente, una vez resuelta su ruta, por lo que puede ser una ruta completa con subdirectorios. Si la cabecera se encuentra mediante una ruta absoluta, la ubicación de la CMI sigue siendo relativa al directorio raíz de las CMI.

Como las cabeceras a menudo no tienen sufijo, normalmente es necesario indicar `-x` para que el compilador trate el archivo fuente como una cabecera. Se puede utilizar `-x c++-header`, `-x c++-user-header` o `-x c++-system-header`. Cuando se utilizan junto con `-fmodules`, las tres variantes implican la opción `-fmodule-header` adecuada. Las dos últimas buscan el archivo en la ruta de inclusión de usuario o de sistema, respectivamente. Esto permite, por ejemplo, compilar cabeceras de la biblioteca estándar como unidades de cabecera sin conocer su ubicación exacta. Al seleccionar una de estas variantes como lenguaje tampoco se genera un archivo objeto, porque las cabeceras no tienen un archivo objeto asociado.

Como alternativa, o cuando la unidad de interfaz de módulo se encuentra en una ubicación de instalación, se puede utilizar `-fsearch-include-path` para buscar el archivo fuente principal en la ruta de inclusión, en lugar de buscarlo en el directorio actual.

Las unidades de cabecera se pueden utilizar de manera muy parecida a las [cabeceras precompiladas](03-22-cabeceras-precompiladas.md), pero con menos restricciones. Un `#include` que se convierta en la importación de una unidad de cabecera puede aparecer en cualquier punto del archivo fuente, y se pueden utilizar varias unidades de cabecera juntas. En particular, funciona la estrategia con `-include`. Con la cabecera `bits/stdc++.h`, que se usa para las cabeceras precompiladas de libstdc++, se puede hacer lo siguiente:

```sh
g++ -fmodules -x c++-system-header -c bits/stdc++.h
g++ -fmodules -include bits/stdc++.h mycode.C
```

Se omiten los `#include` de la biblioteca estándar de `mycode.C`, porque la importación ya ha incorporado la biblioteca completa. Esta puede ser una forma sencilla de acelerar la compilación con módulos sin cambiar el código.

Para la biblioteca estándar en particular, sin embargo, esto no es necesario. Si se ha construido una unidad de cabecera para `bits/stdc++.h` de libstdc++, el compilador convierte el `#include` de cualquier cabecera importable de la biblioteca estándar en una importación de esa unidad de cabecera. Así se acelera la compilación sin necesidad de indicar `-include`. La opción `--compile-std-module` también construye la unidad de cabecera de `bits/stdc++.h`.

La opción `-fmodule-only` impide generar el archivo objeto asociado al compilar una interfaz de módulo. Solo se genera la CMI. Esta opción está implícita cuando se utiliza `-fmodule-header`.

Las opciones `-flang-info-include-translate` y `-flang-info-include-translate-not` indican si se convierten las inclusiones en importaciones o no. Sin argumento, la primera notifica todas las conversiones de inclusiones. La segunda notifica los casos en que no se convierten inclusiones de archivos que no se sabe que sean deliberadamente textuales. Con un argumento, se informa sobre la conversión de las inclusiones de cabeceras cuya ruta termina en el fragmento indicado. Se puede repetir esta forma para abarcar varias cabeceras. Estas opciones pueden ayudar a determinar si se está produciendo la conversión de inclusiones: si funciona correctamente, se comporta como si no existiera.

La opción `-flang-info-module-cmi` permite determinar desde dónde lee el compilador una CMI. Sin esta opción, el compilador no emite ningún aviso cuando la lectura tiene éxito. La opción admite un argumento que limita la notificación a los módulos con nombre o las unidades de cabecera que se indiquen.

La opción `-Winvalid-imported-macros` hace que todas las macros importadas se resuelvan al final de la compilación. Sin ella, las macros importadas solo se resuelven al expandirse, definirse o redefinirse. La opción detecta definiciones de importación en conflicto para todas las macros.

Para más detalles sobre la familia de opciones `-fmodule-mapper`, véase [Asignador de módulos](#3231-asignador-de-módulos).

<!-- @menu
* C++ Module Mapper::       Module Mapper
* C++ Module Preprocessing::  Module Preprocessing
* C++ Compiled Module Interface:: Compiled Module Interface
@end menu -->

<!-- @node C++ Module Mapper -->
<!-- @subsection Module Mapper -->
<!-- @cindex C++ Module Mapper -->

## 3.23.1. Asignador de módulos

Un asignador de módulos proporciona un servidor o un archivo que el compilador consulta para determinar la correspondencia entre los nombres de módulos y los archivos CMI. También se utiliza para construir CMI bajo demanda. *El asignador está en una fase inicial y está pensado para experimentar con la interacción con los sistemas de construcción.*

Se puede indicar un asignador mediante la opción `-fmodule-mapper=val` o la variable de entorno `CXX_MODULE_MAPPER`. El valor puede adoptar una de las formas siguientes:

<!-- @table @gcctabopt -->

### `[hostname]:port[?ident]`

Nombre de equipo opcional y número de puerto al que conectarse. Si se omite el nombre, se utiliza la dirección de bucle local. Si el nombre corresponde a varias direcciones IPv6, se prueban una tras otra hasta que una funciona. Si el equipo no admite IPv6, esta forma no funciona. Si se necesita utilizar IPv4, utilícese `-fmodule-mapper='|ncat ipv4host port'`.

### `=socket[?ident]`

Socket de dominio local. Esta forma no funciona si el equipo no admite sockets de dominio local.

### `|program[?ident] [args...]`

Programa que se inicia y con el que se establece comunicación mediante sus flujos de entrada y salida estándar. El programa se busca en la variable de entorno `PATH`. Los argumentos se separan por espacios, de modo que no se puede pasar al programa un argumento que contenga un espacio. Si `program` empieza por `@`, el programa se busca, sin ese prefijo, en el directorio de binarios internos del compilador. Así, el servidor de ejemplo se puede indicar con `@g++-mapper-server`.

### `<>[?ident]`, `<>inout[?ident]`, `<in>out[?ident]`

Tuberías con nombre o descriptores de archivo por los que se establece la comunicación. La primera forma, `<>`, utiliza la entrada y la salida estándar. Las otras formas permiten indicar un descriptor de archivo o el nombre de una tubería. Un valor numérico se interpreta como descriptor de archivo; si no es numérico, se abre una tubería con nombre. La segunda forma indica una tubería bidireccional; la última permite indicar dos tuberías independientes. El uso directo de descriptores de archivo de esta manera suele ser frágil, porque puede requerir la cooperación de procesos intermedios. En particular, utilizar la entrada y la salida estándar entraña riesgos: otras opciones del compilador también pueden hacer que lea de la entrada estándar o escriba en la salida estándar, y pueden producirse interacciones problemáticas con la entrega de señales desde el terminal.


<!-- Bloque 0170, invoke.texi 37952–38116 -->

### `file[?ident]`

Archivo de correspondencias que contiene, uno por línea, pares de nombre de módulo y nombre de archivo separados por espacios. Solo es necesario proporcionar las correspondencias de las importaciones directas y las de los nombres de módulos que se exporten. Si se proporcionan otras correspondencias, estas prevalecen sobre las almacenadas en los archivos CMI importados. Se puede indicar la raíz del repositorio en el archivo usando `$root` como nombre de módulo en la primera línea activa. Esta opción desactiva cualquier correspondencia predeterminada entre nombres de módulos y nombres de CMI.

<!-- @end table -->

Como se muestra arriba, al final de la primera palabra de la opción se puede añadir un `ident` opcional, precedido de `?`. El valor se utiliza en el intercambio inicial con el servidor de módulos o para indicar un prefijo en las líneas del archivo de correspondencias. En el caso del servidor, si no se indica `ident`, se utiliza el nombre del archivo fuente principal. En el caso del archivo, cuentan todas las líneas no vacías, salvo que se indique un valor: entonces solo cuentan las líneas que empiecen por `ident`. Es necesario separar `ident` del nombre del módulo con espacio en blanco. Los caracteres `<`, `>`, `?` y `|` suelen tener un significado especial para el intérprete de órdenes y puede ser necesario entrecomillarlos.

La conexión con el asignador, o su carga, se difiere hasta que se solicita la primera correspondencia de módulo. Los protocolos de red solo se admiten en equipos que dispongan de red. Si no se indica un asignador, se utiliza el predeterminado.

Se espera que el sistema de construcción que invoca al compilador proporcione un asignador específico para el proyecto, no que exista un servidor de propósito general para todas las compilaciones. Así, el servidor conoce la configuración de construcción, el compilador que invocó y el entorno en el que este se ejecuta, por ejemplo, su directorio de trabajo. Como el sistema puede paralelizar la construcción, varias compilaciones pueden conectarse al mismo socket.

El asignador predeterminado genera archivos CMI en un directorio `gcm.cache`. Los archivos CMI tienen el sufijo `.gcm`. Se utiliza directamente el nombre de la unidad de módulo como nombre base. En las unidades de cabecera se construye una ruta relativa a partir del nombre de la cabecera subyacente. Si la ruta ya es relativa, se antepone un directorio llamado `,`. Los componentes internos `..` se convierten en `,,`. No se intenta canonizar estos nombres de archivo más allá de lo que hace el algoritmo de búsqueda de inclusiones del preprocesador, porque la presencia de enlaces simbólicos suele hacer ambigua esa operación.

El protocolo del asignador se publicó en [«A Module Mapper»](https://wg21.link/p1184). Lo implementa [`libcody`](https://github.com/urnathan/libcody), que especifica la definición canónica del protocolo. En [«Make Me A Module»](https://wg21.link/p1602) se describió, como prueba de concepto, un servidor integrado en `make`.

<!-- @node C++ Module Preprocessing -->
<!-- @subsection Module Preprocessing -->
<!-- @cindex C++ Module Preprocessing -->

## 3.23.2. Preprocesamiento de módulos

Los módulos afectan al preprocesamiento por las unidades de cabecera y la conversión de inclusiones en importaciones. Algunos usos del preprocesador como etapa separada no producen una salida correcta o requieren que las CMI estén disponibles.

Las unidades de cabecera importan macros. Estas macros pueden afectar a inclusiones condicionales posteriores y, en cascada, dar lugar a conjuntos de importaciones distintos. Durante el preprocesamiento es necesario cargar la CMI. Si no está disponible una unidad de cabecera, el preprocesador emite una advertencia y prosigue; si no se está efectuando únicamente el preprocesamiento, se emite un error. Detectar esas importaciones requiere que el preprocesador divida el flujo de entrada en tokens hasta la fase 4 (expansión de macros).

La conversión de inclusiones transforma las directivas `#include`, `#include_next` y `#import` en declaraciones internas `import`. El asignador de módulos controla si se convierte cada directiva. Los nombres de las unidades de cabecera se canonizan durante el preprocesamiento.

Se puede emitir información de dependencias para las importaciones de módulos, lo que amplía la funcionalidad de las distintas opciones `-M`. Para detectar declaraciones de importación es necesario procesar las directivas del preprocesador en la fase 4, pero no expandir las macros, por lo que no es necesario utilizar `-MD`. Véase también `-fdeps-*` para un formato alternativo de información de dependencias de módulos.

La opción `-save-temps` utiliza `-fdirectives-only` para preprocesar y conserva las definiciones de macros en la salida preprocesada. Normalmente también conviene utilizar esta opción al preprocesar explícitamente una unidad de cabecera o al consumir esa salida preprocesada:

```sh
g++ -fmodules -E -fdirectives-only my-header.hh -o my-header.ii
g++ -x c++-header -fmodules -fpreprocessed -fdirectives-only my-header.ii
```

<!-- @node C++ Compiled Module Interface -->
<!-- @subsection Compiled Module Interface -->
<!-- @cindex C++ Compiled Module Interface -->

## 3.23.3. Interfaz de módulo compilada

Las CMI son un resultado adicional al compilar interfaces de módulos con nombre, particiones o unidades de cabecera. Se leen al importar. Su contenido depende de la implementación y, en el caso de GCC, de la versión del compilador. Deben considerarse artefactos de caché que se pueden volver a crear, no objetos que se puedan distribuir.

Al generar una CMI, se crean los componentes de directorio que falten de forma segura para construcciones concurrentes que generen distintas CMI dentro de un mismo árbol de subdirectorios.

El contenido de la CMI se escribe en un archivo temporal y después se cambia su nombre de forma atómica. Un observador ve el contenido anterior, si ya existía un archivo, o el contenido nuevo completo. No ve la CMI mientras se genera. En cambio, un proceso externo sí puede observar la escritura de un archivo objeto.

Si el sistema operativo anfitrión dispone de `mmap`, la lectura de las CMI se difiere hasta que hace falta. Por lo general, los bloques se leen al buscar nombres o instanciar plantillas. Para impedir esta lectura diferida, se puede utilizar `-fno-module-lazy`.

GCC tiene un parámetro interno que limita el número de archivos de módulos abiertos simultáneamente durante la carga diferida. Si se importan más módulos, se utiliza un algoritmo LRU (menos recientemente usado) para decidir qué archivos cerrar hasta que se vuelvan a necesitar. Este límite puede superarse con jerarquías profundas de dependencias entre módulos. En bases de código grandes puede haber más importaciones que descriptores de archivo admitidos por el proceso. De forma predeterminada, el límite se fija un poco por debajo del límite máximo de descriptores de archivo por proceso, si es posible determinarlo.[^límite-descriptores]

Las CMI de GCC emplean ELF32 como formato contenedor independiente de la arquitectura. Se pueden inspeccionar con `readelf`, aunque el contenido de la mayoría de las secciones es difícil de interpretar. La sección `.gnu.c++.README` contiene texto legible. Salvo la primera, cada línea consta de un par `tag: value`.

```text
> readelf -p.gnu.c++.README gcm.cache/foo.gcm

String dump of section '.gnu.c++.README':
  [     0]  GNU C++ primary module interface
  [    21]  compiler: 11.0.0 20201116 (experimental) [c++-modules revision 20201116-0454]
  [    6f]  version: 2020/11/16-04:54
  [    89]  module: foo
  [    95]  source: c_b.ii
  [    a4]  dialect: C++20/coroutines
  [    be]  cwd: /data/users/nathans/modules/obj/x86_64/gcc
  [    ee]  repository: gcm.cache
  [   104]  buildtime: 2020/11/16 15:03:21 UTC
  [   127]  localtime: 2020/11/16 07:03:21 PST
  [   14a]  export: foo:part1 foo-part1.gcm
```

Entre otros datos, se muestran el archivo fuente que se compiló, el dialecto de C++ que se utilizó y las importaciones del módulo.[^contenido-salida] La marca temporal tiene el mismo valor que proporcionan las macros `__DATE__` y `__TIME__` y puede indicarse expresamente mediante la variable de entorno `SOURCE_DATE_EPOCH`. Para más detalles, véase [Variables de entorno](03-21-entorno.md).

Se puede copiar un conjunto de CMI relacionadas siempre que se conserven sus rutas relativas.

El contenido de `.gnu.c++.README` no afecta a la integridad de la CMI, por lo que la sección puede eliminarse o alterarse. La numeración de las secciones cuyos nombres no empiezan por `.gnu.c++.`, o que no son la sección de cadenas, es significativa y no debe modificarse.

[^límite-descriptores]: Cuando corresponda, el límite blando se aumenta según sea necesario hacia el límite máximo.
[^contenido-salida]: El contenido exacto de esta salida puede cambiar.

---

[Anterior: 3.22 — Cabeceras precompiladas](03-22-cabeceras-precompiladas.md) · [Índice](README.md) · [Siguiente: capítulo 4](04-comportamiento-c.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
