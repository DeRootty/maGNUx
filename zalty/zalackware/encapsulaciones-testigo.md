# Zalackware — encapsulaciones lúdicas de acreditación por release

> [Programa Zalackware](README.md) · [Acreditación](acreditacion.md) · [Método de investigación](../../docs/notas/metodologia-investigacion.md) · [Inicio](../../README.md)

**08-12-2026. Horizonte distributivo aprobado para publicación por el autor.** No hay juegos, imágenes descargables, initramfs semiótico ni bancos de pruebas nuevos implementados. Los nombres de juegos son referencias culturales o propuestas provisionales, no marcas adoptadas.

## Propósito y orden de trabajo

El autor propone ofrecer, como gesto amistoso a quien utiliza una distribución semiótica, un entorno arrancable autónomo que permita jugar mientras se contrasta la máquina. No se trata de aprovechar un kernel averiado ni de hacer que el juego sea el diagnóstico: cada encapsulación contiene un core Linux funcional previamente acreditado y un entorno de ejecución especializado, independiente de la instalación que se examina. El juego demuestra funcionalidad asequible al usuario en primer plano; el banco de pruebas ejecuta comprobaciones rigurosas en segundo plano. Se puede jugar mientras se espera a un amigo experto o a un servicio técnico.

**Prioridad expresa del autor:** primero alcanzar y acreditar los objetivos constitutivos que ya están entre manos; solo después encapsular los resultados asequibles en un initramfs semiótico. No desarrollar initramfs ni juegos como nuevo objetivo previo. El initramfs convencional puede utilizarse si lo necesita la semilla. Los prototipos existentes son antecedentes, no pruebas de esta iniciativa. Cada release puede publicar una descarga útil derivada de su patrimonio acreditado sin esperar a Zalty OS completo. No se exige la existencia de ninguna de las encapsulaciones para cerrar una release.

~~~text
ingeniería de Rn → experimentación → acreditación y pulido
               → encapsulación derivada, contrastada como artefacto
                 ├─ primer plano: juego
                 └─ segundo plano: banco de pruebas → informe
               → publicación opcional del artefacto Rn
~~~

Una descarga necesita kernel compatible, initramfs, drivers/firmware, dependencias, recursos y método de arranque documentado o imagen arrancable autónoma; un initramfs aislado no basta. Puede servir también a equipos que nunca hayan instalado Zalty OS. Investigar reutilización de factores acreditados entre generaciones y adecuar cada composición al perfil hardware. No exige un kernel distinto por juego ni el mismo binario para hardware incompatible.

## R1 — xMETUpeD: funcionalidad material

**Autor:** Caveman Ninja y Dungeon Keeper son referencias lúdicas para una encapsulación funcional. Dungeon Keeper se vincula al acceso de recuperación por fallo basal; Caveman Ninja al acceso voluntario. Las figuras funcionales de GRUB se definen en [KernelPanicShut](../../docs/arquitectura/kernel-panic-shut.md), sin que los juegos sean parte del cargador ni requisito para recuperar el arranque.

**Primer plano:** juego de aventura de inspiración retro, con recursos originales o legítimamente licenciados. El objetivo es que el usuario compruebe por experiencia que la computadora funciona y pueda entretenerse, no que deba diagnosticar manualmente el hardware.

**Segundo plano (P):** CPU y cálculo verificable, RAM disponible y patrones, GPU, lectura no destructiva y telemetría SMART/NVMe, temperaturas, alimentación, temporización, buses y periféricos. Pruebas que requieran exclusividad (p. ej. memoria ocupada por el entorno) se separan; registrar cobertura y límites. No probar destructivamente discos ni forzar un equipo térmicamente inseguro.

El éxito del juego y las pruebas positivas tranquilizan y orientan hacia un fallo específico de software/configuración, pero no demuestran que absolutamente todo el hardware esté sano ni excluyen averías intermitentes, de recursos no ejercitados o de almacenamiento. Informar al usuario de qué se ha comprobado y qué no. El fallo en el entorno de referencia tampoco identifica por sí solo la causa material.

## R2 — xGNUpeD: comunicación, seguridad y criptografía

**Autor:** banco comunicativo, de seguridad y criptografía mientras el usuario juega a una reinterpretación humorística de los juegos en primera persona tipo Doom. Los adversarios son tartas conmemorativas; con un lanzacerillas se encienden sus velitas, en lugar de destruir enemigos. **Nombre de trabajo asistido:** Candle Doom; sin adopción comercial.

**Segundo plano (P):** integridad de mensajes, latencia, pérdidas, autenticación de interlocutores, vectores criptográficos conocidos, rechazo de peticiones ilegítimas, vigencia y revocación, interrupción y restablecimiento de comunicaciones y costes de operación. Interlocutores simulados o expresamente autorizados, red aislada por defecto, sin escanear ni atacar máquinas ajenas ni utilizar credenciales reales. No se proclama seguridad absoluta por superar vectores o casos de prueba.

