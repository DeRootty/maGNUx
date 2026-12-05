# Primer hito — xMETUpeD y la jerarquía xuped 01

> [Constitución del userland](README.md) · [xMETUpeD](../../components/xMETUpeD/README.md) · [Acreditación](../../zalackware/acreditacion.md)

**Postulado del autor:** después de reconstruir hasta login, justificar el corte que constituye xMETUpeD y aislarlo del kernel como jerarquía dependiente de xuped 01. **Hipótesis de ejecución:** comenzar sin modificar Linux y sin reemplazar prematuramente SysVinit.

El aislamiento inicial es una frontera de responsabilidad e implementación: xMETUpeD vive en userland, consume interfaces Linux, declara únicamente las capacidades dinámicas admitidas por ROOT, verifica resultados y ofrece su superficie. No es independencia material del kernel ni garantía de aislamiento de seguridad. Las medidas reales (credenciales, capabilities, IPC, restricciones) deberán probarse.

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
2. Seleccionar una operación inocua, registrar fuente/entradas/efectos y responsables.
3. Encapsular la observación, invocación y verificación sin cambiar el kernel.
4. Sustituir solo la parte comprendida, comprobar equivalencia y fallo controlado.
5. Examinar carencia real: solo si la interfaz nativa es insuficiente para una necesidad legítima se estudia un anclaje mínimo en Linux, con justificación y coste de mantenimiento.

**P:** empezar con montajes/observación, luego procesos y credenciales, terminal y una capacidad reversible. Una prueba negativa de disponibilidad no obliga a modificar el kernel: puede revelar una dependencia de fase o configuración.

Los estados de mantenimiento ROOT, éxtasis y pánico siguen el [documento constitutivo](../../components/xMETUpeD/README.md). El R1 requiere autonomía respecto de COMM/ADMIN/Trilobytes, no que todo el userland se haya eliminado. [Superficie candidata](../../components/xMETUpeD/superficies/README.md). **E:** pendiente, ninguna imagen creada.

## Primer consumidor de la semiosis — ampliación 05-12-2026

[Zortage/xuped 02](../../components/xMETUpeD/zortage/README.md) es el primer servicio levantado que reconoce los contratos de xMETUpeD. Después de la semilla y el piloto de xuped 01 se estudiará su reconocimiento de contratos y mantenimiento ROOT sin estratos superiores. No se altera la independencia de la recuperación básica. [Criterios ampliados](../../zalackware/acreditacion.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md)

<!-- magnux:navigation:end -->
