# T-015 — Cribado integral de factores para la dernelización

> [Seguimiento](README.md) · [Ingeniería emergente](../README.md) · [Aula de estudios](../../laboratorios/aula-estudios/README.md)

**Mandato:** 29-12-2026, autorizado por el autor. **Estado:** programado, bloqueado hasta cierre documental explícito de T-002; no ejecutado. **Registro en master:** [T-015 en PENDIENTES.md](https://github.com/DeRootty/maGNUx/blob/ba42733c59917ede357c632225fb5bd25cf6d10c/docs/notas/PENDIENTES.md) y [línea docente de las aulas](https://github.com/DeRootty/maGNUx/blob/ba42733c59917ede357c632225fb5bd25cf6d10c/docs/laboratorios/aula-estudios/README.md#línea-docente-progresiva-y-reutilizable--29-12-2026). **Orden:** T-002 → T-015 → revisión humana → operaciones de laboratorio autorizadas. La extracción colateral por nuevos lotes puede seguir durante T-002. No reabrir ni repetir sus méritos.

## Unidad y denominador

En el hito de inicio fijar el commit de cierre en master, las revisiones exactas upstream, el inventario original, el de destino y los manifiestos de todos los lotes publicados. No usar 042 ni una estimación de lotes como denominador definitivo.

| Inventario de entrada | Tratamiento |
|---|---|
| [6.18.66: superficie de syscalls](../../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/README.md) y [manual](../../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/README.md) | Enumerar fichas, nombres, alias, números, ABI y variantes; todo el registro original, aunque no cambie. |
| [7.3.10: syscalls](../../kernel/superficies-expuestas/linux-7.3.10/syscalls.md) y [manual](../../kernel/superficies-expuestas/linux-7.3.10/man-pages.md) | Conciliar altas, bajas, continuidad y cambios semánticos/documentales; incluir capacidades nuevas o no contempladas en el manual. |
| [Inventarios externos](../../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/inventarios/README.md), [revisión semántica](../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/README.md) y [seguimiento T-002](T-002.md) | Relacionar superficies complementarias, contratos, incertidumbres, dependencias y fuentes. Usar material acreditado, recuperar solo lagunas específicas justificadas. |

No equiparar páginas con syscalls ni números de ABI con contratos. Crear matriz de cobertura con claves únicas por unidad (tipo, versión, perfil/ABI, identificador), agrupación semántica, fuentes fijas, localizador, estado, vínculos y resultado. Toda unidad deberá quedar evaluada con sensibilidad candidata, relación con candidato preexistente, ausencia razonada de sensibilidad adicional o incertidumbre pendiente justificada. Una unidad inaccesible o sin examinar no cuenta como revisada. Llevar por separado denominadores de fichas, nombres/ABI, superficies y contratos; reconciliar duplicados y declarar exclusiones.

## Criterio de sensibilidad

En todas las syscalls y superficies del kernel relativas al espacio de usuario se mantienen las obligaciones de dernelización. La sensibilidad es el interés **para levantar el servicio mediante ingeniería y programación**, no un permiso para descartar syscalls ni una deducción constitutiva. Examinar identidad, autoridad, contrato, transferencia de control, datos, estados, ciclo de vida, asincronía, errores, seguridad, recursos, compatibilidad, aislamiento, disponibilidad, observabilidad, dependencias y límites de perfiles. Buscar también invariantes y capacidades sin delta. Conservar las dudas y contraejemplos.

Por caso: localizar evidencia, describir capacidad y condiciones, separar D/H/I/P/E/T según el método, relacionar con FIE/PLE/CIE previos antes de crear IDs, propuesta de contraste reproducible con precondiciones, operación, observables, resultado esperado falsable, éxito/fallo/inconclusión y límites. Una composición puede sugerirse; no se declara ingeniería emergente acreditada sin ensayos y decisión del autor.

## Continuidad, docencia y criterio de entrega

1. Fijar corte y censar unidades; primer checkpoint con fuente, denominadores y diferencias.
2. Examinar por grupos recuperables, actualizar matriz y registro, persistir por grupo alcanzado con fuentes exactas; reanudar desde el último estado verificado.
3. Reconciliar total, evaluados, pendientes reales y referencias. El informe final distingue cobertura documental, cuestiones abiertas, no ejecución, no certificación humana/bilingüe. No declarar barrido completo si queda alguna unidad no examinada; conservar incertidumbres de ingeniería aun después del cribado.
4. Organizar el índice de factores y preguntas de laboratorio en un itinerario docente gradual: fundamentos, lectura y contraste, relaciones, prácticas reproducibles, resultados y cuestiones abiertas; entradas tanto autónomas como asistidas por IA, con referencias y prerequisitos explícitos. Vincular a las aulas; evitar duplicar corpus y no ejecutar ensayos sin autorización.
5. Presentar acta de cierre documental del cribado y ruta de revisión humana; informar al autor antes de iniciar esa revisión. La investigación es extensible a otros ámbitos con la misma separación entre inventario, sensibilidad, experimentos y aceptación.

El [método](../metodo.md), el [gobierno](../gobierno.md) y el [registro](../registro.json) siguen vigentes. No registrar denominadores ni filas como revisadas hasta fijar el corpus de cierre.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md)

<!-- magnux:navigation:end -->
