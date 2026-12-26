# CD-20261220-048 — Permisos, propietario y grupo de los archivos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-048.json) · [Base](https://github.com/DeRootty/maGNUx/commit/0eabb250930ae38447c687e5c0261d88190843ab)

20-12-2026. Se incorporan 2 páginas. El acumulado alcanza 425 de 501 (84,83 %). Quedan 76 pendientes.

## CD-20261220-048-01 — [chmod(2)](../chmod.md) · [Original roff](../original/chmod.2)

La expresión «se desentiende» ocultaba que chmod() sigue el enlace. El párrafo sobre escritura quedaba cortado en CAP_FSETID y parte de la descripción de S_ISGID seguía en inglés. Se cotejaron los doce bits y sus valores octales. Se precisaron el requisito de CAP_FOWNER, el borrado de S_ISGID sin error cuando concurren las dos condiciones y los efectos sobre NFS. Se distinguieron la interfaz de glibc y la llamada fchmodat() del núcleo, y se conservaron las versiones de cada indicador.

Se cotejaron los 10 apartados y los 6 bloques literales.

## CD-20261220-048-02 — [chown(2)](../chown.md) · [Original roff](../original/chown.2)

El borrador extendía a todo archivo no ejecutable una excepción que depende del permiso de ejecución del grupo. La explicación del efecto de la caché NFS se interrumpía antes de identificar a los otros clientes. Se restituyó la condición sobre S_IXGRP para conservar S_ISGID, el efecto de -1 sobre cada identificador y el vaciado de los conjuntos de capacidades del archivo. Se distinguieron la herencia de grupo al crear archivos, la revocación y el retraso en NFS y las variantes históricas de 16 y 32 bits.

Se cotejaron los 12 apartados y los 7 bloques literales. El ejemplo coincide con el bloque .EX del original tras normalizar los escapes de roff, líneas vacías y espacios marginales.

Los 47 manifiestos anteriores contienen 423 páginas distintas. Ninguna se repite en este lote. Se conservaron los originales roff con sus comentarios, las atribuciones, las licencias y el historial de correcciones. El manifiesto recoge las secciones, los identificadores de blob de Git y las huellas SHA-256 del original, del borrador y de la traducción revisada. Quedan pendientes la revisión humana y la comprobación en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
