# Ficha técnica pública · Lenovo de DeRootty

> [Alumno · DeRootty](README.md) · [Práctica 01](../../01-lenovo-vanilla-sysvinit.md)

**Estado:** inventario de referencia previo al ensayo. Las características de la unidad proceden del historial del laboratorio y se confirmarán en el equipo antes de fijar la configuración efectiva. Esta ficha no acredita un arranque con Linux 6.18.66.

| Componente | Referencia histórica | Por qué se registra |
|---|---|---|
| Equipo | Lenovo IdeaPad 330s | Identifica la familia comercial del portátil. No se presupone la subvariante exacta. |
| CPU | Intel Core i7-8550U, x86-64 | Fija la arquitectura de la práctica. Intel documenta 4 núcleos, 8 hilos y VT-x para ese modelo; falta verificar que la virtualización esté habilitada en este equipo. |
| Memoria | 36 GB instalados, según el inventario histórico | Orienta el dimensionamiento de la VM; se comprobará la memoria detectada por Linux. |
| GPU integrada | Intel UHD Graphics 620 | Referencia para la salida local; el controlador efectivo queda por comprobar. |
| Almacenamiento | SSD SATA de 1 TB y SSD NVMe Kingston A2000 de 250 GB | Permite distinguir las rutas de almacenamiento. No fija cuál contiene la raíz actual ni cuál alojará la raíz de ensayo. |
| Arranque | UEFI con GRUB, según la instalación de referencia | Se comprobarán el modo efectivo y Secure Boot sin cambiar la configuración de firmware ni la EFI interna. |
| Red, fuera del criterio de login | Wi-Fi Qualcomm Atheros QCA9377, según inventario histórico | Se conserva como referencia para una práctica posterior; el login local se ensaya sin red. |

[Especificaciones del i7-8550U (Intel)](https://www.intel.com/content/www/us/en/products/sku/122589/intel-core-i78550u-processor-8m-cache-up-to-4-00-ghz/specifications.html)

## Datos por confirmar antes de compilar para el equipo físico

- IDs PCI de **fabricante y dispositivo** y controlador en uso para almacenamiento y GPU. Añadir solo esos campos, sin adjuntar el volcado completo.
- Medio y sistema de archivos de la raíz de ensayo; controlador necesario antes de montarla. Mantener separado el inventario histórico de la instalación interna.
- Configuración del último kernel que arrancó, modo UEFI, estado de Secure Boot y disponibilidad real de KVM si se usa el portátil como anfitrión.

La ficha no incluye números de serie, etiquetas de servicio, UUID, direcciones MAC, nombres de red ni credenciales. Cualquier evidencia que se publique se revisará antes para conservar solo los campos útiles para reproducir la prueba.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->
