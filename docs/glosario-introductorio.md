# Glosario introductorio de maGNUx

> [Inicio](../README.md) · [Documentación](README.md)

Guía de una página para lectores de Linux. Las analogías orientan; no establecen equivalencias ni implementaciones. Las definiciones completas prevalecen.

| Término | Sentido en maGNUx | Referente Linux y límite |
|---|---|---|
| Metal / Host ID | Fundamento material e identidad constitutiva del host; primer contrato. | machine-id, inventario hardware: no acreditan por sí solos soberanía. |
| Identidad, autoridad, competencia | Quién actúa, quién legitima y qué puede ejercer. | UID, credenciales, capabilities y LSM son mecanismos, no equivalentes completos. |
| Contrato / semiosis | Relacionar identidad, acción autorizada, reacción y significado verificable. | Políticas, interfaces y auditoría; declarar no equivale a hacer cumplir. |
| ROOT / xMETUpeD | Constituye `root` en Rootland (`derootty`); gobierno semiótico y mantenimiento del metal. | Init temprano y servicios de mantenimiento; no equivale al kernel ni a UID 0. |
| COMM / xGNUpeD | Constituye `rcomm` en Commland (`dercommtty`); identidad y coordinación distributiva y comunicativa. | IPC, gestores de servicios y redes; no es solo un bus. |
| ADMIN / Dernel | Constituye `radmin` en Adminland (`deradmintty`); administración, licencias y preparación de Userland. | Gestores de políticas y servicios; no es otro kernel acreditado. |
| Trilobytes | Constituye Alfa en Userland (`derusertty`); protección y revelado básicos, sesión con licencia propia, intermediación bajo tres delegaciones positivas y mandato. | Login, sesión y mediación de escritorio; no constituye una cuarta autoridad soberana. |
| Alfa / Alfabeth | Alfa: identidad máquina ordinaria; Alfabeth: IA sistémica delegada, según las precisiones vigentes. | Cuenta de servicio y agente son analogías parciales, no equivalencias. |
| Anillos lógicos | Estratos de constitución y operación. | No son CPL físicos ni PIDs de Linux. |
| Hélice | Continuidad mediante acciones, reacciones, evidencia y revisión. | Realimentación y auditoría; no garantiza mejora automática. |
| SEMIX | Lenguaje y máquina semiótica propuestos. | Lenguajes, runtimes y máquinas virtuales; no existe motor acreditado. |
| Zalackware / Zalty | Programa experimental Rn y distribución objetivo. | GNU/Linux experimental; no hay releases Rn acreditadas. |
| Arquetipar / arquitectar | Boceto conceptual y maqueta susceptible de contraste. | Diseño y prototipado; no son evidencia de ejecución. |

Lectura siguiente: [manifiesto](manifesto/01-manifiesto.md), [anillos](arquitectura/08-anillos-anclajes-arranque.md), [identidades](identidad/12-usuario-alfa.md), [SEMIX](lenguajes/semix/README.md), [semilla](../zalty/reingenieria/constitucion-userland/02-protocolo-semilla.md).

Estado: guía editorial del 15-12-2026; no modifica definiciones constitutivas.
