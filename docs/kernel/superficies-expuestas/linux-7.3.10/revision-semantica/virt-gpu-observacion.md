# Virtio-GPU: eventos de pantalla y admisión de salida

> [Índice semántico](README.md) · [Manifiesto lote 046](lote-046.json) · [Cruce man-pages](man-pages-lote-046.md)

**Corte:** Linux 6.18.66 → 7.3.10; contraste estático focalizado. No acredita ejecución, seguridad, compatibilidad o autoridad efectiva. Separar hechos de implementación de comportamiento comprobado.

## L046-M — Vblank por temporizador frente a efecto físico

**Estado:** cambio-de-observacion-confirmado.

Se añaden DRM_CRTC_VBLANK_TIMER_FUNCS e inicialización drm_vblank_init para scanouts, vblank_on/off al habilitar/deshabilitar CRTC; flush toma event_lock, extrae y nulifica evento; si vblank_get éxito arma evento, si no lo envía directamente. Es notificación lógica con temporizador/fallback; no prueba de cuadro mostrado por un monitor ni de precisión temporal. Contrastar VBlank/page flip, eventos en disable, host y orden.

Fuentes: `drivers/gpu/drm/virtio/virtgpu_display.c`, `drivers/gpu/drm/virtio/virtgpu_plane.c`.

## L046-N — Admisión de salida y timeout de display info

**Estado:** cambio-de-error-confirmado.

Se propagan errores de drm_crtc_init_with_planes, vgdev_output_init y drm_vblank_init; init deja de ignorar espera de display_info_pending y retorna -ETIMEDOUT si vence 5*HZ, ejecutando reset y fini de modeset. Cursor crea propiedad blend PREMULTI; firmas locales de callbacks atomic_commit sustituyen atomic_state, no declarar nueva syscall ni generalizar a todo DRM. Contrastar fallos de inicialización, presencia de propiedad y perfiles.

Fuentes: `drivers/gpu/drm/virtio/virtgpu_display.c`, `drivers/gpu/drm/virtio/virtgpu_kms.c`, `drivers/gpu/drm/virtio/virtgpu_plane.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/gpu/drm/virtio/virtgpu_display.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_display.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_display.c) |
| `drivers/gpu/drm/virtio/virtgpu_kms.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_kms.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_kms.c) |
| `drivers/gpu/drm/virtio/virtgpu_plane.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_plane.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_plane.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
