# Trilobytes

> [Componentes](../README.md) · [Zalty OS](../../readme.md) · [maGNUx](../../../README.md)

Constitución de Alfa / Userland / `derusertty`. Espacio de desarrollo de la coherencia, representación y mediación de sesión. Su transparencia contractual no implica privilegios indiscriminados.

**Estado:** espacio reservado para código fuente; sin implementación añadida en esta incorporación.

## Arranque de sesión, diagnóstico y retorno a ADMIN

El servicio constitutivo **pid 01** abre la sesión ordinaria cuando puede representar con coherencia los estados, capacidades y límites que le han declarado ROOT, COMM y ADMIN. La representación y las comprobaciones básicas no requieren la IA Alfabeth ni la habilitación de la intermediación. **Intermediar es una capacidad distinta del arranque**: requiere un mandato válido y delegaciones positivas, explícitas y vigentes de las tres autoridades. Una delegación de transparencia ausente o denegada impide la intermediación activa; no equivale por sí sola a un fallo de arranque. La apertura de sesión exige autenticación, licencia y autorizaciones ordinarias propias; la falta de transparencia no concede ni deniega automáticamente esa sesión. Si se suspende Alfabeth o se pierde una concesión, el modo básico y la sesión pueden conservarse mientras sus condiciones sigan satisfechas.

| Resultado | Respuesta |
| --- | --- |
| **Trilobytes listo** | Se abre la sesión ordinaria con las capacidades verificadas y autorizadas. Las no habilitadas no se presentan como disponibles. |
| **Trilobytes no listo, con interfaz básica** | Si dispone de un diagnóstico propio utilizable sin la función que ha fallado, lo presenta sin dar la sesión ordinaria por abierta ni arrogarse autoridad ROOT, COMM o ADMIN. No se presupone un modo de arranque adicional. |
| **Trilobytes sin interfaz utilizable** | [Dernel](../Dernel/README.md) conserva el control desde su interfaz de mantenimiento ADMIN. Queda en éxtasis ante el fallo de Trilobytes y retiene la apertura de sesión y sus dependientes. Si esa interfaz no está disponible, se recurre a la anterior que siga operativa. |

La retención de la sesión no implica detener servicios independientes que puedan seguir operando con seguridad y bajo su contrato. Se aplica la [regla común de dependencias y recuperación](../xMETUpeD/README.md#regla-común-para-los-demonios).

**Sesión y diagnóstico:** se propone reutilizar la TTY normal para `/$`. Si Trilobytes conserva su panel pero no puede abrir la sesión ordinaria, Alfa es el usuario de mantenimiento por defecto y Alfabeth es la IA. Alfa puede solicitar una intervención sustentada en evidencia, no asumir sus privilegios. Si el panel no responde, se conserva el retorno a la última interfaz competente. [Regla común de terminales y derivación de fallos](../../../docs/arquitectura/08-anillos-anclajes-arranque.md#terminales-de-mantenimiento-y-derivación-de-fallos).

La actividad de Trilobytes no habilita por sí sola la capacidad solicitada. Para solicitarla se invoca a `pid 01`; en intermediación siguen siendo necesarias las tres delegaciones y el mandato válido. Véase la [Regla común de invocación y concesión](../../../docs/arquitectura/08-anillos-anclajes-arranque.md#invocación-y-concesión-de-competencia).

[Referencia conceptual](../../../docs/identidad/08-trilobytes.md) · [Política de licenciamiento](../../../LICENSING-AI.md)

## Superficies y madurez documental — 05-12-2026

[Glosario de superficies consumidas y expuestas](superficies/README.md) · [Ingeniería relacional](../../../docs/relaciones/README.md) · [Zalackware Rn](../../zalackware/README.md). 

Las nuevas entradas son candidatos de investigación, no interfaces acreditadas ni cambios a las condiciones de competencia y mantenimiento anteriores.

## Sesión DEV y arquetipado contractual

[IDE semiótico](ide/README.md) · [Derivación tangencial](../../../docs/relaciones/derivacion-contractual.md). La plantilla del IDE y los contratos derivados habilitados dan contexto a la ejecución del desarrollo. No se identifica DEV con una nueva autoridad ni se asigna definitivamente pid 02. [Corpus de servicios 02](../servicios-02/README.md).
