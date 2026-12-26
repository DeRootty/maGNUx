# Resolución peer en xMETUpeD — de la admisión a Reaction

**09-12-2026.** Desarrollo conceptual autorizado por el autor. [Arquitectura](README.md) · [Dernelización](../manifesto/horizonte-dernelizacion.md) · [Cuaderno del asistente](../notas/notas-del-asistente.md)

**Estado del diseño:** peer, admisión y Reaction describen la resolución semiótica que se quiere construir. No son primitivas nativas de Linux acreditadas bajo esos nombres, ni una prueba de interceptación exclusiva de llamadas. Su contraste sigue la [base de idoneidad instrumental](../manifesto/base-axiomatica-idoneidad-instrumental.md), conservando el motor y sus comprobaciones nativas.

## 1. Continuidad interpretativa

Los antecedentes peer recuperados del planteamiento temprano se precisan ahora para evitar la fragmentación interpretativa entre capas. Cada tarea ejecutada requiere memoria de trabajo interpretativo: como piezas de un puzle, los datos adquieren significado conjunto. El autor define peer-in como estados de semáforo que regulan la entrada de piezas a esa memoria y peer-out como bloque interpretativo ya resuelto. No se identifican con pares de red ni con permisos por sí solos. Los estados concretos del semáforo quedan por definir.

## 2. Atención del flujo y resolución

FIFO, LIFO, FILO y LILO son maneras de atender flujos de entrada, no criterios de significado. En estructuras convencionales FIFO y LILO describen el mismo orden, como LIFO y FILO. El autor contempla caché, buffer o buffer que alimente caché. Al declarar un buffer se requieren registros base y una máquina de cómputo que atienda su cinta de instrucciones. La secuencia buffer–caché se desarrolla aquí sin imponerla a toda tarea.

Action declara las instrucciones Action00, Action01, …, ActionNN. No se pasa a la siguiente hasta terminar la actual. El buffer atiende la resolución unitaria y deposita el resultado en la caché; esta conserva los resultados hasta obtener ActionTT. El proceso peer-out-task entrega ActionTT al Reaction que espera. La suma de ActionNN expresa la totalidad resuelta, no necesariamente suma aritmética. Todas estas tareas corresponden a xMETUpeD; Linux aporta el motor operativo.

```text
ID — Action — Reaction (espera)
       |
    peer-in
       |
 buffer / cinta / registros
 Action00 -> Action01 -> ... -> ActionNN
       | resultados unitarios
 caché interpretativa
       |
    ActionTT
       |
 peer-out-task -> Reaction
```

## 3. Cuestiones de ingeniería abiertas

Como hipótesis asistidas: carga, resolución y retorno son tres estados candidatos; ID, IP, IR, ST, WR, RR y TT son nombres provisionales de registros lógicos. No bastan para demostrar completitud de Turing: se requieren instrucciones, transiciones y memoria formalizadas. Quedan abiertos el criterio de terminación, tratamiento de fallos, dependencias, composición de ActionTT, titularidad de memoria y eventual segunda máquina de composición. La atención del flujo no puede romper la secuencia declarada de ActionNN.

La relación con la homeostasis es una inferencia: máquinas especializadas podrían resolver actividad reglada sin intervención permanente de Alfabeth. No se confunde resolución local con autorización de otras capas ni con revelación consciente por Alfa. Véanse [hélice](../manifesto/04-helice-alfa-continuidad.md) y [bus](05-bus-arranque.md).

**Distinción de contraste (AX-04, I/P):** la admisión no equivale a culminación. Si una solicitud se deniega antes de remitir la actuación al kernel, el resultado de esa decisión se testimonia bajo su propia autoridad, sin inventar una Reaction material. Si Action00 ya se materializó y falla Action01, la secuencia no se considera resuelta como un todo ni necesariamente revertida. El tratamiento de ActionNN pendientes, la validez de las condiciones durante la ejecución, el alcance real de los efectos y la eventual recuperación deben contrastarse sin inferir aceptación por silencio o éxito por mera devolución de ActionTT. No se fijan estados o formato de retorno. [Criterio Z-R102](../../zalty/zalackware/acreditacion.md#precisión-de-z-r102--26-12-2026).

## 4. Contraste propuesto

Prototipo inocuo con instrucciones finitas y resultados conocidos: comprobar orden, admisión, depósito unitario, composición, retorno y trazabilidad; ensayar saturación, fallo, interrupción y ausencia de piezas. Medir pérdida, latencia y memoria. Contrastar la frontera con Linux y el frontend Dernel sin atribuir al prototipo protección integral ni compatibilidad universal. Se conserva la prioridad Linux vanilla + SysVinit hasta login.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../README.md)

<!-- magnux:navigation:end -->
