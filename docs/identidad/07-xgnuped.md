# 07 — xGNUpeD: la capa de identidad

> [⬆ Subir a sección](README.md) · [📚 Índice docs](../README.md) · [🏠 Inicio](../../README.md)

> Si no existieran las comunidades Linux, esto no sería necesario.

---

## En pocas palabras

**xGNUpeD** es la capa que permite que un sistema GNU/Linux deje de arrancar como una suma anónima de kernel, drivers, servicios y distribución, y empiece a reconocerse como una entidad con identidad técnica.

Asocia:

- la máquina física o virtual;
- el kernel cargado;
- la distribución instalada;
- la política de arranque;
- la comunidad o linaje del sistema;
- y el lenguaje base con el que el Dernel podrá comunicarse con el kernel.

Su fundamento previo es [xMETUpeD / xuped 01](../../zalty/components/xMETUpeD/README.md): semiosis mínima de ROOT sobre el kernel. xGNUpeD consume ese fundamento y constituye `rcomm` (COMM) en Commland, con terminal `dercommtty`; no lo sustituye ni asume su autoridad material.

No es reducible a un `init` ni a un reemplazo de systemd. Es el **levantamiento constitutivo de la distribución** sobre la semiosis material ya establecida por xMETUpeD: además de declarar identidad, compone recursos y objetos funcionales bajo COMM para preparar las condiciones de constitución de Adminland por Dernel.

### Significado de xGNUpeD

La **x** remite a la familia Unix/Linux; **GNU** representa la operativa administrativa y de usuario; **peD**, unido a la U de GNU (**UpeD**), expresa el cometido de levantar una distribución sobre el núcleo Linux. La U compartida enlaza el entorno GNU con su constitución funcional. No atribuye a xGNUpeD la autoridad ADMIN: prepara las condiciones para que Dernel constituya el dominio en el que la ejercerá.

---

## Qué problema resuelve

Linux puede arrancar, montar raíz, cargar drivers y levantar servicios sin declarar de forma explícita:

```text
quién soy,
de dónde vengo,
qué distribución me interpreta,
qué política me legitima,
y qué continuidad mantengo respecto a mi instalación.
```

El resultado es poderoso, pero difuso. La identidad del sistema queda repartida entre:

- el bootloader;
- el kernel;
- `initramfs`;
- `/etc/os-release`;
- systemd u otro init;
- el gestor de paquetes;
- la configuración de la distribución;
- y la administración humana.

xGNUpeD propone reunir esa información temprana en una **identidad estructural reconocible**, anterior al despliegue ordinario del userspace.

---

## Qué es xGNUpeD

xGNUpeD puede entenderse como el **driver del sistema**.

Si el kernel tuviera una longitud conceptual, xGNUpeD aparecería al final de esa longitud:

```text
firmware
  → bootloader
    → kernel
      → initramfs
        → xMETUpeD / xuped 01 (ROOT)
          → xGNUpeD / guped 01 (COMM)
            → Dernel / duped 01 (ADMIN)
              → Trilobytes / pid 01
                → entorno operativo
```

No sustituye al kernel. No sustituye al init. No sustituye a la distribución.

Su papel es fijar una identidad inicial suficiente para que las capas posteriores no operen sobre una máquina muda, sino sobre un sistema que puede afirmar:

```text
soy este host,
con este kernel,
bajo esta distribución,
con esta política,
en este estado de arranque.
```

---

## Definición constitutiva vigente — 08-12-2026

**Rectificación expresa del autor.** Identidad y simetría son condiciones de las propiedades, no propiedades adicionales. La máquina semiótica resuelve las cuatro propiedades conforme a los contratos.

| Propiedad | Definición del autor |
|---|---|
| Distributiva | Permite un solo kernel y lo hace compatible con cualquier comunidad Linux que ofrezca distribución. |
| Conmutativa | Permite declarar el foco desde el cual Alfa, Alfabeth o un usuario orgánico aborda los mantenimientos y los escalados de privilegios a mayores. |
| Comunicativa | Declara la seguridad punto a punto y el grado en que se tienen en cuenta las propiedades distributiva y conmutativa en el destino. |
| Asociativa | Declara el parque metal que el host soberano debe integrar para resolver el resto de las propiedades dentro del dominio; declara un dominio o una federación. |

