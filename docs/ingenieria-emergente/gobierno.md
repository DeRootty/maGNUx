# Gobierno y continuidad de la investigación

> [Índice](README.md) · [Ingeniería emergente](README.md) · [Inicio de maGNUx](../../README.md)

## Autorización y separación de autoridad

El autor aceptó el 29-12-2026 constituir una rama de propuestas y directorios conceptuales del asistente, con alcance escalable a cualquier tecnología emergente de maGNUx. Esta es autorización de organización editorial, no aceptación de cada propuesta ni permiso de ejecución de laboratorio, incorporación de código, asignación de autoridad o modificación de postulados. La separación se mantiene de acuerdo con [AGENTS.md](../../AGENTS.md), [metodología](../notas/metodologia-investigacion.md), [factorización](../manifesto/horizonte-factorizacion-ingenierias.md) y [gestión de ramas](../gestion-ramas.md).

La rama `investigacion/ingenieria-emergente` es duradera y distinta de las ramas de recuperación T-002: no caduca al publicar un lote, no es un checkpoint ni una rama de integración integral. No debe borrarse como residuo de recuperación. La base de apertura es [master, ace805e](https://github.com/DeRootty/maGNUx/commit/ace805e0c2b4d9415ebd572b3c92f9c9b710c314). Mantener master como fuente de verdad de la documentación acreditada y las decisiones del autor.

## Continuidad y publicación

1. Antes de trabajar, comprobar la punta de master y la de esta rama. Consultar el cuaderno de inferencias, los pendientes y el estudio fuente. Identificar versión/commit, ruta, contrato, límites, evidencia y cambios de criterio. No convertir una referencia en prueba de lectura si no se ha comprobado.
2. Al publicar cada nuevo lote de un estudio, registrar sensibilidades pertinentes en esta rama mediante fuentes fijas y relación con IDs existentes. Si no emergen sensibilidades nuevas tras revisión suficiente, dejar constancia razonada de la clasificación; si falta acceso o tiempo, registrar pendiente/estado parcial. El cotejo T-002 y sus checkpoints conservan su avance independiente. No bloquear actividades independientes ni abrir ensayos por efecto del registro.
3. Para extracción retrospectiva usar manifiestos, fichas y notas acreditadas. No descargar de nuevo las fuentes íntegras ni repetir mérito. Si se necesita contexto adicional o existe contradicción, declarar la carencia y diferir la comprobación específica. Preservar todos los pendientes previos.
4. Si el corpus principal avanza, citar commits exactos de master, incluso si las fuentes posteriores no existen en la rama; no enlazar a rutas relativas inexistentes. Para sincronización, revisar ancestro común, diferencias, dependencias, licencias y navegación; actualizar desde master solo en integración controlada sin sacrificar el historial exclusivo. Nunca enviar la rama íntegra a master, reescribir refs ni abrir una fusión masiva sin decisión.
5. Cada cambio propuesto queda en commit identificado con su fuente, alcance y estados. Guardar avances parciales cuando haya un grupo coherente o riesgo de interrupción, actualizar `registro.json` y seguimiento, no afirmar trabajo no publicado. Revisar divergencias y enlaces; actualizar refs sin force, con verificación de la punta anterior.
6. Promoción selectiva: el autor acepta/rectifica/rechaza una propuesta para un destino concreto, mediante revisión documental y experimental pertinente. Registrar decisión, evidencia y referencias; llevar al corpus principal solo lo aprobado con trazabilidad. No transferir automáticamente un resultado favorable a otro perfil o ámbito.
7. No publicar conversaciones privadas ni datos personales, claves, secretos o trazas sensibles. Aplicar [política de inferencia y licencias](../../LICENSING-AI.md) y conservar procedencia y avisos; la abstracción no autoriza copiar código ni altera sus licencias.

## Identificadores y estados

Los prefijos FIE (factor instrumental de ingeniería), PLE (propuesta de laboratorio de ingeniería), CIE (composición de ingeniería) y EIE (evidencia de ingeniería) se usan en esta rama; los códigos de ámbito se asignan al registrarlos y los IDs no se reutilizan. Son identificadores editoriales de investigación, no ID-Action-Reaction, no IDs constitutivos, no números de contrato ni anillo. La forma es `TIPO-AMBITO-NNNN`, con longitud extensible y código inicial conservado aun al reutilizar un factor en otro ámbito. El catálogo registra referencias externas a los IDs ya existentes de maGNUx sin renumerarlos.

Estados separados: clase documental D/H/A/I/P/E/T (según metodología), suficiencia documental (suficiente, insuficiente, indeterminada, pendiente), revisión de propuesta (candidata, en contraste, aceptada para alcance, rechazada, rectificada, sustituida), estado experimental (sin protocolo, protocolo propuesto/diseñado, no ejecutado, ejecutado con resultado positivo/negativo/inconcluyente, reproducido en perfil) y decisión de incorporación (pendiente, justificada y aceptada por autor, descartada). Usar el grado de recuperación R cuando corresponda. Ninguna columna sustituye a otra.

[Registro](registro.json) y [seguimiento](seguimiento/README.md) se actualizan por cambios comprobados, sin inflar un porcentaje de avance a partir de número de fichas. Para revisión humana conservar fuentes exactas, preguntas, límites y trazabilidad, incluso si se descarta un candidato.
