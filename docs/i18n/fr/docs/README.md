# Éditeur de thème QDeck

[简体中文](../../../README.md) · [繁體中文](../../zh-TW/docs/README.md) · [English](../../en/docs/README.md) · [日本語](../../ja/docs/README.md) · [한국어](../../ko/docs/README.md) · [Deutsch](../../de/docs/README.md) · [Español](../../es/docs/README.md) · [Português (Brasil)](../../pt-BR/docs/README.md) · [Italiano](../../it/docs/README.md) · [Русский](../../ru/docs/README.md) · [Türkçe](../../tr/docs/README.md) · [Bahasa Indonesia](../../id/docs/README.md) · [Tiếng Việt](../../vi/docs/README.md) · [Polski](../../pl/docs/README.md)

> Traduction automatique. Consultez l’original chinois.

Format de thème v1 pour QDeck 5.36.9 et supérieur. L'éditeur s'exécute indépendamment et peut être fermé une fois terminé.

![éditeur de thème](../../../preview.png)

## Faire pour la première fois

1. Exécutez QDeckThemeEditor.exe et sélectionnez « Obtenir la couleur à partir de l'image » ou cliquez sur un ensemble de préréglages. Disponible en PNG, JPG, BMP, jusqu'à 32 millions de pixels. L'image n'est colorée que localement et l'image originale ne sera pas écrite dans le thème.
2. Basculer entre l'aperçu clair et sombre. La sélection de la couleur principale régénérera deux ensembles de correspondances de couleurs. Il est recommandé de décider d'abord de la couleur principale, puis d'ajuster les couleurs séparément. Les deux modes se mettent à jour ensemble lorsque vous ajustez l'espacement, les titres, les coins arrondis et les effets dynamiques.
3. "Icône et fenêtre contextuelle" peut remplacer un seul fichier PNG et ajuster l'arrière-plan, la bordure et les coins arrondis de la fenêtre contextuelle. "Terminé" revient à l'éditeur. La réinitialisation effacera toutes les substitutions dans le brouillon, veuillez d'abord exporter la version que vous souhaitez conserver.
4. Après avoir modifié le nom, cliquez sur « Exporter le thème » et enregistrez-le sous .theme.json. Ouvrez dans les paramètres de QDeck → Thème et correspondance des couleurs → Importer le thème. Le fichier pourra être réimporté dans l'éditeur ultérieurement pour poursuivre les modifications. Veuillez exporter avant de fermer l'éditeur, le brouillon ne sera pas automatiquement enregistré.
5. Cliquez sur le commutateur clair à foncé en haut de QDeck pour afficher deux versions de la même œuvre. Sélectionnez la couleur claire intégrée, la couleur sombre ou suivez le système pour quitter le thème. Si une invite de remplacement du même nom ou à faible contraste apparaît lors de l'importation, veuillez d'abord vérifier l'aperçu.

## Exemples et partage

"Mon thème" est le modèle de base. "Pine Forest" utilise la respiration, "Iris" utilise la lumière flottante et le reste est statique par défaut. Lors de la publication de votre travail, il est recommandé de joindre deux captures d'écran, peu profondes et sombres, les versions applicables, la description de l'effet dynamique, l'auteur, la source matérielle et la licence. Veuillez partager uniquement les icônes que vous êtes autorisé à utiliser. Les utilisateurs n'ont besoin que du fichier JSON du thème.

## Création de l'interface v1

La limite des fichiers JSON UTF-8 est de 256 Ko. Les champs obligatoires sont la version (entier 1), le nom (1 à 24 caractères imprimables), clair, sombre, style et icônes. Les champs ou scripts inconnus ne seront pas chargés. Peut être utilisé directement[Modèle de base](../../../../templates/我的主题.theme.json)。

Les nombres 0, 1 et 2 des coins, de la densité, du type et du style contextuel correspondent aux trois engrenages du petit au grand. Motion utilise 0 pour représenter le statique, 1 pour représenter la respiration de l'icône de navigation sélectionnée et 2 pour représenter la lumière flottante. L'animation est mise à jour toutes les 50 millisecondes, soit un cycle d'environ 3,2 secondes. L'animation sera mise en pause lors de la rétraction du plateau ou de la fermeture de l'interface. Le thème ne prend pas en charge les scripts, les vidéos et les références de ressources externes.

Le clair et le foncé contiennent chacun les couleurs ci-dessous au format #RRGGBB. Les fenêtres contextuelles font référence aux fenêtres contextuelles et aux barres d'invite automatiquement dessinées par QDeck. Les fenêtres du système Windows sont gérées par le système.

| Champ | Objectif |
|---|---|
| popup_bg | Fond contextuel |
| popup_line | Bordure de la fenêtre pop-up |
| bg | Pages |
| card | carte |
| soft | Contrôle |
| line | diviseur |
| text | Texte |
| muted | Texte auxiliaire |
| accent | couleur d'accent |
| on_accent | texte du bouton |
| selection | Sélectionnez l'arrière-plan |
| warning | avertissement |
| cpu | Courbe du processeur |
| gpu | GPU et mémoire vidéo |
| ram | mémoire physique |
| pagefile | mémoire virtuelle |
| ram_track | Emplacement inférieur de la mémoire |
| pagefile_track | creux virtuel |
| gpu_track | Emplacement inférieur de la mémoire |

## Icône de bouton facultatif

les icônes peuvent être un objet vide. Chacun des éléments suivants peut être remplacé indépendamment. Les icônes non spécifiées utilisent le style par défaut. Il est recommandé d'utiliser un PNG carré avec un fond transparent et une largeur et une hauteur maximales de 4096 pixels. L'icône est mise à l'échelle, centrée et exportée sous forme de chaîne Base64 48 × 48, ligne par ligne, de pixels bruts RGBA8888. Icônes partagées claires et sombres, il est recommandé de vérifier la visibilité sur les deux fonds.

| Champ | emplacement |
|---|---|
| layout-dashboard | Aperçu |
| fan | ventilateur |
| keyboard | périphériques |
| chart-no-axes-combined | histoire |
| settings | paramètres |
| circle-question-mark | Descriptif |
| search | Rechercher |
| sun | passer à la couleur de la lumière |
| moon | passer au noir |
| fullscreen | plein écran |
| compact | petite fenêtre |
| model | Détails de l'appareil |
| ec | Diagnostic CE |
| disclosure | Solution de ventilateur |
| touchpad | pavé tactile |
| camera | caméra |

## Construction autonome

Utilisation de Python 3.13, PySide6 et PyInstaller 6 sur Windows x64. Exécutez la commande suivante.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m PyInstaller QDeckThemeEditor.spec
```

Le dist/QDeckThemeEditor.exe généré peut être exécuté indépendamment. Le code source est sous licence MIT qui l'accompagne. Veuillez également connaître les licences pour Qt, PySide6 et autres composants tiers lors de la distribution du produit fini.