Identidad permite referenciar los participantes; simetría permite contrastar su correspondencia respecto de la propiedad concreta. No se presupone simetría absoluta, igualdad de autoridad ni una ley algebraica de cualquier operación. Una asimetría de autoridad puede coexistir con simetrías funcionales pactadas.

**Consecuencias de la refundición (I):** el reconocimiento del linaje y de las adaptaciones comunitarias, incluido /LoaD/, sirve al objetivo distributivo; seleccionar una perspectiva o entorno admitido puede ser un caso del foco conmutativo, pero no agota su definición ni concede privilegio. Las asociaciones de repositorios y formatos son antecedentes de compatibilidad, no la definición asociativa vigente. Autenticidad, cifrado, trazabilidad y autorización son cuestiones de realización comunicativa; un enlace no prueba por sí mismo el reconocimiento contractual en destino.

El objetivo de kernel común no promete que un mismo binario sirva para cualquier ISA, hardware o userland: se preserva la especialización material, la adhesión voluntaria y la necesidad de demostrar compatibilidades. No se decide aquí si se utilizarán distintas configuraciones o versiones dentro de la base común.

La máquina semiótica contrasta contrato, identidades, condiciones de simetría, estado observado y acción solicitada. Una propiedad declarada no equivale a una propiedad satisfecha; se permite, limita, retiene o deniega según el contrato y las autoridades competentes. No fija protocolo, algoritmo, ubicación ni implementación. Véanse [Metal Users y agentes](12-usuario-alfa.md), [dominio y federación](../manifesto/horizonte-soberania-intercomputacional.md) y [máquina semiótica](../lenguajes/semix/maquina-semiotica.md).

**Lectura histórica:** los encabezados «identidad distributiva», «identidad asociativa», «identidad conmutativa» e «identidad comunicativa» y matrices anteriores conservadas debajo documentan la evolución. No constituyen definiciones alternativas vigentes; las aplicaciones técnicas se conservan solo en lo compatible con la tabla anterior.

## Una identidad de sistema que emerge de cuatro propiedades

En la lectura desarrollada para el sitio editorial de maGNUx, **distributiva, asociativa, conmutativa y comunicativa son cuatro propiedades de una misma identidad sistémica**, no cuatro identidades de Host que deban competir entre sí. Los encabezados históricos «identidad distributiva», «identidad asociativa» y equivalentes se conservan en este documento para mantener la continuidad del corpus: describen cuatro aspectos de la identidad declarada por xGNUpeD.

```text
propiedad distributiva
+ propiedad asociativa
+ propiedad conmutativa
+ propiedad comunicativa
→ identidad del sistema declarada y susceptible de comprobación
```

La composición no consiste en sumar campos sin criterio. Requiere que las declaraciones no se contradigan y que pueda identificarse qué fuente, política o contexto respalda cada una. Una propiedad desconocida se debe declarar como tal; no se da por satisfecha por silencio.

Esta distinción permite conservar la diversidad distributiva sin convertirla en pérdida automática de identidad: xGNUpeD reconoce el linaje, las asociaciones aceptadas, las capacidades conmutables y la forma de comunicar su estado. El Dernel recibe una identidad articulada, no cuatro autoridades independientes.

---

## Identidad distributiva

La **identidad distributiva** expresa la relación del sistema con la distribución que lo interpreta.

No todos los GNU/Linux son equivalentes en su modo de administrar:

- instalación de aplicaciones;
- resolución de dependencias;
- actualización del sistema;
- estructura de repositorios;
- ciclo de vida de paquetes;
- políticas de seguridad;
- servicios iniciales;
- integración con escritorio o servidor.

La identidad distributiva permite declarar:

```text
este sistema pertenece a este linaje,
usa esta filosofía de distribución,
y debe ser gobernado de acuerdo con ella.
```

Ejemplos conceptuales:

| Distribución | Identidad distributiva probable |
|---|---|
| Gentoo | Construcción explícita, USE flags, control fino, compilación local. |
| openSUSE | Integración administrativa, YaST, Btrfs/Snapper, coherencia empresarial/comunitaria. |
| NixOS | Declaratividad fuerte, reproducibilidad, estado expresado como configuración. |
| Debian | Estabilidad, universalidad, contrato social, gestión clásica de paquetes. |

xGNUpeD no impone una distribución. La reconoce.

El [manifiesto de Zalty OS](../../zalty/MANIFESTO.md) propone un primer escenario de estudio de la propiedad distributiva: una identidad propia alimentada por fuentes Slackware y Gentoo/Portage, sin activar inicialmente la conmutación. Declara también el alcance específico del mapa conmutativo de Zalty. Se trata de una hipótesis experimental, no de una modificación de las competencias constitutivas ni de una capacidad demostrada.

