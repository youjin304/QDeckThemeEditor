# Editor de temas QDeck

[简体中文](../../../README.md) · [繁體中文](../../zh-TW/docs/README.md) · [English](../../en/docs/README.md) · [日本語](../../ja/docs/README.md) · [한국어](../../ko/docs/README.md) · [Deutsch](../../de/docs/README.md) · [Français](../../fr/docs/README.md) · [Português (Brasil)](../../pt-BR/docs/README.md) · [Italiano](../../it/docs/README.md) · [Русский](../../ru/docs/README.md) · [Türkçe](../../tr/docs/README.md) · [Bahasa Indonesia](../../id/docs/README.md) · [Tiếng Việt](../../vi/docs/README.md) · [Polski](../../pl/docs/README.md)

> Traducción automática. Consulta el original chino.

Formato de tema v1 para QDeck 5.36.9 y superior. El editor se ejecuta de forma independiente y se puede cerrar una vez finalizado.

![editor de temas](../../../preview.png)

## primera vez haciendo

1. Ejecute QDeckThemeEditor.exe y seleccione "Obtener color de la imagen" o haga clic en un conjunto de ajustes preestablecidos. Disponible en PNG, JPG, BMP, hasta 32 millones de píxeles. La imagen solo se colorea localmente y la imagen original no se escribirá en el tema.
2. Alternar vista previa clara y oscura. Al seleccionar el color principal se regenerarán dos conjuntos de combinación de colores. Se recomienda decidir primero el color principal y luego ajustar los colores por separado. Ambos modos se actualizan juntos cuando ajustas el espaciado, los títulos, las esquinas redondeadas y los efectos dinámicos.
3. "Icono y ventana emergente" puede reemplazar un solo PNG y ajustar el fondo, el borde y las esquinas redondeadas de la ventana emergente. "Listo" regresa al editor. Al restablecer se borrarán todas las sustituciones en el borrador. Exporte primero la versión que desea conservar.
4. Después de cambiar el nombre, haga clic en "Exportar tema" y guárdelo como .theme.json. Abra en Configuración de QDeck → Tema y combinación de colores → Importar tema. El archivo se puede volver a importar en el editor en el futuro para continuar con las modificaciones. Exporte antes de cerrar el editor; el borrador no se guardará automáticamente.
5. Haga clic en el interruptor de claro a oscuro en la parte superior de QDeck para ver dos versiones del mismo trabajo. Seleccione el color claro incorporado, el color oscuro o siga el sistema para salir del tema. Si aparece un mensaje de reemplazo del mismo nombre o de bajo contraste durante la importación, verifique primero la vista previa.

## Ejemplos y compartir

"Mi tema" es la plantilla básica. "Pine Forest" usa respiración, "Iris" usa luz flotante y el resto son estáticos de forma predeterminada. Al publicar su trabajo, se recomienda adjuntar dos capturas de pantalla, superficial y oscura, versiones aplicables, descripción del efecto dinámico, autor, fuente del material y licencia. Comparta únicamente íconos para los que tenga permiso de usar. Los usuarios solo necesitan el archivo JSON del tema.

## Haciendo interfaz v1

El límite de archivos UTF-8 JSON es 256 KiB. Los campos obligatorios son versión (entero 1), nombre (de 1 a 24 caracteres imprimibles), claro, oscuro, estilo e íconos. No se cargarán campos o scripts desconocidos. Se puede utilizar directamente[Plantilla básica](../../../../templates/我的主题.theme.json)。

Los números 0, 1 y 2 de esquinas, densidad, tipo y estilo emergente corresponden a los tres engranajes de pequeño a grande. Motion usa 0 para representar estática, 1 para representar la respiración del ícono de navegación seleccionado y 2 para representar la luz flotante. La animación se actualiza cada 50 milisegundos, un ciclo de aproximadamente 3,2 segundos. La animación se detendrá al retraer la bandeja o cerrar la interfaz. El tema no admite guiones, videos ni referencias de recursos externos.

Claro y oscuro contienen cada uno los siguientes colores en el formato #RRGGBB. Las ventanas emergentes se refieren a las ventanas emergentes y barras de mensajes autodibujadas de QDeck. Las ventanas del sistema Windows son administradas por el sistema.

| campo | Propósito |
|---|---|
| popup_bg | Fondo emergente |
| popup_line | Borde de ventana emergente |
| bg | Página |
| card | tarjeta |
| soft | controlar |
| line | divisor |
| text | Texto |
| muted | Texto auxiliar |
| accent | color de acento |
| on_accent | texto del botón |
| selection | Seleccionar fondo |
| warning | advertencia |
| cpu | curva de CPU |
| gpu | GPU y memoria de vídeo |
| ram | memoria fisica |
| pagefile | memoria virtual |
| ram_track | Ranura inferior de memoria |
| pagefile_track | canal virtual |
| gpu_track | Ranura inferior de memoria |

## Icono de botón opcional

Los iconos pueden ser un objeto vacío. Cada uno de los siguientes elementos se puede reemplazar de forma independiente. Los iconos no especificados utilizan el estilo predeterminado. Se recomienda utilizar un PNG cuadrado con fondo transparente y un ancho y alto máximo de 4096 píxeles. El icono se escala, se centra y se exporta como una cadena Base64 de 48 × 48, línea por línea, de píxeles sin procesar RGBA8888. Íconos compartidos claros y oscuros; se recomienda verificar la visibilidad en ambos fondos.

| campo | ubicación |
|---|---|
| layout-dashboard | Descripción general |
| fan | ventilador |
| keyboard | periféricos |
| chart-no-axes-combined | historia |
| settings | ajustes |
| circle-question-mark | Descripción |
| search | Buscar |
| sun | cambiar a color claro |
| moon | cambiar a oscuro |
| fullscreen | pantalla completa |
| compact | pequeña ventana |
| model | Detalles del dispositivo |
| ec | Diagnóstico CE |
| disclosure | Solución de ventilador |
| touchpad | panel táctil |
| camera | cámara |

## Construcción independiente

Usando Python 3.13, PySide6 y PyInstaller 6 en Windows x64. Ejecute el siguiente comando.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m PyInstaller QDeckThemeEditor.spec
```

El dist/QDeckThemeEditor.exe generado se puede ejecutar de forma independiente. El código fuente tiene la licencia MIT adjunta. Tenga también en cuenta las licencias de Qt, PySide6 y otros componentes de terceros al distribuir el producto terminado.
