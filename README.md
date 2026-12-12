# Mortalité maternelle, dépenses de santé et éducation des femmes dans l'UEMOA (2005–2023)

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776ab)](https://www.python.org/)
[![Stata](https://img.shields.io/badge/Stata-19-1f4e79)](https://www.stata.com/)
[![Licence](https://img.shields.io/badge/Code-MIT-green)](LICENSE)

## Présentation

Ce projet étudie les relations entre les dépenses de santé par habitant, l'éducation des femmes et le ratio de mortalité maternelle dans les pays de l'Union économique et monétaire ouest-africaine (UEMOA), sur la période 2005–2023.

**Auteurs :** AZANWO Ibn Tasfaoud et SANOU Maré Michel.

La base initiale couvre 8 pays et 152 observations. En raison de valeurs manquantes pour l'éducation des femmes, l'échantillon d'estimation comprend 7 pays et 106 observations.

## Question de recherche

Dans quelle mesure les dépenses de santé par habitant et le niveau d'éducation des femmes sont-ils associés à l'évolution du ratio de mortalité maternelle dans les pays de l'UEMOA ?

## Données et variables

| Variable | Description | Source indiquée |
|---|---|---|
| `country` | Code du pays | Identification du panel |
| `year` | Année | Identification temporelle |
| `health_exp` | Dépenses totales de santé par habitant, USD PPA constants | Banque mondiale – WDI |
| `mmr` | Ratio de mortalité maternelle pour 100 000 naissances vivantes | Banque mondiale – WDI |
| `educ_fem` | Années moyennes de scolarisation des femmes de 25 ans et plus | Global Data Lab |

La base du panel est publiée dans `data/Data.csv` (152 observations). `educ_fem` comporte des valeurs manquantes, notamment pour le Togo et pour le Niger sur 2013–2023. Les conditions de redistribution des données tierces doivent être vérifiées avant leur diffusion. La licence MIT couvre le code, pas automatiquement les données.

## Modèle économétrique

La spécification de référence est un modèle de panel à effets fixes individuels :

\[
MMR_{it}=\alpha_i+\beta_1\ln(HealthExp_{it})+\beta_2EducFem_{it}+\varepsilon_{it}
\]

Les analyses incluent différentes spécifications de panel et des tests de robustesse.

## Résultats principaux rapportés

| Spécification | Coefficient de l'éducation | p-value |
|---|---:|---:|
| Effets fixes, erreurs-types clusterisées | −107,2 | 0,050 |
| Bootstrap sauvage (Webb) | −107,2 | 0,078 |
| Effets fixes + effets année | −37,1 | 0,414 |
| Effets fixes + tendance commune | −53,8 | 0,253 |
| Effets fixes + tendances par pays | −10,5 | 0,716 |
| Différences premières | +5,3 | 0,815 |

Les dépenses de santé ne sont pas statistiquement significatives dans la spécification de référence (p ≈ 0,86). L'association négative entre éducation et mortalité maternelle n'est pas robuste aux contrôles temporels et ne permet pas de conclure à un effet causal.

## Structure prévue

```text
.
├── data/          # Données et documentation
├── stata/         # Scripts Stata
├── python/        # Scripts Python
├── results/       # Résultats numériques (results.json) et documentation
├── docs/          # Synthèses documentaires
├── portfolio/     # Portfolio web
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Ressources publiées\n\n- [Données du panel (CSV)](data/Data.csv)\n- [Résultats numériques (JSON)](results/results.json)\n- [Synthèse des résultats](results/README.md)\n- [Portfolio web](portfolio/index.html)\n- [Rapport — synthèse Markdown](docs/Rapport_mortalite_maternelle_UEMOA_resume.md)\n- [Notice du mémoire](docs/Memoire_mortalite_maternelle_UEMOA_notice.md)\n\nLes fichiers Word originaux et certaines figures raster n'ont pas encore été transférés. Les synthèses Markdown ne remplacent pas les documents Word complets.\n\n## Reproduction

Cloner le dépôt :

```bash
git clone https://github.com/iazanwo-ops/panel-uemoa-mortalite-maternelle.git
cd panel-uemoa-mortalite-maternelle
```

Installer les dépendances Python :

```bash
python -m venv .venv
# Windows : .venv\Scripts\activate
# macOS/Linux : source .venv/bin/activate
pip install -r requirements.txt
python python/replication.py
```

Avec Stata 19, depuis la racine du dépôt :

```stata
do stata/panel_uemoa.do
```

## Limites

- L'échantillon d'estimation ne comprend que 7 pays.
- La couverture de l'éducation des femmes est incomplète.
- Les résultats sont sensibles aux contrôles temporels.
- Les estimations décrivent des associations et ne démontrent pas à elles seules une causalité.

Les résultats numériques doivent être vérifiés en réexécutant les scripts.

## Licence et citation

Le code est distribué sous licence MIT (voir [LICENSE](LICENSE)), sous réserve des droits applicables aux données et documents tiers.

AZANWO Ibn Tasfaoud et SANOU Maré Michel, *Mortalité maternelle, dépenses de santé et éducation des femmes dans l'UEMOA (2005–2023)*, dépôt de recherche et de réplication.
