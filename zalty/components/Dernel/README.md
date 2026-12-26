# Dernel

> [Componentes](../README.md) · [Zalty OS](../../readme.md) · [maGNUx](../../../README.md)

Ámbito `radmin` (ADMIN) / Adminland / `deradmintty`: espacio de desarrollo de la administración y legitimidad contractual. Las interfaces y anclajes se formalizarán conforme avance la investigación.

**Estado:** espacio reservado para código fuente; sin implementación añadida en esta incorporación.

## Arranque, mantenimiento y retención en ADMIN

El servicio constitutivo **duped 01** constituye Adminland a partir de las condiciones preparadas por [xGNUpeD](../xGNUpeD/README.md). ADMIN está listo para su tramo cuando puede comprobar el contrato operativo y establecer las condiciones administrativas que necesitan sus dependientes: licencias, configuración de los demonios levantados por COMM y límites de operación, según corresponda. Ninguna de esas tareas le otorga autoridad material ROOT ni le permite sustituir a COMM.

| Resultado | Respuesta |
| --- | --- |
| **ADMIN listo** | Dernel licencia los servicios cuyas condiciones administrativas estén satisfechas y habilita el paso ordinario a [Trilobytes](../Trilobytes/README.md), que constituye Alfa/Userland. |
| **ADMIN no listo, con interfaz básica** | El fallo se atiende en mantenimiento ADMIN, en el entorno xSYSUpeD previsto para ese ámbito. La interfaz básica no debe depender del servicio administrativo que ha fallado. |
| **ADMIN sin interfaz utilizable** | xGNUpeD conserva el control desde su interfaz de mantenimiento COMM, en éxtasis ante el fallo de Dernel. Retiene los servicios que requieren ADMIN sin asumir sus atribuciones. |

Si ADMIN está operativo pero Trilobytes no llega a ofrecer un diagnóstico propio, Dernel puede retener la apertura de la sesión ordinaria desde la interfaz ADMIN. Si esta interfaz no está disponible, se vuelve a la interfaz anterior que siga operativa, dentro de su competencia. Se aplica la [regla común de dependencias y recuperación](../xMETUpeD/README.md#regla-común-para-los-demonios).

**Terminal ADMIN:** `deradmintty.bin` (`/>`) es el ejecutable previsto para xSYSUpeD, el entorno de mantenimiento de Dernel. La terminal conserva los límites de ADMIN y no sustituye a ROOT ni a COMM. [Regla común de terminales y derivación de fallos](../../../docs/arquitectura/08-anillos-anclajes-arranque.md#terminales-de-mantenimiento-y-derivación-de-fallos).

La actividad de Dernel no confiere por sí sola competencia de ADMIN. Para solicitarla se invoca a `duped 01`; el resultado queda sujeto al contrato. Véase la [Regla común de invocación y concesión](../../../docs/arquitectura/08-anillos-anclajes-arranque.md#invocación-y-concesión-de-competencia).

[Referencia conceptual](../../../docs/identidad/09-dernel.md) · [Política de licenciamiento](../../../LICENSING-AI.md)

## Superficies y madurez documental — 05-12-2026

[Glosario de superficies consumidas y expuestas](superficies/README.md) · [Ingeniería relacional](../../../docs/relaciones/README.md) · [Zalackware Rn](../../zalackware/README.md). 

Las nuevas entradas son candidatos de investigación, no interfaces acreditadas ni cambios a las condiciones de competencia y mantenimiento anteriores.

## Marco de desarrollo e integración

[Zamework / duped 02](zamework/README.md) (nombre e identificador de trabajo): mantenimiento del framework contractual para desarrolladores, sin absorber las competencias de ROOT o COMM. [IDE semiótico](../Trilobytes/ide/README.md) · [Corpus de servicios 02](../servicios-02/README.md).
