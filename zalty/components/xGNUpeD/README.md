# xGNUpeD

**Definición vigente 08-12-2026:** [cuatro propiedades sistémicas](../../../docs/identidad/07-xgnuped.md). La máquina semiótica las resuelve conforme al contrato. La conmutación entre perfiles sigue siendo un caso candidato del foco conmutativo; no equivale a la propiedad completa. No se altera el programa Slackware–Portage.

> [Componentes](../README.md) · [Zalty OS](../../readme.md) · [maGNUx](../../../README.md)

Ámbito `rcomm` (COMM) / Commland / `dercommtty`: espacio de desarrollo de la mediación comunicativa y las propiedades de xGNUpeD. La integración distributiva de fuentes Slackware y Portage constituye una línea experimental propuesta, no una capacidad implementada. El [manifiesto de Zalty OS](../../MANIFESTO.md) declara sus términos, los anclajes que deberán aportarse a Dernel y el asesoramiento de Trilobytes. La conmutación permanece inactiva en la fase de identidad única.

**Estado:** espacio reservado para código fuente; sin implementación añadida en esta incorporación.

## Arranque, mantenimiento y retención en COMM

El servicio constitutivo **guped 01** inicia su tramo cuando [xMETUpeD](../xMETUpeD/README.md) ha verificado el fundamento ROOT. El éxito de la semiosis mínima de ROOT no prueba que guped 01 esté listo. COMM debe poder comprobar las interfaces y el contrato inicial que permiten levantar sus demonios de negociación antes de habilitar los servicios dependientes y el paso a [Dernel](../Dernel/README.md). Dernel configura esos demonios desde ADMIN; su configuración posterior no puede ser el requisito que haga imposible el primer arranque de COMM.

| Resultado | Respuesta |
| --- | --- |
| **COMM listo** | Se levantan los servicios cuyas dependencias están satisfechas y se habilita el paso a Dernel. |
| **COMM no listo, con interfaz básica** | xGNUpeD dirige el fallo a su terminal de mantenimiento COMM. La terminal no depende de la capacidad que ha fallado ni acredita un arranque normal. |
| **COMM sin interfaz utilizable** | xMETUpeD conserva el control desde su interfaz básica ROOT: queda en éxtasis ante el fallo de xGNUpeD y no habilita los servicios que necesitan ese tramo de COMM. |

Si COMM ya está operativo y Dernel no llega a ofrecer mantenimiento propio, xGNUpeD puede retener el paso desde su interfaz COMM. No asume por ello la autoridad ADMIN. Se aplica la [regla común de dependencias y recuperación](../xMETUpeD/README.md#regla-común-para-los-demonios).

**Terminal COMM:** `dercommtty.bin` (`/&`) es el ejecutable previsto para mantenimiento comunicativo y distributivo. Si el diagnóstico revela una carencia fuera de COMM, se deriva con su evidencia a la autoridad competente, sin trasladar permisos. [Regla común de terminales y derivación de fallos](../../../docs/arquitectura/08-anillos-anclajes-arranque.md#terminales-de-mantenimiento-y-derivación-de-fallos).

La actividad de xGNUpeD no confiere por sí sola competencia de COMM. Para solicitarla se invoca a `guped 01`; el resultado queda sujeto al contrato. Véase la [Regla común de invocación y concesión](../../../docs/arquitectura/08-anillos-anclajes-arranque.md#invocación-y-concesión-de-competencia).

[Referencia conceptual](../../../docs/identidad/07-xgnuped.md) · [Política de licenciamiento](../../../LICENSING-AI.md)

## Superficies y madurez documental — 05-12-2026

[Glosario de superficies consumidas y expuestas](superficies/README.md) · [Ingeniería relacional](../../../docs/relaciones/README.md) · [Zalackware Rn](../../zalackware/README.md). [Motor distributivo](distribucion.md).

Las nuevas entradas son candidatos de investigación, no interfaces acreditadas ni cambios a las condiciones de competencia y mantenimiento anteriores.

## Capa criptográfica y mantenimiento

[Zryptage / guped 02](zryptage/README.md) (nombre e identificador de trabajo): confianza entre comunicaciones internas y externas. COMM utiliza [Zortage](../xMETUpeD/zortage/README.md) para el patrimonio que le corresponde, sin apropiarse del motor común. [Corpus de servicios 02](../servicios-02/README.md).

## Referente paradigmático de ingeniería semiótica — 08-12-2026

El autor propone estudiar un Kubernetes despojado de la orquestación de contenedores como candidato de raíz arquitectónica de xGNUpeD, injertando la filosofía maGNUx tras factorizar sus mecanismos. No se adopta Kubernetes ni se incorpora su código. EnvTest (API server + etcd sin kubelet ni controller-manager) y kcp son antecedentes de laboratorio; evaluar declaración, observación, negociación, vigencia y reconciliación, y delimitar qué pertenece a ADMIN. El motor local de COMM no debe depender de Dernel ni de red externa para constituirse; no se presupone que los componentes externos satisfagan esta condición. Apache-2.0 y GPL-2.0-only requieren evitar la combinación derivada incompatible; estudiar implementación propia o separación de servicios según licencia. [Programa abierto y fuentes](../../../docs/manifesto/horizonte-factorizacion-ingenierias.md). No se altera la prioridad de R1.
