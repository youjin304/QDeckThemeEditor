# Éditeur de thème QDeck

[简体中文](../../README.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Deutsch](de.md) · [Español](es.md) · [Português (Brasil)](pt-BR.md) · [Italiano](it.md) · [Русский](ru.md) · [Türkçe](tr.md) · [Bahasa Indonesia](id.md) · [Tiếng Việt](vi.md) · [Polski](pl.md)

> Traduction automatique. Consultez l’original chinois.


Sélectionnez la langue de l'interface dans le coin supérieur droit. Veuillez utiliser QDeck 5.37 et supérieur pour la disposition, les commandes et les icônes d'état.

La version actuelle du code source est **Éditeur de thème 1.1.0**。[Typographie, icônes et émoticônes de statut v3](fr/docs/Theme-v3.md) · [Guide de création et de compatibilité de thèmes de calques](fr/docs/Theme-v2.md) · La version sur la page de téléchargement est soumise à la marque Release.

pour [QDeck](https://github.com/youjin304/QDeck) Créez des thèmes pour la version 5.36.9 et supérieure. L'éditeur fonctionne de manière autonome et prend en charge Windows x64. Les images ne sont colorées que localement.

[Télécharger l'éditeur](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeckThemeEditor.exe) · [Téléchargez six ensembles de modèles](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeck-Themes-v1.zip) · [Créer des didacticiels et des listes d'icônes](fr/docs/README.md) · [Version et somme de contrôle](https://github.com/youjin304/QDeckThemeEditor/releases/latest)

![Aperçu léger du thème Pine Forest](../preview.png)

## [Modèle de présentation de Noël d'Aiyin · v3](fr/templates/anon-christmas/README.md)

Téléchargez la version standard, la version respirante ou la version icône pure, puis importez-la pour découvrir la disposition des cartes, le remplacement des icônes de personnages, les expressions de statut et les points de contrôle des flocons de neige. Un éditeur et un programme principal prenant en charge la v3 sont requis. Les exemples sont des œuvres de fans non officielles et les illustrations des personnages ne s'appliquent pas à la licence de code source MIT du référentiel.

## Créez votre premier thème

1. Ouvrez QDeckThemeEditor.exe, cliquez sur « Choisir la couleur à partir de l'image » ou sélectionnez un préréglage.
2. Basculer entre l'aperçu clair et sombre. Vous pouvez modifier 19 couleurs de chaque mode, remplacer les icônes PNG dans 16 positions et définir des fenêtres contextuelles, des coins arrondis, des espacements, des titres et des animations de navigation.
3. Remplissez le nom du thème, cliquez sur "Exporter le thème" et enregistrez-le sous .theme.json. Une fois l'éditeur fermé, le fichier exporté peut être rouvert pour modification.
4. Sélectionnez le fichier dans "Paramètres → Thème et couleur → Importer le thème" dans QDeck. Lors du partage, envoyez simplement ce fichier.

## Choisissez un modèle

| [Modèle](../../templates) | Effet de navigation |
|---|---|
| mon sujet | Couleurs par défaut et icônes statiques |
| forêt de pins | Respirer |
| iris | flotter légèrement |
| Soirée Sakura, Baie, Caramel | statique |

Les formats de sujet v1 à v3 contiennent uniquement des données. Les effets dynamiques sont joués par QDeck et le thème ne peut pas charger de scripts ni accéder au matériel. Désactivez l'animation de l'interface QDeck pour mettre en pause.

## Exécuter à partir des sources

Sous Windows x64 et Python 3.13, exécutez la commande suivante à la racine du référentiel.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m unittest discover -s tests
python -m PyInstaller QDeckThemeEditor.spec
```

Le fichier exécutable est généré dans `dist/QDeckThemeEditor.exe`. Bienvenue pour partager des modèles via Pull Request. Veuillez joindre un aperçu peu profond et sombre, la version applicable et les instructions d'autorisation du matériel.

## licence

Code source du projet adopté [MIT](../../LICENSE). icône de test suivre [Licence Lucide](../../data/icons/lucide/LICENSE.txt)。[Description du composant tiers](fr/THIRD_PARTY.md)。
