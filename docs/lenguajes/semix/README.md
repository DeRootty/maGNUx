# SEMIX — programación por herencia semiótica

> [Lenguajes](../README.md) · [Máquina semiótica](maquina-semiotica.md) · [Compatibilidad](compatibilidad.md) · [Antecedentes](antecedentes.md) · [Programa experimental](programa-experimental.md) · [Inicio](../../../README.md)

**Fecha:** 05-12-2026. **Estado:** denominación SEMIX aprobada expresamente por el autor, propuesta de lenguaje y horizonte de estándar. No hay gramática, compilador, runtime, especificación normativa ni certificación de conformidad publicados. La explicación SEMIOtics + unIX es la propuesta de nombre del asistente adoptada por el autor; disponibilidad jurídica y colisiones de nombre no investigadas.

Horizonte relacionado: [Testigos de ejecución y soberanía mantenible](../../manifesto/horizonte-testigos-semix.md).

## Delimitación vigente — 08-12-2026

**Precisión expresa del autor:** SEMIX es un lenguaje de programación que usa un framework que abstrae los desarrollos del metal. El framework ofrece las abstracciones de ingeniería; la máquina semiótica resuelve las propiedades conforme a los contratos. No son la misma entidad ni SEMIX es el motor de resolución. Se conserva la herencia semiótica, el fundamento POSIX como referencia y la posibilidad de modalidades nativas y portables; la máquina semiótica como horizonte de ejecución de una modalidad portable sigue siendo una hipótesis, no una obligación para todo programa.

No se identifica automáticamente el framework con Zamework: su relación, interfaces, gramática, adaptadores, compilación y runtime quedan abiertos. La abstracción del metal no elimina dependencias físicas ni garantiza portabilidad universal.

## Tesis

El autor plantea una abstracción de usuario que desvincula la ingeniería de aplicaciones de las particularidades del metal y la hace depender de la semiosis declarada. Puede usar recursos tradicionales cuando el contrato lo permite, pero la vía preferida consiste en que el código recaiga en la herencia del sector observado al compilar. El referente evolucionó de BASIC/Visual Basic/C# a un estándar semejante a Java, con máquina semiótica como horizonte de ejecución.

La independencia es de la lógica de la aplicación respecto a detalles materiales, no física. El kernel y los adaptadores se especializan para su arquitectura. La aplicación se dirige a significados, capacidades y condiciones contractuales. La ausencia de una capacidad no se enmascara por una interfaz nominalmente compatible.

## Entidades y competencias

| Entidad | Papel |
|---|---|
| maGNUx | Manifiesto y arquitectura de soberanía sistémica, primer marco de investigación |
| Zalty OS | Implementación experimental del manifiesto |
| [Zamework](../../../zalty/components/Dernel/zamework/README.md) | Marco de ingeniería, plantillas y superficies versionadas |
| [Trilobytes e IDE](../../../zalty/components/Trilobytes/ide/README.md) | Sesión DEV y arquetipado, derivación de contratos y ejecución experimental |
| SEMIX | Lenguaje de programación que utiliza un framework de abstracción del metal; aspirante a estándar |
| Framework de SEMIX | Abstracciones para la ingeniería de software; relación con Zamework por determinar |
| Máquina semiótica | Resolución contractual de propiedades; ejecución abstracta portable como hipótesis |

SEMIX no se define como exclusivo de maGNUx, Zalty o Linux. Otra arquitectura podría implementar el futuro estándar si acredita la semántica y las condiciones exigidas; esto no presupone adhesión, disponibilidad ni reconocimiento de otras comunidades. POSIX es fundamento de interoperabilidad e implementación inicial propuesto por el autor, no garantía de portabilidad binaria ni obligación de invocar directamente sus APIs en la lógica de aplicación.

## Herencia del sector observado

Se interpreta sector observado como el conjunto versionado de capacidades, significados, superficies y condiciones visibles al proyecto desde su arquetipo y objetivo de compilación. No equivale al inventario completo del host ni a una dirección RAM; tampoco a herencia de clases. Una observación no concede autoridad. La definición formal de sector, herencia, identidad y resolución de referencias queda abierta.

