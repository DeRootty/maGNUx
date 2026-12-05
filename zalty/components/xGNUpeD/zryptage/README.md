# Zryptage — capa criptográfica de COMM

> [xGNUpeD](../README.md) · [Servicios 02](../../servicios-02/README.md) · [Zortage](../../xMETUpeD/zortage/README.md)

**Postulado del autor:** el equivalente especializado de COMM es la capa criptográfica que relaciona comunicaciones internas y mundo exterior. **Propuesta asistida:** guped 02, nombre de trabajo Zryptage. La dirección del desarrollo fue asentida; no se presupone especificación ni nombre público definitivo.

El servicio consume las condiciones declaradas por guped 01 y los fundamentos ROOT; ofrece relaciones de confianza comunicativa sin asumir autoridad ADMIN. Dernel administra las condiciones de legitimidad dentro de su competencia. La sesión puede conocer el estado autorizado sin recibir secretos.

| ID candidato | Capacidad | Límite |
|---|---|---|
| ZCR-01 | identidad y autenticación de interlocutor | autenticado no significa autorizado |
| ZCR-02 | integridad y procedencia, firma/verificación | validar anclajes y alcance |
| ZCR-03 | establecimiento de canal y confidencialidad | protocolo estándar y contrato aplicable |
| ZCR-04 | ciclo de vida de claves y credenciales | custodia, rotación, revocación y separación de roles |
| ZCR-05 | reconocimiento contractual de comunicación | distinguir identidad, permiso, destino y finalidad |
| ZCR-06 | evidencia y diagnóstico | no registrar claves privadas ni secretos |

La criptografía elemental para ROOT (verificación de fuentes y artefactos, arranque y mantenimiento) debe ser viable sin COMM. No es lo mismo una biblioteca criptográfica que un servicio de gobierno de relaciones de confianza. No se obliga a pasar toda llamada criptográfica por guped 02. No diseñar primitivas o protocolos propios como primer recurso; estudiar bibliotecas y protocolos mantenidos, dependencias, reloj/frescura, entropía, almacenamiento de claves y políticas iniciales sin ADMIN. El transporte seguro no autoriza por sí solo el acceso al recurso.

**P:** interlocutor legítimo pero sin contrato, certificado/clave revocada, alteración de mensaje, dependencia de ADMIN ausente durante R2, caída del servicio sin impedir el mantenimiento autónomo de ROOT. Verificar rechazo, diagnóstico y retención limitada a dependientes. **E:** pendiente.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
