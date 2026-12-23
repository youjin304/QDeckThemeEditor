# Editor de temas QDeck

[简体中文](../../README.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Deutsch](de.md) · [Français](fr.md) · [Español](es.md) · [Italiano](it.md) · [Русский](ru.md) · [Türkçe](tr.md) · [Bahasa Indonesia](id.md) · [Tiếng Việt](vi.md) · [Polski](pl.md)

> Tradução automática. Consulte o original em chinês.


Selecione o idioma da interface no canto superior direito. Use QDeck 5.37 e superior para layout, controles e ícones de status.

A versão atual do código-fonte é **Editor de Tema 1.1.0**。[Tipografia, ícones e emoticons de status v3](pt-BR/docs/Theme-v3.md) · [Guia de criação e compatibilidade de tema de camada](pt-BR/docs/Theme-v2.md) · A versão na página de download está sujeita à marca Release.

para [QDeck](https://github.com/youjin304/QDeck) Crie temas para a versão 5.36.9 e superior. O editor é executado de forma independente e oferece suporte ao Windows x64. As imagens são coloridas apenas localmente.

[Baixar editor](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeckThemeEditor.exe) · [Baixe seis conjuntos de modelos](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeck-Themes-v1.zip) · [Fazendo tutoriais e listas de ícones](pt-BR/docs/README.md) · [Versão e soma de verificação](https://github.com/youjin304/QDeckThemeEditor/releases/latest)

![Visualização clara do tema Pine Forest](../preview.png)

## [Modelo de apresentação de Natal de Aiyin · v3](pt-BR/templates/anon-christmas/README.md)

Baixe a versão padrão, versão respiratória ou versão de ícone puro e, em seguida, importe-a para experimentar o layout do cartão, substituição de ícone de personagem, expressões de status e pontos de controle de floco de neve. São necessários um editor e um programa principal que suporte v3. Os exemplos são obras de fãs não oficiais e a arte dos personagens não se aplica à licença de código-fonte do MIT do repositório.

## Faça seu primeiro tema

1. Abra QDeckThemeEditor.exe, clique em “Escolher cor da imagem” ou selecione uma predefinição.
2. Alternar visualização clara e escura. Você pode modificar 19 cores de cada modo, substituir ícones PNG em 16 posições e definir janelas pop-up, cantos arredondados, espaçamento, títulos e animações de navegação.
3. Preencha o nome do tema, clique em “Exportar tema” e salve-o como .theme.json. Depois que o editor for fechado, o arquivo exportado poderá ser reaberto para modificação.
4. Selecione o arquivo em “Configurações → Tema e Cor → Importar Tema” no QDeck. Ao compartilhar, basta enviar este arquivo.

## Escolha um modelo

| [Modelo](../../templates) | Efeito de navegação |
|---|---|
| meu tópico | Cores padrão e ícones estáticos |
| floresta de pinheiros | Respire |
| íris | flutuar levemente |
| Noite Sakura, Baía, Caramelo | estático |

Os formatos de tópico v1 a v3 contêm apenas dados. Os efeitos dinâmicos são reproduzidos pelo QDeck e o tema não pode carregar scripts ou acessar hardware. Desligue a animação da interface do QDeck para pausar.

## Executar da fonte

Usando Windows x64 e Python 3.13, execute o seguinte comando na raiz do repositório.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m unittest discover -s tests
python -m PyInstaller QDeckThemeEditor.spec
```

O arquivo executável é gerado em `dist/QDeckThemeEditor.exe`. Bem-vindo ao compartilhar modelos por meio de Pull Request. Anexe uma visualização superficial e escura, a versão aplicável e as instruções de autorização do material.

## licença

Código-fonte do projeto adotado [MIT](../../LICENSE). ícone de teste seguir [Licença Lucide](../../data/icons/lucide/LICENSE.txt)。[Descrição do componente de terceiros](pt-BR/THIRD_PARTY.md)。
