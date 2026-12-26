# 07 — Dominio Alfa: arranque temprano y procesamiento heterogéneo

**Rectificación constitutiva del 08-12-2026:** [Alfa es el Metal User ordinario de Trilobytes; Alfabeth es el agente IA](../identidad/12-usuario-alfa.md). Los usos anteriores de «Alfa» como IA, inferencia, vórtice, transparencia de mediación o dominio de IA se conservan como antecedentes y se interpretan respecto de Alfabeth o de su relación acreditada con Alfa. La existencia de Alfa no exige inferencia, NPU ni triple delegación. Las condiciones de transparencia, mandato, seguridad, evidencia y soporte siguen aplicando a la mediación IA, no a la mera existencia del usuario máquina. No se confiere competencia por el nombre ni se modifica el modelo técnico de forma automática.

> [⬆ Arquitectura](README.md) · [📚 Documentación](../README.md) · [🏠 Inicio](../../README.md)

**Estado:** propuesta de arquitectura objetivo; pendiente de prueba en hardware concreto.  
**Continuidad:** [04 — Inicio estratificado](04-inicio-sistema.md) → [05 — Bus de arranque](05-bus-arranque.md) → este dominio especializado.  
**Identidad:** [Usuario Alfa](../identidad/12-usuario-alfa.md). **Verificación:** [Especificación de observabilidad](../propuesta-tecnica/04-alfa-observabilidad-spec.md).

## La cuestión que se abre después del protosistema raíz

Los artefactos históricos HostID v0.1 de Zalty están destinados a ensayar identidad, política y comunicación temprana sobre Linux/initramfs; su existencia no acredita una ejecución QEMU. La semilla Linux vanilla + SysVinit hasta login conserva la prioridad práctica. La propuesta Alfa investiga una etapa futura: **instanciar antes del Linux ordinario un dominio de ejecución con memoria reservada**, para que Linux descubra después su interfaz como un recurso del sistema.

No es «instalar un segundo kernel dentro del archivo RAM» y esperar que Linux lo reconozca. RAM almacena código y estado, pero **el micronúcleo seL4 necesita instrucciones ejecutadas por un procesador compatible**. Una NPU especializada en operaciones tensoriales no ejecuta necesariamente un sistema operativo.

La hipótesis preferida separa:
- un **control de dominio basado en seL4**, sobre un núcleo general compatible o controlador adecuado;
- una **NPU** que sustenta principalmente la inferencia de Alfa;
- una **GPU dedicada** para cargas paralelas y transformaciones;
- una **APU** con CPU para Linux y gráficos integrados para presentar la sesión.

Este reparto es **lógico y experimental**, no un requisito universal demostrado de maGNUx.

## Secuencia objetivo de constitución material (candidata)

**Distinción constitutiva (02-12-2026):** esta secuencia prepara soporte de ejecución. No acredita por sí sola la mediación sistémica de Alfabeth, denominada Alfa sistémico en la formulación inicial: su alcance depende de la [transparencia contractual de Trilobytes](09-transversalidad-semiotica.md). La constitución de Alfa como Metal User no depende de este soporte. No se exige que el soporte esté precargado ni que se use esta configuración.

~~~text
Firmware / UEFI / gestor de arranque
  ├─ verifica política, estado y recursos disponibles
  ├─ reserva memoria y recursos de control del dominio Alfa
  ├─ inicia dominio seL4 sobre CPU/controlador compatible (si la plataforma lo permite)
  │    ├─ declara capacidades y versión de interfaz
  │    ├─ prepara acceso legítimo a NPU / GPU
  │    └─ expone descriptores de recursos y canal de comunicación
  └─ transfiere control al arranque de Linux
          ├─ memoria reservada excluida de gestión Linux
          ├─ descubre dispositivo lógico / canal del dominio Alfa
          ├─ valida protocolo, versión, permisos y estado
          ├─ integra la evidencia del dominio en ROOT/COMM/ADMIN
          └─ inicia antesala de sesión de usuarios normales
~~~

Que Linux pueda **descubrir** el dominio no significa que deba controlarlo directamente ni que el dominio adquiera las facultades de ROOT. La frontera de autoridad se define por contrato y debe aplicarse en mecanismos capaces de hacerla cumplir.

