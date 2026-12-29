# FIE-DER-0002 — Granularidad direccional de la acción

> [Índice](README.md) · [Ingeniería emergente](../../../README.md) · [Inicio de maGNUx](../../../../../README.md)

**Estado:** candidato I sobre fundamento documental D; suficiencia para un protocolo experimental aún pendiente; no aceptado como factor de ingeniería ni acreditado. **Primo y exponente:** indeterminados. **Origen:** extracción estática del cotejo acreditado T-002, no nueva revisión de fuente.

**Procedencia:** [L041-M, ficha técnica](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-team-control-datos.md) · [manifiesto 041](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-041.json) · [corte fijo de la ficha](https://github.com/DeRootty/maGNUx/blob/ace805e0c2b4d9415ebd572b3c92f9c9b710c314/docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-team-control-datos.md). Linux 6.18.66 `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → 7.3.10 `ea5adf2e9e933a41805de530979d773340ee0cc0`. Fuentes delimitadas por el contrato: `drivers/net/team/team_core.c`, `drivers/net/team/team_nl.c`, `include/linux/if_team.h`, `include/uapi/linux/if_team.h`, `Documentation/netlink/specs/team.yaml`, `tools/testing/selftests/drivers/net/team/options.sh`. El manifiesto conserva hashes y alcances. El análisis original no se repite ni se contabiliza otra vez.

## Observación documentada (D)

Team incorpora opciones nominales rx_enabled y tx_enabled mediante los mecanismos existentes. enabled conserva la conjunción y su setter modifica ambos; la igualdad de enumeraciones UAPI no aísla semántica nominal.

## Sensibilidad y necesidad de investigación (I/H)

La autorización o habilitación de una capacidad puede requerir granularidad independiente por dirección y una representación agregada que no pierda significado.

## Unidad candidata y fronteras

Entradas: estado anterior, dirección, orden de configuración; salida: estado RX/TX, entrega y notificaciones. Dependencias: modos team y permisos GENL. No afirmar que habilitar un sentido cambie automáticamente el otro ni que los eventos representen snapshot conjunto.

## Propuesta de laboratorio (P)

Comparar cuatro estados RX/TX, setter agregado, transiciones parciales, tráfico de ambos sentidos, observación y eventos.

Véase [PLE-DER-0002](../laboratorio/README.md#ple-der-0002). Pregunta preliminar, sin diseño completo, mediciones, umbrales acordados ni ejecución. El estudio debe respetar el perfil autorizado, sus dependencias y controles, con preservación de incertidumbres del contrato de origen.

**Límite:** Una representación agregada puede ocultar estados parciales; no convertir la conjunción de team en regla universal.

**Relaciones:** consultar [composiciones](../composiciones/README.md) y el [registro transversal](../../../registro.json). La posible reutilización fuera de DER requerirá justificar semejanza y diferencias, sin replicar ID. No se ha adoptado ninguna implementación ni se modifican las competencias del manifiesto.

**Historial:** 29-12-2026, apertura del registro, propuesta de Alfazeth. Sin decisión de incorporación; pendiente de revisión humana.
