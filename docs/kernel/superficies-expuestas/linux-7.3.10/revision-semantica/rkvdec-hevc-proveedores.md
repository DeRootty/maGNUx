# Rockchip rkvdec: proveedores HEVC y reacción diferencial

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 061](lote-061.json) · [Cruce man-pages](man-pages-lote-061.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. Ausencias comprobadas por inventarios de directorios fijados; no cobertura de toda media ni pruebas en ejecución.

## L061-J — Registro selectivo de HEVC según variante Rockchip

**Clasificación:** incorporación de proveedores y controles.

En destino se enlazan objetos HEVC y comunes, con rutas por variante. El formato HEVC_SLICE del proveedor anterior en rkvdec usa rkvdec_hevc_ctrls; VDPU381 y VDPU383 usan vdpu38x_hevc_ctrls y sus operaciones propias. Los CIDs extendidos se registran en la tabla de VDPU38x. S_CTRL acumula has_sps_st_rps/has_sps_lt_rps según has_changed. No confundir existencia de los CIDs de UAPI con disponibilidad ni con suministro válido durante cada request.

**Evidencia:** [Makefile · 7.3.10 · L1-L15](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/Makefile#L1-L15) · [rkvdec.c · 7.3.10 · L150-L165](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec.c#L150-L165) · [rkvdec.c · 7.3.10 · L278-L294](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec.c#L278-L294) · [rkvdec.c · 7.3.10 · L495-L527](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec.c#L495-L527) · [rkvdec.c · 7.3.10 · L548-L562](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec.c#L548-L562) · [rkvdec-hevc.c · 7.3.10 · L543-L560](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec-hevc.c#L543-L560).

**Verificación pendiente:** Confirmar selección de variante, perfiles, admisión de nodos, cambios de sesión, reset de flags, control supply por request y ciclo de vida; resto de H264/VP9 no revisado.

## L061-K — Preparación del RPS y estado de caché

**Clasificación:** incorporación de cálculo focalizado y observaciones estáticas.

El preámbulo recoge el puntero p_cur de los controles si el indicador de presencia está activo. El ensamblador LT recorre el número del SPS; ST calcula predicciones o deltas y materializa campos. El código compara y copia únicamente sizeof de una estructura ST aunque procesa un array; además la reserva calculada es seguida por el bucle sin verificación de NULL en ese fragmento. Se registra para revisión de invalidación si cambian elementos posteriores, longitud disponible frente a cuenta y tratamiento de reserva; no se ha reproducido fallo, explotación ni resultado de decodificación incorrecto.

**Evidencia:** [rkvdec-hevc-common.c · 7.3.10 · L153-L182](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec-hevc-common.c#L153-L182) · [rkvdec-hevc-common.c · 7.3.10 · L205-L222](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec-hevc-common.c#L205-L222) · [rkvdec-hevc-common.c · 7.3.10 · L287-L304](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec-hevc-common.c#L287-L304) · [rkvdec-hevc-common.c · 7.3.10 · L330-L366](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec-hevc-common.c#L330-L366) · [rkvdec-hevc-common.c · 7.3.10 · L449-L462](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec-hevc-common.c#L449-L462).

**Verificación pendiente:** Probar cache con primer elemento fijo y posteriores variables, cuenta/longitud, reserva fallida, predicción y flags; contrastar rutas superiores y documentación antes de calificar defecto.

## L061-L — VDPU381: ausencia de RPS y continuación

**Clasificación:** diferenciación de comportamiento del proveedor.

Si las cuentas SPS requieren ST/LT y falta su indicador, el código emite aviso rate-limited; el comentario indica que podrían obtenerse imágenes incorrectas. En caso contrario ensambla RPS. Ambos caminos configuran registros, completan postámbulo, programan watchdog e inician decodificación, retornando cero. No se interpreta aceptación como imagen válida ni se afirma haber visto el resultado.

**Evidencia:** [rkvdec-vdpu381-hevc.c · 7.3.10 · L602-L625](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec-vdpu381-hevc.c#L602-L625).

**Verificación pendiente:** Probar buffer y resultado, ausencia parcial y total, errores, transiciones y watchdog; verificar qué comunica user space en cada reacción.

## L061-M — VDPU383: ausencia de RPS y rechazo

**Clasificación:** diferenciación de comportamiento del proveedor.

Ante la misma condición, VDPU383 emite error rate-limited y devuelve EINVAL antes de configurar registros e iniciar decodificación; el comentario upstream motiva esta diferencia por fallos de páginas IOMMU si faltan RPS. No es una demostración experimental de esos fallos. El camino válido calcula tablas, configura registros e inicia el hardware. El contraste con VDPU381 separa admisión, ejecución y consecuencia observada.

**Evidencia:** [rkvdec-vdpu383-hevc.c · 7.3.10 · L547-L581](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec-vdpu383-hevc.c#L547-L581) · [rkvdec-vdpu381-hevc.c · 7.3.10 · L602-L625](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec-vdpu381-hevc.c#L602-L625).

**Verificación pendiente:** Verificar propagación al estado de buffers, recuperación, IOMMU y continuidad con ambos proveedores físicos; no afirmar seguridad por retorno aislado.

## Fuentes auxiliares preservadas

Adquisición de objetos y contexto sin atribución de análisis contractual exhaustivo. Incluye cambios del documento de controles codec distintos de los tratados aquí (background detection, pendiente 062).

- [rkvdec-hevc-common.h · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec-hevc-common.h)
- [rkvdec.h · 6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/rockchip/rkvdec/rkvdec.h) / [rkvdec.h · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec.h)
