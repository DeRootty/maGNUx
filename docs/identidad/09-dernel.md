# 09 — Dernel: licencia operativa

> [⬆ Subir a sección](README.md) · [📚 Índice docs](../README.md) · [🏠 Inicio](../../README.md)

**Continuación del estudio Dernel || Kernel:** [Dernelización del kernel](../manifesto/horizonte-dernelizacion.md). Desde allí se accede a la superficie del kernel candidata a estudio y a la documentación técnica en español.

> Dernel expresa una intuición importante: el sistema necesita una capa capaz de **traducir soberanía material en capacidad operativa legítima**.

---

## En pocas palabras

La descripción de Dernel expresa su función en la arquitectura objetivo. No presupone que exista un frontend protegido implantado sobre Linux; el [contraste instrumental](../manifesto/base-axiomatica-idoneidad-instrumental.md) distingue esa expectativa del motor nativo y de los ensayos acreditados.

**Dernel** constituye **Adminland** y capacita a `radmin` (ADMIN; terminal `deradmintty`) a partir de las condiciones preparadas por xGNUpeD. Convierte la identidad estructural del Host en **licencia operativa** para el Guest y prepara las condiciones de Userland, cuya constitución corresponde a Trilobytes. ADMIN es su autoridad propia dentro de ese contrato; el usuario ordinario no hereda esa autoridad.

No sustituye al kernel. No es un init completo. No es simplemente un gestor de servicios.

Su función es más concreta:

```text
recibir una identidad de sistema ya declarada por xGNUpeD,
y decidir bajo qué condiciones el entorno operativo puede usar el Host.
```

En la lectura antigua aparecía como Dernel/ZaltID. En esta refundición, **ZaltID** queda entendido como el modelo de identidad del Dernel: la forma en que el Dernel reconoce, delimita y concede autoridad operativa.

---

## Qué problema resuelve

En Linux tradicional, el sistema pasa del kernel al espacio de usuario mediante mecanismos muy eficaces, pero la frontera entre autoridad estructural y operación cotidiana no siempre queda formulada como contrato.

El resultado es que muchas piezas acaban mezcladas:

- init;
- supervisor de servicios;
- sesiones;
- permisos;
- comunicación;
- política;
- administración;
- entorno gráfico;
- servicios de usuario;
- privilegios root.

Dernel intenta separar dos preguntas:

```text
¿quién sostiene materialmente el sistema?
```

Y:

```text
¿quién tiene licencia para operar sobre ese sistema?
```

La primera pregunta pertenece al Host. La segunda pertenece al Guest autorizado.

---

## Qué no es Dernel

Dernel no es:

- un nuevo kernel;
- un microkernel;
- un init universal;
- un reemplazo completo de systemd;
- un gestor de escritorio;
- un demonio de sesión;
- un simple policy manager.

Dernel no intenta hacer todo. Precisamente intenta evitar que una sola pieza mezcle autoridad, operación, sesión, comunicación y política sin una separación explícita.

---

## Qué sí es Dernel

Dernel es una **capa de licencia operativa**.

Media entre:

```text
Host estructural
(kernel instrumental + xMETUpeD/Rootland + xGNUpeD/Commland)
        ↓
Adminland (Dernel / ADMIN)
        ↓ licencia operativa
Trilobytes / Alfa / Userland
        ↓
Guest operativo
(entorno de usuario, servicios y sesión)
```

Su tarea es responder:

1. qué parte del Host puede ser usada;
2. por qué entidad Guest;
3. bajo qué política;
4. con qué límites;
5. durante qué estado del sistema;
6. con qué trazabilidad;
7. y bajo qué posibilidad de revocación.

---

### Operativa humana y ejecución en modo estricto

El Dernel dota al sistema de capacidad de **operativa humana**: dentro de su competencia, traduce las operaciones autorizadas para que su resultado, sea ejecución o denegación, pueda apreciarse en el plano orgánico. Que un proceso figure como iniciado no demuestra que haya prestado el servicio esperado. Trilobytes puede hacer visible el resultado en la sesión; el Dernel no es la interfaz de usuario ni el motor que ejecuta la operación material.

