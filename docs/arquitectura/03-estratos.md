# 03 — Los tres estratos: ROOT, COMM, ADMIN

> [⬆ Subir a sección](README.md) · [📚 Índice docs](../README.md) · [🏠 Inicio](../../README.md)

> El principio rector de maGNUx es la **separación entre control y operación**.

---

## En pocas palabras

Los estratos expresan competencias de la arquitectura objetivo, no anillos físicos de privilegio ni capas ya instaladas. Su contraste parte de las capacidades nativas de Linux y de la [idoneidad instrumental](../manifesto/base-axiomatica-idoneidad-instrumental.md); Zalackware organiza el programa de ensayos de constitución progresiva de los dominios.

maGNUx organiza el sistema en tres estratos persistentes:

```text
ROOT
→ autoridad estructural, identidad temprana, base material

COMM
→ mediación, comunicación, coherencia y reconciliación

ADMIN
→ autoridad administrativa de Dernel; licencia y preparación del paso a Userland
```

La idea central no es añadir una capa decorativa sobre Linux. Es evitar que el sistema confunda:

```text
fundamento
```

con:

```text
operación
```

En maGNUx, el suelo no desaparece cuando se levanta la casa.

---

## Control y operación

### Control

Se entiende por **control** la capacidad de someter el hardware y los fundamentos del sistema a una autoridad estructural máxima.

Esta autoridad no debe confundirse simplemente con el privilegio tradicional de `root`, sino con una raíz más profunda: la instancia desde la que el sistema obtiene legitimidad, continuidad y capacidad de persistencia.

Control responde a la pregunta:

```text
¿qué sostiene el sistema y con qué legitimidad?
```

### Operación

Se entiende por **operación** la materialización útil del sistema para usuarios, servicios, procesos y administradores.

Es el plano donde aparecen:

- tareas cotidianas;
- entornos reconocibles;
- administración;
- sesiones;
- servicios;
- aplicaciones;
- interacción ordinaria.

Operación responde a la pregunta:

```text
¿qué puede hacerse con el sistema una vez constituido?
```

### Consecuencia

La arquitectura contemporánea suele mezclar ambos planos.

maGNUx propone separarlos con claridad para evitar que la operación cotidiana absorba o diluya la autoridad estructural del sistema.

---

## Diagrama general

```text
Kernel Linux (instrumento material)
  ↓
xMETUpeD · root (ROOT) · Rootland · derootty
  ↓
xGNUpeD · rcomm (COMM) · Commland · dercommtty
  ↓
Dernel · radmin (ADMIN) · Adminland · deradmintty
  ↓
Trilobytes · Alfa · Userland · derusertty
```