En compilación se estudia heredar el significado de ID–Action–Reaction, tipos, condiciones, versiones, dependencias, resultados y errores; no fijar en la modalidad portable una identidad RAM efímera o un dispositivo concreto. El compilador puede comprobar requisitos declarados y producir un artefacto con referencias, no garantizar disponibilidad o autorización futura. En ejecución, se resuelve la capacidad equivalente y se valida la vigencia del contrato con la autoridad competente. Los metadatos de trazabilidad no alteran automáticamente el token ID–Action–Reaction.

El IDE deriva tangencialmente contratos desde la plantilla para habilitar la ejecución experimental, dentro de las condiciones permitidas o solicitando nueva autorización. Esta derivación no otorga por sí misma permiso de despliegue. Los contratos de consumo y provisión son dimensiones distintas y combinables.

## Modalidades candidatas

- Nativa: compilación especializada por objetivo; portabilidad de fuente si la semántica se conserva.
- Portable: representación intermedia independiente de ISA, ejecutada por una máquina semiótica compatible.
- Interoperabilidad tradicional: llamadas POSIX u otras superficies autorizadas explícitamente, con dependencias y restricciones declaradas. No se convierte un escape nativo en una garantía portable ni se permite eludir la semiosis.

La traducción inicial a C, un frontal propio, Wasm como objetivo o un formato nuevo son alternativas de estudio, no decisiones. Tampoco se obliga a una VM para toda ejecución ni a usar SEMIX en los demonios constitutivos.

Ejemplo exclusivamente conceptual, sin gramática establecida:
~~~text
inherit session.storage
object Documento {
    action guardar(contenido) {
        storage.persist(contenido)
    }
}
~~~
El significado de persistir, sus garantías de durabilidad, privacidad, errores y ámbito han de estar definidos; almacenamiento local o remoto solo puede sustituirse si satisface esas condiciones y cuenta con autorización.

## Líneas de desarrollo

[Dos ámbitos de ingeniería](../../../zalty/components/Dernel/zamework/ambitos-ingenieria.md) · [Derivación contractual](../../relaciones/derivacion-contractual.md) · [Registro permanente](../../notas/PENDIENTES.md). El proyecto debe demostrar la suficiencia de la semiosis como abstracción antes de afirmar novedad, diseñar una gramática definitiva o construir una cadena completa de herramientas.

## Horizonte de acreditación — 12-12-2026

El autor establece SEMIX como lenguaje de desarrollo final de Trilobytes, tras alcanzar este una madurez razonable y realizar pruebas de depuración del motor SEMIX. Go o Rust son alternativas instrumentales iniciales aún no decididas. Se aprueba la inferencia asistida de que sostener el propio entorno de usuario mediante SEMIX constituye un hito de acreditación de la máquina semiótica, no una prueba ya realizada ni una obligación de implementar en SEMIX los demás componentes. Véase [hoja de ruta sysXinit](../../laboratorios/aula-estudios/sysxinit.md). Los criterios de madurez y equivalencia quedan pendientes.

## Justificación por dureza semiótica — 12-12-2026

El autor exige demostrar las ventajas principalmente semióticas de SEMIX frente a motores existentes utilizando únicamente cambios de lógica del programa. La dureza semiótica, denominación propuesta por el asistente y autorizada para publicación, designa provisionalmente la resistencia arquitectónica a asumir competencias semióticas. Distinguir programar la semiosis de ejecutar semióticamente; no presuponer que una VM propia sea necesaria o superior. Comparar motor existente sin modificar, motor adaptado y motor experimental propio bajo requisitos equivalentes. Si una ingeniería existente satisface los requisitos, favorecer su aprovechamiento conforme a no fragmentación sistémica. [Programa de contraste](programa-experimental.md) y [Aula de Estudios](../../laboratorios/aula-estudios/README.md). No se acredita todavía dureza ni ventaja.
