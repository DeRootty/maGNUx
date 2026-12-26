# CD-20261222-118 — Trazado de procesos, paradas y control de acceso

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-118.json) · [Base](https://github.com/DeRootty/maGNUx/commit/2eca4ad98fac582bbdcd5511dc325dde661c082b)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 500 de 501 (99,80 %). Queda 1 pendiente.

## CD-20261222-118-01 — [ptrace(2)](../ptrace.md) · [Original roff](../original/ptrace.2)

El borrador deformaba la relación trazador/trazado y su naturaleza por hilo, confundía direcciones y desplazamientos, trasladaba datos en sentido incorrecto, omitía argumentos ignorados y restricciones, truncaba secuencias de eventos, señales y reanudaciones, mezclaba parada de grupo, de entrega de señal y de llamada al sistema, alteraba condiciones y negaciones de comprobaciones de acceso, confundía commoncap, credenciales y capacidades, y deformaba los valores de retorno y fallos históricos.

Se cotejaron las once secciones y diecisiete subsecciones, incluida toda la lista de operaciones: PEEK/POKE, registros y señales, opciones, máscaras, eventos, continuciones, arquitectura, TLS, filtros y estructuras de información de llamada al sistema. Se restituyeron las cuatro clases de paradas, condiciones de ESRCH, waitpid, WIFSTOPPED, WNOHANG, __WALL, inyección/supresión y reinicio, efectos de SIGCONT y señales de parada, los eventos y su codificación, las distinciones históricas de seccomp entre Linux 3.5–4.7 y desde 4.8, el marcador de ausencia de documentación de SINGLESTEP, la secuencia de vinculación/desvinculación y las carreras, el cambio de identificador durante execve, padre real, retornos y seis errores. Se cotejó el algoritmo de acceso por pasos 1–6, sus condiciones conjuntivas y alternativas, los modos internos de acceso y modificadores, UID/GID reales y de sistema de archivos, capacidades efectivas y permitidas, dumpable, commoncap, restricciones de Yama 0–3 y distinción entre ABI de llamada y envoltorio glibc. Se restauró la descripción de fallos históricos, se mantuvo la sustancia de los cuatro pasajes del cotejo parcial anterior y se comprobó la presencia de los 120 identificadores técnicos extraídos del texto visible y las versiones citadas.

En vinculación, el original enumera PTRACE_O_TRACEFORK, PTRACE_O_TRACEVFORK y PTRACE_O_TRACECLONE pero invierte el orden respectivo de las descripciones de vfork y fork respecto a las definiciones individuales; se conserva y se señala. En execve, la frase sobre WIFEXITED afirma «hasta que haya al menos otro hilo vivo», frente a Fallos, que indica que no se entrega hasta que terminan todos los demás hilos; se preservan ambas y se registra su contradicción. La fuente utiliza iov.len, presenta PTRACE_SET_SYSCALL tanto en un FIXME histórico como en la descripción visible, y conserva la formulación sobre el padre del trazado y la generalización inicial de execve/SIGTRAP; se mantienen tal como figuran y con las salvedades de la propia página. El original indica que los detalles de PTRACE_SINGLESTEP stops siguen sin documentarse; no se rellenan por inferencia. Las afirmaciones históricas, los comentarios FIXME, las referencias a confirmaciones de fallos antiguas y los nombres internos PTRACE_MODE_* no se presentan como validación del ABI, el comportamiento actual o los permisos efectivos de Linux 6.18.66. No se cambiaron políticas Yama, seccomp ni capacidades del sistema.

Se cotejaron los once apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `SEE ALSO`), diecisiete subsecciones y 32 bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `64c58701354cf9984cb0f3fe6b6a470efd4f1c52` | `c63c97b30b438794aa4acfcc5a6a34da94bc0db4d9f884467d1e22f6b74154d3` |
| Traducción anterior | `531e3fb7d4a5d15fb17d0b232ee04ac95f23eff2` | `bb38675b92ee0ccf214d4786fc259b4be85ce56fe6f93d79d9e4c2f6a6076238` |
| Traducción revisada | `5b02db497f01372a11d9aaf701ebc80f4d5a4716` | `621043fe21c90b98edad31e19de16449ea5644354999f13e9afeba5dbb8a3e46` |

Se contrastó el inventario de los 117 manifiestos anteriores: sus 499 entradas corresponden a páginas únicas y ninguna corresponde a ptrace(2). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y las evidencias del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
