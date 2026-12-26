# maGNUx — Propuesta técnica introductoria

> [⬆ Subir a sección](README.md) · [📚 Índice docs](../README.md) · [🏠 Inicio](../../README.md)

**Revisión editorial:** 07-12-2026; actualización de la propuesta 0.2-draft.  
**Estado:** arquitectura y programa experimental; ninguna de las cuatro capas constitutivas se acredita implementada por este documento.  
**Base práctica vigente:** Linux vanilla, SysVinit y reconstrucción hasta login TTY; initramfs/QEMU como banco de pruebas auxiliar.  
**Arquitectura de referencia inicial:** x86_64.  
**Programa de implementación experimental:** Zalty, mediante [Zalackware Rn](../../zalty/zalackware/README.md).

## En pocas palabras

La propuesta traduce el manifiesto en una hipótesis evaluable: ¿cómo constituir y mantener una computadora con identidades, competencias y contratos explícitos, sobre un kernel común, sin trasladar a este responsabilidades que pueden ejercerse legítimamente desde fuera de él?

El primer objetivo no es construir simultáneamente las cuatro capas, sino reproducir el arranque convencional y justificar el corte que permite constituir **xMETUpeD** como interfaz de ROOT. Su semiosis mínima es precondición del paso a COMM. La identidad sistémica de xGNUpeD no sustituye esa base material.

## Problema técnico e hipótesis

En Linux convencional, la información sobre arranque, hardware, distribución, políticas y servicios se reparte entre firmware, bootloader, kernel, initramfs, init y herramientas de administración. maGNUx estudia cómo relacionar estas declaraciones con recursos, competencias y resultados verificables, sin confundir una declaración con una autorización efectiva.

El kernel reconoce y arbitra recursos materiales. Se propone que xMETUpeD interprete contratos y utilice las interfaces Linux existentes para observar, invocar y verificar operaciones legítimas de ROOT. No se presupone que Linux interprete la semiosis ni que sus interfaces basten para toda necesidad futura. Solo una carencia imprescindible demostrada justifica estudiar un anclaje mínimo en el kernel.

## Arquitectura mínima: cuatro anillos lógicos

```text
firmware / bootloader
  ↓
kernel Linux — instrumento material
  ↓
anillo 0 — xMETUpeD / xuped 01 — root (ROOT) / Rootland
  semiosis mínima, mantenimiento y verificación material
  ↓ condición de ROOT comprobada
anillo 1 — xGNUpeD / guped 01 — rcomm (COMM) / Commland
  identidad sistémica, distribución y demonios de negociación
  ↓ condiciones distributivas comprobadas
anillo 2 — Dernel / duped 01 — radmin (ADMIN) / Adminland
  configuración, licencia y límites de operación
  ↓ condiciones de licencia comprobadas
anillo 3 — Trilobytes / pid 01 — Alfa / Userland
  representación, coherencia y sesión ordinaria
```

La secuencia representa dependencias constitutivas y no un árbol de procesos ni los anillos físicos x86. Cada estrato permanece operativo en su competencia. Los nombres de demonio no son PID Linux. En el piloto puede conservarse SysVinit como PID 1; la asignación futura se decidirá mediante evidencia. Un demonio activo no concede competencia: la invocación se somete a su contrato y puede ser denegada.

| Anillo | Componente y dominio | Responsabilidad | Terminal prevista |
|---:|---|---|---|
| 0 | [xMETUpeD](../../zalty/components/xMETUpeD/README.md), xuped 01 · `root` / Rootland | Constitución de ROOT, lectura de contratos, operación material autorizada y verificación; habilita el paso a COMM. | `derootty` (`derootty.bin`, `/#`) |
| 1 | [xGNUpeD](01-xgnuped-spec.md), guped 01 · `rcomm` / Commland | Constituye COMM y la identidad distributiva, asociativa, conmutativa y comunicativa sobre ROOT; levanta la distribución y los demonios de negociación; prepara las condiciones de Adminland. | `dercommtty` (`dercommtty.bin`, `/&`) |
| 2 | [Dernel](02-dernel-spec.md), duped 01 · `radmin` / Adminland | Constituye ADMIN; configura los demonios levantados por COMM, gobierna licencia y política administrativa; prepara las condiciones contractuales de Userland. | `deradmintty` (`deradmintty.bin`, `/>`), entorno xSYSUpeD |
| 3 | [Trilobytes](03-trilobytes-mediacion-spec.md), pid 01 · Alfa / Userland | Constituye el dominio ordinario; representa la composición de los estratos, verifica coherencia y revela la sesión; intermedia solo con mandato y triple delegación positiva. | `derusertty`: sesión ordinaria `/$` o panel básico |