## R3 — Dernel: contratos y cuentas

**Autor:** pruebas de contratos y cuentas máquina y orgánicas. Juego de inspiración Street Fighter en el que un mecánico se enfrenta a un motor averiado. Con la llave inglesa y buenos combos sustituye piezas rotas y ajusta tornillos; si falla, acaba cubierto de grasa y con las piezas esparcidas por el escenario. No es una pelea contra personas. **Nombre de trabajo asistido:** Wrench Fighter.

**Segundo plano (P):** constitución y habilitación de Metal Users, autenticación de agentes orgánicos, cuentas de máquina, administración contractual, configuración de demonios, delegación, escalados y rechazos, vigencia y revocación, auditoría y recuperación. Usar cuentas y contratos de laboratorio; no modificar los del propietario de la máquina.

## R4 — Trilobytes: sesiones, IA y transferencia contractual

**Autor:** probar inicios de sesión, inteligencia artificial y transferencia de privilegios contractuales; cubrir todos los contratos disponibles a ese nivel. El juego transcurre en un bar donde servir alcohol exige mayoría de edad: si se sirve a un menor, el jugador pierde vida. **Nombre de trabajo asistido:** Contract Bar. Las mecánicas de identidad, condiciones y autorización pueden extenderse a solicitudes legítimas, denegaciones, delegaciones a un camarero y revocación; son propuestas de juego, no nuevas reglas de seguridad del OS.

**Segundo plano (P):** matriz versionada de contratos disponibles, inicio/cierre de sesión, Alfa como Metal User, Alfabeth como agente IA, agentes orgánicos, concesión/delegación/transferencia y revocación efectiva de competencias, rechazo de suplantaciones y escaladas, auditoría y responsabilidades e intermediación entre estratos. Probar cada contrato aplicable con condiciones positivas, negativas, de límite y fallo; declarar exclusiones y motivos. No confundir transferencia autorizada con cesión ilimitada de autoridad; no usar privilegios reales ni conectar IA a credenciales o recursos externos por defecto. No proclamar acreditada una IA por una única prueba.

## Condiciones comunes de la realización (I/P)

- El banco de pruebas es independiente de la habilidad, puntuación, duración y finalización del juego. Resultados no dependen de ganar; se informa si se interrumpe o no concluye un ensayo. No se acredita automáticamente todo el sistema.
- Programar y medir la interferencia de cargas: el juego y las pruebas compiten por CPU, memoria, GPU y energía. Registrar concurrencia, comparar con pruebas aisladas y reservar ensayos exclusivos; controlar temperatura, interrupción segura y límites.
- No modificar por defecto el sistema instalado, sus cuentas, credenciales, contratos ni datos. Aislar red y almacenamiento, exportar informe solo con autorización, evitar secretos en registros. La posibilidad de jugar no concede autoridad de reparación.
- Registrar versión, manifiesto y hash de artefactos, perfil hardware, condiciones, ID–Action–Reaction cuando corresponda, casos ejecutados/omitidos, resultado positivo/negativo/inconcluyente, cobertura, límites y regresiones. No inventar evidencias; distinguir diagnóstico local de acreditación del desarrollo. La imagen derivada necesita su propia verificación de empaquetado y arranque.
- Reutilizar ingeniería común de pruebas y encapsulación antes de introducir cuatro pilas independientes. Cada release puede heredar ensayos anteriores donde corresponda. Las reglas y capacidades de Rn no se anticipan desde R1.
- Juegos comerciales de referencia (Caveman Ninja/Joe & Mac, Dungeon Keeper, Doom y Street Fighter): no se presume permiso para nombres, marcas, código, sprites, audio ni otros recursos. Elegir denominaciones finales y recursos originales o licenciados; verificar licencias por componente, incluida cualquier separación de obras. Los nombres de trabajo son editoriales.
- El usuario puede elegir diagnóstico sin juego, consultar o exportar resultados, detener las pruebas de forma segura y reiniciar/apagar. No se promete plazo ni publicación de binarios.

La iniciativa es técnica, distributiva y potencialmente pedagógica. Primero constituir, después acreditar y finalmente encapsular; la diversión no se interpone en el camino crítico. El usuario juega mientras la máquina se examina y puede compartir voluntariamente evidencias con el técnico o la comunidad. La continuidad en hélice se alimenta de evidencia y no de la puntuación del jugador.

Referencia técnica: [Linux — Ramfs, rootfs and initramfs](https://docs.kernel.org/filesystems/ramfs-rootfs-initramfs.html). Los perfiles, recetas, pruebas, licencias y versiones se fijarán cuando los resultados constitutivos lo permitan.
