# Résultats économétriques

Les chiffres ci-dessous sont issus du rapport d'étude et du fichier de résultats du projet.

| Spécification | Coefficient de l'éducation | p-value |
|---|---:|---:|
| Effets fixes, erreurs-types clusterisées par pays | −107,16 | 0,050 |
| Bootstrap sauvage clusterisé (Webb) | −107,16 | 0,078 |
| Effets fixes + effets année | −37,14 | 0,414 |
| Effets fixes + tendance linéaire commune | −53,84 | 0,253 |
| Effets fixes + trois sous-périodes | −66,06 | 0,116 |
| Effets fixes + tendances linéaires par pays | −10,45 | 0,716 |
| Différences premières | +5,29 | 0,815 |

Les dépenses de santé ne sont pas statistiquement significatives dans la spécification de référence (coefficient −9,30 ; p = 0,856).

## Interprétation

Le coefficient négatif de l'éducation est à la limite de la significativité dans le modèle de référence. Il devient non significatif dès que l'on contrôle les évolutions temporelles communes ou propres aux pays, et en différences premières. L'éducation des femmes évolue fortement avec le temps dans chaque pays : la relation en niveaux peut donc refléter une tendance commune. Les estimations ne permettent pas d'établir un effet causal.

## Échantillon et limites

- Panel initial : 8 pays, 152 observations.
- Échantillon d'estimation : 7 pays, 106 observations.
- L'éducation des femmes est manquante pour le Togo et incomplète pour plusieurs pays, dont le Niger.
- Le faible nombre de grappes (7 pays) limite la précision des méthodes d'inférence.

Voir le [rapport d'étude](../docs/Rapport_mortalite_maternelle_UEMOA.docx) et le [mémoire](../docs/Memoire_mortalite_maternelle_UEMOA.docx) lorsqu'ils seront présents dans le dépôt.
