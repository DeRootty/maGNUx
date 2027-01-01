# Cruce man-pages — lote 070

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 070](lote-070.json) · [Registro general](../man-pages.json).

Diez originales centrales de man-pages 6.20 → 6.21, identidad y cribado históricos reutilizados por su relación con descriptores, prctl, planificación, IDs y sincronización. No constituyen manual específico de RSEQ, NTSYNC o spec_ctrl. No se descargan ni recalculan aquí los originales o firmas; contratos sustentados por el código y documentación kernel fijados.

| Original | SHA-256 6.20 | SHA-256 6.21 | Estado/cribado registrado |
|---|---|---|---|
| man/man2/close.2 | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | identical |
| man/man2/execve.2 | `79cdd0741c208331e6d8dabf0d47e3d41e3969e01038c17936af6908627da4ae` | `5bdf84f075b184dd5ab1e31793113e0fb7e6cc936c27dcb68dc55be09dc76553` | changed / normalized-identical |
| man/man2/futex.2 | `ef2d871a1f7a42f9a667ca285362aab1e7ce69ddd4ff461761f251a42f14c7c8` | `0a69cffe6e8c74f7d6938ed743071907badce2a70fd086096331a6e2d4289800` | changed / requires-content-review |
| man/man2/getcpu.2 | `1ba5c961f595f6e28f7735215c0eb52812a5b46780ae1fb910b220a9467a3f8a` | `1ba5c961f595f6e28f7735215c0eb52812a5b46780ae1fb910b220a9467a3f8a` | identical |
| man/man2/gettid.2 | `442f51c434cabe48fbfa67227cd097945d762a83a78dfbf321b6274c076b7997` | `442f51c434cabe48fbfa67227cd097945d762a83a78dfbf321b6274c076b7997` | identical |
| man/man2/ioctl.2 | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | identical |
| man/man2/membarrier.2 | `a4f208e3f7c33532c173ea3d120b67872c184548b9b7a655a2e77119e14ada70` | `848a6cfee8c457e5c2330e83398a1164ddb59b5195efdb66b1a5ac3ac06ee2aa` | changed / normalized-identical |
| man/man2/open.2 | `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e` | `79370d9a92723f1ef29f4163e94ed35a49fb1db722a02e6e912347b830d66956` | changed / normalized-identical |
| man/man2/prctl.2 | `9ecd0f7b12934aa7b415a6c784928efded5165ab1d444eefa3eb01bbe7b0683f` | `9ecd0f7b12934aa7b415a6c784928efded5165ab1d444eefa3eb01bbe7b0683f` | identical |
| man/man2/sched_yield.2 | `58efd68ef8b1017b83402c098a8394fbe2d787dc235f59f4d030f4666d22ad52` | `58efd68ef8b1017b83402c098a8394fbe2d787dc235f59f4d030f4666d22ad52` | identical |

**L070-T:** Cotejo textual frase a frase, avisos/licencias, revisión humana y firma; originales no revalidados, pruebas de ABI/compat, autoridad, concurrencia, hardware, recursos, kernel y otras rutas no ejecutadas; futex requiere revisión de contenido; normalización no acredita equivalencia.
