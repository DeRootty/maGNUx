# KernelPanicShut — recuperación preconstitutiva de GRUB

> [Índice de arquitectura](README.md) · [Arquitectura de arranque](08-anillos-anclajes-arranque.md) · [xMETUpeD](../../zalty/components/xMETUpeD/README.md) · [Hito R1](../../zalty/reingenieria/constitucion-userland/01-hito-root.md) · [Inicio](../../README.md)

**08-12-2026. Postulado del autor y diseño pendiente de acreditación.** No hay parche, módulo, prompt nuevo ni ruta de transferencia implementados. No cambia la prioridad Linux vanilla + SysVinit.

## Competencia y límite

El autor propone KernelPanicShut (panic_shut) únicamente si no existe un xMETUpeD cargable o este falla en su nivel basal, antes de poder sostener su propia interfaz de mantenimiento ROOT. No es un sustituto general de panic(), una shell de Linux ni una nueva identidad sistémica. Su propósito es recuperar el propio GRUB en modo prompt, no recrear su intérprete dentro del kernel.

| Circunstancia | Resolución prevista |
|---|---|
| Arranque normal sin intervención | GRUB entrega el control; no se constituye figura de custodia |
| Solicitud voluntaria de prompt de GRUB | Caveman Ninja, figura preconstitutiva; grub> |
| xMETUpeD ausente, no ejecutable o fallo basal sin terminal ROOT operativa | KernelPanicShut, recuperación de GRUB; Dungeon Keeper, kps#_ |
| ROOT operativo pero semiosis mínima propia insuficiente | Mantenimiento ROOT, /# |
| xMETUpeD operativo, sucesor guped 01 no constituido ni capaz de atender su fallo | Éxtasis de xMETUpeD, /# |
| Fallo crítico que impide una transferencia fiable | Contención o pánico/reinicio conforme al mecanismo disponible; no prometer recuperación |

Caveman Ninja y Dungeon Keeper son figuras funcionales contingentes propuestas por el autor, no Metal Users, cuentas Linux, nuevos anillos ni rangos de privilegio. No hay Dungeon Keeper si no hay constitución frustrada; la solicitud voluntaria de un prompt no lo constituye. Pueden compartir el intérprete de GRUB: la procedencia y finalidad distinguen el contexto, no implican permisos diferentes. El prompt propuesto es literalmente kps#_ (KernelPanicShut#_); GRUB no lo ofrece actualmente. La custodia preconstitutiva no equivale a ROOT ni concede acceso irrestricto.

## Vía técnica por contrastar

El autor propone una intervención mínima y opcional, expresable mediante CONFIG_PANIC_SHUT. **I/P:** si se necesita en el camino previo a init, un componente configurado como built-in (opción booleana y, eventualmente, fichero panic_shut.c) evita depender de un módulo .ko que deba cargar userland. No se afirma que la opción exista en Linux. Antes de decidir un parche estudiar el código de la revisión fijada, los caminos de no-init y fallo/terminación de PID 1, los mecanismos existentes de reinicio y la interfaz de GRUB. No interceptar indiscriminadamente todos los pánicos. La señal de disponibilidad basal y el eventual watchdog, el testigo de fallo, la transferencia/reinicio, el reconocimiento del motivo por GRUB y la prevención de bucles requieren diseño y prueba.

Linux puede reiniciar después de panic mediante su configuración existente; ello no garantiza que GRUB entre en modo interactivo ni que se conserve el motivo. El cargador no queda residente como shell del kernel. Si se usa reinicio, no se conserva la ejecución del kernel anterior en éxtasis: se recupera el control de la máquina. Distinguir retención operativa en el mismo kernel y recuperación preconstitutiva. Estudiar si basta una política de arranque y un testigo fiable antes de modificar Linux; si es imprescindible, justificar el parche acotado y su coste de mantenimiento. No ejecutar operaciones complejas en contexto de pánico comprometido. No se promete escritura persistente segura desde ese contexto.

**P:** preservar autenticación de GRUB y cadena de arranque, integridad de artefactos, separación de acceso voluntario y por fallo, medios de rescate y límites de escritura. Probar primero en VM: arranque normal, solicitud manual, ausencia/no ejecución de init, fallo basal, ROOT disponible con COMM ausente, pérdida del testigo, fallo de transferencia y reinicio repetido. No confundir el prompt con autenticación ni con evidencia de hardware sano. Todos pendientes.

La encapsulación lúdica de diagnóstico es un artefacto independiente opcional, no parte de panic_shut, ni del kernel comprometido. [Colección distributiva](../../zalty/zalackware/encapsulaciones-testigo.md).

Referencias de contraste: [Linux: No working init found](https://docs.kernel.org/admin-guide/init.html), [parámetros del kernel](https://docs.kernel.org/admin-guide/kernel-parameters.html), [GNU GRUB: autenticación y autorización](https://www.gnu.org/software/grub/manual/grub/html_node/Authentication-and-authorisation.html). Fijar fuentes y versiones para los ensayos.