---

## Identidad asociativa

La **identidad asociativa** permite crear relaciones semejantes con otras distribuciones, comunidades, repositorios o tiendas de aplicaciones, sin perder la identidad propia.

Un sistema puede necesitar dialogar con:

- repositorios externos;
- formatos de paquete ajenos;
- contenedores;
- capas Flatpak, Snap, AppImage o similares;
- tiendas de aplicaciones;
- herramientas de construcción cruzada;
- entornos de compatibilidad.

La identidad asociativa no dice “todo vale”. Dice:

```text
puedo asociarme con otros ecosistemas,
pero la asociación debe respetar mi identidad estructural.
```

Así, la compatibilidad no destruye soberanía. La amplía bajo contrato.

---

## Identidad conmutativa

La **identidad conmutativa** permite reconocer, filtrar o conmutar propiedades de otros sistemas sin confundirlas con la identidad base.

Por ejemplo, una distribución puede querer adoptar:

- una forma de instalar aplicaciones de otra distribución;
- una política de actualización distinta;
- un modelo de aislamiento;
- un runtime alternativo;
- un sistema de perfiles;
- una capa declarativa;
- o una estrategia de repositorios.

La identidad conmutativa permite distinguir:

```text
esto es propio,
esto es compatible,
esto es prestado,
esto es ajeno,
esto rompe el contrato.
```

Conmutar no significa perder identidad. Significa poder intercambiar propiedades bajo una regla explícita.

La precisión del autor del 28-11-2026 delimita el alcance de esa propiedad por compilación de xGNUpeD: `/LoaD/` materializa los recursos de las compatibilidades declaradas. Ampliar el conjunto admitido requiere recompilar xGNUpeD y adecuar los recursos; operar dentro del conjunto existente es una cuestión distinta de validación y autorización COMM. Véase [nota de compatibilidad conmutativa y /LoaD/](../notas/load-compatibilidad-xgnuped.md). No constituye una función ya implementada. La comunidad que quiera incorporar una filosofía distributiva deberá aportar su factor de compatibilidad con el fundamento común de maGNUx. La adhesión es voluntaria; las variantes acreditadas incorporarán Z al nombre propio, no a Linux (por ejemplo, ArchZ Linux y VoidZ Linux). Véase [adhesión voluntaria y convención Z](../../zalty/ECOSISTEMA-Z.md). GentooZ es un ejemplo hipotético: las particularidades que puedan trasladarse se expresarán en xGNUpeD y /LoaD/, bajo los límites de ROOT y ADMIN, sin exigir un kernel distinto para esa comunidad. Véase la [rectificación del autor](../notas/kernel-fundamento-magnux.md).

---