Las tres autoridades son ROOT, COMM y ADMIN. Trilobytes no es una cuarta soberanía; Alfa/Alfabeth tampoco constituye un quinto anillo. Véanse [anillos y anclajes](../arquitectura/08-anillos-anclajes-arranque.md) y [transversalidad](../arquitectura/09-transversalidad-semiotica.md).

### Contrato y continuidad

- `/boot/metal/`: declaraciones persistentes de capacidades y contratos ID–Action–Reaction; xMETUpeD las interpreta cuando el almacenamiento está accesible. No es un volcado de /proc o /sys ni un formato de disco ya cerrado.
- `/LoaD/`: recursos de compatibilidad distributiva; xMETUpeD debe poder preparar su acceso para mantenimiento sin constituir COMM. La conmutación es competencia COMM dentro del conjunto admitido por compilación.
- `/run/maGNUx/`: superficie experimental de estado vivo y evidencia; no sustituye las fuentes materiales ni las declaraciones persistentes.
- HostID: el prototipo anterior explora datos de máquina, kernel, distribución y contexto. La identidad material observada es fundamento de ROOT; xGNUpeD la consume y articula una identidad sistémica, sin apropiarse del metal. El reparto exacto de estructuras e identificadores queda pendiente; HostID no es por sí solo un contrato ni un permiso.

Si una capa no está lista, se atiende el fallo en su interfaz básica si funciona; si no, la última interfaz operativa competente retiene los dependientes afectados (éxtasis). Cuando xMETUpeD no arranca, la retención corresponde al kernel si conserva un estado seguro; el pánico queda reservado a la imposibilidad de sostenerlo. Se traslada evidencia, no privilegios; la recuperación no depende de los servicios fallidos. Son condiciones de diseño aún por acreditar.

## Qué debe demostrar el primer hito ROOT

La [semilla Linux + SysVinit](../../zalty/reingenieria/constitucion-userland/practicas/01-lenovo-vanilla-sysvinit.md) debe preceder a la [lectura y primer corte de SysVinit](../../zalty/reingenieria/constitucion-userland/practicas/02-sysvinit-a-xmetuped.md). El [hito xMETUpeD](../../zalty/reingenieria/constitucion-userland/01-hito-root.md) desarrolla los criterios:

