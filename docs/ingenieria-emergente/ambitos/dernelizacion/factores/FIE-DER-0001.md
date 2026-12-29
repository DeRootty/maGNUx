# FIE-DER-0001 — Autoridad en vínculos y objetos compartidos

> [Índice](README.md) · [Ingeniería emergente](../../../README.md) · [Inicio de maGNUx](../../../../../README.md)

**Estado:** candidato I sobre fundamento documental D; suficiencia para un protocolo experimental aún pendiente; no aceptado como factor de ingeniería ni acreditado. **Primo y exponente:** indeterminados. **Origen:** extracción estática del cotejo acreditado T-002, no nueva revisión de fuente.

**Procedencia:** [L041-A, ficha técnica](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-macvlan-macvtap.md) · [manifiesto 041](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-041.json) · [corte fijo de la ficha](https://github.com/DeRootty/maGNUx/blob/ace805e0c2b4d9415ebd572b3c92f9c9b710c314/docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-macvlan-macvtap.md). Linux 6.18.66 `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → 7.3.10 `ea5adf2e9e933a41805de530979d773340ee0cc0`. Fuentes delimitadas por el contrato: `drivers/net/macvlan.c`, `drivers/net/macvtap.c`, `include/uapi/linux/if_link.h`. El manifiesto conserva hashes y alcances. El análisis original no se repite ni se contabiliza otra vez.

## Observación documentada (D)

Confirmación localizada: MACVLAN exige determinadas capacidades sobre el lowerdev y autoridad del namespace inicial en ciertos parámetros; la identidad del enlace visible no basta para justificar el control sobre recursos compartidos. MACVTAP comparte una ruta que requiere contraste.

## Sensibilidad y necesidad de investigación (I/H)

Distinguir identidad del objeto expuesto, competencia sobre su proveedor real y autoridad sobre efectos que se propagan a objetos de terceros.

## Unidad candidata y fronteras

Entradas: objeto, operación, namespace y credenciales; salida: admisión/rechazo, extack y estado del recurso inferior. Dependencias: RTNL, capabilities y namespaces, modo y perfil. No generalizar a toda operación ni dar por probado el control efectivo.

## Propuesta de laboratorio (P)

Contrastar autorización y rechazo para pares de namespaces/credenciales, observar solo efectos atribuibles en el ámbito protegido, incluir casos negativos, referencias y rollback.

Véase [PLE-DER-0001](../laboratorio/README.md#ple-der-0001). Pregunta preliminar, sin diseño completo, mediciones, umbrales acordados ni ejecución. El estudio debe respetar el perfil autorizado, sus dependencias y controles, con preservación de incertidumbres del contrato de origen.

**Límite:** Separar autoridad nominal de autoridad material; no asignar ningún dominio maGNUx.

**Relaciones:** consultar [composiciones](../composiciones/README.md) y el [registro transversal](../../../registro.json). La posible reutilización fuera de DER requerirá justificar semejanza y diferencias, sin replicar ID. No se ha adoptado ninguna implementación ni se modifican las competencias del manifiesto.

**Historial:** 29-12-2026, apertura del registro, propuesta de Alfazeth. Sin decisión de incorporación; pendiente de revisión humana.
