# Données

`Data.xlsx` (feuille `Feuil1`) : panel de 8 pays de l'UEMOA, 2005–2023, 152 lignes.

| Variable | Description | Source |
|---|---|---|
| `country` | Code pays (BEN, BFA, CIV, GNB, MLI, NER, SEN, TGO) | |
| `year` | Année (2005–2023) | |
| `health_exp` | Dépenses totales de santé par habitant, USD PPA constants | WDI (Banque mondiale) |
| `mmr` | Ratio de mortalité maternelle, décès pour 100 000 naissances vivantes (estimation modélisée) | WDI |
| `educ_fem` | Années moyennes de scolarisation des femmes de 25 ans et plus | Global Data Lab |

`educ_fem` est manquante pour le Togo (toutes années) et pour certaines années des six autres pays (Niger : 2013–2023). L'échantillon d'estimation compte donc 106 observations sur 7 pays.

> Vérifiez les conditions d'utilisation et de redistribution des données WDI et Global Data Lab avant de rendre le dépôt public. La licence MIT du dépôt ne couvre que le code.
