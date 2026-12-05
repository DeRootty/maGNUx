# 5. Comportamiento de C++ definido por la implementación

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción completa según la cola Texinfo, bloque 0175; cotejada con el [HTML oficial de GCC 16.1.0](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/C_002b_002b-Implementation.html), pendiente de revisión humana. Traducción no oficial asistida por IA.
**Original:** [implement-cxx.texi, líneas 1–62](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/implement-cxx.texi#L1-L62), blob `19af6d9eb183eb28425b94ba52ae0d17303a3233`.
Copyright © 2009–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0175, implement-cxx.texi 1–62 -->

<!-- @node C++ Implementation
@chapter C++ Implementation-Defined Behavior
@cindex implementation-defined behavior, C++ language -->

Una implementación conforme con ISO C++ debe documentar el comportamiento que ha elegido en cada uno de los ámbitos que la norma designa como «definidos por la implementación». A continuación se enumeran todos esos ámbitos, con las secciones correspondientes de las normas ISO/IEC 14882:1998 e ISO/IEC 14882:2003. Algunos se definen por la implementación en una sola versión de la norma.

Algunas decisiones dependen de la interfaz binaria de aplicaciones (ABI) fijada externamente para la plataforma, incluidas las codificaciones de caracteres estándar, y GCC se ajusta a ella. Más abajo se indican como «Determinado por la ABI». Véanse la [compatibilidad binaria](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Compatibility.html) y las [referencias de GCC](https://gcc.gnu.org/readings.html). Algunas decisiones se documentan en el manual del preprocesador; véase [Comportamiento definido por la implementación](https://gcc.gnu.org/onlinedocs/cpp/Implementation-defined-behavior.html). Otras se documentan en el [capítulo correspondiente al lenguaje C](04-comportamiento-c.md). Algunas corresponden a la biblioteca y al sistema operativo, o a otro entorno cuando se compila para un entorno independiente. Consúltese su documentación para más detalles.

<!-- @menu
* Conditionally-supported behavior::
* Exception handling::
@end menu -->

- [5.1. Comportamiento admitido de forma condicional](#51-comportamiento-admitido-de-forma-condicional)
- [5.2. Manejo de excepciones](#52-manejo-de-excepciones)

<!-- @node Conditionally-supported behavior
@section Conditionally-Supported Behavior -->

## 5.1. Comportamiento admitido de forma condicional

*Cada implementación debe incluir documentación que identifique todas las construcciones de soporte condicional que no admite* (C++0x 1.4).

<!-- @itemize @bullet -->

- **Si se admite pasar como argumento a `...` un objeto de tipo clase con un constructor de copia o un destructor no trivial** (C++0x 5.2.2).

  Se admite este paso de argumentos. Se utiliza el mismo mecanismo de paso por referencia invisible que para los argumentos ordinarios de función de esos tipos.

<!-- @end itemize -->

<!-- @node Exception handling
@section Exception Handling -->

## 5.2. Manejo de excepciones

<!-- @itemize @bullet -->

- **Cuando no se encuentra un manejador de excepciones que coincida, queda definido por la implementación si se desenrolla la pila antes de llamar a `std::terminate()`** (C++98 15.5.1).

  No se desenrolla la pila antes de llamar a `std::terminate`.

<!-- @end itemize -->

---

[Anterior: capítulo 4, Comportamiento de C definido por la implementación](04-comportamiento-c.md) · [Índice](README.md) · [Siguiente: capítulo 6](06-extensiones-c.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
