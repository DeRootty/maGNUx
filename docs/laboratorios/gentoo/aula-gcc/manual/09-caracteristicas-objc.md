# 9. Características de GNU Objective-C

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial, bloque 0343, apartados 9.1–9.2. Traducción no oficial asistida por IA, pendiente de revisión humana y cotejo HTML íntegro.
**Original:** [objc.texi, líneas 1–280](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/objc.texi#L1-L280), blob `b87f9db480a6d8249f896ed06885d9b908aec710`.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0343, objc.texi 1–280 -->
<a id="bloque-0343"></a>

<!-- @node Objective-C -->
<!-- @comment node-name, next, previous, up -->
<!-- @chapter GNU Objective-C Features -->

Este documento tiene por objeto describir algunas características de GNU Objective-C. No pretende enseñar Objective-C. Existen varios recursos en Internet que presentan el lenguaje.

<!--
@menu
* GNU Objective-C runtime API::
* Executing code before main::
* Type encoding::
* Garbage Collection::
* Constant string objects::
* compatibility_alias::
* Exceptions::
* Synchronization::
* Fast enumeration::
* Messaging with the GNU Objective-C runtime::
@end menu
-->

## 9.1. API del entorno de ejecución de GNU Objective-C

<!-- @node GNU Objective-C runtime API -->

Este apartado es específico del entorno de ejecución de GNU Objective-C. Si utiliza un entorno de ejecución distinto, puede omitirlo.

El entorno de ejecución de GNU Objective-C proporciona una API que permite interactuar con el sistema de ejecución de Objective-C, consultar las estructuras activas en tiempo de ejecución e incluso manipularlas. Esto permite, por ejemplo, inspeccionar y recorrer clases, métodos y protocolos; definir nuevas clases o nuevos métodos, e incluso modificar clases o protocolos existentes.

Si utiliza una biblioteca «Foundation» como GNUstep-Base, esta le proporcionará un amplio conjunto de funcionalidades para realizar la mayor parte de las tareas de inspección, y probablemente solo necesite acceso directo a la API del entorno de ejecución de GNU Objective-C para definir nuevas clases o métodos.

<!--
@menu
* Modern GNU Objective-C runtime API::
* Traditional GNU Objective-C runtime API::
@end menu
-->

### 9.1.1. API moderna del entorno de ejecución de GNU Objective-C

<!-- @node Modern GNU Objective-C runtime API -->

El entorno de ejecución de GNU Objective-C proporciona una API similar a la que ofrece el entorno de ejecución de Objective-C «Objective-C 2.0» de Apple/NeXT. La API está documentada en los archivos de cabecera públicos del entorno de ejecución de GNU Objective-C:

- `objc/objc.h`: es la cabecera básica de Objective-C, que define los tipos básicos de Objective-C, como `id`, `Class` y `BOOL`. Debe incluir esta cabecera para hacer casi cualquier cosa con Objective-C.
- `objc/runtime.h`: esta cabecera declara la mayoría de las funciones de la API pública del entorno de ejecución que permiten inspeccionar y manipular las estructuras de datos del entorno de ejecución de Objective-C. Estas funciones están bastante estandarizadas entre los entornos de ejecución de Objective-C y son casi idénticas a las del entorno de ejecución de Objective-C de Apple/NeXT. No declara funciones de ciertas áreas especializadas (construcción y reenvío de invocaciones de mensajes, gestión de hilos), que se encuentran en las demás cabeceras que se indican a continuación. Debe incluir `objc/objc.h` y `objc/runtime.h` para utilizar cualquiera de las funciones, como `class_getName()`, declaradas en `objc/runtime.h`.
- `objc/message.h`: esta cabecera declara funciones públicas utilizadas para construir, descomponer y reenviar invocaciones de mensajes. Como el envío de mensajes se realiza de manera bastante distinta en diferentes entornos de ejecución, las funciones de esta cabecera son específicas de la implementación del entorno de ejecución de GNU Objective-C.
- `objc/objc-exception.h`: esta cabecera declara algunas funciones públicas relacionadas con las excepciones de Objective-C. Por ejemplo, las funciones de esta cabecera permiten lanzar una excepción de Objective-C desde código C/C++ ordinario.
- `objc/objc-sync.h`: esta cabecera declara algunas funciones públicas relacionadas con la sintaxis `@synchronized()` de Objective-C, que permiten emular un bloque `@synchronized()` de Objective-C en código C/C++ ordinario.
- `objc/thr.h`: esta cabecera declara una capa de la API pública del entorno de ejecución para la gestión de hilos que solo proporciona el entorno de ejecución de GNU Objective-C. Declara funciones como `objc_mutex_lock()`, que proporcionan un conjunto de funciones de gestión de hilos independiente de la plataforma.

Los archivos de cabecera contienen documentación detallada de cada función de la API del entorno de ejecución de GNU Objective-C.

### 9.1.2. API tradicional del entorno de ejecución de GNU Objective-C

<!-- @node Traditional GNU Objective-C runtime API -->

El entorno de ejecución de GNU Objective-C proporcionaba anteriormente una API diferente, que llamamos API «tradicional» del entorno de ejecución de GNU Objective-C. Las funciones pertenecientes a esta API son fáciles de reconocer porque utilizan una convención de nombres distinta, como `class_get_super_class()` (API tradicional) en lugar de `class_getSuperclass()` (API moderna). El software que utiliza esta API incluye el archivo `objc/objc-api.h`, donde está declarada.

A partir de GCC 4.7.0, la API tradicional del entorno de ejecución de GNU ya no está disponible.

## 9.2. `+load`: ejecución de código antes de `main`

<!-- @node Executing code before main -->

Este apartado es específico del entorno de ejecución de GNU Objective-C. Si utiliza un entorno de ejecución distinto, puede omitirlo.

El entorno de ejecución de GNU Objective-C proporciona un mecanismo que permite ejecutar código antes de que la ejecución del programa entre en la función `main`. El código se ejecuta por cada clase y por cada categoría, mediante un método especial de clase, `+load`.

Este mecanismo resulta muy útil si desea inicializar variables globales a las que el programa pueda acceder directamente, sin enviar antes un mensaje a la clase. La forma habitual de inicializar variables globales, en el método `+initialize`, podría no ser útil porque `+initialize` solo se invoca cuando se envía el primer mensaje a un objeto de clase, lo que en algunos casos podría ser demasiado tarde.

Suponga, por ejemplo, que tiene una clase `FileStream` que declara `Stdin`, `Stdout` y `Stderr` como variables globales, del modo siguiente:

~~~objc
FileStream *Stdin = nil;
FileStream *Stdout = nil;
FileStream *Stderr = nil;

@implementation FileStream

+ (void)initialize
{
    Stdin = [[FileStream new] initWithFd:0];
    Stdout = [[FileStream new] initWithFd:1];
    Stderr = [[FileStream new] initWithFd:2];
}

/* Other methods here */
@end
~~~

En este ejemplo, la inicialización de `Stdin`, `Stdout` y `Stderr` en `+initialize` se produce demasiado tarde. El programador puede enviar un mensaje a uno de estos objetos antes de que las variables se hayan inicializado realmente, enviando así mensajes al objeto `nil`. El método `+initialize` que inicializa efectivamente las variables globales no se invoca hasta que se envía el primer mensaje al objeto de clase. La solución exigiría que estas variables se inicializaran justo antes de entrar en `main`.

La solución correcta del problema anterior consiste en utilizar el método `+load` en lugar de `+initialize`:

~~~objc
@implementation FileStream

+ (void)load
{
    Stdin = [[FileStream new] initWithFd:0];
    Stdout = [[FileStream new] initWithFd:1];
    Stderr = [[FileStream new] initWithFd:2];
}

/* Other methods here */
@end
~~~

`+load` es un método que las categorías no sobrescriben. Si tanto una clase como una categoría de dicha clase implementan `+load`, se invocan ambos métodos. Esto permite realizar inicializaciones adicionales en una categoría.

Este mecanismo no pretende sustituir a `+initialize`. Debe conocer sus limitaciones cuando decida utilizarlo en lugar de `+initialize`.

<!--
@menu
* What you can and what you cannot do in +load::
@end menu
-->

### 9.2.1. Qué puede y qué no puede hacer en `+load`

<!-- @node What you can and what you cannot do in +load -->

`+load` debe utilizarse únicamente como último recurso. Como se ejecuta muy pronto, la mayor parte de los mecanismos del entorno de ejecución de Objective-C no estarán preparados cuando se ejecute `+load`; por tanto, `+load` funciona mejor para ejecutar código C independiente del entorno de ejecución de Objective-C.

La implementación de `+load` en el entorno de ejecución de GNU garantiza lo siguiente:

- Puede escribir cualquier código C que desee.
- Puede asignar memoria a objetos y enviarles mensajes cuando su clase está implementada en el mismo archivo.
- La implementación de `+load` de todas las superclases de una clase se ejecuta antes de que se ejecute el `+load` de dicha clase.
- La implementación de `+load` de una clase se ejecuta antes que la implementación de `+load` de cualquier categoría.

En particular, no se garantizan las siguientes operaciones, aunque puedan funcionar en un caso concreto:

- Asignar memoria a objetos arbitrarios o enviarles mensajes.
- Asignar memoria a objetos o enviarles mensajes cuando sus clases tienen una categoría implementada en el mismo archivo.
- Enviar mensajes a cadenas constantes de Objective-C (`@"this is a constant string"`).

Al escribir el `+load` de una clase, no debe presuponer nada sobre la recepción de `+load` en clases hermanas. No se garantiza el orden en que las clases hermanas reciben `+load`.

El orden en el que se invocan `+load` y `+initialize` puede resultar problemático si dicho orden importa. Si no asigna memoria a objetos dentro de `+load`, se garantiza que `+load` se invoque antes que `+initialize`. Si crea un objeto dentro de `+load`, el método `+initialize` de la clase del objeto se invoca aunque no se haya invocado `+load`. Observe que, si invoca explícitamente `+load` en una clase, se invocará primero `+initialize`. Para evitar posibles problemas, intente implementar solo uno de estos métodos.

El método `+load` también se invoca cuando se carga dinámicamente un paquete (bundle) en un programa en ejecución. Esto sucede automáticamente, sin ninguna operación por su parte. Cuando escriba paquetes y necesite escribir `+load`, podrá crear objetos y enviar mensajes de forma segura a aquellos cuyas clases ya existan en el programa en ejecución. Las mismas restricciones anteriores se aplican a las clases definidas en el paquete.

**Punto de continuación:** bloque `0344-09-objc.texi`, desde la línea 281 de `objc.texi`.

---

[Anterior: capítulo 8, Extensiones del lenguaje C++](08-extensiones-cpp.md) · [Índice](README.md)
