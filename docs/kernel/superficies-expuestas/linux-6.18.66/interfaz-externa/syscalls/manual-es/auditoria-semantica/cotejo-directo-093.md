# CD-20261221-093 — Examen y cambio de acciones de señales

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-093.json) · [Base](https://github.com/DeRootty/maGNUx/commit/3435087ba724fff272c7b434c408634fb985cf8f)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 475 de 501 (94,81 %). Quedan 26 pendientes.

## CD-20261221-093-01 — [sigaction(2)](../sigaction.md) · [Original roff](../original/sigaction.2)

El borrador deformaba los requisitos de macros de glibc, las disposiciones de señales, el reinicio de llamadas al sistema, la comprobación de SA_UNSUPPORTED (incluso invertía la condición de versiones anteriores a Linux 5.11), el valor y el puntero de ucontext, el recuento de expiraciones adicionales de temporizadores, la diferencia entre señales síncronas y asíncronas y numerosas causas si_code. Confundía FPE_FLTUND con overflow, operandos con operadores, y los procesos hijos con niños. Se habían perdido la prohibición POSIX.1-1990 sobre SIGCHLD y el final del párrafo sobre bucle infinito.

Se restituyeron los requisitos de macros, la estructura sigaction, las tres acciones de sa_handler, los diez indicadores y sus dos sinónimos históricos, la máscara por hilo, los tres argumentos del manejador SA_SIGINFO y la selección de los campos significativos de siginfo_t. Se cotejaron los 63 valores de si_code en los nueve grupos de señales y el grupo general, comprobando la coincidencia exacta de identificadores y orden. Se recuperaron la comprobación dinámica, el retorno, los dos errores, las diferencias de ABI entre glibc y rt_sigaction, la historia POSIX/BSD/SVr4 y las notas de herencia de disposiciones, seguridad asíncrona y fallos históricos. Se conservaron nueve bloques literales, el ejemplo de sondeo y las referencias.

Se conserva la declaración ilustrativa de sigaction y siginfo_t (incluidas las uniones explicadas en el texto) sin presentarlas como definiciones ABI compilables; en siginfo_t el roff no cierra con punto y coma. Se conserva sizeof(sigset_t) en la descripción de rt_sigaction; antes de utilizar la llamada directa debe verificarse el tamaño del conjunto de señales de la ABI del núcleo frente al tipo de usuario de glibc. Se conserva la formulación de los bits desconocidos, incluidos los indicadores introducidos antes de Linux 5.11, y la afirmación sobre si_addr en el contexto de la excepción de hardware; no se extrapola a señales generadas por el usuario. No se compiló ni ejecutó el ejemplo.

Se cotejaron los trece apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `EXAMPLES`, `SEE ALSO`), seis subsecciones y nueve bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `44682899ff085197002bac3d8b9c319864afaad1` | `f43c759f9f13f65c365744a97ec9e227a73d5a0fab7ee3e1ad2ed33a89d27c0a` |
| Traducción anterior | `375c83e799fa163c849359c7bdd6bb8d4fd64829` | `b4848649a7f23e2519a5603e98be79057a5bb12c91963a17212b3c1cd6a2879d` |
| Traducción revisada | `5b9318dead2d58c80f00e67eb6d3bd6c2f6c6c13` | `6d2b405876d89415806e3e7b2dc1ab6bc05e5f8eb82576af7bcfbf6ed61866a2` |

Se contrastaron los 92 manifiestos anteriores: sus 474 entradas corresponden a páginas únicas y ninguna corresponde a sigaction(2). Se conservaron el original roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
