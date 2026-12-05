# Zortage — xuped 02

> [xMETUpeD](../README.md) · [Servicios 02](../../servicios-02/README.md) · [Repositorios y contratos](repositorios.md) · [COMM](../../xGNUpeD/distribucion.md)

**Postulado del autor:** una especie de APT semiótico, híbrido con Portage, primer servicio levantado bajo xuped 01 que reconoce los contratos declarados por xMETUpeD en instalación y sucesivas revisiones de mantenimiento. Zortage es xuped 02. Cada estrato tiene sus repositorios de alcance contractual. xDOWNpeD es la expresión del mantenimiento ROOT; ztg o x3ztg son candidatos de invocación. No se ha decidido bifurcar Portage, reutilizarlo como backend o desarrollar adaptadores.

## Constitución

Linux → xMETUpeD/xuped 01 → semiosis mínima verificada → Zortage/xuped 02. /boot/metal/ conserva las declaraciones de las capacidades materiales negociables, no un inventario indiferenciado de software. Zortage reconoce la revisión vigente y su relación con el estado material antes de planificar. El servicio no es el autor de sus propios permisos. Si falta semiosis mínima, se mantiene la vía básica ROOT independiente; no se presupone Zortage operativo en ese fallo.

Zortage existe en R1 sin depender de guped 01, duped 01, pid 01 ni Alfa. Para mantenimiento remoto ROOT se investigará el acceso limitado a repositorios autorizados y el funcionamiento offline, con verificación criptográfica mínima propia o reutilizada; no se amplía aquí el alcance de red de ROOT. Los perfiles de otros estratos se habilitan cuando sus constitutivos y contratos estén disponibles. El código común no exige un proceso global privilegiado; perfiles, aislamiento e instancias auxiliares son propuestas por probar.

## Ciclo de continuidad

1. Reconocer contrato vigente, identidad, estado instalado y fuentes admitidas.
2. Actualizar catálogo sin instalar paquetes; verificar origen, autenticidad, integridad y frescura según política.
3. Resolver dependencias técnicas y contractuales; formular plan explícito y solicitudes interestrato si proceden.
4. Obtener autorización, verificar revisión contractual y precondiciones inmediatamente antes de ejecutar.
5. Ejecutar dentro del alcance concedido; registrar cambios, resultados y errores.
6. Verificar superficies y propiedades afectadas; la autoridad competente declara las revisiones contractuales que correspondan.
7. Reconocer la nueva revisión y conservar la historia de la transformación.

La actualización de un kernel puede alterar capacidades que sustentan contratos; no se garantiza continuidad por instalarlo. Propuesta: conservar artefactos de arranque anteriores y prueba de recuperación; si la revisión falla, retener cambios dependientes y no afirmar rollback universal. Diferenciar revisión esperada, evidencia observada y autorización. No conceder automáticamente permiso por una dependencia técnica.

## Superficie candidata

| ID | Consume / expone | Condición |
|---|---|---|
| ZTG-01 | reconoce contrato y contexto de invocación | identidad verificable, revisión vigente |
| ZTG-02 | sincroniza catálogo de ámbito | repositorio admitido y verificado |
| ZTG-03 | expone plan y conflictos | sin mutar estado instalado |
| ZTG-04 | ejecuta plan autorizado y registra resultados | ámbito de escritura y precondiciones |
| ZTG-05 | solicita intervención interestrato | no traslada autoridad |
| ZTG-06 | expone estado de mantenimiento y continuidad | resultados comprobados y límites |

Los IDs son fichas documentales, no API ni identidad RAM. La firma de un repositorio no prueba la autorización de cada operación. La [política del corpus](../../../../LICENSING-AI.md) se aplica al código futuro respetando licencias de terceros. **E:** pendiente.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
