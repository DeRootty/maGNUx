# Práctica 02 · Leer SysVinit para deducir el primer corte hacia xMETUpeD

> [Prácticas maGNUx](README.md) · [Práctica 01](01-lenovo-vanilla-sysvinit.md)

**Estado:** propuesta de laboratorio con lectura preliminar del código. No se ha modificado ni ejecutado SysVinit.  
**Precondición para ensayar:** tener la evidencia de la [Práctica 01](01-lenovo-vanilla-sysvinit.md) para el perfil correspondiente. Realizar las variantes de esta práctica en una copia de la VM, sin discos físicos expuestos. Conservar su instantánea y su imagen de arranque original.

## Pregunta y resultado esperado

¿Qué parte de SysVinit conviene conservar como mecanismo de ejecución y qué decisión debe pasar a un contrato semiótico de xMETUpeD? La respuesta se entrega como **mapa comentado del código, lista razonada de cambios y evidencia de un primer cambio aislado**. No basta con renombrar el binario ni con añadir una llamada antes de `login`.

Anclar la lectura en [SysVinit 3.01](https://github.com/slicer69/sysvinit/tree/3.01), referencia de la semilla Slackware64 15.0. Antes de comparar una ejecución, identificar también el paquete de distribución o el fuente reconstruido, sus parches efectivos, opciones de compilación y hash. La etiqueta upstream no acredita que el binario de Slackware sea idéntico. Leer en paralelo el [inittab de la semilla](https://mirrors.slackware.com/slackware/slackware64-15.0/source/a/sysvinit-scripts/scripts/inittab), los scripts `rc.S`, `rc.M`, `rc.K` y `rc.6` efectivos y los programas que delegan.

## 1. Lectura comentada: de dónde sale cada responsabilidad

| Punto del código upstream | Qué hace y qué se deduce |
|---|---|
| [`init_main()`](https://github.com/slicer69/sysvinit/blob/3.01/src/init.c#L2801-L2960) | Mantiene el bucle de PID 1: lee la configuración, procesa señales y revisa qué arrancar. **Conservar ese ciclo**. Una negociación de arranque no debe bloquearlo indefinidamente ni sustituirlo por una shell improvisada. |
| [`read_inittab()`](https://github.com/slicer69/sysvinit/blob/3.01/src/init.c#L1436-L1620) y [`boot_transitions()`](https://github.com/slicer69/sysvinit/blob/3.01/src/init.c#L2584-L2669) | Distinguen configuración, acciones y transición entre estados de arranque. `inittab` ya expresa política operativa (por ejemplo `wait` y `respawn`), pero no acredita competencias de maGNUx. **No sustituir toda esa política de una vez**. |
| [`start_if_needed()`](https://github.com/slicer69/sysvinit/blob/3.01/src/init.c#L1877-L1965) y [`spawn()`](https://github.com/slicer69/sysvinit/blob/3.01/src/init.c#L1035-L1320) | Un punto decide qué entrada procede arrancar en el estado actual; el otro crea y ejecuta el proceso. **Colocar el primer criterio de admisión por encima del lanzamiento**, no reescribir `fork` o `exec` ni interponer el contrato ante todos los procesos. |
| [`chld_handler()`](https://github.com/slicer69/sysvinit/blob/3.01/src/init.c#L648-L697) y [`fail_check()`](https://github.com/slicer69/sysvinit/blob/3.01/src/init.c#L2118-L2165) | Recogen terminaciones y vigilan el relanzamiento. **Mantener la recogida de hijos y el control de reintentos**. Un hijo vivo o relanzado no equivale a un servicio acreditado como listo. |
| [`check_init_fifo()`](https://github.com/slicer69/sysvinit/blob/3.01/src/init.c#L2439-L2568) y [`process_signals()`](https://github.com/slicer69/sysvinit/blob/3.01/src/init.c#L2671-L2799) | Tramita el control local y las señales del init. **Inventariar las entradas y la secuencia de parada/rescate** antes de sustituir ninguna. El canal de control de SysVinit no se convierte, por existir, en el canal de admisión de xMETUpeD. |

Comentar por **operación**, no solo por función: archivo y líneas, dato de entrada, llamada al kernel o programa delegado, precondición, efecto observable, tratamiento de error, autoridad y decisión (conservar, separar, cambiar o no resuelto). Seguir también la ruta hasta `agetty` y `login`: su prompt y la autenticación no salen por sí solos del binario SysVinit. Registrar qué queda en kernel, qué queda en PID 1 y qué queda en los scripts o auxiliares.

## 2. Primer objetivo: dejar constancia de los contratos hardware en /boot/metal/

**Rectificación del autor (07-12-2026):** esta es la primera mutación de SysVinit hacia xMETUpeD. La admisión de procesos descrita a continuación pasa a ser un ensayo posterior, no se elimina.

Propuesta de contraste (P): con la semilla ya acreditada, seleccionar una capacidad material observable, identificar el punto de disponibilidad de su interfaz Linux y del almacenamiento persistente, y registrar una declaración ID–Action–Reaction con procedencia y condiciones de comprobación. Comenzar por una capacidad no destructiva; distinguir la lectura de la declaración persistente, la observación viva y el resultado. Probar ausencia del recurso o falta de acceso autorizado al destino sin fabricar datos ni sobrescribir contratos legítimos. No se fija todavía un esquema de archivo, un identificador hardware universal o una nueva política de permisos. No es requisito que el propio PID 1 escriba los archivos: debe establecerse la fase y el mecanismo de ejecución adecuados. Véase [primer hito ROOT](../01-hito-root.md).

**Criterio candidato:** demostrar la persistencia de una declaración contractual identificable y su correspondencia verificable con la capacidad observada, sin alterar el comportamiento convencional de PID 1 ni presuponer autorización de ejecución. La prueba aún no se ha realizado sobre la semilla.

## 3. Ensayo posterior: una sola admisión, fuera de PID 1

- **A, referencia:** SysVinit intacto y mismo arranque de la Práctica 01.
- **B, piloto:** el mismo SysVinit, el mismo Linux y la misma raíz de referencia. Añadir, como proceso separado, un piloto de `xuped 01` que decida sobre **un servicio de ensayo que solo escriba un registro**. El servicio representa al siguiente consumidor; no es xGNUpeD y no recibe competencias reales. No colocar el servicio también en un `respawn` independiente que pueda arrancarlo sin pasar por el control previsto.
- Separar **solicitud**, **acreditación**, **permiso de arranque**, **ejecución** y **confirmación de que el servicio está listo**. Un disparo manual o automatizado inicia la solicitud; un vencimiento solo constata que no se obtuvo confirmación. No cargar contratos reales en el reproductor de prueba ni permitir que el servicio cambie la condición que lo autoriza.
- Conservar la TTY y la recuperación convencional fuera de esa dependencia mientras dura el piloto. Si el servicio de ensayo no confirma disponibilidad, retener solo el paso dependiente. Si falla el piloto mismo, SysVinit debe seguir vivo y el camino de recuperación continuar disponible. Esto **no implementa** un éxtasis del kernel ni justifica un parche a Linux.

## 4. Pruebas de admisión y criterio de paso

| Caso en VM | Evidencia esperada |
|---|---|
| No hay solicitud, o la solicitud no está autorizada | El servicio de ensayo no arranca ni escribe su registro de actividad; el login y el cierre de sesión siguen funcionando. Distinguir ausencia de solicitud de denegación observada por la ruta de admisión, que puede producir un testigo autorizado separado. |
| Solicitud autorizada | El ejecutor inicia el servicio una vez y el registro distingue «lanzado» de «listo». |
| Servicio lanzado pero no confirma dentro del plazo | No se da paso al siguiente tramo; se registra el vencimiento; la TTY sigue disponible. |
| Piloto no disponible | SysVinit sigue ejerciendo PID 1, se mantiene la recuperación prevista y ningún inicio dependiente queda autorizado por defecto. |
| Retorno a A | Arranque y apagado de referencia recuperados desde la imagen o instantánea anterior. |

Al cierre, adjuntar la matriz, trazas de A y B y una lista de cambios con sus pruebas. **Solo si se demuestra que una obligación no puede verificarse o supervisarse fuera de PID 1 se estudia incorporarla al responsable PID 1.** Si se llega a derivar y distribuir código de SysVinit, registrar procedencia y preservar los avisos y la licencia aplicable.

Para el contraste negativo, el registro escrito por el servicio de prueba es distinto del testigo de la decisión del piloto. Comprobar con observaciones de proceso y de efectos que el servicio no se lanzó por otra vía, no solo que falta su línea de log; distinguir arranque denegado de un servicio lanzado que falla o no confirma disponibilidad. Aplicar la [precisión de Z-R102](../../../zalackware/acreditacion.md#precisión-de-z-r102--26-12-2026), sin convertir este ensayo posterior en la primera mutación de ROOT.

[Primer hito ROOT publicado](https://github.com/DeRootty/maGNUx/blob/master/zalty/reingenieria/constitucion-userland/01-hito-root.md) · [Manifiesto de xMETUpeD](https://github.com/DeRootty/maGNUx/blob/master/zalty/components/xMETUpeD/README.md) · [Registro de evidencia](https://github.com/DeRootty/maGNUx/blob/master/zalty/reingenieria/constitucion-userland/03-registro-evidencia.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
