# FIE-DER-0004 — Distinción entre ausencia, valor y residuo material

> [Índice](README.md) · [Ingeniería emergente](../../../README.md) · [Inicio de maGNUx](../../../../../README.md)

**Estado:** candidato I sobre fundamento documental D; suficiencia para un protocolo experimental aún pendiente; no aceptado como factor de ingeniería ni acreditado. **Primo y exponente:** indeterminados. **Origen:** extracción estática del cotejo acreditado T-002, no nueva revisión de fuente.

**Procedencia:** [L042-B, ficha técnica](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-vlan-control.md) · [manifiesto 042](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-042.json) · [corte fijo de la ficha](https://github.com/DeRootty/maGNUx/blob/ace805e0c2b4d9415ebd572b3c92f9c9b710c314/docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-vlan-control.md). Linux 6.18.66 `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → 7.3.10 `ea5adf2e9e933a41805de530979d773340ee0cc0`. Fuentes delimitadas por el contrato: `net/8021q/vlan_dev.c`, `net/8021q/vlan_netlink.c`, `net/8021q/vlanproc.c`, `include/linux/if_vlan.h`, `include/uapi/linux/if_vlan.h`, `include/uapi/linux/if_link.h`. El manifiesto conserva hashes y alcances. El análisis original no se repite ni se contabiliza otra vez.

## Observación documentada (D)

El mapa de egreso VLAN elimina asignaciones QoS de valor cero y no reserva un nodo si no existe; recorrido y liberación pasan a RCU. La base podía retener un nodo de valor cero. Se observan diferencias potenciales de recursos y proc; no snapshot global.

## Sensibilidad y necesidad de investigación (I/H)

El equivalente valor observable no garantiza identidad del estado del recurso; la ausencia de representación y la asignación explícita pueden tener efectos materiales y de observación distintos.

## Unidad candidata y fronteras

Entradas: prioridad, QoS, presencia de nodo; salidas: valor consultado, registro de configuración y recursos. Dependencias: RCU, RTNL, presión de memoria. No inferir garantías de liberación inmediata ni atomicidad de un dump.

## Propuesta de laboratorio (P)

Comparar alta de no-cero, puesta a cero, cero inexistente, lectura simultánea y baja; medir representaciones observadas, resultado, error de reserva y vida de nodo, con perfil fijado.

Véase [PLE-DER-0004](../laboratorio/README.md#ple-der-0004). Pregunta preliminar, sin diseño completo, mediciones, umbrales acordados ni ejecución. El estudio debe respetar el perfil autorizado, sus dependencias y controles, con preservación de incertidumbres del contrato de origen.

**Límite:** No imponer que toda ausencia de contrato sea semánticamente cero.

**Relaciones:** consultar [composiciones](../composiciones/README.md) y el [registro transversal](../../../registro.json). La posible reutilización fuera de DER requerirá justificar semejanza y diferencias, sin replicar ID. No se ha adoptado ninguna implementación ni se modifican las competencias del manifiesto.

**Historial:** 29-12-2026, apertura del registro, propuesta de Alfazeth. Sin decisión de incorporación; pendiente de revisión humana.
