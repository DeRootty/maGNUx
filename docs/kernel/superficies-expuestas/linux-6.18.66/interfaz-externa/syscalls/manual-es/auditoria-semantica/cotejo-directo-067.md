# CD-20261220-067 — Archivos anónimos y sellado

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-067.json) · [Base](https://github.com/DeRootty/maGNUx/commit/4ace33d508ee0c5f8d24c2414a74beeee114a1d3)

20-12-2026. Se incorpora una página. El acumulado alcanza 446 de 501 (89,02 %). Quedan 55 pendientes.

## CD-20261220-067-01 — [memfd_create(2)](../memfd_create.md) · [Original roff](../original/memfd_create.2)

El borrador confundía el cierre al ejecutar un programa con un acceso web, alteraba el nombre hugetlbfs y dejaba truncada la explicación del tercer argumento del ejemplo y de la consulta de sellos. Se recuperó la referencia a la memoria anónima que respalda todas las páginas y se aclararon la herencia del descriptor, la diferencia entre los límites por proceso y del sistema, y las restricciones sobre mapeos compartidos.

Se cotejaron 11 apartados y se conservaron los bloques literales (6).

Se verificaron los tres subapartados, los cinco indicadores y las ocho entradas de error, incluidas las tres causas de EINVAL.

### Pruebas en Linux 6.18.64, x86_64

Se compilaron ambos ejemplos con GCC y `-Wall -Werror`. Con los argumentos `my_memfd_file 4096 sw`, el enlace del descriptor apuntó a `/memfd:my_memfd_file (deleted)` y el segundo programa mostró `Existing seals: WRITE SHRINK`. El primero se detuvo tras la consulta porque espera en pause(). Aunque la explicación del original describe el mapeo, el código lo omite. Una prueba independiente en C cubrió ese paso.

| Prueba independiente | Resultado |
| --- | --- |
| Creación sin indicadores | F_SEAL_SEAL como único sello |
| MFD_ALLOW_SEALING y MFD_CLOEXEC | Tamaño inicial 0, sin sellos y con FD_CLOEXEC |
| Nombres de 249 y 250 bytes | Se aceptó el primero. El segundo dio EINVAL |
| Añadir F_SEAL_WRITE con un mapeo compartido escribible de 4096 bytes | EBUSY |
| Añadir F_SEAL_FUTURE_WRITE, F_SEAL_SHRINK y F_SEAL_GROW | Se aceptaron los tres sellos |
| Escribir mediante el mapeo ya existente | pread recuperó el byte escrito |
| write y nuevo mapeo compartido escribible | EPERM en ambos casos |
| Cambiar el tamaño a 0 y a 8192 bytes | EPERM en ambos casos |
| Añadir F_SEAL_WRITE tras desmapear la región | Éxito |

### Discrepancia de versión

El original incluye la combinación de MFD_HUGETLB y MFD_ALLOW_SEALING entre las causas de EINVAL sin acotar la versión. En la descripción admite la combinación desde Linux 4.16. En este entorno se pudo crear el archivo con ambos indicadores, tamaño 0 y sin sellos. No se asignaron ni se mapearon páginas enormes.

Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