1. Reproducir el arranque hasta login TTY con fuentes, configuración, dependencias y evidencias registradas.
2. Identificar las responsabilidades efectivas de PID 1 y conservar las obligaciones necesarias.
3. Seleccionar una operación material legítima, registrar su fuente, precondiciones y efectos, e interpretar su contrato sin modificar inicialmente Linux.
4. Encapsular observación, invocación autorizada y verificación; contrastar estado protegido anterior y posterior, ausencia de efectos no autorizados y evidencia legítima de la denegación. Distinguirla de un fallo después de iniciar la actuación ([Z-R102](../../zalty/zalackware/acreditacion.md#precisión-de-z-r102--26-12-2026)).
5. Acreditar la independencia de mantenimiento ROOT respecto a COMM, ADMIN y Trilobytes; ensayar fallo, retención y recuperación.
6. Justificar cualquier carencia real antes de plantear un anclaje en Linux. Una ausencia de interfaz durante una fase puede deberse a configuración o dependencias, no necesariamente a falta de código en el kernel.

La [matriz de acreditación Zalackware](../../zalty/zalackware/acreditacion.md) es la referencia de pruebas. Todos esos hitos continúan pendientes de evidencia de ejecución.

## Qué se conserva del prototipo HostID v0.1

El [prototipo histórico initramfs/QEMU](../../zalty/initramfs/prototipo-hostid-v0.1/README.md) conserva `host_identity.c`, `boot_validator.c`, `early_comm.c`, `policy.conf` y los scripts como antecedente. El diseño reunía funciones de arranque, identidad, validación y licencia dentro de un único laboratorio. No se descarta ese material, pero **no define el reparto actual de competencias**.

| Elemento histórico | Lectura compatible con la arquitectura vigente |
|---|---|
| HostID | Ensayo de recogida y composición de datos; distinguir observación material ROOT de identidad sistémica COMM. |
| boot-validator | Candidato a comprobación de condiciones de su fase; la admisión material corresponde a ROOT, y cada estrato comprueba sus propias precondiciones. |
| early-comm / Kommu mínimo | Ensayo de eventos y transporte; no constituye por sí solo guped 01. ROOT debe poder registrar y mantener su estado sin depender de COMM. |
| Dernel policy | Ensayo de política y licencia; no atribuye a ADMIN gobierno del arranque material ni autorización de COMM. |
| initramfs y switch_root | Mecanismos Linux de laboratorio; no son anillos constitutivos ni requisitos universales del despliegue. |

No se cambia aquí el código, el ABI, los criterios históricos de HostID v0.1 ni el resultado de pruebas anteriores; tampoco se acredita que los scripts hayan arrancado con éxito en QEMU.

## Hoja de ruta y madurez

| Corte | Objeto de investigación | Estado |
|---|---|---|
| Semilla | Linux vanilla, SysVinit y login TTY reproducible. | Pendiente de evidencia del perfil real. |
| R1 | xMETUpeD / xuped 01: semiosis mínima y mantenimiento ROOT independiente; [Zortage / xuped 02](../../zalty/components/xMETUpeD/zortage/README.md) como primer consumidor. | Propuesta y criterios de prueba. |
| R2 | xGNUpeD / guped 01: identidad y levantamiento distributivo, contrato inicial sin Dernel, negociación y constitución de Commland; preparación del paso a Dernel. [Zryptage / guped 02](../../zalty/components/xGNUpeD/zryptage/README.md), nombre de trabajo. | Propuesta; conmutación inicialmente inactiva. |
| R3 | Dernel / duped 01: constitución de Adminland, política ADMIN y configuración de demonios, sin absorber ROOT/COMM. [Zamework / duped 02](../../zalty/components/Dernel/zamework/README.md), nombre de trabajo. | Propuesta. |
| R4 | Trilobytes / pid 01: constitución de Alfa/Userland, sesión, representación y mediación condicionada. | Propuesta. |
| Horizonte | Alfa, seL4, aceleradores, SEMIX y hardware especializado. | Investigación; no requisito para acreditar R1. |

## Entregables y navegación

| Documento | Función |
|---|---|
| [xMETUpeD: interfaz ROOT](../../zalty/components/xMETUpeD/README.md) | Definición operativa, semiosis mínima, mantenimiento y paso a COMM. |
| [Primer hito ROOT](../../zalty/reingenieria/constitucion-userland/01-hito-root.md) | Diseño piloto y selección del corte. |
| [Especificación xGNUpeD](01-xgnuped-spec.md) | Marco COMM vigente y antecedente HostID conservado. |
| [Especificación Dernel](02-dernel-spec.md) | Marco ADMIN vigente y política experimental anterior. |
| [Trilobytes](03-trilobytes-mediacion-spec.md) | Representación e intermediación. |
| [Alfa y observabilidad](04-alfa-observabilidad-spec.md) | Propuesta de evidencias y realimentación. |

*Documento base: [Manifiesto completo](../manifesto/01-manifiesto.md)*  
*Siguiente: [Especificación xGNUpeD →](01-xgnuped-spec.md)*
