# GNU GPLv3 — traducción informativa no oficial (parte 1/4)

> [Presentación y guía](gpl-informativa.md) · [Original inglés íntegro](originales/gpl_v3.texi) · [Edición y licencia](00-edicion-y-licencia.md) · [Parte siguiente](gpl-traduccion-0371.md)

**Fuente:** `gcc/doc/include/gpl_v3.texi`, GCC 16.1.0, líneas 1–202, bloque 0370, blob `4193d6fd55d4a590aa0a6cfcf6dbe88f65ddbeaa`. Traducción adicional no oficial asistida, pendiente de cotejo y revisión humana; no sustituye al original inglés. Los comandos Texinfo, avisos repetidos y metadatos de man se preservan en el archivo original íntegro. La licencia del manual GCC es GFDL, no GPLv3.

**Licencia Pública General de GNU**

Versión 3, 29 de junio de 2007.

Copyright © 2007 Free Software Foundation, Inc. <https://www.fsf.org>

Se permite a toda persona copiar y distribuir copias literales de este documento de licencia, pero no se permite modificarlo.

## Preámbulo

La Licencia Pública General de GNU es una licencia libre, de copyleft, para software y otras clases de obras.

Las licencias de la mayoría del software y de otras obras prácticas están diseñadas para privarle de su libertad de compartir y modificar las obras. Por el contrario, la Licencia Pública General de GNU pretende garantizar su libertad de compartir y modificar todas las versiones de un programa, para asegurar que siga siendo software libre para todos sus usuarios. Nosotros, la Free Software Foundation, utilizamos la Licencia Pública General de GNU para la mayor parte de nuestro software; se aplica también a cualquier otra obra publicada de este modo por sus autores. Usted también puede aplicarla a sus programas.

Cuando hablamos de software libre, nos referimos a la libertad, no al precio. Nuestras Licencias Públicas Generales están diseñadas para asegurar que usted tenga la libertad de distribuir copias de software libre (y cobrar por ellas si lo desea), que reciba el código fuente o pueda obtenerlo si lo desea, que pueda modificar el software o utilizar partes de él en nuevos programas libres, y que sepa que puede hacer estas cosas.

Para proteger sus derechos, necesitamos impedir que otros le nieguen esos derechos o le pidan que renuncie a ellos. Por tanto, usted tiene ciertas responsabilidades si distribuye copias del software o si lo modifica: responsabilidades de respetar la libertad de los demás.

Por ejemplo, si distribuye copias de un programa de esta clase, ya sea gratuitamente o a cambio de una remuneración, debe transmitir a los destinatarios las mismas libertades que usted recibió. Debe asegurarse de que ellos también reciban o puedan obtener el código fuente. Y debe mostrarles estos términos para que conozcan sus derechos.

Los desarrolladores que utilizan la GNU GPL protegen sus derechos mediante dos pasos: (1) hacen valer los derechos de autor sobre el software y (2) le ofrecen esta Licencia que le concede permiso legal para copiarlo, distribuirlo y/o modificarlo.

Para proteger a desarrolladores y autores, la GPL explica claramente que no existe garantía para este software libre. Por el bien tanto de los usuarios como de los autores, la GPL exige que las versiones modificadas se marquen como modificadas, de modo que sus problemas no se atribuyan erróneamente a los autores de versiones anteriores.

Algunos dispositivos están diseñados para negar a los usuarios la posibilidad de instalar o ejecutar versiones modificadas del software que contienen, aunque el fabricante sí pueda hacerlo. Esto es fundamentalmente incompatible con el objetivo de proteger la libertad de los usuarios de modificar el software. El patrón sistemático de tales abusos se da en el ámbito de los productos destinados al uso de particulares, que es precisamente donde resulta más inaceptable. Por ello, hemos diseñado esta versión de la GPL para prohibir esa práctica respecto de dichos productos. Si problemas de esta clase surgen de manera sustancial en otros ámbitos, estamos dispuestos a extender esta disposición a esos ámbitos en futuras versiones de la GPL, según sea necesario para proteger la libertad de los usuarios.

Por último, todo programa está constantemente amenazado por las patentes de software. Los Estados no deberían permitir que las patentes restrinjan el desarrollo y el uso de software en ordenadores de propósito general, pero en aquellos que lo hacen deseamos evitar el peligro especial de que las patentes aplicadas a un programa libre puedan convertirlo de hecho en propietario. Para impedirlo, la GPL asegura que las patentes no puedan utilizarse para convertir el programa en no libre.

A continuación figuran los términos y condiciones precisos para la copia, distribución y modificación.

## TÉRMINOS Y CONDICIONES

### 0. Definiciones

«Esta Licencia» se refiere a la versión 3 de la Licencia Pública General de GNU.

«Derechos de autor» significa también las leyes análogas a las de derechos de autor que se aplican a otras clases de obras, como las máscaras de semiconductores.

«El Programa» se refiere a cualquier obra susceptible de protección por derechos de autor licenciada bajo esta Licencia. Cada licenciatario es interpelado como «usted». Los «licenciatarios» y los «destinatarios» pueden ser personas físicas u organizaciones.

