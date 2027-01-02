# Cruce man-pages — lote 076

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 076](lote-076.json) · [Registro general](../man-pages.json).

Diez originales centrales de man-pages 6.20 → 6.21, identidad y cribado históricos reutilizados por su relación con descriptores, I/O, ioctl, mapeo de memoria y mensajería. No constituyen manual específico de USB Type-C, Power Delivery, ch9/CDC/FunctionFS, reboot-mode, ACPI FPDT, RSU, GSMI o SoC. No se descargan ni recalculan aquí los originales o firmas; contratos sustentados por el código y documentación kernel fijados.

| Original | SHA-256 6.20 | SHA-256 6.21 | Estado/cribado registrado |
|---|---|---|---|
| man/man2/close.2 | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | identical |
| man/man2/ioctl.2 | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | identical |
| man/man2/mmap.2 | `8446f9f8951047c799c484662a38bcac83b57a2b25524ae308046502856969c5` | `7bce2d74f79812712a5aa3b727215eb7339ff9681f92661ef294a1ed98855ce6` | changed / requires-content-review |
| man/man2/msync.2 | `bcc4f0e32233431b7b486b1202bc6a3a123218b73eadc2588ad45c3dd071c959` | `fc67dd83825cfedf29e2bd0e83bda98e0d2a4dac602df19be536442939981af8` | changed / normalized-identical |
| man/man2/open.2 | `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e` | `79370d9a92723f1ef29f4163e94ed35a49fb1db722a02e6e912347b830d66956` | changed / normalized-identical |
| man/man2/read.2 | `338ffacab563d4ba3b5a13918a108bc564f8d285d7a06eca15e487447202d697` | `8b97a7009d27f23b331d7d46c15fffbcacd660ccb11f802b8ab1d89552e6d4dc` | changed / normalized-identical |
| man/man2/recv.2 | `84ce49863514a05a9ef076b50bb1f2fefb878c7757e4688c21b458a41ab9593f` | `808c11ae2737f4603ee488d9c3cee24da043d3b5727d293a27af2358563d3d65` | changed / normalized-identical |
| man/man2/send.2 | `e94809fae5e60c5cf288b232ab3f76c64b1beb920b5fd55d444ea74e270ec508` | `93c10d96586648f6984a883bb9adb15289eb52d394ca6cd5bbac2a11770a92ee` | changed / normalized-identical |
| man/man2/socket.2 | `24c3e05fe0d95a1079e47df7d2a5f777335f0418cc0b0ee507f6772e50108f54` | `24c3e05fe0d95a1079e47df7d2a5f777335f0418cc0b0ee507f6772e50108f54` | identical |
| man/man2/write.2 | `4bec21b46f12e201aa448bd637bdd2301f3a9a687462c21c6647e5a3c138e4d0` | `ee1deb458d54a57ea5f0ad0b3e6ff734d05fc5030c340b374e89bb5aec2f496a` | changed / normalized-identical |

**L076-T:** Cotejo textual frase a frase, avisos/licencias, revisión humana y firma; originales no revalidados, pruebas de ABI/compat, autoridad, namespaces, concurrencia, recursos y kernel no ejecutadas; normalización no acredita equivalencia.
