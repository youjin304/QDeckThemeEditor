# Editor de temas QDeck

[简体中文](../../../README.md) · [繁體中文](../../zh-TW/docs/README.md) · [English](../../en/docs/README.md) · [日本語](../../ja/docs/README.md) · [한국어](../../ko/docs/README.md) · [Deutsch](../../de/docs/README.md) · [Français](../../fr/docs/README.md) · [Español](../../es/docs/README.md) · [Italiano](../../it/docs/README.md) · [Русский](../../ru/docs/README.md) · [Türkçe](../../tr/docs/README.md) · [Bahasa Indonesia](../../id/docs/README.md) · [Tiếng Việt](../../vi/docs/README.md) · [Polski](../../pl/docs/README.md)

> Tradução automática. Consulte o original em chinês.

Formato de tema v1 para QDeck 5.36.9 e superior. O editor é executado de forma independente e pode ser fechado após a conclusão.

![editor de tema](../../../preview.png)

## Primeira vez fazendo

1. Execute QDeckThemeEditor.exe e selecione "Obter cor da imagem" ou clique em um conjunto de predefinições. Disponível em PNG, JPG, BMP, até 32 milhões de pixels. A imagem é colorida apenas localmente e a imagem original não será gravada no tema.
2. Alternar visualização clara e escura. Selecionar a cor principal irá regenerar dois conjuntos de correspondência de cores. Recomenda-se decidir primeiro a cor principal e depois ajustar as cores separadamente. Ambos os modos são atualizados juntos quando você ajusta espaçamento, títulos, cantos arredondados e efeitos dinâmicos.
3. "Ícone e janela pop-up" pode substituir um único PNG e ajustar o plano de fundo, a borda e os cantos arredondados da janela pop-up. "Concluído" retorna ao editor. A redefinição limpará todas as substituições no rascunho. Exporte primeiro a versão que deseja manter.
4. Após alterar o nome, clique em “Exportar tema” e salve-o como .theme.json. Abra em Configurações do QDeck → Tema e correspondência de cores → Importar tema. O arquivo pode ser reimportado no editor no futuro para continuar as modificações. Exporte antes de fechar o editor, o rascunho não será salvo automaticamente.
5. Clique no botão claro para escuro na parte superior do QDeck para visualizar duas versões do mesmo trabalho. Selecione a cor clara integrada, a cor escura ou siga o sistema para sair do tema. Se uma substituição com o mesmo nome ou um prompt de baixo contraste aparecer durante a importação, verifique primeiro a visualização.

## Exemplos e compartilhamento

"Meu tema" é o modelo básico. "Pine Forest" usa respiração, "Iris" usa luz flutuante e o resto é estático por padrão. Ao publicar seu trabalho, recomenda-se anexar duas capturas de tela, rasa e escura, versões aplicáveis, descrição do efeito dinâmico, autor, fonte do material e licença. Compartilhe apenas ícones que você tem permissão para usar. Os usuários só precisam do arquivo JSON do tema.

## Fazendo interface v1

O limite de arquivo JSON UTF-8 é de 256 KiB. Os campos obrigatórios são versão (número inteiro 1), nome (1 a 24 caracteres imprimíveis), claro, escuro, estilo e ícones. Campos ou scripts desconhecidos não serão carregados. Pode ser usado diretamente[Modelo básico](../../../../templates/我的主题.theme.json)。

Os números 0, 1 e 2 de cantos, densidade, tipo e estilo pop-up correspondem às três marchas, de pequena a grande. O movimento usa 0 para representar estática, 1 para representar a respiração do ícone de navegação selecionado e 2 para representar a luz flutuante. A animação é atualizada a cada 50 milissegundos, um ciclo de aproximadamente 3,2 segundos. A animação será pausada ao retrair a bandeja ou fechar a interface. O tema não oferece suporte a scripts, vídeos e referências de recursos externos.

Claro e escuro contêm as cores abaixo no formato #RRGGBB. As janelas pop-up referem-se às janelas pop-up desenhadas automaticamente e às barras de prompt do QDeck. As janelas do sistema Windows são gerenciadas pelo sistema.

| Campo | Objetivo |
|---|---|
| popup_bg | Fundo pop-up |
| popup_line | Borda da janela pop-up |
| bg | Página |
| card | cartão |
| soft | Controle |
| line | divisor |
| text | Texto |
| muted | Texto auxiliar |
| accent | cor de destaque |
| on_accent | texto do botão |
| selection | Selecione o plano de fundo |
| warning | aviso |
| cpu | Curva da CPU |
| gpu | GPU e memória de vídeo |
| ram | memória física |
| pagefile | memória virtual |
| ram_track | Slot inferior de memória |
| pagefile_track | cocho virtual |
| gpu_track | Slot inferior de memória |

## Ícone de botão opcional

os ícones podem ser um objeto vazio. Cada um dos seguintes itens pode ser substituído de forma independente. Ícones não especificados usam o estilo padrão. Recomenda-se usar um PNG quadrado com fundo transparente e largura e altura máximas de 4096 pixels. O ícone é dimensionado, centralizado e exportado como uma sequência Base64 linha por linha de 48 × 48 de pixels brutos RGBA8888. Ícones compartilhados claros e escuros, recomenda-se verificar a visibilidade em ambos os fundos.

| Campo | localização |
|---|---|
| layout-dashboard | Visão geral |
| fan | fã |
| keyboard | periféricos |
| chart-no-axes-combined | história |
| settings | configurações |
| circle-question-mark | Descrição |
| search | Pesquisar |
| sun | mudar para cor clara |
| moon | mudar para escuro |
| fullscreen | tela cheia |
| compact | pequena janela |
| model | Detalhes do dispositivo |
| ec | Diagnóstico CE |
| disclosure | Solução de ventilador |
| touchpad | touchpad |
| camera | câmera |

## Construção autônoma

Usando Python 3.13, PySide6 e PyInstaller 6 no Windows x64. Execute o seguinte comando.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m PyInstaller QDeckThemeEditor.spec
```

O dist/QDeckThemeEditor.exe gerado pode ser executado de forma independente. O código-fonte está licenciado sob a licença MIT que o acompanha. Esteja ciente também das licenças para Qt, PySide6 e outros componentes de terceiros ao distribuir o produto final.
