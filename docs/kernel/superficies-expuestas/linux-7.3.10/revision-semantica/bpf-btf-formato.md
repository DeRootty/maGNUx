# BPF/BTF: representación, admisión y etiquetas de tipo

> [Índice semántico](README.md) · [Evidencia lote 022](lote-022.json) · [Lote 007: syscall](bpf-syscall.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L022-A — Cabecera BTF y sección de layout

El formato conserva BTF_MAGIC y BTF_VERSION=1. Se añaden layout_off y layout_len (u32 después de str_len); la cabecera C pasa de 24 a 32 bytes, por suma de campos de 16/8/32 bits y alineación de 4. Cada btf_layout ocupa 4 bytes (info_sz u8, elem_sz u8, flags u16, reservado según comentario UAPI). Son offsets relativos al final de la cabecera, no punteros. En destino btf_parse_hdr copia hasta el tamaño conocido y exige cero para extensión no reconocida (E2BIG si no cero); el parser de sección omite layout si hdr_len es menor que la cabecera completa o layout_len es cero. Si presente, se comprueban alineación de offset a cuatro bytes, longitud múltiplo de cuatro, límites y ausencia de huecos/solapes entre las secciones. En base, una extensión no nula más allá de la cabecera conocida se rechaza; producir un BTF con layout requiere distinguir revisión, no basarse solo en BTF_VERSION. No equiparar aceptación de la sección con validación exhaustiva de cada descriptor ni con compatibilidad de lectores externos.


## L022-B — Ampliación de vlen y kind sin crear tipos válidos automáticamente

BTF_INFO_VLEN cambia de máscara 0xffff a 0xffffff (16 a 24 bits); BTF_INFO_KIND de 0x1f a 0x7f (5 a 7 bits). KFLAG conserva bit 31. Los anteriores límites definidos con macros pasan a enum btf_max; BTF_MAX_TYPE y BTF_MAX_NAME_OFFSET mantienen valor, BTF_MAX_VLEN aumenta y aparece BTF_MAX_KIND. Esto afecta lectores, escritores y comprobaciones de compilación que traten esas constantes como macros del preprocesador. El parser antiguo rechazaba los bits de info no admitidos; el nuevo elimina esa comprobación de bits reservados, pero btf_check_meta sigue rechazando kind > BTF_KIND_MAX y BTF_KIND_UNKN, y cada kind comprueba metadatos/longitudes. No significa que todo valor representable (127 clases o 16 777 215 elementos) sea válido ni realizable; sigue límite global de tamaño de BTF. El documento btf.rst cambia las posiciones de bits de forma concordante con la cabecera. No se afirma que un lector de 6.18.66 pueda interpretar correctamente un BTF nuevo.


## L022-C — Orden de TYPE_TAG y modificadores; retorno arena de subprograma

btf_check_type_tags en base rechazaba EINVAL cuando una etiqueta TYPE_TAG aparecía después de otros modificadores de la cadena. Destino usa btf_check_modifier_chain_length: conserva detección de ciclo o máxima longitud (ELOOP) pero elimina esa restricción de precedencia. No se eliminan el resto de comprobaciones de metadatos ni las reglas de tipo de los programas. En evaluación de firma, btf_scan_decl_tags mantiene restricciones para arg:... de funciones estáticas; btf_scan_type_tags examina la cadena asociada al primer puntero y reconoce arena. btf_validate_return_type admite punteros arena etiquetados para subprogramas distintos del principal; void y escalares continúan permitidos. Regla del parser de programa y regla de admisión por verificador no son equivalentes: no se acredita matriz de compilador, JIT, tags duplicados, seguridad o todas las firmas STRUCT_OPS.

**Ensayos y límites:** Ensayar BTF antiguo y nuevo, tamaño de cabecera y campo extra no cero, secciones inválidas, kind fuera de implementación y vlen por tipo, cadena de modificadores con y sin ciclo y firmas arena de función principal/subprograma. Sin ejecutar BPF_BTF_LOAD ni verificador.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/bpf/btf.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/bpf/btf.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/bpf/btf.rst) |
| `include/linux/btf.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/btf.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/btf.h) |
| `include/uapi/linux/btf.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/btf.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/btf.h) |
| `kernel/bpf/bpf_struct_ops.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/bpf_struct_ops.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/bpf_struct_ops.c) |
| `kernel/bpf/btf.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/btf.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/btf.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