La secuencia distingue **tres autoridades soberanas y cuatro dominios funcionales semióticos**. El kernel reconoce y gobierna materialmente los recursos; xMETUpeD constituye ROOT en Rootland. Cada capa constituye su identidad y dominio y prepara las condiciones del siguiente, sin constituirlo en su lugar ni transferirle automáticamente su propia autoridad. Trilobytes constituye Alfa y Userland y revela la sesión de manera transversal dentro de sus condiciones. [Constitución vigente](../manifesto/01-manifiesto.md#constitución-de-la-distribución-y-habilitación-de-dominios).

Estos estratos no deben leerse como etapas desechables. Cada uno permanece vivo durante el ciclo de vida del sistema.

---

## ROOT

ROOT no es el superusuario clásico ni el kernel por sí mismo: adquiere su soberanía semiótica mediante xMETUpeD, sobre los mecanismos materiales del kernel.

ROOT es la raíz estructural del sistema: la instancia que garantiza:

- continuidad;
- legitimidad inicial;
- base material;
- orientación del arranque;
- persistencia del fundamento;
- gobierno contractual del fundamento material del que dependen la comunicación y la licencia operativa, sin absorber las competencias propias de COMM o ADMIN.

ROOT absorbe aquí los conceptos antiguos de:

- protosistema raíz;
- soberanía enraizada;
- init_ID;
- VMKZ;
- autoridad del Host;
- hroot, croot y droot.

ROOT es el estrato que permite decir:

```text
este sistema no solo funciona;
este sistema tiene fundamento.
```

---

La [nota sobre Linux como fundamento general](../notas/kernel-fundamento-magnux.md) recoge la precisión del autor: el kernel debe albergar las condiciones operativas generales de maGNUx, sin incorporar las particularidades distributivas de xGNUpeD. Los requisitos efectivos determinarán qué mecanismos existentes bastan y cuáles requieren ampliación; no es una capacidad ya implementada.

## COMM

COMM no es solo red ni transporte entre procesos. Es el plano de mediación y coherencia.

En COMM, la comunicación deja de ser mero intercambio y pasa a convertirse en:

- coordinación;
- validación;
- reconciliación de estado;
- secuenciación;
- gobierno de permisos;
- comunicación temprana;
- trazabilidad.

COMM absorbe conceptos antiguos como:

- Kommu;
- identidad comunicativa;
- buses de arranque;
- DBus reinterpretado;
- IPC bajo contrato;
- comunicación entre Host y Guest;
- comunicación entre Dernel y Trilobytes.

xGNUpeD constituye rcomm (COMM) y Commland sobre los recursos mediados por xMETUpeD: levanta la distribución, constituye objetos funcionales y prepara las condiciones para que Dernel constituya Adminland. COMM es el estrato que permite decir:

```text
las partes del sistema no solo hablan;
hablan bajo una coherencia común.
```

---

## ADMIN

ADMIN es la máxima autoridad administrativa dentro del contrato de Dernel, no una autoridad sobre ROOT. Dernel constituye radmin y Adminland sobre las condiciones preparadas por xGNUpeD; mediante licencia operativa prepara el paso a Trilobytes, que constituye Alfa y Userland. El entorno de usuario resultante contiene el Linux reconocible:

- shells;
- servicios;
- herramientas;
- procesos de usuario;
- administración cotidiana;
- gestores de paquetes;
- tiendas de aplicaciones;
- escritorio;
- sesión;
- experiencia funcional.

ADMIN no equivale al usuario ordinario ni a sus procesos. Su ámbito administrativo hace posible un Userland útil y gobernable, sin confundirse con el fundamento que lo legitima.

La relación entre ADMIN y el Userland constituido por Trilobytes permite situar los conceptos antiguos de:

- operación delegada;
- Guest;
- VMDZ;
- sadmin, uadmin y aadmin;
- servicios de usuario;
- sesión orgánica;
- administración de aplicaciones.

ADMIN permite decir:

```text
el sistema puede usarse,
pero su uso no agota su soberanía.
```

---

### Perímetro de Adminland y Userland

ADMIN administra el ciclo de vida de servicios y aplicaciones, identidades operativas, usuarios, grupos, permisos, configuración, dependencias y acceso autorizado a logs. Puede ejecutar cambios dentro de cuotas y capacidades concedidas. COMM gobierna las relaciones comunicativas, no solamente Internet: una escucha local o un IPC puede estar preautorizado por su contrato sin exigir una decisión nueva para cada operación. ROOT conserva el control material y los límites que protegen la estabilidad y las reservas de los estratos.

| Objeto o actividad | Atribución funcional | Límite |
|---|---|---|
| Infraestructura de un servicio y su supervisión | Adminland | Contratos ROOT y COMM |
| Trabajo de una aplicación o sesión, también sin usuario interactivo | Userland | Licencia operativa de Dernel |
| Política de escucha, alcance y exposición de un canal | COMM | Recursos y protección de ROOT |
| Páginas, buffers de kernel y objetos de socket | ROOT en su gestión material; consumo atribuible a la actividad | Contabilidad y protección efectivas |

### Direccionamiento semiótico de RAM

La pertenencia de un recurso no viene determinada exclusivamente por el proceso que lo crea, sino por la función a cuya existencia contribuye. Una referencia semiótica debe relacionar el objeto lógico, su dominio, actividad, autoridades competentes, contrato vigente y evidencia de su respaldo material. Debe conservar esa relación al cambiar la ubicación de las páginas o al reutilizarse un identificador; la identidad y el ciclo de vida no se reducen a un PID o a una dirección.

No se prescribe particionar físicamente la RAM. MMU, espacios de direcciones, cgroups v2, namespaces y políticas de acceso son mecanismos candidatos, cada uno con garantías diferentes. La clasificación semiótica no es un aislamiento en sí misma; la contabilidad no equivale a control de acceso. Las páginas compartidas, cachés y recursos de kernel requieren reglas explícitas de atribución que eviten dobles conteos y distingan el consumo no atribuible. Los registros persistentes siguen necesitando almacenamiento.

Este planteamiento se concreta con el [ejemplo de Apache](../identidad/09-dernel.md) y el [contrato experimental de observabilidad](../propuesta-tecnica/04-alfa-observabilidad-spec.md).

#### Configuración semiótica como condición de coexistencia

**Postulado del autor (28-11-2026):** sin una configuración de RAM semiótica no es posible la coexistencia y conmutación de filosofías operativas en la forma que propone maGNUx. La memoria semiótica permite que DebianZ sostenga servicios de continuidad, GentooZ ejecute ingeniería y SteamZ OS atienda el juego simultáneamente, bajo una misma identidad material, un mismo LinuxZ y una misma sesión. El interfaz debe reconocer bajo qué semiosis se aborda la sesión. Cambiar esa perspectiva no equivale a detener los otros dominios.

La necesidad es constitutiva del modelo maGNUx, no una afirmación de que Linux no pueda ejecutar entornos concurrentes sin él. La atribución deberá relacionar objeto, identidad de dominio y actividad, contrato, autoridad, estado, respaldo material, ciclo de vida y referencias compartidas; conservar la distinción entre semiosis activas y perspectiva de interacción. No se prescribe una partición física, ni una implementación única, ni se afirma que toda página tenga un significado exclusivo. El mecanismo de identificación, la granularidad y su coste quedan abiertos.

Las capas semióticas expresan los límites y compromisos; ROOT debe hacer efectivos los mecanismos materiales de aislamiento, arbitraje, protección y reserva. La negociación por demonios levantados por COMM y configurados por ADMIN no puede sobrepasarlos. Un kernel compartido conserva un dominio de fallo común; no se garantiza eternidad ni rendimiento ilimitado. Véanse [coexistencia en xGNUpeD](../identidad/07-xgnuped.md#coexistencia-de-semiosis-bajo-contrato) y [perspectiva de sesión](../identidad/08-trilobytes.md#perspectiva-semiótica-de-la-sesión).

### Desacoplamiento de las líneas de ingeniería

La precisión del autor del 28-11-2026 establece como objetivo concentrar el mantenimiento del kernel en el hardware, su activación, controladores y mecanismos fundamentales. La evolución funcional que pueda expresarse sobre tales mecanismos corresponde a los estratos superiores. xGNUpeD levanta los demonios de negociación contractual en su ámbito semiótico; Dernel los configura en su ámbito administrativo. Se mantienen las garantías de ROOT, la gestión administrativa de servicios y la separación de autoridades.

La propuesta asistida distingue tres líneas de evolución —física, semiótica y administrativa— articuladas por interfaces y contratos. Es una lectura de la hélice de continuidad, no una nueva formalización matemática ni tres hélices independientes demostradas. Véase [fundamento general, legitimidad y economía de ingeniería](../notas/kernel-fundamento-magnux.md#economía-de-ingeniería-y-ram-semiótica).

## Dominios de autoridad

ROOT se expresa mediante dominios de autoridad que después se desarrollan en el bloque de identidad:

| Dominio | Relación | Función |
|---|---|---|
| Servicios primitivos | hroot | Hardware, CPU, memoria, dispositivos, materialidad. |
| Servicios de comunicación | croot | IPC, red, buses, Kommu, comunicación interna. |
| Servicios operativos | droot | Licencia Dernel, autorización y transición Host/Guest. |
| Servicios administrativos | admin | Gestión cotidiana bajo contrato. |
| Servicios de usuario | guest | Sesión, aplicaciones y actividad orgánica. |

La raíz efectiva del sistema emerge cuando estos dominios quedan articulados bajo una misma coherencia estructural.

---

## Secuencia de permanencia

maGNUx no concibe el arranque como una escalera que se tira después de subir.

```text
xMETUpeD / ROOT / Rootland permanece
  xGNUpeD / COMM / Commland permanece
    Dernel / ADMIN / Adminland permanece
      Trilobytes / Alfa / Userland constituye y revela la sesión
```

El punto crucial es que ADMIN no reemplaza a COMM, y COMM no reemplaza a ROOT.

Cada estrato sostiene al siguiente sin transferirle necesariamente su propia autoridad. El usuario ordinario no es ADMIN; las sesiones excepcionales adquieren roles mediante autorización expresa.

---

## Qué sí es y qué no es maGNUx

### Sí es

- Una arquitectura conceptual para pensar el gobierno explícito del sistema.
- Una tentativa de dotar al arranque de identidad y soberanía.
- Una separación entre fundamento, mediación y operación.
- Una propuesta transicional apoyada en Linux.
- Una teoría del sistema orientada a trazabilidad, coherencia y legitimidad del estado.
- Una gramática para ordenar piezas existentes y otras aún por definir.

### No es

- Un reemplazo inmediato de Linux.
- Una implementación terminada.
- Un sistema operativo clásico ya cerrado.
- Una negación del valor de systemd, DBus, namespaces, cgroups o el userland contemporáneo.
- Una simple secuencia nueva de instrucciones de arranque.
- Una promesa de invulnerabilidad absoluta.

---

## La metáfora del edificio y la conexión transversal

Los tres estratos persistentes admiten una representación espacial:

| Planta | Ámbito | Figura de autoridad/operación |
|---|---|---|
| Alta | **Dernel** | **ADMIN** |
| Media | **xGNUpeD** | **COMM** |
| Baja | **xMETUpeD**, sobre el kernel instrumental | **ROOT** |

**Trilobytes es la escalera de incendios**, una conexión transversal entre los tres ámbitos. No constituye una cuarta planta de autoridad soberana; sí constituye el cuarto dominio funcional, Userland, sin alterar la distinción entre control y operación.

La metáfora no sustituye el orden temporal del arranque ni implica que Trilobytes tenga acceso ilimitado a todas las plantas. La identidad se constituye tempranamente; la intermediación transversal es una **función posterior y condicionada**.

Para intermediar, Trilobytes necesita la luz verde de **ROOT, COMM y ADMIN**: tres delegaciones positivas e independientes. La identidad común de la arquitectura no implica autoridad común.

La descripción completa está en [Trilobytes](../identidad/08-trilobytes.md).

---

## Ecología de los estratos y objetos emergentes

La metáfora del ecosistema precisa lo que significa «cada estrato sostiene al siguiente». El kernel reconoce y gobierna los recursos fundamentales. COMM/xGNUpeD consume esos recursos y puede declarar servicios y objetos comunicativos con identidad propia. ADMIN/Dernel puede consumir recursos R y entidades G y declarar objetos administrativos que no figuran como tipos nativos del kernel.

Ejemplo ilustrativo de la rama RGBA: `r:net0` (interfaz) → `g:connectivity` (servicio constituido por COMM) → `b:network-policy` (entidad administrativa de Dernel). El kernel suministra y protege dependencias materiales; la representación semiótica no altera su competencia.

Esta emergencia es funcional, no una fuente adicional de soberanía. La propuesta original de observabilidad contempla un grafo de procedencia: identidad de emisor, clase de objeto, dependencias, estado del ciclo de vida y contratos que gobiernan su uso. Un objeto derivado no debe permanecer declarado como plenamente operativo si pierde una dependencia material indispensable.

La capacidad de carga sistémica describe el límite dinámico de sostenibilidad de esta organización: recursos físicos, latencia, dependencia, bloqueo y posibilidad de recuperación. Un kernel sano es compatible con un servicio COMM o ADMIN degradado. Alfa podría ayudar a anticipar esa degradación dentro de sus facultades autorizadas.

Véanse el [modelo ecológico RGBA](../manifesto/04-modelo-ecologico-rgba.md) y la [especificación provisional](../propuesta-tecnica/04-sesion-rgba-spec.md). Se trata de formulaciones preexistentes del 23-11-2026, no de nuevas decisiones de implementación.

---

## Anillos lógicos y anclajes (01-12-2026)

Los tres estratos de autoridad se mantienen. El autor distingue cuatro anillos operativos: xMETUpeD/Rootland (sobre el kernel), xGNUpeD/Commland, Dernel/Adminland y Trilobytes/Userland. Los anclajes y los nombres de demonio se detallan en el documento siguiente. El cuarto anillo no constituye una cuarta autoridad. [Formulación y límites](08-anillos-anclajes-arranque.md).

## Criterio de aceptación conceptual

La arquitectura de estratos queda correctamente formulada si permite responder:

1. qué pertenece al fundamento ROOT;
2. qué pertenece a la mediación COMM;
3. qué pertenece a la operación ADMIN;
4. qué permanece vivo tras el arranque;
5. qué no debe confundirse con root tradicional;
6. cómo se evita mezclar control y operación;
7. cómo se prepara la transición hacia identidad, Dernel y Zalty.

---

*← [Horizonte tecnológico y arquetipos](../manifesto/horizonte-arquetipado.md) | [Índice](../README.md) | Siguiente: [Inicio del sistema →](04-inicio-sistema.md)*
