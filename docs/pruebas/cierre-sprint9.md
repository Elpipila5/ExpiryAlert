# Cierre técnico del Sprint 9

Base técnica al 26/11/2026: versión 1.4.2, código 9. Actualización de aceptación del usuario: 30/11/2026. El alcance funcional del cronograma F01–F10 está implementado. Este cierre atiende correcciones, integración y validación técnica; las participaciones se excluyen a petición del solicitante.

## Alcance disponible

| Cronograma | Funciones integradas |
| --- | --- |
| Sprints 1–5, F01–F05 | Cuenta y sesión; productos por usuario con foto opcional; registro manual, código de barras y OCR con confirmación; inventario clasificado y alertas con confirmación/archivo. |
| Sprint 6, F06–F07 | Consumos con conversiones kg/g/mg y L/ml, saldo restante, rechazo de cantidades imposibles, confirmación y corrección periódica. |
| Sprint 7, F08/F10 | Umbral de bajo stock, avisos, lista de compras; 28 recetas completas/parciales e ideas sin inventario, faltantes, preparación y YouTube. |
| Sprint 8, F09 | Hora de desayuno configurable, recordatorio aproximado, registro de consumo y permisos opcionales. |
| Sprint 9 | Correcciones 1.4.2, pruebas locales/Android/reglas, diagnóstico de actualización Windows y paquete con APK, fuente, manuales y hashes. |

Se conservan diseño adaptativo, modos claro/oscuro y personalización de nombre/foto de perfil. Compras, preferencias y foto de perfil son locales por cuenta; productos y fotos del producto se guardan en Firestore.

## Correcciones y evidencia

La [ejecución final](https://github.com/Elpipila5/ExpiryAlert/actions/runs/45927237633) aprobó 101 pruebas locales, 37 Android 15 y 14 de reglas, sin fallos ni omisiones, además de lint, APK y diagnóstico Windows. PR #30 integrado; `main` y `v21` sincronizados.

El [informe de 1.4.2](correcciones-142.md) documenta los defectos reproducidos antes de corregir, las soluciones y los flujos completos de Android con Firebase local. El workflow del commit entregado y sus artefactos identifican los resultados reales; no se declara terminado un caso solo por su fecha planeada.

Las reglas del Firebase propio `expiryalert-49b5e` se publicaron el 24/11. El usuario confirmó posteriormente que su cuenta aparece en Authentication y que encontró la vista de datos de Firestore. Este cambio conserva la configuración del servicio y sus reglas.

## Aceptación comunicada desde el teléfono — 30/11/2026

El usuario confirmó directamente el funcionamiento de estos casos en su aplicación:

| Caso | Resultado comunicado |
| --- | --- |
| Fotos de productos | Las imágenes se guardan. |
| Foto de perfil | La foto se guarda. |
| Notificaciones diarias | Los avisos llegan al teléfono. |
| Productos por reponer | Una bolsa de papitas que el usuario ya consumió aparece como producto para reponer. El usuario confirma el funcionamiento de esta detección. |

La fuente de esta aceptación es el reporte del usuario en el chat. Complementa las pruebas automatizadas y la confirmación previa de Authentication. Los pasos concretos de cierre/reinicio de sesión, horario de desayuno y configuración de batería no se detallaron en este reporte; la prueba se registra con el alcance comunicado.

## Material para la entrega

El APK, el código fuente, los manuales y los resultados de pruebas están preparados. Conservar capturas o una demostración como evidencia de presentación. [Entrega y manuales](../entrega/LEEME.md).

La presentación final del cronograma se registra por separado del funcionamiento de la aplicación. Las participaciones quedan fuera de esta revisión, según lo solicitado.
