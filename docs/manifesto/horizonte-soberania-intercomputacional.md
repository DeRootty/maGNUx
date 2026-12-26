# Horizonte tecnológico — Regímenes de soberanía intercomputacional

> [Manifiesto](README.md) · [Arquetipado](horizonte-arquetipado.md) · [Inicio de maGNUx](../../README.md)

**Fecha:** 07-12-2026. **Estado:** horizonte tecnológico autorizado para publicación por el autor. No constituye una especificación de red, una implementación ni un hito acreditado de Zalackware. Su realización se abordará cuando madure el fundamento constitutivo local; no es requisito de la semilla Linux/SysVinit ni de R1.

## Punto cero — Soberanía intercomputacional y política contractual

El autor plantea extender la soberanía de una computadora a la relación entre varias computadoras que comparten un sistema base. Distingue dos regímenes, **monarquía computacional** y **federación computacional**, en función de la autoridad máxima y de los contratos habilitados para cada modo. La política en este contexto gobierna capacidades y competencias computacionales, no territorios geográficos ni gobiernos humanos.

El fundamento común parte de la secuencia constitutiva vigente y de la precisión del autor sobre Rootland:

```text
Kernel (instrumento)
  → xMETUpeD / ROOT / Rootland
  → xGNUpeD / COMM / Commland
  → Dernel / ADMIN / Adminland
  → Trilobytes / Alfa / Userland → Logon
```

Rootland es el dominio constituido por xMETUpeD sobre el fundamento material; no equivale al kernel ni a /root. El perímetro técnico de cada dominio permanece sujeto a investigación. La constitución de dominios no exige una correspondencia unívoca entre un gestor y sus consumidores.

**Desarrollo asistido (I):** distinguir identidad material, identidad sistémica, pertenencia, autorización, competencia y estado. La topología física de una red, la distribución lógica de componentes y el régimen de autoridad son dimensiones diferenciables. Un contrato expresa condiciones de relación; la política determina qué contratos se habilitan y bajo qué criterios; la soberanía determina dónde reside la autoridad constitutiva. Una conexión no concede por sí misma autoridad.

Los dos ejes siguientes comparten ese punto cero. Su desarrollo puede mantenerse separado, conforme al criterio de simetría documental, sin convertir el punto cero en un tercer régimen ni asumir transición dinámica entre ellos.

## Bis — Monarquía computacional

**Postulado del autor:** el servidor constituye la autoridad máxima del sistema común, arranca xMETUpeD y carga xGNUpeD centralizado. Cada estación conectada solo carga su Dernel y Trilobytes, en lo relativo a los componentes constitutivos maGNUx.

```text
Servidor: kernel → xMETUpeD/Rootland → xGNUpeD/Commland
                                             │
                                    fundamento COMM común
                                             │
                 ┌───────────────────────────┴────────────────────┐
          Estación A                                       Estación B
          Dernel/Adminland → Trilobytes/Userland       Dernel/Adminland → Trilobytes/Userland
```

Cada estación conserva su administración operativa y su interfaz de sesión dentro de la autoridad y condiciones que le habilita el sistema central. No necesita constituir otro xGNUpeD propio.

**I/P:** estudiar la representación de estaciones dentro del sistema central, identidad y ámbitos separados de cada Dernel, admisión, provisión y consumo de capacidades y política de revocación. Adminland común describe una relación lógica, no memoria ni permisos necesariamente compartidos. El soporte de arranque, ejecución, reconocimiento de hardware y comunicación inicial de cada estación está pendiente de definición; no se presupone que una estación física funcione sin kernel o mecanismos equivalentes, ni que ROOT del servidor arbitre directamente todos los recursos remotos.

## Tris — Federación computacional

**Postulado del autor:** cada computadora conserva su soberanía y aporta su propio xGNUpeD. Si existe un servidor para el grupo de trabajo, deberá habilitar sus propiedades distributiva y conmutativa para reconocer cada máquina y su configuración soberana y semiótica. La red recibe la denominación **red federativa de computadoras**.

```text
Host A: ROOT → COMM propio → ADMIN → sesión
                 ↕ contratos de asociación
Host B: ROOT → COMM propio → ADMIN → sesión
                 ↕ contratos de asociación
Host C: ROOT → COMM propio → ADMIN → sesión
```

