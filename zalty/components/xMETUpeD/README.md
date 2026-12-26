# xMETUpeD

> [Componentes](../README.md) · [Zalty OS](../../readme.md) · [maGNUx](../../../README.md)

Capa constitutiva de `root` (ROOT) / Rootland / `derootty` sobre el kernel instrumental. No equivale al kernel ni implica modificarlo.

El servicio constitutivo propio de xMETUpeD es xuped 01. SysVinit es la primera referencia de reingeniería, junto con otros sistemas init; véase el [programa común](../../reingenieria/README.md).

**Estado:** espacio reservado para código fuente; sin implementación añadida en esta incorporación.

## Salvedad de diseño: semiosis mínima y anclajes en Linux

La primera vía es levantar xMETUpeD sobre el kernel Linux de referencia, sin modificarlo. xMETUpeD aporta la semiosis mínima del ámbito ROOT: interpreta el contrato, invoca las operaciones del kernel a través de sus interfaces y verifica sus resultados. Linux no tiene que interpretar el contrato ni haber sido diseñado para la semiosis.

Esta vía es una hipótesis que se debe comprobar en el equipo y en la fase de arranque o mantenimiento donde haga falta. Solo se estudiará un anclaje en el kernel si se identifica una operación imprescindible que xMETUpeD no pueda realizar, observar o verificar mediante las interfaces existentes en esa fase. La carencia demostrada determinará qué anclaje mínimo se necesita y en qué punto tendría sentido incorporarlo. No se presupone que haga falta modificar Linux ni que sus interfaces actuales basten.

## Protección del arranque: mantenimiento ROOT, éxtasis y pánico

Los servicios y demonios que dependen de la semiosis mínima solo se levantan en el arranque normal cuando xMETUpeD la ha completado. Si la carga no llega a ese punto, importa distinguir quién conserva el control y qué puede hacer:

| Estado | Cuándo se aplica | Qué hace el sistema |
| --- | --- | --- |
| **Mantenimiento ROOT** | xMETUpeD arranca, pero no consigue completar la semiosis mínima. | xMETUpeD abre su interfaz básica de diagnóstico y mantenimiento. Esa interfaz debe poder funcionar sin la semiosis que ha fallado. No se levanta la cadena de servicios que depende de ella. |
| **Éxtasis** | xMETUpeD no llega a arrancar y el kernel aún puede mantener un estado seguro. | El kernel conserva el control y retiene la carga de los servicios dependientes de xMETUpeD. Si existe una vía de diagnóstico o recuperación, debe ser independiente de xMETUpeD. |
| **Pánico** | El kernel no puede sostener ni siquiera un estado seguro. | Se detiene la carga. No se presupone que quede disponible una interfaz de mantenimiento. |

El **éxtasis** es una decisión de protección, no una pérdida de control: el kernel sigue operativo, pero no autoriza el siguiente paso. Es un estado de diseño de maGNUx, no un modo que se dé por implementado en Linux. Esta distinción no altera el orden de trabajo: primero se prueban las interfaces existentes y solo una carencia demostrada justifica estudiar un anclaje.

## Continuidad hacia COMM

El servicio constitutivo **xuped 01** habilita el paso a [xGNUpeD](../xGNUpeD/README.md) cuando se ha comprobado la semiosis mínima de ROOT y las interfaces que COMM necesita para iniciar su tramo. Que el proceso exista o que responda su terminal básica no acredita esa condición.

Si xMETUpeD está operativo y xGNUpeD no llega a ofrecer una interfaz propia de mantenimiento, **xMETUpeD queda en éxtasis ante el fallo de xGNUpeD**: conserva el control mediante su interfaz ROOT y retiene la carga que depende de COMM. Eso no significa que xMETUpeD haya fallado ni que pueda asumir atribuciones de COMM. Si xGNUpeD sí puede atender el fallo con su propia interfaz, se usa mantenimiento COMM. Si quien no llega a iniciar es xMETUpeD, la retención corresponde al kernel en los términos de la sección anterior.

### Regla común para los demonios

Cada demonio declara sus dependencias indispensables, la evidencia de que está listo, si tiene una interfaz básica utilizable sin la capacidad que puede fallar y qué interfaz anterior recibe el fallo si la propia no está disponible. Hay tres resultados: continuar cuando se comprueba que está listo; atender el fallo en mantenimiento propio cuando sea posible; o retener el paso en la última interfaz operativa con competencia para hacerlo.

El éxtasis se atribuye a quien **retiene el paso**, y el fallo, a quien **no está listo**. Se retienen los dependientes directos e indirectos de la capacidad fallida, no los servicios independientes que puedan seguir funcionando con seguridad y dentro de su contrato. El control de recuperación no transfiere autoridad. La decisión debe dejar constancia del componente que no está listo, la condición incumplida y la interfaz que queda disponible, siempre que sea posible conservar esa evidencia. Para reanudar se vuelve a comprobar la condición que detuvo el paso. El pánico queda reservado a la imposibilidad del kernel de sostener un estado seguro.

