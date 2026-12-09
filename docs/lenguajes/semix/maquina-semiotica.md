# Máquina semiótica — horizonte de ejecución SEMIX

> [SEMIX](README.md) · [Compatibilidad](compatibilidad.md) · [Experimentos](programa-experimental.md)

**Postulado del autor:** observar SEMIX como posibilidad de ejecución en una máquina semiótica equivalente conceptualmente a una máquina virtual. **Propuesta asistida:** SVM (Semiotic Virtual Machine) como abreviatura provisional, no aprobada como nombre definitivo. No se identifica con un hipervisor, KVM, emulación de un procesador ni con una cuarta autoridad. No se decide su estrato, servicio 02, topología o implementación.

## Resolución contractual — precisión vigente del 08-12-2026

La máquina semiótica resuelve las [cuatro propiedades sistémicas](../../identidad/07-xgnuped.md) según lo pactado en los contratos: distributiva, conmutativa, comunicativa y asociativa. Identidad y simetría son condiciones de esas propiedades. Una resolución contrasta lo pactado con el estado computacional observado y la acción solicitada; no crea autoridad, no garantiza factibilidad ni modifica unilateralmente un contrato. Las autoridades competentes conservan la concesión y el kernel la protección material.

SEMIX es el lenguaje; su framework abstrae los desarrollos del metal. La máquina semiótica no se identifica con ninguno. El diagrama de ejecución portable y las funciones MS-01 a MS-06 conservadas abajo son candidatos de realización, no definición exhaustiva de la máquina ni runtime acreditado. Quedan por decidir su implantación y el vínculo concreto con el framework.

~~~text
Fuente SEMIX + sector observado + arquetipo contractual
                 |
       compilación / validación
                 |
     objeto semiótico portable (candidato)
                 |
           máquina semiótica
                 |
   resolución de capacidades y contratos vigentes
                 |
  superficies autorizadas / adaptación del anfitrión
                 |
         kernel especializado / metal
~~~

El diagrama es una relación lógica, no la ruta obligatoria de cada llamada. La máquina semiótica es consumidora de capacidades del sistema y no sustituye la declaración de las autoridades. Se distingue plataforma abstracta de ejecución, resolución de significados, concesión efectiva y evidencia. Los mecanismos de control del anfitrión forman parte de la frontera de confianza; un manifiesto no impone por sí solo restricciones.

## Responsabilidades candidatas

| ID | Función | Condición de estudio |
|---|---|---|
| MS-01 | cargar y verificar objeto | versión, formato, integridad, requisitos y procedencia |
| MS-02 | resolver importaciones semióticas | equivalencia del significado y condiciones, no solo nombres |
| MS-03 | comprobar autorización vigente | identidad, alcance, revisión y contexto |
| MS-04 | ejecutar lógica y mediar operaciones | control efectivo de memoria, recursos y llamadas externas |
| MS-05 | observar Reaction y estado | resultado esperado frente a observado, fallos explícitos |
| MS-06 | conservar evidencia y continuidad | sin secretos, diagnóstico de incompatibilidad y revocación |

IDs de fichas de estudio, no ABI ni API ya disponible. El código portable puede requerir perfiles o extensiones; las extensiones no deben anunciarse como núcleo universal. Propuesta de ejecución: validar antes de cargar, resolver de forma controlada, comprobar permisos también en operaciones sensibles, revocar o invalidar según contrato, no autorizar silenciosamente una sustitución. La máquina puede usar adaptadores POSIX y de otras plataformas; las llamadas tradicionales permitidas conservan sus límites y pueden reducir portabilidad.

## Formato y ejecución: alternativas

Interpretación, AOT, JIT, compilación a C y objetivos intermedios existentes son alternativas de investigación. No se prescribe bytecode propio, recolector, modelo de memoria, tipos, ABI, FFI, lenguaje de implementación ni ubicación exacta. La equivalencia de comportamientos nativo/portable requiere pruebas. Si se permite FFI, se deben comprobar sus efectos y evitar que el código nativo eluda el control del runtime.

Un objeto candidato podría acompañarse de versión de lenguaje, perfil, capacidades requeridas y ofrecidas, condiciones contractuales, dependencias, huella y evidencia de construcción. No incluir secretos ni dar a la declaración del propio objeto autoridad para conceder permisos. La especificación de formato vendrá después de demostrar una operación mínima.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md)

<!-- magnux:navigation:end -->

## Reporte de aplicaciones no Z

El [desarrollo sobre dernelización](../../manifesto/horizonte-dernelizacion.md) distingue semiosis sistémica, participación nativa y revelación por Alfabeth a través de Alfa; no fija runtime ni topología.
