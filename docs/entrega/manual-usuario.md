# Manual de usuario de ExpiryAlert 1.4.2

Actualizado: 30 de noviembre de 2026. Aplicación Android, versión 1.4.2, código 9. La versión instalada se consulta al final de **Mi perfil**.

## Cuenta y despensa

1. Abrir ExpiryAlert y seleccionar registro si aún no se tiene una cuenta, o iniciar sesión con la cuenta existente.
2. Completar los datos solicitados y acceder a **Mi despensa**. Es necesaria conexión para crear la cuenta y guardar cambios en el inventario.
3. Consultar productos, cantidades y estados de caducidad. Cada cuenta consulta sus propios productos; los archivados se ocultan del inventario activo.

Al actualizar desde 1.4.1 se utiliza la misma cuenta. La foto del producto, la foto de perfil y las preferencias tienen las formas de conservación explicadas al final de este manual.

## Registrar un producto

Pulsar **Nuevo producto**. Escribir nombre, categoría, marca opcional, cantidad inicial, unidad y fecha. La fecha puede quedar pendiente. El código EAN/UPC ayuda a completar datos del catálogo; no identifica la fecha de una unidad específica. La cámara o galería permiten leer fecha y cantidad impresas por OCR; revisar los datos detectados antes de guardar.

### Foto opcional del producto

La foto del producto es independiente de la imagen de perfil y del OCR.

1. Escribir nombre y marca y pulsar **Buscar foto automática**, o escanear un código con imagen en el catálogo.
2. Comprobar la vista previa y pulsar **Usar esta foto**. La app busca coincidencias de nombre y marca en Open Food Facts; un código identifica la presentación del catálogo.
3. Si no aparece una coincidencia, pulsar **Buscar en Google Imágenes**. La búsqueda contiene nombre y marca. Descargar la imagen elegida y volver a **Elegir foto del dispositivo**; también se puede copiar su enlace HTTPS directo y usar **Cargar vista previa**.
4. Pulsar **Guardar en inventario**. La miniatura queda asociada al producto en Firestore y se recupera con esa cuenta. El enlace de origen del catálogo se conserva con su atribución.

En **Editar datos** se puede cambiar o quitar la foto; guardar confirma el cambio. La imagen se prepara antes del guardado: no es necesario conservar el archivo original ni un permiso permanente de galería. Si no se encuentra foto o falla Internet, se puede registrar el producto sin imagen.

## Editar o eliminar un producto

1. En la tarjeta del producto, abrir **Opciones del producto** mediante el botón de tres puntos.
2. Seleccionar **Editar datos**, modificar nombre, categoría, marca, fecha o foto y pulsar **Guardar cambios**. El saldo se cambia desde **Consumir** o **Ajustar cantidad**.
3. Para borrar el registro, seleccionar **Eliminar producto** y confirmar **Eliminar** en el diálogo.

Guardar conserva el estado de la operación al girar el teléfono y evita enviar dos veces el mismo formulario mientras está pendiente.

## Consumo y revisión

**Consumir** descuenta una cantidad positiva del saldo vigente. Se pueden convertir kg/g/mg y L/ml, pero no masa en volumen. No se admiten saldos negativos ni consumos mayores a lo disponible. **Ajustar cantidad** corrige el saldo; una reposición se registra como otro producto/lote. **Revisar cantidades** permite confirmar productos pendientes de verificación.

Por ejemplo: si hay **1000 g** y se consumen **0.25 kg** —también se admite coma decimal—, quedan **750 g**. Para corregir el saldo se puede indicar una cantidad de cero hasta la inicial. La fecha se selecciona como **dd/MM/yyyy**; puede dejarse pendiente y comprobarse después.

## Alertas

Conceder notificaciones cuando Android las solicite. Los avisos de caducidad permiten indicar si aún se conserva el producto o archivarlo. Una respuesta atendida no vuelve a aparecer por girar el teléfono. Editar o eliminar un producto actualiza/cancela sus avisos. WorkManager puede retrasar recordatorios por batería y conectividad.

## Compras y desayuno

Agregar a compras desde un producto con bajo stock, manualmente o desde ingredientes faltantes de una receta. Se puede editar la lista y marcar compras. En Mi perfil → Inventario y recordatorios se configuran umbral de stock, intervalo de revisión y desayuno. Mi desayuno permite registrar explícitamente lo consumido.

Si un producto se agota o alcanza el umbral configurado, aparece para reponer. En el caso comprobado por el usuario, una bolsa de papitas ya consumida aparece en esa sección. **Agregar a compras** lo incorpora a la lista; marcarlo como comprado no aumenta el inventario automáticamente. Registrar la nueva compra con su cantidad y caducidad.

## Recetas

El catálogo local de 28 recetas distingue preparables, recetas con faltantes e ideas sin coincidencias. Excluye vencidos, archivados, agotados y categorías no alimentarias reconocidas. Prioriza ingredientes próximos a vencer y advierte fechas pendientes. Cada receta muestra pasos, compras faltantes y búsqueda de preparación en YouTube. No descuenta productos automáticamente al consultar una receta.

## Personalización y conservación de datos

El botón luna/sol cambia el tema y recuerda la elección. Mi perfil permite modificar nombre y foto personal. Productos y fotos de producto se guardan en Firestore; perfil fotográfico, compras y preferencias se conservan por cuenta en el dispositivo. El tema es una preferencia del dispositivo. Cerrar sesión conserva esos datos privados para la próxima entrada de la misma cuenta.

## Ayuda ante problemas frecuentes

| Situación | Qué hacer |
| --- | --- |
| No aparece un producto | Comprobar la cuenta abierta y si se archivó. Usar **Reintentar** si aparece un error de carga. |
| Aparecen datos guardados en el dispositivo | Conectarse para comprobar el inventario con el servidor y guardar consumos. |
| No llegan notificaciones | Comprobar el permiso y el canal de ExpiryAlert en los ajustes de Android. Revisar las preferencias de recordatorios de la app. |
| No se encuentra una foto | Revisar nombre/marca, elegir otra imagen del dispositivo o guardar el producto sin foto. |
| Una receta muestra ingredientes faltantes | Agregarlos a la lista de compras o consultar otra propuesta. Verificar también la cantidad para las porciones deseadas. |
