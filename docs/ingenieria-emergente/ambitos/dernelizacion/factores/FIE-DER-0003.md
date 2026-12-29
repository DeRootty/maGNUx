# FIE-DER-0003 — Separación temporal de acción, reacción y efecto

> [Índice](README.md) · [Ingeniería emergente](../../../README.md) · [Inicio de maGNUx](../../../../../README.md)

**Estado:** candidato I sobre fundamento documental D; suficiencia para un protocolo experimental aún pendiente; no aceptado como factor de ingeniería ni acreditado. **Primo y exponente:** indeterminados. **Origen:** extracción estática del cotejo acreditado T-002, no nueva revisión de fuente.

**Procedencia:** [L042-A, ficha técnica](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-vlan-control.md) · [manifiesto 042](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-042.json) · [corte fijo de la ficha](https://github.com/DeRootty/maGNUx/blob/ace805e0c2b4d9415ebd572b3c92f9c9b710c314/docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-vlan-control.md). Linux 6.18.66 `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → 7.3.10 `ea5adf2e9e933a41805de530979d773340ee0cc0`. Fuentes delimitadas por el contrato: `net/8021q/vlan.c`, `net/8021q/vlan_dev.c`, `net/8021q/vlan.h`, `include/linux/netdevice.h`, `tools/testing/selftests/drivers/net/bonding/bond_vlan_real_dev.sh`. El manifiesto conserva hashes y alcances. El análisis original no se repite ni se contabiliza otra vez.

## Observación documentada (D)

En VLAN, determinados eventos del inferior pasan a programar ndo_work; se consulta estado en la ejecución y hay cancelación explícita de trabajo link-state. No se demuestra una latencia garantizada ni propagación inmediata del error.

## Sensibilidad y necesidad de investigación (I/H)

Una llamada o notificación aceptada no necesariamente equivale a culminación material del efecto. Identificar estados intermedios observables, cancelación, dependencias y convergencia antes de formular garantías.

## Unidad candidata y fronteras

Entradas: eventos UP/DOWN, MTU/features y estado inferior; salidas: estado observado, aplicación diferida o cancelación. Dependencias: planificador netdev_work, binding y topología. El contrato temporal y hardware siguen pendientes.

## Propuesta de laboratorio (P)

Registrar orden de eventos, llamada/retorno, observaciones intermedias y efecto final en ambos cortes; contrastar cambios rápidos y baja, con controles de cancelación y ausencia de plazo garantizado.

Véase [PLE-DER-0003](../laboratorio/README.md#ple-der-0003). Pregunta preliminar, sin diseño completo, mediciones, umbrales acordados ni ejecución. El estudio debe respetar el perfil autorizado, sus dependencias y controles, con preservación de incertidumbres del contrato de origen.

**Límite:** No atribuir una nueva semántica de Reaction ni un tiempo real certificado.

**Relaciones:** consultar [composiciones](../composiciones/README.md) y el [registro transversal](../../../registro.json). La posible reutilización fuera de DER requerirá justificar semejanza y diferencias, sin replicar ID. No se ha adoptado ninguna implementación ni se modifican las competencias del manifiesto.

**Historial:** 29-12-2026, apertura del registro, propuesta de Alfazeth. Sin decisión de incorporación; pendiente de revisión humana.
