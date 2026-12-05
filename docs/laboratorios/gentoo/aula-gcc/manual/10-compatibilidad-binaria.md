# 10. Compatibilidad binaria

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción directa completa según la cola Texinfo, bloque 0348. Traducción no oficial asistida por IA, pendiente de revisión humana y cotejo HTML íntegro.
**Original:** [compat.texi, líneas 1–156](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/compat.texi#L1-L156), blob `ec6f8fb26c776ca9cee51f058a85f7180710ddd5`.
Copyright © 2002–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0348, compat.texi 1–156 -->
<a id="bloque-0348"></a>

<!-- @node Compatibility -->
<!-- @chapter Binary Compatibility -->
<!-- @cindex binary compatibility -->
<!-- @cindex ABI -->
<!-- @cindex application binary interface -->

La compatibilidad binaria abarca varios conceptos relacionados:

**Interfaz binaria de aplicación (ABI)**

El conjunto de convenciones de ejecución que siguen todas las herramientas que trabajan con representaciones binarias de un programa, incluidos los compiladores, ensambladores, enlazadores y el soporte de ejecución del lenguaje. Algunas ABI son formales y cuentan con una especificación escrita, posiblemente diseñada por varias partes interesadas. Otras son simplemente la forma en que un conjunto determinado de herramientas hace realmente las cosas.

**Conformidad con la ABI**

Un compilador se ajusta a una ABI si genera código que sigue todas las especificaciones enumeradas por dicha ABI. Una biblioteca se ajusta a una ABI si se implementa conforme a ella. Una aplicación se ajusta a una ABI si se construye utilizando herramientas conformes a esa ABI y no contiene código fuente que modifique específicamente el comportamiento que la ABI especifica.

**Convenciones de llamada**

Las convenciones de llamada son un subconjunto de una ABI que especifica cómo se pasan los argumentos y cómo se devuelven los resultados de las funciones.

**Interoperabilidad**

Distintos conjuntos de herramientas son interoperables si generan archivos que pueden utilizarse en el mismo programa. El conjunto de herramientas incluye compiladores, ensambladores, enlazadores, bibliotecas, archivos de cabecera, archivos de inicio y depuradores. Los binarios producidos por distintos conjuntos de herramientas no son interoperables a menos que implementen la misma ABI. Esto se aplica tanto a versiones diferentes de las mismas herramientas como a herramientas de distintos proveedores.

**Capacidad de llamada mutua (intercallability)**

La posibilidad de que una función de un binario construido con un conjunto de herramientas llame a una función de un binario construido con otro conjunto de herramientas es un subconjunto de la interoperabilidad.

**Características definidas por la implementación**

Los estándares de los lenguajes incluyen listas de características definidas por la implementación cuyo comportamiento puede variar de una implementación a otra. Algunas de estas características están normalmente cubiertas por la ABI de una plataforma y otras no. Las características no cubiertas por una ABI afectan generalmente al comportamiento de un programa, pero no a la capacidad de llamada mutua.

**Compatibilidad**

Tanto la conformidad con la misma ABI como el mismo comportamiento de las características definidas por la implementación son relevantes para la compatibilidad.

La interfaz binaria de aplicación implementada por un compilador de C o C++ afecta a la generación de código y al soporte de ejecución en lo referente a:

- tamaño y alineación de los tipos de datos;
- disposición de los tipos estructurados;
- convenciones de llamada;
- convenciones de uso de registros;
- interfaces para el soporte aritmético en tiempo de ejecución;
- formatos de archivos objeto.

Además, la interfaz binaria de aplicación implementada por un compilador de C++ afecta a la generación de código y al soporte de ejecución en lo referente a:

- codificación de nombres (name mangling);
- tratamiento de excepciones;
- invocación de constructores y destructores;
- disposición, alineación y relleno de las clases;
- disposición y alineación de las tablas virtuales.

Algunas opciones de compilación de GCC hacen que el compilador genere código que no se ajusta a la ABI predeterminada de la plataforma. Otras opciones hacen que el programa se comporte de forma distinta en características definidas por la implementación que no están cubiertas por una ABI. Estas opciones se proporcionan para mantener la coherencia con otros compiladores que no siguen la ABI predeterminada de la plataforma o el comportamiento habitual de las características definidas por la implementación para dicha plataforma. Tenga mucho cuidado al utilizar estas opciones.

La mayoría de las plataformas tienen una ABI bien definida que cubre el código C, pero las ABI que cubren la funcionalidad de C++ aún no son habituales.

A partir de GCC 3.2, las convenciones binarias de GCC para C++ se basan en una ABI de C++ escrita y neutral respecto al proveedor, diseñada específicamente para Itanium de 64 bits, pero que también incluye especificaciones genéricas aplicables a cualquier plataforma. Esta ABI de C++ también la implementan otros proveedores de compiladores en algunas plataformas, especialmente en sistemas GNU/Linux y BSD. Nos hemos esforzado mucho por proporcionar una ABI estable que sea compatible con futuras versiones de GCC, pero es posible que encontremos problemas que dificulten esto. Tales problemas podrían incluir interpretaciones diferentes de la ABI de C++ por parte de distintos proveedores, errores en la ABI o errores en la implementación de la ABI en distintos compiladores. La opción `-Wabi` de GCC avisa cuando G++ genera código que probablemente no sea compatible con la ABI de C++.

La biblioteca de C++ utilizada con un compilador de C++ incluye la biblioteca estándar de C++, con la funcionalidad definida en el estándar de C++, además del soporte de ejecución del lenguaje. El soporte de ejecución se incluye en una ABI de C++, pero no existe una ABI formal para la biblioteca estándar de C++. Dos implementaciones de esa biblioteca son interoperables si una sigue la ABI de facto de la otra y si ambas se construyen con el mismo compilador o con compiladores que se ajusten a la misma ABI para el compilador de C++ y el soporte de ejecución.

Cuando G++ y otro compilador de C++ se ajustan a la misma ABI de C++, pero las implementaciones de la biblioteca estándar de C++ que utilizan normalmente no siguen la misma ABI para dicha biblioteca, los archivos objeto construidos con esos compiladores solo pueden utilizarse en el mismo programa si emplean la misma biblioteca de C++. Esto requiere especificar la ubicación de los archivos de cabecera de la biblioteca de C++ al invocar el compilador cuya biblioteca habitual no se está utilizando. La ubicación de las cabeceras de C++ de GCC depende de cómo se configuró la construcción de GCC, pero puede verse utilizando la opción `-v` de G++. Con las opciones de configuración predeterminadas de G++ 3.3, la línea de compilación de un compilador de C++ distinto necesita incluir:

~~~
    -Igcc_install_directory/include/c++/3.3
~~~

De manera similar, compilar con G++ código que deba utilizar una biblioteca de C++ distinta de la biblioteca de C++ de GNU requiere especificar la ubicación de los archivos de cabecera de esa otra biblioteca.

La forma más sencilla de enlazar un programa para utilizar una biblioteca de C++ determinada consiste en utilizar un controlador de C++ que especifique esa biblioteca de C++ de forma predeterminada. El controlador `g++`, por ejemplo, indica al enlazador dónde encontrar la biblioteca de C++ de GCC (`libstdc++`), además de las otras bibliotecas y los archivos de inicio que necesita, en el orden adecuado.

Si un programa debe utilizar una biblioteca de C++ distinta y no es posible efectuar el enlace final mediante un controlador de C++ que utilice esa biblioteca de forma predeterminada, es necesario indicar a `g++` la ubicación y el nombre de esa biblioteca. También podría ser necesario especificar archivos de inicio diferentes y otras bibliotecas de soporte de ejecución, y suprimir el uso de las bibliotecas de soporte de GCC mediante una o varias de las opciones `-nostdlib`, `-nostartfiles` y `-nodefaultlibs`.

**Fin del capítulo 10.** El bloque `0349-11-gcov.texi` abre el capítulo 11, gcov.

---

[Anterior: capítulo 9, Características de GNU Objective-C](09-caracteristicas-objc.md) · [Índice](README.md) · [Siguiente: capítulo 11, gcov](11-gcov.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