**I:** el servidor puede coordinar o prestar servicios comunes sin convertirse por ello en autoridad máxima de los miembros. Reconocer una configuración no significa sustituirla ni conmutar globalmente a ella. Cada miembro conserva las condiciones de su soberanía; las relaciones comunes se habilitan conforme a los acuerdos y competencias autorizados. No se presupone igualdad de permisos, consenso distribuido ni una topología física específica.

La coherencia federativa no exige uniformidad distributiva. El reconocimiento operativo se limita al conjunto de compatibilidades admitido en la compilación de xGNUpeD y los recursos correspondientes de /LoaD/, conforme al criterio vigente. No se presupone que un perfil desconocido pueda operar, ni se concede permiso por la mera declaración de identidad.

## Precisión del 08-12-2026 — parque metal y resolución de propiedades

El primer contrato es Host ID. En el régimen monárquico el xMETUpeD del servidor reconoce Host ID 00 → Server (Metal 00), Host ID 01 → Metal 01 y así sucesivamente por cada máquina reconocida dentro del dominio. xGNUpeD establece la conexión; un vasallo apagado no puede responder, pero su indisponibilidad no equivale por sí sola a revocación de su pertenencia. La propiedad comunicativa queda legitimada por los xGNUpeD que entran en el dominio, bajo los contratos correspondientes.

Habilitadas las propiedades, especialmente conmutativa y distributiva, se establece la asociativa; esta declara el parque metal que el host soberano debe integrar para resolver las demás dentro del dominio. Las simetrías sistémicas entre vasallos se esperan respecto de propiedades habilitadas y pactadas, no por identidad de hardware ni subordinación automática. Identidad y simetría son condiciones, no propiedades. Véase [definición vigente de las cuatro propiedades](../identidad/07-xgnuped.md). La máquina semiótica resuelve lo pactado, sin inventar condiciones ni modificar unilateralmente los contratos.

**I/P:** separar reconocimiento, alcance, acreditación y autorización de participación efectiva; ausencia de respuesta no prueba que una máquina esté apagada. La correspondencia entre Metal 00 local y referencias numeradas por dominio es propuesta de modelado, no asignación global ratificada.

**Topología abierta:** la formulación inicial de monarquía contempla xGNUpeD centralizado y estaciones sin xGNUpeD constitutivo propio; la nueva declaración habla de los xGNUpeD que entran en el dominio. No se decide si son interlocutores remotos con instancia propia, interfaces delegadas del COMM central u otra organización. No se fuerza una reinterpretación que elimine alguno de los postulados. La federación conserva xGNUpeD propio y soberanía de cada miembro. No se presupone una modalidad híbrida aprobada.

El orden de habilitación no impone una dependencia circular: distinguir la declaración del parque de la resolución efectiva de asociación (inferencia). La secuencia de admisión queda por contrastar. Este horizonte no bloquea la semilla Linux/SysVinit ni acredita red implementada.

**Lectura histórica de la tabla siguiente:** los usos candidatos del 07-12 no sustituyen las definiciones del 08-12.

## Las propiedades de xGNUpeD en la relación entre máquinas

La siguiente extensión es una inferencia de diseño, no cuatro propiedades nuevas ni una capacidad de red demostrada.

| Propiedad vigente | Aplicación intercomputacional candidata |
|---|---|
| Distributiva | Reconocer linaje, filosofía y configuración de cada estación. |
| Conmutativa | Contrastar equivalencias, compatibilidades y límites de las capacidades ajenas. |
| Asociativa | Articular pertenencia y acuerdos sin confundir identidad propia y ajena. |
| Comunicativa | Materializar interlocución, autenticidad, coherencia, trazabilidad y estado. |

Se distingue la declaración de una semiosis de su autenticidad comprobada, de su compatibilidad y de la autorización efectiva para actuar.

## Políticas de habilitación contractual

| Dimensión | Monarquía | Federación |
|---|---|---|
| Autoridad máxima | Servidor en el ámbito central declarado | Cada computadora en su propio ámbito |
| Fundamento COMM | xGNUpeD central | xGNUpeD propio de cada miembro |
| Incorporación | Según política central | Según acuerdos de asociación |
| Competencias | Delegadas bajo contrato central | Concedidas bajo contratos entre autoridades competentes |
| Administración y sesión | Dernel y Trilobytes propios por estación | Dernel y Trilobytes propios por miembro |
| Recursos comunes y revocación | Según competencias y política central | Según contratos y autoridades de la asociación |