### Contrato de descubrimiento

Una interfaz provisional Alfa/Linux declararía, al menos:

| Campo | Propósito |
|---|---|
| `abi_version` | Compatibilidad y negociación de protocolo |
| `boot_id`, `host_id` | Vínculo entre arranque, equipo y dominio |
| `domain_state` | Ausente, preparado, activo, degradado o fallido |
| `features` | Inferencia, datos de sensores, perturbaciones controladas, diagnósticos |
| `npu_profile`, `gpu_profile` | Recursos realmente disponibles, no supuestos |
| `shared_memory_layout` | Rangos, tamaños, permisos y coherencia de cachés |
| `interrupt_or_signal` | Notificación y sincronización |
| `authority_contract` | Referencias autenticadas a facultades, no permisos autoafirmados |
| `health` | Latido, fallos y versión de firmware/modelos |
| `provenance` | Fuentes y grados de certeza de evidencias |

`/dev/magnux-alpha` podría ser un nombre de dispositivo lógico en Linux, solo si se desarrolla un controlador real. El nombre no constituye por sí mismo una API.

## Camino de implementación: posibilidades, no equivalencias automáticas

En sistemas con coprocesadores compatibles, Linux dispone de **remoteproc**, **rpmsg** y **virtio**; pueden servir como referencias para descubrimiento o comunicación con dominios remotos. No significa que funcionen automáticamente con cualquier NPU de PC ni que un seL4 arrancado antes de Linux sea reconocido por `remoteproc` sin un controlador o plataforma específicos.

La memoria reservada debe declararse mediante mecanismos del firmware y del sistema de arranque (p. ej., tablas UEFI/ACPI en PC o Device Tree en otras plataformas). El aislamiento requiere asimismo considerar IOMMU, DMA, IRQ, memoria compartida, actualizaciones y recuperación ante fallo. Reservar una página no asegura que un dispositivo no pueda acceder a ella.

Para intercambio entre GPU y presentación de la iGPU existen técnicas de compartición de búferes (p. ej., DRM PRIME / DMA-BUF), condicionadas por controladores, sincronización y hardware. La NPU puede requerir APIs distintas. Los copiados de datos y su coste deben medirse, no ignorarse.

## Modelo de estados (propuesta, no especificación implementada)

~~~text
TRILOBYTES_ARRANCADO
    ├─ triple denegación → protección básica de acceso
    ├─ concesiones parciales → facultades por definir
    └─ triple concesión vigente → TRANSPARENCIA_HABILITADA

SOPORTE_PREPARADO (compartido o especializado)
    + TRANSPARENCIA_HABILITADA
    + mandato + inferencia + recursos + política válidos
        → ALFA_ACTIVO si se autoriza
        → fallos recuperables: limitar / ALFA_DEGRADADO
        → pérdida de garantías: TRILOBYTES / RECUPERACIÓN

ALFA_ACTIVO
    └─ puede adquirir rol ROOT / COMM / ADMIN
       solamente desde contextos humanos autorizados
~~~

El modelo distingue preparación física, concesiones y operación efectiva. Los nombres conceptuales ALFA_ACTIVO y ALFA_DEGRADADO del esquema original describen la activación o degradación de la mediación de Alfabeth, no la existencia o desaparición del Metal User Alfa. El retorno a TRILOBYTES significa retorno al modo básico; la sesión continúa si conserva sus condiciones propias. No confiere nuevas facultades a estados parciales. La GPU dedicada, APU, NPU y seL4 son medios candidatos, no requisitos universales ni suficientes. La IPU permanece como [horizonte de especialización](../notas/horizonte-hardware-zalty.md), no condición de la mediación IA ni calendario industrial. El testigo temporal y el ejecutor de suspensión deben ofrecer independencia efectiva de Alfa; queda por validar cómo conseguirla en hardware convencional y especializado.

## La secuencia de arranque no altera la soberanía