El [principio de competencia por finalidad distributiva](../notas/kernel-fundamento-magnux.md#principio-de-competencia-por-finalidad-distributiva) precisa el límite: las particularidades cuya razón de ser sea una filosofía comunitaria corresponden a xGNUpeD. La procedencia de un mecanismo o su uso minoritario no bastan para excluirlo del kernel común. La separación efectiva está pendiente de contraste y no altera las competencias ADMIN.

## Identidad comunicativa

La **identidad comunicativa** dota al sistema de una forma coherente de registrar, auditar y transmitir su estado.

En el corpus anterior se vinculaba esta propiedad con un posible **motor de criptografía soberano**. Refundido dentro de maGNUx, esto significa:

```text
la comunicación del sistema debe poder ser trazable,
autenticable,
y coherente con la identidad declarada.
```

La identidad comunicativa conecta con:

- logs tempranos;
- medición de arranque;
- huellas de estado;
- comunicación entre capas;
- IPC;
- DBus;
- Kommu;
- cifrado;
- políticas de confianza cero.

Sin identidad comunicativa, el sistema puede ejecutar. Pero no puede explicar de forma fiable qué ejecutó, desde dónde y bajo qué legitimidad.

La constitución semiótica de las comunicaciones exige que xGNUpeD permita identificar los canales y objetos comunicativos que habilita: extremos, alcance local o externo, identidad funcional, capacidades y contrato aplicable. COMM gobierna las condiciones de comunicación, no toda la operación que utiliza un canal. Una autorización de escucha local puede concederse por anticipado; exponer el servicio o cambiar su alcance exige respetar el contrato COMM. El socket y sus buffers permanecen materialmente bajo el kernel; su consumo puede atribuirse a una actividad de Userland o a infraestructura compartida de Adminland según la evidencia, sin convertir esa atribución en un permiso.

La procedencia de las referencias deberá poder verificarse y su revocación propagarse. El diseño no presupone que una dirección IP, puerto o descriptor identifique por sí solo una aplicación. Esta distinción conecta con [la atribución de recursos en Dernel](09-dernel.md).

---

## Las cuatro propiedades como matriz

| Propiedad | Pregunta que responde | Riesgo si falta |
|---|---|---|
| Distributiva | ¿A qué linaje pertenece este sistema? | Linux genérico sin autoridad contextual. |
| Asociativa | ¿Con quién puede relacionarse sin perder coherencia? | Compatibilidad caótica. |
| Conmutativa | ¿Qué puede adoptar, filtrar o rechazar? | Mezcla insegura de políticas incompatibles. |
| Comunicativa | ¿Cómo declara y transmite su estado? | Opacidad, logs sin autoridad, trazabilidad débil. |

Estas cuatro propiedades no son decoración teórica. Son la base para que el Dernel pueda operar sobre un sistema que ya tiene una identidad mínima.

---

## Criterio práctico de observación

La lectura editorial del sitio propone convertir cada propiedad en una pregunta que pueda investigarse:

| Propiedad | Declaración esperada | Observación o comprobación pendiente |
|---|---|---|
| Distributiva | Distribución, kernel y linaje base | Contrastar los datos declarados con el Host arrancado. |
| Asociativa | Comunidad, repositorios, perfil y relaciones admitidas | Comprobar que una asociación está amparada por política y contrato. |
| Conmutativa | Capacidades propias, compatibles, prestadas o rechazadas; contexto de arranque | Verificar que el cambio de contexto o de componente no falsea la identidad. |
| Comunicativa | Eventos, estado y origen de las declaraciones | Examinar trazas, integridad y continuidad entre etapas. |

Una hipótesis adicional del sitio pregunta si las propiedades declaradas permitirían **reducir comprobaciones redundantes o recorridos innecesarios**. Sigue siendo una cuestión de investigación, no una mejora de rendimiento acreditada. Habría que comparar trazas, número de verificaciones, costes y resultados bajo configuraciones equivalentes.

Para el subconjunto técnicamente definido, véase la [especificación HostID](../propuesta-tecnica/01-xgnuped-spec.md).

---

## Horizonte de conmutación comunitaria

La meta experimental es una única implementación de xGNUpeD que reconozca Gentoo, Slackware y Arch Linux y permita a un usuario autenticado invocar COMM temporalmente para conmutar de filosofía distributiva, preservando la identidad constitutiva y la continuidad de Adminland y Userland. No se requiere invocar ADMIN para la selección distributiva; las operaciones que afecten competencias ajenas necesitan autorización y ejecutores conformes. No se confunde seleccionar un entorno con sustituir todo el userland. Los [cuatro laboratorios](../laboratorios/README.md) preparan el contraste, y el [horizonte de identidad en transformación](../manifesto/05-horizonte-identidad-temporal.md) formula criterios y límites. No es una capacidad implementada.

### Coexistencia de semiosis bajo contrato

**Ampliación del autor (28-11-2026):** la propiedad conmutativa permite no solo seleccionar una filosofía distributiva, sino mantener varias operativas al mismo tiempo bajo una misma sesión, gracias a la configuración semiótica de RAM. SteamZ OS designa una posible adaptación orientada al gaming; DebianZ y GentooZ ilustran respectivamente continuidad de servicio e ingeniería. Son nombres conceptuales, no adaptaciones existentes ni adhesiones de sus comunidades o de Valve.

| Semiosis | Actividad y prioridad contractual ilustrativa |
|---|---|
| DebianZ | Servicio estable y continuo, con recursos y tolerancias previamente comprometidos. |
| GentooZ | Ingeniería, estudio de arquitectura y compilación, con demanda variable. |
| SteamZ OS | Juego, gráficos y latencia, dentro del presupuesto material disponible. |

Un usuario ordinario solicita mediante privilegios COMM la conmutación de perspectiva o la activación de una semiosis ya admitida y autorizada. Los otros dominios pueden continuar operando. xGNUpeD levanta los demonios de negociación y coordina los contratos; Dernel configura esos demonios y conserva ADMIN; ROOT arbitra y protege materialmente. Los recursos de compatibilidad corresponden a /LoaD/ y se mantienen las condiciones de compilación, despliegue, validación y autorización. La selección de perspectiva no equivale a una nueva concesión de privilegios ni a una recompilación del kernel.

**Deriva asistida:** conmutación, concurrencia, composición de capacidades y preservación de actividades son manifestaciones candidatas de la misma propiedad conmutativa, no cuatro propiedades constitutivas nuevas. Componer no significa mezclar sin control bibliotecas, bases de paquetes o espacios de nombres. Un contrato incompatible se rechaza o aplaza; ningún perfil puede garantizar potencia que el hardware no ofrece. Véanse [RAM semiótica como condición](../arquitectura/03-estratos.md#configuración-semiótica-como-condición-de-coexistencia) y [Trilobytes](08-trilobytes.md#perspectiva-semiótica-de-la-sesión).

## Relación con systemd

systemd resuelve problemas reales: orden de arranque, servicios, cgroups, sesiones, logs, dependencias, activación de unidades y estado del sistema.

Pero lo hace dentro de un espacio que ya presupone que el sistema existe.

xGNUpeD se sitúa antes en la pregunta:

```text
¿qué tiene que quedar declarado para que ese sistema pueda existir con identidad propia?
```

Por eso la comparación con systemd es razonable, pero xGNUpeD es más que un gestor de arranque y servicios: constituye la distribución y Commland. Dernel constituye Adminland y concede las licencias pertinentes; Trilobytes constituye Userland y revela la sesión. En Linux real no existe un PID 0 de userland; el eventual proceso init (PID 1), supervisor o gestor de servicios pertenece al diseño técnico, que puede reutilizar mecanismos existentes.

---

## Metaconfiguración y anclajes (01-12-2026)

xGNUpeD se inicia tras la habilitación por xMETUpeD (cuyo demonio propio es xuped 01); el demonio constitutivo propio de COMM es guped 01 según la rectificación del 02-12-2026. xGNUpeD asigna un ID administrativo a cada instancia creada por Dernel. No necesita gestionar la estructura interna de ADMIN. /LoaD/ declara cómo interactuar con el kernel para utilizar las capacidades distributivas admitidas. La finalidad es el potencial dinámico general de xGNUpeD, incluida la negociación concurrente; la baja latencia es un ejemplo. Véanse [anillos](../arquitectura/08-anillos-anclajes-arranque.md) y [metaconfiguración](../notas/metaconfiguracion-xgnuped.md). No se modifica la propiedad conmutativa ni se presume que un ID confiera permisos.

## RAM semiótica y demonios de negociación

**Precisión constitutiva del autor (28-11-2026):** xGNUpeD utiliza la RAM semiótica para constituir el ámbito funcional sobre los recursos materiales de ROOT. Es xGNUpeD quien levanta los demonios encargados de negociar contratos; su configuración corresponde al ámbito de Dernel/ADMIN. La finalidad es desacoplar la evolución de estas capacidades de la evolución del código del kernel.

El kernel proporciona, arbitra y protege los recursos; COMM constituye y media las relaciones semióticas; ADMIN configura los demonios y gobierna la utilización administrativa dentro de los límites concedidos. No se confunde el levantamiento de los demonios de negociación con la gestión administrativa de todos los servicios. Tampoco se confunde la negociación de un contrato con la autoridad para otorgar permisos que pertenecen a otro estrato.

El [direccionamiento semiótico de RAM](../arquitectura/03-estratos.md#direccionamiento-semiótico-de-ram) no prescribe una partición física de memoria ni reemplaza las garantías materiales de ROOT. Quedan por especificar las interfaces, el contrato de arranque previo a ADMIN, el ciclo de vida, la configuración, la revocación y el tratamiento de fallos. Véase [economía de ingeniería y RAM semiótica](../notas/kernel-fundamento-magnux.md#economía-de-ingeniería-y-ram-semiótica).

**Continuación del 29-11-2026 (registro del autor):** la [precisión sobre ID–Action–Reaction, Token, Feed y tablas semióticas](../manifesto/EPILOGO.md#29-de-noviembre--ram-semiótica-token-y-feed) se conserva en el epílogo, pendiente de recuperar el diálogo completo y formalizar sus consecuencias. No constituye una especificación de implementación.


---

## xGNUpeD como estrato intermedio de existencia funcional (canal G)

COMM/xGNUpeD no se limita a renombrar un socket o una interfaz: puede articular recursos y servicios bajo una identidad de comunicación, estado y dependencias, de modo que una entidad funcional sea significativa para otras capas aunque el kernel solo registre sus componentes técnicos.

Ejemplo de la propuesta RGBA: `r:net0` es un recurso reconocido por el kernel; `g:connectivity` es un servicio de identidad y comunicación que usa ese recurso. Dernel puede incorporar la segunda entidad a sus propias estructuras sin necesidad de que el kernel interprete su significado administrativo.

El descriptor ilustrativo del 23-11-2026 propone `issuer=COMM`, identificador estable, clase, dependencias con R, versión de estado y contratos asociados. Su presentación no sustituye la legitimación ni la aplicación de permisos materiales. Estos campos no son una API aprobada ni una redefinición de ID–Action–Reaction, Token o Feed.

Véanse el [modelo ecológico](../manifesto/04-modelo-ecologico-rgba.md) y la [especificación provisional de sesión](../propuesta-tecnica/04-sesion-rgba-spec.md).

---

## Relación con Dernel

El Dernel necesita saber sobre qué host concede licencia operativa.

No puede conceder licencia sobre una máquina abstracta. Necesita una identidad de base:

```text
xMETUpeD constituye ROOT y Rootland sobre el kernel.
xGNUpeD constituye COMM y Commland y levanta la distribución.
Dernel constituye ADMIN y Adminland; concede licencia operativa.
Trilobytes constituye Alfa y Userland, verifica y revela la sesión.
```

Sin xGNUpeD, el Dernel sería una autoridad sin sujeto claro.

---

## Secuencia de identidad

```text
Kernel (instrumento material)
  └── xMETUpeD / xuped 01 / ROOT / Rootland
       ↓
      xGNUpeD / guped 01 / COMM / Commland
        ├── identidad distributiva
        ├── identidad asociativa
        ├── identidad conmutativa
        └── identidad comunicativa
              ↓
            Dernel / ADMIN / Adminland
              ↓ licencia operativa
            Trilobytes / Alfa / Userland
              ↓
            Sesión de usuario
```

---

## COMM, identidad y delegación a Trilobytes

La asociación funcional propuesta es **COMM ↔ xGNUpeD**, del mismo modo que ROOT opera ante el Kernel y ADMIN ante Dernel. Este vínculo **no** sustituye la misión original de xGNUpeD: declarar una identidad técnica temprana distributiva, asociativa, conmutativa y comunicativa.

La identidad sistémica del Host, con sus cuatro propiedades, se articula en xGNUpeD a partir del fundamento material previamente reconocido y verificado por ROOT mediante xMETUpeD. Trilobytes **no inventa ni reemplaza** esa identidad; la utiliza para vincular actividad, sesión, contrato y mandato a un mismo sistema reconocible.

COMM puede conceder desde su ámbito una **delegación positiva** para la futura intermediación de Trilobytes. Dicha concesión no equivale a la de ROOT o ADMIN, no confiere permisos ajenos y debe verificarse junto a las otras dos antes de habilitar al agente.

La relación es **secuencial al constituir identidad** y puede volverse **transversal durante la operación**: una vez iniciado, Trilobytes puede dialogar con xGNUpeD/COMM sin alterar la identidad de origen.

Véase [la ampliación de Trilobytes](08-trilobytes.md) y su [especificación propuesta](../propuesta-tecnica/03-trilobytes-mediacion-spec.md).

---

## Criterio de aceptación conceptual

xGNUpeD existe correctamente si permite responder antes del userspace ordinario:

1. qué sistema está arrancando;
2. qué distribución lo interpreta;
3. qué kernel lo sostiene;
4. qué política mínima lo legitima;
5. qué asociaciones acepta;
6. qué propiedades puede conmutar;
7. cómo comunica su estado;
8. qué continuidad mantiene hacia Dernel.

---

*← [Capas POSIX](../arquitectura/06-capas-posix.md) | [Índice](../README.md) | Siguiente: [Trilobytes →](08-trilobytes.md)*

## Frontera de evidencia semiótica — 09-12-2026

La [dernelización](../manifesto/horizonte-dernelizacion.md) distingue testimonio interno de intercambio interdominios: COMM resuelve la salida de evidencia conforme a contratos, sin conferir al proveedor de una aplicación autoridad sobre la observación sistémica.