«Modificar» una obra significa copiar de ella o adaptar toda la obra o parte de ella de una manera que requiera autorización conforme a los derechos de autor, distinta de realizar una copia exacta. La obra resultante se denomina «versión modificada» de la obra anterior u obra «basada en» la obra anterior.

Una «obra cubierta» significa el Programa sin modificar o una obra basada en el Programa.

«Propagar» una obra significa realizar con ella cualquier acto que, sin autorización, le haría directa o secundariamente responsable de una infracción conforme a la legislación aplicable de derechos de autor, excepto ejecutarla en un ordenador o modificar una copia privada. La propagación incluye la copia, la distribución (con o sin modificación), la puesta a disposición del público y, en algunos países, también otras actividades.

«Transmitir» una obra significa cualquier clase de propagación que permita a otras partes realizar o recibir copias. La mera interacción con un usuario a través de una red informática, sin transferencia de una copia, no constituye transmisión.

Una interfaz de usuario interactiva muestra «Avisos Legales Apropiados» en la medida en que incluye un elemento de fácil acceso y claramente visible que (1) muestra un aviso de derechos de autor apropiado y (2) informa al usuario de que no existe garantía para la obra (excepto en la medida en que se proporcionen garantías), de que los licenciatarios pueden transmitir la obra bajo esta Licencia y de cómo consultar una copia de esta Licencia. Si la interfaz presenta una lista de órdenes u opciones de usuario, como un menú, un elemento destacado de la lista cumple este criterio.

### 1. Código fuente

El «código fuente» de una obra significa la forma preferida de la obra para realizar modificaciones en ella. «Código objeto» significa cualquier forma de una obra que no sea código fuente.

Una «Interfaz Estándar» significa una interfaz que es un estándar oficial definido por un organismo de normalización reconocido o, en el caso de interfaces especificadas para un lenguaje de programación concreto, una interfaz ampliamente utilizada entre los desarrolladores que trabajan en ese lenguaje.

Las «Bibliotecas del Sistema» de una obra ejecutable incluyen todo aquello, distinto de la obra en su conjunto, que (a) se incluye en la forma normal de empaquetar un Componente Principal, pero que no forma parte de dicho Componente Principal, y (b) sirve únicamente para permitir el uso de la obra con ese Componente Principal, o para implementar una Interfaz Estándar cuya implementación esté disponible al público en forma de código fuente. Un «Componente Principal», en este contexto, significa un componente esencial principal (kernel, sistema de ventanas, etc.) del sistema operativo específico (si lo hay) en el que se ejecuta la obra ejecutable, o un compilador utilizado para producir la obra, o un intérprete de código objeto utilizado para ejecutarla.

El «Código Fuente Correspondiente» de una obra en forma de código objeto significa todo el código fuente necesario para generar, instalar y (en el caso de una obra ejecutable) ejecutar el código objeto y para modificar la obra, incluidos los scripts que controlan esas actividades. Sin embargo, no incluye las Bibliotecas del Sistema de la obra, ni herramientas de propósito general o programas libres disponibles de manera general que se utilicen sin modificar para realizar esas actividades, pero que no formen parte de la obra. Por ejemplo, el Código Fuente Correspondiente incluye los archivos de definición de interfaces asociados con los archivos fuente de la obra, y el código fuente de bibliotecas compartidas y subprogramas enlazados dinámicamente que la obra esté diseñada específicamente para requerir, por ejemplo, mediante una comunicación estrecha de datos o de flujo de control entre dichos subprogramas y otras partes de la obra.

El Código Fuente Correspondiente no tiene por qué incluir nada que los usuarios puedan regenerar automáticamente a partir de otras partes del Código Fuente Correspondiente.

El Código Fuente Correspondiente de una obra en forma de código fuente es esa misma obra.

### 2. Permisos básicos

Todos los derechos concedidos bajo esta Licencia se conceden durante el plazo de los derechos de autor sobre el Programa y son irrevocables siempre que se cumplan las condiciones establecidas. Esta Licencia afirma expresamente su permiso ilimitado para ejecutar el Programa sin modificar. El resultado de ejecutar una obra cubierta queda cubierto por esta Licencia únicamente si dicho resultado, dado su contenido, constituye una obra cubierta. Esta Licencia reconoce sus derechos de uso legítimo (fair use) u otros equivalentes, tal como los establece la legislación de derechos de autor.

Puede realizar, ejecutar y propagar obras cubiertas que no transmita, sin condiciones mientras su licencia siga vigente por lo demás. Puede transmitir obras cubiertas a otros con el único propósito de que realicen modificaciones exclusivamente para usted, o le proporcionen medios para ejecutar esas obras, siempre que cumpla los términos de esta Licencia al transmitir todo material cuyos derechos de autor no controle. Quienes de ese modo realicen o ejecuten las obras cubiertas para usted deben hacerlo exclusivamente en su nombre, bajo su dirección y control, en condiciones que les prohíban realizar copias de su material protegido por derechos de autor fuera de su relación con usted.

La transmisión en cualesquiera otras circunstancias se permite únicamente bajo las condiciones establecidas más abajo. No se permite sublicenciar; la sección 10 hace innecesaria la sublicencia.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