La precarga de seL4 tiene como objetivo dar soporte estable a Alfa, **no reemplazar el kernel Linux** ni someter ROOT a Dernel. La cadena de arranque debe conservar la distinción ROOT/xMETUpeD sobre el kernel instrumental, COMM/xGNUpeD y ADMIN/Dernel. Trilobytes constituye Alfa/Userland y revela los estados constituidos y las decisiones auténticas de los mecanismos competentes.

El modo ROOT puro de mantenimiento debe seguir disponible como ruta excepcional prevista. Un fallo de seL4, NPU o GPU **no debe destruir por defecto el inicio básico de Linux**: se registra causa, se declara el fallo del soporte o del agente Alfabeth y se respetan políticas de recuperación, sin deducir automáticamente que Alfa o Userland hayan dejado de existir.

## Acceso semiótico del dominio Alfa

La constitución temprana de Alfa no implica acceso irrestricto al espacio de direcciones de Linux. Las referencias semióticas a recursos ROOT, COMM, Adminland y Userland deben exponerse mediante interfaces autorizadas y verificables que preserven la procedencia de datos, los límites del contrato y la revocación. Una referencia conceptual a un objeto no habilita leer su memoria material. La NPU o el dominio de control no adquieren permisos de DMA por la sola necesidad de inferencia.

La [hipótesis de homeostasis computacional](../manifesto/04-helice-alfa-continuidad.md) distingue entre diagnóstico y ejecución de respuestas. La eventual detección de amenazas o desequilibrios se somete a controles independientes de Alfa; su fallo o compromiso no debe desactivar las garantías esenciales de ROOT, COMM y ADMIN. El [contrato de observabilidad](../propuesta-tecnica/04-alfa-observabilidad-spec.md) detalla cómo ensayar la atribución semiótica antes de trasladarla al dominio especializado.

## Riesgos y límites de seguridad

- El soporte de seL4 y sus **garantías verificadas** dependen de arquitectura, plataforma, características y configuración concretas.
- Drivers, firmware NPU/GPU, aceleradores, DMA y memoria compartida quedan fuera de muchas garantías del núcleo salvo pruebas adicionales.
- Ejecutar Linux y seL4 en CPUs físicas o núcleos separados requiere gobierno efectivo de arranque, recursos e interrupciones; no basta con cargar dos imágenes.
- La concurrencia sobre un mismo dispositivo puede causar conflictos si no existe asignación y arbitraje real.
- Un dominio remoto con facultades elevadas debe contar con autorización verificable, límites, trazabilidad y revocación efectiva.

## Hoja de pruebas propuesta

| Fase | Experimento | Evidencia de éxito |
|---|---|---|
| A | Simular el protocolo Alfa/Linux como dos servicios separados bajo Linux/QEMU | Descubrimiento, negociación y estados reproducibles |
| B | Reservar memoria e intercambiar mensajes sin seL4 | Ausencia de solapamientos, comprobaciones de integridad y recuperación |
| C | Arrancar seL4 en plataforma compatible y controlar un servicio de prueba | Aislamiento y comunicación básica medidos |
| D | Incorporar NPU real cuando su interfaz y firmware lo permitan | Inferencia atribuida al dispositivo y coste CPU cuantificado |
| E | Añadir GPU paralela e iGPU de presentación | Rendimiento y coste de copias comparables |
| F | Fallos, revocación, ataque y apagado | Linux continúa; no hay escapes de capacidades; registros verificables |

Estas fases no son hitos cumplidos del repositorio. [Zalty](../../zalty/readme.md) conserva el alcance de su prototipo HostID.

## Referencias externas

- [seL4: plataformas soportadas](https://docs.sel4.systems/Hardware/) y [configuraciones verificadas](https://docs.sel4.systems/projects/sel4/verified-configurations.html).
- [Linux: Remote Processor Framework](https://docs.kernel.org/staging/remoteproc.html).
- [Linux: DMA-BUF](https://docs.kernel.org/driver-api/dma-buf.html).
- [Linux: DRM memory management / PRIME](https://docs.kernel.org/gpu/drm-mm.html).

**Siguiente lectura:** [04 — Observabilidad y evidencia Alfa](../propuesta-tecnica/04-alfa-observabilidad-spec.md).
