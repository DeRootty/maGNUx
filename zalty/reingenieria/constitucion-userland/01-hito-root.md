# Primer hito — xMETUpeD y la jerarquía xuped 01

> [Constitución del userland](README.md) · [xMETUpeD](../../components/xMETUpeD/README.md) · [Acreditación](../../zalackware/acreditacion.md)

**Postulado del autor:** después de reconstruir hasta login, justificar el corte que constituye xMETUpeD y aislarlo del kernel como jerarquía dependiente de xuped 01. **Hipótesis de ejecución:** comenzar sin modificar Linux y sin reemplazar prematuramente SysVinit.

El aislamiento inicial es una frontera de responsabilidad e implementación: xMETUpeD vive en userland, consume interfaces Linux, declara únicamente las capacidades dinámicas admitidas por ROOT, verifica resultados y ofrece su superficie. No es independencia material del kernel ni garantía de aislamiento de seguridad. Las medidas reales (credenciales, capabilities, IPC, restricciones) deberán probarse.

## Prioridad de la primera mutación — 07-12-2026

**Postulado del autor:** el primer objetivo de SysVinit en su transformación a xMETUpeD es dejar constancia en `/boot/metal/` de los contratos hardware. Esta prioridad precede a la admisión semiótica de procesos; no cambia el requisito de reconstruir y acreditar primero la semilla Linux/SysVinit hasta login.

**Desarrollo asistido (I/P, no formato aprobado):** identificar una capacidad material expuesta por Linux, establecer qué ID referencia el recurso, qué Action describe la operación legítima y qué Reaction permite reconocer su resultado esperado y contrastarlo. Registrar en `/boot/metal/` la declaración contractual persistente y su procedencia; relacionarla con la observación efectiva y las evidencias del arranque en el estado vivo. Un inventario de dispositivos o un volcado de /sys no equivale a contratos hardware; tampoco la detección de un recurso concede autoridad sobre él.

La primera variante debe conservar SysVinit como responsable PID 1 y probar, inicialmente con un auxiliar acotado, el reconocimiento y registro de una capacidad sin modificar Linux. Determinar en qué fase están disponibles sus interfaces y el almacenamiento que contiene /boot/metal/; si falta evidencia o acceso de escritura autorizado, declarar el límite, no fabricar contratos ni sobrescribir una declaración vigente. La elección del recurso, esquema persistente, revisión y mecanismo de actualización requiere contraste. No se presupone que todo hardware sea accesible o negociable.

El ensayo local P02 de admisión sigue siendo un antecedente útil para la fase posterior: consumir contratos ya declarados, validar las condiciones y habilitar dependientes. No constituye por sí mismo la primera mutación hardware ni acredita R1.

## Diseño piloto

```text
Linux (sin parches propios inicialmente)
  └─ PID 1 convencional (responsable de sus obligaciones)
       ├─ herramientas tradicionales todavía necesarias
       └─ xuped 01
            ├─ observación material
            ├─ invocación autorizada
            ├─ verificación e integridad
            └─ mantenimiento ROOT
```

Jerarquía funcional propuesta, no árbol de procesos obtenido. El servicio xuped 01 puede pilotarse bajo SysVinit; determinar después si conviene integrarlo en el responsable PID 1. No confundir nombre semiótico con PID. Se conservará una ruta de rescate y un medio de arranque anterior.

## Contrato y exposición

/boot/metal/ representa las capacidades negociables y sus términos ID–Action–Reaction, no un volcado indiscriminado de /sys ni de /proc. La fuente de verdad material sigue siendo el kernel. No se presume que un socket por sí solo autentique ni que Linux interprete semiosis. Las declaraciones persistentes se relacionan con identidades vivas al arrancar; estados, fallos y resultados se registran aparte. /LoaD/ conserva su función distributiva ya documentada; no se redefine aquí.

## Selección del corte

1. Reproducir la semilla sin modificaciones.
2. Seleccionar una capacidad hardware y dejar constancia de su contrato en /boot/metal/; distinguir declaración, disponibilidad observada y evidencia.
3. Encapsular la observación, invocación y verificación sin cambiar el kernel.
4. Ensayar posteriormente la admisión de un consumidor de esa capacidad; sustituir solo la parte comprendida, comprobar equivalencia y fallo controlado.
5. Examinar carencia real: solo si la interfaz nativa es insuficiente para una necesidad legítima se estudia un anclaje mínimo en Linux, con justificación y coste de mantenimiento.

**P:** empezar con montajes/observación, luego procesos y credenciales, terminal y una capacidad reversible. Una prueba negativa de disponibilidad no obliga a modificar el kernel: puede revelar una dependencia de fase o configuración.

Los estados de mantenimiento ROOT, éxtasis y pánico siguen el [documento constitutivo](../../components/xMETUpeD/README.md). El R1 requiere autonomía respecto de COMM/ADMIN/Trilobytes, no que todo el userland se haya eliminado. [Superficie candidata](../../components/xMETUpeD/superficies/README.md). **E:** pendiente, ninguna imagen creada.

## Primer consumidor de la semiosis — ampliación 05-12-2026

[Zortage/xuped 02](../../components/xMETUpeD/zortage/README.md) es el primer servicio levantado que reconoce los contratos de xMETUpeD. Después de la semilla y el piloto de xuped 01 se estudiará su reconocimiento de contratos y mantenimiento ROOT sin estratos superiores. No se altera la independencia de la recuperación básica. [Criterios ampliados](../../zalackware/acreditacion.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md)

<!-- magnux:navigation:end -->
