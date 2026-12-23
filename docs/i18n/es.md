# Editor de temas QDeck

[简体中文](../../README.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Deutsch](de.md) · [Français](fr.md) · [Português (Brasil)](pt-BR.md) · [Italiano](it.md) · [Русский](ru.md) · [Türkçe](tr.md) · [Bahasa Indonesia](id.md) · [Tiếng Việt](vi.md) · [Polski](pl.md)

> Traducción automática. Consulta el original chino.


Seleccione el idioma de la interfaz en la esquina superior derecha. Utilice QDeck 5.37 y superior para el diseño, los controles y los iconos de estado.

La versión actual del código fuente es **Editor de temas 1.1.0**。[Tipografía, iconos y emoticonos de estado v3](es/docs/Theme-v3.md) · [Guía de compatibilidad y creación de temas de capas](es/docs/Theme-v2.md) · La versión en la página de descarga está sujeta a la marca de lanzamiento.

para [QDeck](https://github.com/youjin304/QDeck) Cree temas para la versión 5.36.9 y superiores. El editor se ejecuta de forma independiente y es compatible con Windows x64. Las imágenes sólo están coloreadas localmente.

[Descargar editor](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeckThemeEditor.exe) · [Descargue seis conjuntos de plantillas](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeck-Themes-v1.zip) · [Hacer tutoriales y listas de iconos](es/docs/README.md) · [Versión y suma de comprobación](https://github.com/youjin304/QDeckThemeEditor/releases/latest)

![Vista previa ligera del tema Bosque de pinos](../preview.png)

## [Plantilla de presentación navideña de Aiyin · v3](es/templates/anon-christmas/README.md)

Descargue la versión estándar, la versión de respiración o la versión de íconos puros, y luego impórtela para experimentar el diseño de la tarjeta, el reemplazo de íconos de personajes, expresiones de estado y puntos de control de copos de nieve. Se requiere un editor y un programa principal que admita v3. Los ejemplos son trabajos no oficiales de fans y el arte de los personajes no se aplica a la licencia de código fuente del MIT del repositorio.

## Haz tu primer tema

1. Abra QDeckThemeEditor.exe, haga clic en "Seleccionar color de la imagen" o seleccione un ajuste preestablecido.
2. Alternar vista previa clara y oscura. Puede modificar 19 colores de cada modo, reemplazar íconos PNG en 16 posiciones y configurar ventanas emergentes, esquinas redondeadas, espaciado, títulos y animaciones de navegación.
3. Complete el nombre del tema, haga clic en "Exportar tema" y guárdelo como .theme.json. Una vez cerrado el editor, el archivo exportado se puede volver a abrir para modificarlo.
4. Seleccione el archivo en "Configuración → Tema y color → Importar tema" en QDeck. Al compartir, simplemente envíe este archivo.

## Elige una plantilla

| [Plantilla](../../templates) | Efecto de navegación |
|---|---|
| mi tema | Colores predeterminados e iconos estáticos |
| bosque de pinos | respirar |
| iris | flotar ligeramente |
| Tarde Sakura, Bahía, Caramelo | estático |

Los formatos de tema v1 a v3 contienen únicamente datos. QDeck reproduce efectos dinámicos y el tema no puede cargar scripts ni acceder al hardware. Desactive la animación de la interfaz QDeck para pausarla.

## Ejecutar desde la fuente

Con Windows x64 y Python 3.13, ejecute el siguiente comando en la raíz del repositorio.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m unittest discover -s tests
python -m PyInstaller QDeckThemeEditor.spec
```

El archivo ejecutable se genera en `dist/QDeckThemeEditor.exe`. Bienvenido a compartir plantillas a través de Pull Request. Adjunte una vista previa superficial y oscura, la versión aplicable y las instrucciones de autorización del material.

## licencia

Código fuente del proyecto adoptado [MIT](../../LICENSE). icono de prueba seguir [Licencia lucida](../../data/icons/lucide/LICENSE.txt)。[Descripción del componente de terceros](es/THIRD_PARTY.md)。