En un sistema estrictamente semiótico, una operación de aplicación solo se remite al kernel cuando se ha respetado la soberanía de todas las capas que intervienen. Cada capa acredita las condiciones que le corresponden. **El Dernel traduce la operación autorizada; no crea la autorización al traducirla.** En el modo protegido descrito en la [dernelización](../manifesto/horizonte-dernelizacion.md), el Dernel es el frontend para Userland y xMETUpeD conserva la interlocución material con el kernel.

Por ejemplo, el consentimiento orgánico para instalar una aplicación no sustituye su contrato de ejecución. Si falta un contrato exigible o no es válido, en modo estricto se deniega el arranque antes de traducir o remitir al kernel las operaciones de esa ejecución. Que la aplicación pudiera ejecutarse sobre Linux convencional no justifica una vía alternativa en modo estricto. La persona puede recibir una respuesta que indique qué condición contractual impidió el arranque, sin confundir la denegación con un fallo del kernel.

En el contraste de esa frontera, impedir una ejecución no autorizada es distinto de impedir cualquier modificación del estado de la máquina. Un testigo legítimo del rechazo puede existir sin producir ni conceder el efecto denegado; sus datos y divulgación también están sujetos a contrato. Si el motor no recibió la operación, no se le atribuye un resultado. Si ya fue invocada, una devolución de error no demuestra que todos sus efectos se hayan evitado o revertido. [Precisión de aceptación Z-R102](../../zalty/zalackware/acreditacion.md#precisión-de-z-r102--26-12-2026).

Esta regla describe el diseño de maGNUx. No acredita que Linux vanilla implemente esa mediación ni modifica por sí sola el modo de compatibilidad. El [registro de fuentes dernelizables de Linux 6.18.66](../kernel/superficies-expuestas/linux-6.18.66/README.md) sirve de referencia para estudiar las interfaces, no como prueba de que el modo estricto ya funcione.

### Adminland sostiene la capacidad; Userland consume la capacidad

Dernel administra la instalación y retirada de software, la configuración, supervisión y ejecución de servicios, la gestión de usuarios y grupos, permisos ordinarios, dependencias y registros administrativos. Puede modificar propiedades de ejecución y distribuir cuotas dentro de los límites ROOT y COMM previamente concedidos. El hecho de que una acción sea administrativa no le autoriza a ampliar su exposición de red, modificar políticas comunicativas o disponer de reservas materiales fuera de contrato. Userland incluye actividades no interactivas y servicios de aplicación: no equivale únicamente a la sesión de una persona.

#### Caso constitutivo: Apache

Un servidor Apache puede sostener una web, una webapp, una API y sus dependencias de backend. No todo lo que consume Apache pertenece semióticamente a Adminland por el hecho de ejecutarse en sus procesos.

| Recurso o relación | Atribución propuesta |
|---|---|
| Proceso maestro, configuración y supervisión del servicio | Adminland |
| Capacidad de escucha y política de exposición | COMM, con ejecución material ROOT |
| Peticiones, trabajo de aplicación y memoria exclusiva de sus backends | Userland, por identidad de actividad |
| Buffers atribuibles a conexiones o peticiones | Consumo de la actividad correspondiente; gestión material ROOT |
| Trabajadores, cachés, librerías y conexiones compartidas | Infraestructura o consumo compartido según función y evidencia; sin atribución exclusiva ficticia |
| Registros administrativos y de actividad | Acceso y retención bajo contratos distintos según finalidad y sensibilidad |

Un socket de escucha puede atender múltiples virtual hosts; una conexión persistente puede servir distintas peticiones y HTTP/2 puede multiplexar flujos. El destino funcional puede conocerse después de establecer la conexión. Por ello no se deduce una aplicación a partir de cada socket sin instrumentación y contexto. La clasificación podrá ser provisional, actualizarse o quedar indeterminada.

Dernel mantiene la licencia y los límites administrativos y operativos de cada actividad. El sistema podría ensayar esta separación mediante procesos o grupos de trabajadores dedicados, cgroups v2 y telemetría de servicio; los recursos compartidos no se vuelven separables automáticamente. Una referencia semiótica debe describir la actividad y el contrato que la legitiman, enlazar con evidencia verificable y distinguir recursos medidos de estimaciones. El acceso a logs no implica acceso indiscriminado a datos de otros dominios.

La separación se desarrolla en [los estratos](../arquitectura/03-estratos.md) y proporciona a Alfa un mapa conceptual para investigar la causa de anomalías sin confundir infraestructura con demanda.

## Dernel run time y Dernel guest

El Dernel se divide conceptualmente en dos áreas:

### Dernel run time

Pertenece al área del Host.

Gestiona:

- ciclo de ejecución acreditado;
- relación con hardware disponible;
- continuidad entre identidad temprana y operación;
- validación de procesos críticos;
- estado del sistema desde el punto de vista de autoridad estructural.

### Dernel guest

Pertenece al área Guest.

Gestiona:

- licencia recibida por el entorno operativo;
- límites del usuario o sesión;
- condiciones de ejecución;
- permisos derivados;
- relación con Logon, Login y Trilobytes.

```text
Host:
  ├── Kernel host
  ├── xGNUpeD
  ├── Kommu services
  └── Dernel run time

Guest:
  ├── Dernel guest
  ├── Trilobytes
  ├── Logon service
  └── Login sesión
```

---

## ZaltID como modelo del Dernel

ZaltID no debe entenderse como un nombre decorativo. Es el modelo de identidad que permite al Dernel operar con una pregunta precisa:

```text
¿qué identidad está solicitando licencia operativa sobre este Host?
```

ZaltID concentra:

- identidad del Host;
- identidad del Guest;
- relación entre distribución y sistema;
- política de arranque;
- contrato operativo;
- estado de confianza;
- legitimación de la sesión;
- capacidad de revocación.

Dernel sin ZaltID sería una capa de permisos sin teoría de identidad.

ZaltID sin Dernel sería una identidad sin capacidad operativa.

---

## Relación con el idle y los procesos no legítimos

El corpus anterior planteaba una intuición importante: los tiempos muertos o zonas difusas del arranque pueden convertirse en ventanas de ataque.

No se trata de afirmar que todo idle sea vulnerable por sí mismo, sino de reconocer una idea sistémica:

```text
si el sistema no sabe distinguir qué proceso aporta al levantamiento
y qué proceso solo aparece durante una ventana ambigua,
entonces la legitimidad del arranque queda debilitada.
```

Dernel introduce una pregunta temprana:

```text
¿este proceso contribuye a levantar el Host
o intenta aprovecharse de una fase no declarada?
```

Por eso la distinción es:

| Resultado | Interpretación |
|---|---|
| Aporta a la continuidad del Host | Proceso candidato a validación. |
| No aporta y aparece en fase crítica | Proceso sospechoso o exploit. |
| Aporta pero excede contrato | Proceso degradable, aislable o rechazable. |

---

## Relación con systemd

systemd mantiene una línea de continuidad operativa muy potente: servicios, unidades, dependencias, logs, cgroups, sesiones y activación.

Dernel no niega esa utilidad. La reubica.

La crítica conceptual es que systemd puede terminar siendo:

```text
arranque + supervisión + sesión + política + operación
```

Dernel propone separar:

```text
fundamento semiótico / Rootland → xMETUpeD
identidad distributiva / Commland → xGNUpeD
licencia / Adminland → Dernel
constitución de Userland y revelado de sesión → Trilobytes
servicios concretos → init/supervisor compatible
```

Así, un sistema podría usar systemd, OpenRC, runit, dinit u otro supervisor, pero ya no como fundamento semántico de identidad. Solo como pieza operativa dentro de un contrato mayor.

---

## Configuración administrativa de los demonios de negociación

La precisión del autor del 28-11-2026 distingue el levantamiento constitutivo de los demonios que negocian contratos, competencia de xGNUpeD/COMM, de su configuración, competencia del ámbito de Dernel/ADMIN. Dernel administra las condiciones de operación que le corresponden; no adquiere por ello soberanía sobre ROOT ni suplanta la competencia comunicativa de COMM. El permiso efectivo debe respetar las garantías de las autoridades competentes.

El contrato inicial que permite levantar esos demonios antes de la habilitación de ADMIN, las interfaces de configuración y la revocación aún requieren especificación. Véanse [RAM semiótica y demonios de negociación](07-xgnuped.md#ram-semiótica-y-demonios-de-negociación) y [economía de ingeniería](../notas/kernel-fundamento-magnux.md#economía-de-ingeniería-y-ram-semiótica).

---

### Administración de semiosis concurrentes

La coexistencia propuesta de DebianZ, GentooZ y SteamZ OS exige que Dernel configure los demonios de negociación levantados por xGNUpeD y establezca las condiciones administrativas de servicios, licencias, cuotas y dependencias dentro de los límites concedidos. El usuario puede solicitar la selección de una perspectiva mediante COMM sin invocar ADMIN para esa selección ordinaria; no puede por ello alterar las garantías administrativas de otro dominio. Un servicio de DebianZ no se desactiva por cambiar de perspectiva a SteamZ OS. Los cambios de configuración que excedan los contratos vigentes requieren las autorizaciones competentes. Véase [coexistencia de semiosis](07-xgnuped.md#coexistencia-de-semiosis-bajo-contrato).

## Instancias administrativas y preempción (01-12-2026)

El autor traslada al Dernel el paradigma de objeto e instancia descartado para el kernel temprano. xGNUpeD asigna un ID administrativo por instancia constituida por Dernel; duped 01 ancla Dernel a COMM. El contrato ADMIN a nivel de preempción queda por especificar, bajo arbitraje material de ROOT. No se presupone equivalencia ID–PID, una multiplicidad de Dernel completos ni una reserva de CPU por el mero ID. [Anillos y contratos de instancia](../arquitectura/08-anillos-anclajes-arranque.md).

## Contrato operativo

El Dernel concede licencia bajo contrato.

Ese contrato puede incluir:

- identidad del Host;
- identidad del Guest;
- capacidades concedidas;
- servicios disponibles;
- límites administrativos;
- comunicación permitida;
- acceso a hardware;
- política de escalada;
- reglas de revocación;
- trazabilidad mínima.

Ejemplo conceptual:

```text
Host reconocido: sí
xGNUpeD válido: sí
política de arranque: dev/test
Guest solicitado: sesión orgánica local
licencia Dernel: limitada
Trilobytes: requerido
```

---

## Dernel como compositor administrativo (canal B)

Dernel conserva su competencia de licencia operativa y su relación ADMIN. En la composición RGBA, puede utilizar tanto recursos del kernel (canal R) como servicios de xGNUpeD (canal G) para constituir entidades organizativas y administrativas que el kernel no reconoce como clases nativas.

Un contrato de servicio o una política de administración, por ejemplo `b:network-policy`, puede depender de `g:connectivity` y, por transitividad, de `r:net0`. La política es real en ADMIN, pero sigue limitada por los permisos efectivos sobre los recursos inferiores. Dernel puede tener una política inconsistente aunque el driver o el kernel continúen funcionando; la coherencia contractual debe incluir el estado de las dependencias.

Trilobytes no crea esa política por revelarla: recibe las declaraciones y comprobaciones de los dominios competentes. Alfa podrá interpretarla si su contrato lo permite. Un usuario ordinario puede trabajar sobre una sesión que contiene objetos B sin poseer el rol administrativo />.

Véanse el [modelo ecológico RGBA](../manifesto/04-modelo-ecologico-rgba.md) y la [especificación provisional de sesión](../propuesta-tecnica/04-sesion-rgba-spec.md), antecedentes del 23-11-2026. No se modifica la habilitación vigente de Adminland y Userland ni las competencias de los demonios de negociación.

---

## Relación con Trilobytes

Dernel no autentica por sí solo la actividad orgánica. Concede el marco.

Trilobytes revela la coherencia del paso hacia sesión según las comprobaciones autorizadas, sin originar la decisión de autoridad.

```text
Dernel
→ concede licencia operativa

Trilobytes
→ revela las comprobaciones de que la actividad orgánica respeta la licencia
```

---

## Relación con Root

Como antecedente conceptual de la distribución de competencias (no como denominación vigente de los cuatro dominios), Dernel root (`droot`) forma parte de la composición de autoridad raíz descrita en maGNUx:

```text
hroot + croot + droot = root
```

El Dernel no es toda la raíz. Es el dominio que gobierna la licencia operativa.

- `hroot` gobierna la materialidad del hardware.
- `croot` gobierna el plano de comunicación.
- `droot` gobierna la licencia operativa.

La raíz completa emerge cuando esos dominios se coordinan.

---

## Secuencia conceptual

```text
Kernel (instrumento material)
  ↓
xMETUpeD / ROOT / Rootland
  ↓
xGNUpeD / COMM / Commland
  ↓
Dernel run time / ADMIN / Adminland
  ↓
Dernel guest: licencia y condiciones de entrada
  ↓
Trilobytes / Alfa / Userland
  ↓
Logon
  ↓
Login
  ↓
Sesión operativa
```

---

## ADMIN, delegación y mandato de intermediación

Se propone expresar la relación funcional como **ADMIN es a Dernel lo que ROOT es a xMETUpeD** (el kernel es el instrumento material, no la autoridad semiótica). ADMIN ejerce la máxima autoridad administrativa **dentro del contrato Dernel**, no sobre la soberanía de ROOT.

Dernel sigue traduciendo identidad del Host en **licencia operativa del Guest**. Esa licencia no debe confundirse con la eventual **delegación positiva de ADMIN a Trilobytes** para que pueda ejercer intermediación. Son decisiones relacionadas, pero distintas:

- **Licencia Guest:** qué operaciones están habilitadas para una entidad o sesión.
- **Delegación ADMIN a Trilobytes:** qué facultades administrativas concretas aporta ADMIN a la habilitación del agente.
- **Mandato de representación:** en interés de quién debe trabajar el agente (usuario, organización o proveedor).

Trilobytes no adquiere autoridad por tener una licencia de sesión; requiere asimismo las delegaciones independientes de **ROOT y COMM**, además de la de ADMIN. Si falta cualquiera de ellas, no se activa la intermediación.

Un arranque especial **ROOT puro** queda conceptualmente fuera de la jurisdicción administrativa de Dernel; no equivale a una concesión automática a Trilobytes. En Linux real, la implementación de esta distinción requiere mecanismos efectivos de privilegios y políticas, no solo nombres de roles.

La propuesta técnica de [delegaciones y revocación](../propuesta-tecnica/03-trilobytes-mediacion-spec.md) desarrolla esta separación sin alterar el Dernel v0.1.

---

## Criterio de aceptación conceptual

Dernel existe correctamente si permite responder:

1. qué Host se ofrece como base material;
2. qué identidad xGNUpeD lo declara;
3. qué Guest solicita operar;
4. qué licencia se concede;
5. qué capacidades se limitan;
6. qué procesos son críticos;
7. qué procesos son sospechosos;
8. qué comunicación queda permitida;
9. qué revocación es posible;
10. cómo se entrega la licencia a Trilobytes.

---

*← [Trilobytes](08-trilobytes.md) | [Índice](../README.md) | Siguiente: [Host y Guest →](10-host-guest.md)*

## Continuidad de aplicaciones no Z

La [dernelización del kernel](../manifesto/horizonte-dernelizacion.md) prolonga la licencia operativa sin exigir refactorización previa; no atribuye a ADMIN la observación de todas las capas ni la frontera COMM.

La licencia operativa adquiere una frontera explícita: el autor establece como objetivo del modo protegido que **el Dernel se muestra al userland y el kernel solo se muestra a xMETUpeD** (no es el estado de Linux vanilla). Dernel es frontend, no motor ni autoridad ROOT. La continuidad de la ABI convencional es una cuestión de ingeniería por acreditar, no una licencia para eludir la protección. Véanse [dernelización](../manifesto/horizonte-dernelizacion.md) y [resolución peer](../arquitectura/resolucion-peer.md).

## Referencia metodológica — 24-12-2026

[Base axiomática de idoneidad instrumental](../manifesto/base-axiomatica-idoneidad-instrumental.md): asunciones de laboratorio y contraste entre mecánica teorizada y observada, sin asignación de competencias ni acreditación experimental.
