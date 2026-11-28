# Kernel particular, contribución upstream y reciprocidad Zalbyte

> [Notas](README.md) · [Notas GCC](gcc/README.md) · [Documentación](../README.md) · [Inicio](../../README.md)

**Fecha:** 28-11-2026. **Estado:** propuesta abierta del autor de maGNUx, con precisiones técnicas asistidas por IA; no es una especificación implantada ni una decisión de terceros.

## 1. Postulados nuevos del autor

Partiendo del árbol Linux vanilla y de la configuración concreta, estudiar el conjunto de fuentes C preprocesadas destinado a la compilación. El autor contempla desarrollar y publicar código que pueda proponerse para incorporar al Linux upstream, de forma que el kernel pueda servir de sustrato a distribuciones inspiradas en maGNUx.

Zalty sigue siendo la distribución experimental en gestación. Como ejemplo hipotético de expansión comunitaria, si en el futuro la comunidad Debian quisiera participar, el autor propone provisionalmente la denominación **DebianZ**. La Z final remitiría a Zalty/maGNUx y a su filosofía de reconocimiento y remuneración contributiva mediante una criptodivisa comunitaria basada en blockchain, cuyo nombre propuesto es **Zalbyte**.

No existe en esta nota acuerdo, afiliación ni participación acreditada de Debian, aceptación de parches por Linux, moneda emitida, cotización ni plataforma financiera operativa. Los nombres son propuestas; cualquier uso de marcas de terceros exige verificar permisos y políticas aplicables.

## 2. Precisión técnica — el corpus efectivo del kernel

Kconfig resuelve la configuración; Kbuild decide las unidades y órdenes de construcción; GCC, mediante -E, permite materializar el fuente preprocesado por unidad C. No hay un único .i universal que sustituya todo el árbol. Un .i puede contener declaraciones, definiciones inline o ramas ordinarias que no produzcan código final; tampoco recoge por sí mismo ensamblador, Rust, archivos generados, blobs ni el enlace. La configuración de un kernel puede incluir soporte para hardware no presente en la máquina.

La propuesta experimental consiste en registrar, para una revisión, configuración, arquitectura y herramienta determinadas, los objetos efectivamente solicitados y sus unidades de origen, los argumentos reales, cabeceras, macros, .i, representaciones intermedias, objetos y evidencia de incorporación a vmlinux o módulos. Separar herramientas host de código objetivo, módulos de código integrado y unidades omitidas de fallos de captura. Mantener marcadores de línea para procedencia; no concatenar archivos .i como si constituyeran una sola unidad compilable.

La comparación de configuraciones permitirá distinguir selección de unidades, cambios preprocesados, cambios semánticos o de optimización, y cambios de enlace. El corpus .i es una proyección condicionada del árbol fuente, no una prueba exhaustiva de funcionalidad, necesidad de cada línea ni equivalencia entre distribuciones.

Véanse [G-N11](gcc/gentoo.md), [G02](../laboratorios/gentoo/02-traza-kbuild.md), [manual §3.2](../laboratorios/gentoo/aula-gcc/manual/03-02-tipo-salida.md) y [Kbuild](https://docs.kernel.org/kbuild/makefiles.html). No se ha compilado aquí el kernel ni producido el corpus.

## 3. Contribuir sin imponer una filosofía al kernel

**Hipótesis de integración:** Zalty puede probar mecanismos de uso general que posteriormente se propongan a upstream, y conservar políticas propias en xGNUpeD/Dernel y espacio de usuario. Antes de proponer una modificación se estudiará si Linux ya ofrece un mecanismo suficiente. Una propuesta eventual necesita un problema general, pruebas reproducibles, evaluación de seguridad y rendimiento, compatibilidad y revisión de los mantenedores. El procedimiento oficial está descrito en [Submitting patches](https://docs.kernel.org/process/submitting-patches.html). No se anticipa un símbolo CONFIG_MAGNUX, módulo o interfaz concreta ni se afirma su aceptación.

La aspiración es permitir diferentes distribuciones compatibles con una filosofía común sin obligarlas a abandonar su identidad. DebianZ es un ejemplo hipotético, no un quinto laboratorio activo. No se convierte la Z en una certificación ni se reserva el nombre de otras comunidades.

La [precisión sobre Linux como fundamento general de maGNUx](kernel-fundamento-magnux.md) desarrolla los criterios para distinguir configuración, extensiones y modificaciones de fuente justificadas. No se afirma todavía la necesidad de un parche concreto.

## 4. Zalbyte — dimensión contributiva, no autoridad del kernel

La denominación propuesta desarrolla la [reciprocidad económica computacional](../manifesto/03-reciprocidad-economica-computacional.md). El blockchain sería un mecanismo candidato de registro verificable; no certifica por sí mismo autoría, mérito, impacto ni financiación. Separar evidencias de contribución, evaluación contextual revisable, decisión de remuneración y recursos efectivamente disponibles. La remuneración debe ser voluntaria y compatible con las licencias libres. La participación económica no debe condicionar el arranque, la ejecución, el acceso a derechos de software libre ni la autoridad ROOT/COMM/ADMIN.

No se fijan suministro, protocolo de consenso, emisión, precio, convertibilidad o reparto. Antes de una implementación real se requieren diseño, gobernanza, seguridad, privacidad, mecanismos de impugnación, fuentes de financiación y análisis jurídico independiente. Las identidades privadas, datos de las máquinas y código no publicable no deben exponerse innecesariamente en un registro inmutable. La IA podría asistir en la valoración, pero no sustituir la revisión humana ni establecer una puntuación irrevocable de personas.

## 5. Siguiente paso

La prioridad permanece en la investigación GCC/Gentoo: reproducir G01 y G02; medir el alcance real de la proyección preprocesada. Mantener el laboratorio LFS como referencia vanilla y aplazar los protocolos propios de Slackware y Arch hasta su apertura. La idea upstream y Zalbyte quedan registradas para revisión futura del manifiesto, sin sustituir sus postulados ni avanzar la cola de traducción (siguiente bloque 0021).
