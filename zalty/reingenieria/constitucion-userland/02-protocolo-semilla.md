# Protocolo piloto — semilla Zalackware hasta login

> [Constitución progresiva](README.md) · [Primer hito ROOT](01-hito-root.md) · [Acreditación](../../zalackware/acreditacion.md) · [Registro de evidencia](03-registro-evidencia.md)

**P — propuesta asistida del 05-12-2026. No ejecutada.** El propósito es convertir la reconstrucción convencional en una secuencia auditable, no instalar todavía Zalackware sobre el equipo físico. No se publica una receta de compilación cerrada sin comprobar las dependencias, fuentes y herramientas.

## 0. Entorno y fuentes

Perfil piloto propuesto: VM x86-64, disco virtual desechable, consola serie capturable, red desactivada durante las primeras pruebas. QEMU/KVM es candidato; comprobar disponibilidad de aceleración en el anfitrión sin hacerla requisito para comprender el arranque. Fijar firmware y máquina virtual, CPU virtual, RAM, dispositivo de almacenamiento, sistema de archivos y consola. Conservar configuración de la VM y no exponer discos reales.

| Elemento | Referencia | Pendiente antes de construir |
|---|---|---|
| Kernel | Linux 6.18.66, [commit fijado](../../../docs/kernel/superficies-expuestas/linux-6.18.66/README.md) | archivo, firma, hash, configuración |
| Método | LFS 12.4 SysVinit | fuentes pertinentes, adaptar orden y dependencias sin copiar versiones por defecto |
| Semilla | Slackware 15.0 x86-64, propuesta | ISO/árbol exacto, inventario de paquetes, revisiones y firmas |
| SysVinit | versión efectiva en la semilla | código fuente, parches, licencia, binario y ELF |
| Scripts | inittab, rc.S, rc.M, rc.K, rc.6, scripts llamados | origen, hash, líneas, archivos de configuración |
| Toolchain | [Aula GCC](../../../docs/laboratorios/gentoo/aula-gcc/README.md) | GCC, binutils, libc, cabeceras, flags, target, dependencias |

Separar árbol de fuentes, salida de compilación, raíz huésped y evidencias. No confundir la selección de GCC para traducir con su uso acreditado para construir este kernel. Registrar si se reutilizan binarios de Slackware o se reconstruyen; etiquetar cada variante y no llamar LFS puro a la mezcla.

**AX-05 — comprobación de referencia antes de una conclusión de conformidad:** para cada expectativa SEED-Pxx fijar el instrumento y versión real, fuente concreta, condiciones del perfil, precondiciones, resultado esperado y límites. Indicarlos en el [registro de evidencia](03-registro-evidencia.md) junto al dictamen documental del [método](../../../docs/notas/metodologia-investigacion.md#condicion-documental-ax-05). Si falta un dato decisivo (por ejemplo, el binario real de SysVinit o la configuración que permite montar la raíz), anotar insuficiencia o indeterminación y qué consulta/ensayo exploratorio permitirá resolverla; no deducir éxito o defecto. No se exige terminar toda la documentación Linux/GCC para caracterizar un caso bien delimitado. Los controles de aceptación y la prioridad de Linux vanilla + SysVinit hasta login permanecen intactos.

## 1. Secuencia de experimentación

| Prueba | Cambio único o unidad controlada | Observación de aceptación | Control negativo |
|---|---|---|---|
| SEED-P01 | kernel + consola | versión, parámetros y punto de entrega a init | ausencia de init utilizable |
| SEED-P02 | primer /init mínimo, estático | ejecución, PID 1 vivo, salida por consola, recogida de hijo | hijo con error controlado |
| SEED-P03 | raíz, /dev, procfs y sysfs según necesidad | montajes correctos, dispositivo y estado verificable | superficie ausente o permiso insuficiente |
| SEED-P04 | loader, libc, shell y utilidades | ELF ejecutable en raíz huésped, dependencias satisfechas | dependencia ausente en copia desechable |
| SEED-P05 | SysVinit e inittab mínimos | PID 1, ejecución de acción y parada ordenada | servicio de prueba no disponible |
| SEED-P06 | getty, login y shell | autenticación de usuario de laboratorio, sesión, cierre y nuevo login | credencial de prueba incorrecta |
| SEED-P07 | secuencia convencional Slackware | arranque y apagado de referencia, inventario de operaciones | fallo seleccionado de servicio no crítico |
| SEED-P08 | repetición de construcción y arranque | trazas reproducibles, diferencias justificadas, recuperación | arranque anterior conservado |

No realizar los controles negativos fuera de la VM. No confundir la ejecución de un programa que imprime un mensaje y sale con un PID 1 funcional. En arranque directo, los drivers necesarios para la raíz deben estar disponibles antes del montaje; con initramfs se documentará cómo se obtienen. En ambos casos se conserva un solo responsable PID 1 efectivo por namespace. Un login exitoso no demuestra por sí solo parada, recuperación ni seguridad.

## 2. Disección de Slackware

Por cada llamada de inittab y cada unidad funcional de los scripts: fijar archivo/líneas, programa ejecutado, parámetros, privilegios y dependencias; observar las operaciones reales sin atribuir al script las del kernel. Identificar qué se puede omitir en el perfil mínimo, qué se necesita para login y qué se reserva para otros ámbitos. Los scripts se estudian en el orden efectivo, no por una lista inferida.

No convertir el procedimiento de trazado en requisito de producción: herramientas de diagnóstico pueden cambiar tiempos y dependencias. Registrar límites de observación. Contrastar la lectura estática, la traza de arranque y una prueba focalizada. Vincular cada resultado con una [ficha relacional](../../../docs/relaciones/ficha.md) y el [glosario KSE](../../../docs/kernel/superficies-expuestas/linux-6.18.66/glosario.md).

## 3. Puerta de paso a R1

Primero acreditar semilla convencional (Z-S01 y Z-S02). Luego elegir una operación discreta y sustituir solo la parte comprendida bajo supervisión de xuped 01, manteniendo las otras responsabilidades y ruta de rescate. No modificar el kernel como primer recurso. Conservar comparación anterior/posterior. Para el piloto de R1, observar y verificar montajes es candidato de baja complejidad; no constituye por sí solo la semiosis mínima ni la acreditación de ROOT.

La preparación documental puede continuar en paralelo a la cola GCC; los ensayos quedan pendientes hasta disponer del entorno. No se ha compilado kernel ni generado imagen.

## Continuidad posterior a la semilla — 08-12-2026

La semilla convencional hasta login no se convierte en xMETUpeD antes de acreditarla. Después, fijar las unidades funcionales y sus recurrencias de init.c, inittab, scripts rc.S/rc.M efectivos, herramientas de terminal y dependencias; comparar las necesidades ROOT con factores de NixOS y, selectivamente, Kubernetes. No confundir systemd ni un controlador con SysVinit. [Factorización](../../../docs/manifesto/horizonte-factorizacion-ingenierias.md). El objetivo de la mutación y sus casos negativos se mantienen en el [hito ROOT](01-hito-root.md); no se añade una dependencia de NixOS/Kubernetes a la semilla. Conservar medio de rescate, binario/configuración anteriores y responsabilidad efectiva de PID 1.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md)

<!-- magnux:navigation:end -->