**Terminal ROOT:** `derootty.bin` (`/#`) es el ejecutable previsto para mantenimiento material. Su disponibilidad no depende de COMM, ADMIN ni Alfa. [Regla común de terminales y derivación de fallos](../../../docs/arquitectura/08-anillos-anclajes-arranque.md#terminales-de-mantenimiento-y-derivación-de-fallos).

La actividad de xMETUpeD no confiere por sí sola competencia de ROOT. Para solicitarla se invoca a `xuped 01`; el resultado queda sujeto al contrato. Véase la [Regla común de invocación y concesión](../../../docs/arquitectura/08-anillos-anclajes-arranque.md#invocación-y-concesión-de-competencia).

[Referencia conceptual](../../../docs/arquitectura/08-anillos-anclajes-arranque.md) · [Política de licenciamiento](../../../LICENSING-AI.md)

## Superficies y madurez documental — 05-12-2026

[Glosario de superficies consumidas y expuestas](superficies/README.md) · [Ingeniería relacional](../../../docs/relaciones/README.md) · [Zalackware Rn](../../zalackware/README.md). [Primer hito ROOT](../../reingenieria/constitucion-userland/01-hito-root.md) · [Protocolo semilla](../../reingenieria/constitucion-userland/02-protocolo-semilla.md).

Las nuevas entradas son candidatos de investigación, no interfaces acreditadas ni cambios a las condiciones de competencia y mantenimiento anteriores.

## Primer consumidor semiótico: xuped 02

[Zortage](zortage/README.md) · [Repositorios y alcance contractual](zortage/repositorios.md). Asignación expresa del autor: primer servicio levantado que reconoce los contratos declarados por xMETUpeD en instalación y mantenimiento. Su alcance transversal no confiere gobierno unilateral de otros patrimonios. Se levanta normalmente tras verificar la semiosis mínima; la interfaz básica de recuperación debe conservar independencia. [Corpus de servicios 02](../servicios-02/README.md).

## Dualidad de acreditación orgánica y computacional — 07-12-2026

**Principio constitutivo aprobado.** xMETUpeD habilita los contratos de las identidades sistémicas ROOT, COMM y ADMIN. La protección de sus accesos máquina queda vinculada al texto constitutivo aportado en la instalación; cada contraseña orgánica se establece en el primer acceso humano previamente autorizado. Ambas modalidades acreditan agentes distintos ante una misma identidad funcional y no confieren automáticamente competencia. La sesión máquina y los procesos autónomos autorizados no dependen de la contraseña ni de la sesión orgánica.

La cuenta personal de Trilobytes se habilita aparte; el usuario establece su propia contraseña. El sistema soberano se considera cargado cuando Dernel acredita su disponibilidad; el fallo de manifestación de Trilobytes no equivale por sí mismo a aborto del arranque.

Véase la [especificación constitutiva, condiciones de seguridad y criterios de laboratorio](../../../docs/arquitectura/08-anillos-anclajes-arranque.md#6-dualidad-de-acreditación-orgánica-y-computacional). No se acredita una implementación ni se prescribe aún un algoritmo criptográfico. El texto publicado no será el único secreto; quedan por diseñar la protección de credenciales, el primer acceso, la revocación y la recuperación.

## Primer contrato y Metal Users — 08-12-2026

[Host ID / Metal 00](../../../docs/arquitectura/08-anillos-anclajes-arranque.md) precede a la habilitación de ROOT, COMM, ADMIN y Alfa, usuarios máquina. [Alfa y Alfabeth](../../../docs/identidad/12-usuario-alfa.md) se distinguen de los agentes orgánicos; la dualidad de acreditación de mantenimiento permanece. La numeración de dominio se estudia en [soberanía intercomputacional](../../../docs/manifesto/horizonte-soberania-intercomputacional.md); no acredita identidad remota ni conexión por sí sola.

## Especialización de SysVinit y sucesor constitutivo — 08-12-2026

El objetivo R1 es constituir xMETUpeD mediante la mutación progresiva de SysVinit, habilitar ROOT como Metal User, ofrecer mantenimiento propio y admitir exclusivamente guped 01 como sucesor constitutivo, conforme a contrato y a la comprobación de la semiosis mínima. Esto no prohíbe auxiliares ROOT, Zortage, terminal, diagnóstico ni responsabilidades de PID 1; tampoco requiere un login orgánico para habilitar ROOT. La acreditación de máquina y el protocolo de paso se deben especificar.

Se conserva la regla de retención: si el sucesor no puede constituirse ni atender su propio fallo, xMETUpeD permanece en éxtasis con su interfaz independiente; una insuficiencia propia se atiende en mantenimiento ROOT si es posible. El éxtasis del kernel ante falta de init no se da por implementado en Linux; GRUB no es una interfaz residente a la que Linux retorne automáticamente. [Hito R1](../../reingenieria/constitucion-userland/01-hito-root.md) · [Factorización de ingenierías](../../../docs/manifesto/horizonte-factorizacion-ingenierias.md).

## Límite de KernelPanicShut — precisión posterior del 08-12-2026

El autor restringe panic_shut a la ausencia de xMETUpeD cargable o fallo basal sin interfaz ROOT operativa. Su objetivo es recuperar GRUB en modo prompt kps#_, no desarrollar otro intérprete dentro de Linux. Véase [KernelPanicShut](../../../docs/arquitectura/kernel-panic-shut.md). Si ROOT es operativo, se mantiene la derivación a mantenimiento propio o éxtasis ante el sucesor. Un retorno mediante reinicio no conserva el kernel anterior en éxtasis; la posibilidad de transferencia, el testigo y la necesidad de parche mínimo configurable quedan por demostrar. No se convierte la encapsulación de diagnóstico en requisito previo de R1.
