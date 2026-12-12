# Rapport d'étude — version texte

**Mortalité maternelle, dépenses de santé et éducation des femmes dans l’UEMOA : analyse en données de panel, 2005–2023**

AZANWO Ibn Tasfaoud & SANOU Maré Michel — Rapport d’étude, Économétrie des données de panel, version révisée, décembre 2026.

## Résumé
Ce rapport estime l’effet des dépenses de santé par habitant et de l’éducation des femmes sur le ratio de mortalité maternelle (MMR) dans sept pays de l’UEMOA entre 2005 et 2023 (106 observations, panel non cylindré). Les tests conduisent à un modèle à effets fixes. L’inférence usuelle est invalidée par l’hétéroscédasticité et l’autocorrélation.

Avec des écarts-types clusterisés par pays, l’éducation des femmes est associée à une baisse de 107 décès pour 100 000 naissances par année de scolarisation supplémentaire, mais l’estimation est à la limite de la significativité (p ≈ 0,05 en cluster ; p ≈ 0,08 par bootstrap sauvage). Ce résultat disparaît avec les contrôles temporels (effets année : −37, p = 0,41 ; tendance : −54, p = 0,25) ou en différences premières. Les dépenses de santé ne sont significatives dans aucune spécification. Les résultats décrivent une corrélation tendancielle, pas un effet causal établi.

## Données et modèle
Le panel initial comporte 8 pays et 19 années (152 observations). L’éducation est entièrement manquante pour le Togo et partiellement pour plusieurs pays, notamment le Niger (2005–2012). L’échantillon d’estimation comporte 106 observations sur 7 pays.

Le modèle à effets individuels est :
`MMR_it = α_i + β log(Dépenses_it) + γ Éducation_it + ε_it`.

MMR : ratio pour 100 000 naissances vivantes (WDI). Dépenses : dépenses totales de santé par habitant en dollars PPA constants (WDI). Éducation : années moyennes de scolarisation des femmes de 25 ans et plus (Global Data Lab).

## Principaux résultats
- FE cluster : coefficient de l'éducation −107,16 ; écart-type 43,79 ; p = 0,050.
- Bootstrap sauvage Webb : p = 0,078 pour l'éducation et p = 0,846 pour les dépenses.
- FE + effets année : éducation −37,14 ; p = 0,414.
- FE + tendance linéaire commune : éducation −53,84 ; p = 0,253.
- FE + tendances propres aux pays : éducation −10,45 ; p = 0,716.
- Différences premières : éducation +5,29 ; p = 0,815.
- Dépenses de santé, modèle de référence : coefficient −9,30 ; p = 0,856.

## Diagnostics et limites
Les tests de Wald modifié et de Wooldridge signalent hétéroscédasticité et autocorrélation. Le test de Pesaran ne rejette pas l'indépendance transversale, mais sa puissance est limitée avec sept pays. Le bootstrap sauvage est utilisé en complément en raison du faible nombre de grappes. L'éducation est fortement corrélée au temps (0,89 à 1,00 selon le pays). Les MMR sont des estimations modélisées et lissées ; l'endogénéité, les variables omises variant dans le temps et la stationnarité ne sont pas résolues.

## Conclusion
L’éducation des femmes est négativement associée à la mortalité maternelle dans le modèle de référence, au seuil de 10 % en cluster et par bootstrap. Cette association disparaît lorsque l’évolution commune du temps est contrôlée. Les dépenses totales de santé ne présentent pas d’association statistiquement significative. Les données disponibles ne permettent pas d’établir un effet causal.

**Note de transparence :** les chiffres du rapport ont été calculés en Python avec les mêmes formules et corrections de petit échantillon que Stata ; il est recommandé d’exécuter le do-file et de comparer les sorties. Cette version Markdown est une transcription synthétique du rapport Word original, pas le fichier DOCX original.