La política computacional no equivale al protocolo de transporte. La disposición de un servidor físico no determina por sí sola el régimen. La posibilidad de configuraciones híbridas constituye una inferencia abierta; no se añade como eje aprobado ni se presupone conmutación dinámica.

## Diversidad de entidades y gestores administrativos

El autor propone estudiar también la incorporación de entidades externas de distinta naturaleza que demanden capacidades mecánicas o una interfaz de sesión. Dos vías candidatas son contextualizar la invocación a duped 01 mediante argumentos o cargar en Adminland gestores especializados de naturaleza Dernel. El autor se inclina por aislar esas naturalezas. Botnel, Andernel, Andrernel y Mernel son nombres exploratorios, no componentes ni identificadores aprobados.

**I:** distinguir la naturaleza de la entidad, su función en la topología y su interfaz de sesión. Una máquina o servicio externo puede necesitar una sesión sin escritorio o login humano. La especialización de competencias no obliga a duplicar código. ROOT conserva el arbitraje material; COMM, las condiciones comunicativas; ADMIN, la licencia operativa; la modalidad de representación de sesión queda por definir. Un argumento de invocación no concede permisos. No se decide si un gestor especializado recibe delegación de Dernel o tiene un contrato propio paralelo, ni se asigna duped 02 (identificador de trabajo de Zamework).

## Programa futuro de ingeniería y contraste

Antes de ensayar la extensión, madurar el fundamento local, sus contratos y la separación efectiva de responsabilidades en el arranque. Después, proponer pruebas aisladas y reproducibles:

| Contraste candidato | Evidencia esperada |
|---|---|
| Centralización con dos estaciones | Incorporación sin xGNUpeD constitutivo propio; sesiones y ámbitos administrativos diferenciados. |
| Federación heterogénea | Reconocimiento de dos configuraciones admitidas sin reemplazarlas; rechazo o relación limitada ante incompatibilidad. |
| Habilitación y revocación | Operaciones autorizadas observables; rechazo fuera de alcance y tras revocación. |
| Interrupción y retorno | Comportamiento delimitado durante desconexión, recuperación y reconciliación verificables. |
| Entidad externa especializada | Sesión acotada y capacidad inocua observable, sin interferir en actividades independientes. |

Quedan abiertos el arranque y soporte material remoto, protocolo, formato contractual, autenticación, vigencia, confianza, resolución de conflictos, continuidad, aislamiento efectivo y eventual transición entre regímenes. No se prescribe modificar el kernel ni una fecha o versión de implementación. No hay resultados experimentales.

## Trazabilidad y conexiones

- [xGNUpeD y sus cuatro propiedades](../identidad/07-xgnuped.md): fundamento del reconocimiento de identidades y compatibilidades.
- [Compatibilidad conmutativa y /LoaD/](../notas/load-compatibilidad-xgnuped.md): límite del conjunto admitido.
- [Estratos](../arquitectura/03-estratos.md), [Dernel](../identidad/09-dernel.md), [Trilobytes](../identidad/08-trilobytes.md): competencias constitutivas y sesión.
- [Host y Guest](../identidad/10-host-guest.md): identidad material y operación delegada.
- [Derivación contractual](../relaciones/derivacion-contractual.md): límites de las competencias derivadas.
- [Notas NA-0019 a NA-0025](../notas/notas-del-asistente.md#na-0019--rootland-y-umbrales-constitutivos): procedencia del diálogo del 07-12-2026, formulaciones del autor e inferencias asistidas diferenciadas.
- [Registro de pendientes](../notas/PENDIENTES.md) y [programa de constitución](../../zalty/reingenieria/constitucion-userland/README.md): preservar la secuencia de maduración y la distinción entre publicación y acreditación.

La soberanía intercomputacional amplía el horizonte de maGNUx: no basta con que las máquinas puedan comunicarse; importa qué autoridad legitima sus relaciones y qué contratos hacen posible su cooperación.
