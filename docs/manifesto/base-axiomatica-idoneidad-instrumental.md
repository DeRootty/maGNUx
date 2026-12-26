# Base axiomática de idoneidad instrumental

[Índice del manifiesto](README.md) · [Índice docs](../README.md) · [Manifiesto](01-manifiesto.md) · [Método de investigación](../notas/metodologia-investigacion.md) · [Inicio](../../README.md)

**Fecha:** 24-12-2026. **Estado:** fundamento metodológico aprobado por el autor para publicación; asunciones de laboratorio pendientes de contraste. Redacción asistida a partir del razonamiento del autor. No acredita implementación ni asigna competencias arquitectónicas.

## 1. El origen de referencia

El [arquetipado](horizonte-arquetipado.md) permite formular qué relaciones debe satisfacer la maqueta; el [método de investigación](../notas/metodologia-investigacion.md) ordena su contraste. Aquí se delimita el punto de partida instrumental de esa maqueta, antes de entrar en las propuestas de arquitectura y en su ensayo.

Antes de desplegar una ingeniería sobre herramientas suministradas por terceros, maGNUx establece qué comportamiento espera de ellas. La perfección instrumental es una idealización de laboratorio, no una afirmación de ausencia de defectos ni de suficiencia universal. Los axiomas de trabajo son revisables: delimitan el modelo esperado y permiten reconocer desviaciones sin prejuzgar su origen.

La primera aplicación es Linux vanilla como fundamento experimental de Zalty. Se conserva la prioridad de alcanzar login con Linux vanilla y SysVinit. No se introduce una dependencia nueva ni se exige modificar Linux.

## 2. Actuación, mando y condición

Una instalación eléctrica elemental permite encender y apagar una luminaria. Una instalación gobernada por demanda añade observación, lógica de mando y condiciones de continuidad del servicio; un PLC y sensores son una realización posible, no una exigencia universal.

La hipótesis instrumental distingue el mecanismo que materializa una actuación, el mando que la solicita y las condiciones que justifican su inicio, continuidad y cese. La legitimidad de encender no implica por sí sola la de mantener encendido ni la de apagar un recurso compartido. La separación es lógica: no presupone procesos, anillos, módulos ni espacios de ejecución diferentes.

En Linux se espera poder identificar mecanismos elementales de reconocimiento, abstracción y actuación sobre hardware, así como mecanismos de gobierno. El kernel ya ejerce gobierno basal antes de userland; los demonios pueden añadir políticas de servicio posteriormente. El arranque real puede solapar estas fases. No se presupone que todo mecanismo sea accesible desde userland, sustituible o separable sin modificar el código, ni que los demonios actuales acrediten contratos maGNUx.

## 3. Asunciones operativas

| Asunción | Expectativa a contrastar |
|---|---|
| Reconocimiento | Identificación de recursos compatibles en condiciones especificadas. |
| Abstracción | Representación operable de los recursos reconocidos. |
| Actuación | Efectos conformes a las garantías de la interfaz bajo precondiciones válidas. |
| Separabilidad | Distinción lógica entre actuación, mando y condición; grado de acoplamiento por determinar. |
| Gobernabilidad | Identificación de qué condiciones pueden configurarse, delegarse o sustituirse y cuáles no. |
| Observabilidad | Evidencia suficiente para contrastar efectos y límites. |
| Reproducibilidad | Resultados compatibles con las garantías semánticas bajo condiciones equivalentes, sin exigir determinismo donde no corresponde. |

## 4. Contraste entre mecánicas

La mecánica teorizada fija expectativas antes del ensayo; la mecánica observada registra lo que efectivamente ocurre. Para cada prueba se fijarán versión y fuente del instrumento, hardware, configuración, dependencias, precondiciones, procedimiento, resultados esperados, tolerancias, controles y evidencias. Los criterios se versionarán y no se modificarán retrospectivamente para acomodar resultados.

**Precisión metodológica (AX-05, 26-12-2026):** para que una expectativa sobre el instrumento sea contrastable, se identificará qué garantía se invoca, su fuente y versión, el alcance aplicable, la configuración, las precondiciones y los límites. Esta suficiencia documental es relativa a la afirmación que se quiere comprobar, no una propiedad de perfección o totalidad de los manuales ni una octava asunción. Si un dato decisivo falta o las fuentes no permiten determinar qué esperar, registrar la insuficiencia o indeterminación conforme al [método de investigación](../notas/metodologia-investigacion.md#condicion-documental-ax-05); no atribuir un defecto ni un éxito a partir de esa carencia. Puede continuarse la exploración, identificándola como tal y sin fingir la existencia de una garantía establecida.

Primero se caracteriza el instrumento sin la lógica nueva cuando sea viable; después se incorpora la ingeniería de forma incremental y se contrastan ambos comportamientos. Se conservan resultados negativos e inconcluyentes. La documentación y el análisis estático no equivalen a ejecución acreditada.

## 5. Aislamiento de desviaciones

Una discrepancia abre hipótesis alternativas: asunción teórica incorrecta, defecto de implementación propia, integración incorrecta, configuración o entorno inadecuados, limitación del instrumento o defecto del mismo. Pueden coexistir varias causas. Se requieren controles y reproducción para atribuirlas; si la evidencia no discrimina, se declara indeterminación.

Una herramienta conforme a sus especificaciones puede ser insuficiente para una necesidad nueva sin ser defectuosa. No se atribuye a terceros una obligación de satisfacer el modelo de maGNUx.

## 6. Realimentación hacia terceros

Cuando el contraste produzca conocimiento útil, podrá comunicarse a los responsables de las herramientas mediante versiones identificadas, protocolo reproducible, expectativas, resultados, límites y, si procede, propuesta de mejora. Cada comunidad conserva su autoridad para valorar o rechazar cambios. El retorno de conocimiento no depende de que adopten maGNUx ni de que acepten modificar sus instrumentos.

La secuencia editorial y experimental es fundamentación, arquetipado, método, idoneidad instrumental, arquitectura, ensayo, contraste y revisión. La evidencia puede corregir cualquiera de sus premisas.

**Principio:** antes de atribuir una desviación a la ingeniería aplicada, establecer y contrastar el comportamiento esperado de los instrumentos que la sustentan.

Siguiente paso: [Estratos de arquitectura](../arquitectura/03-estratos.md) · [Inicio del sistema](../arquitectura/04-inicio-sistema.md). Aplicación experimental: [Zalackware: construcción y acreditación](../../zalty/zalackware/README.md) · [Dernel y kernel](../identidad/09-dernel.md).
