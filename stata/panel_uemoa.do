*==============================================================================
* Panel UEMOA : mortalité maternelle, dépenses de santé, éducation des femmes
* Auteurs : AZANWO Ibn Tasfaoud & SANOU Maré Michel      (version corrigée)
* Prérequis : data/Data.xlsx (feuille Feuil1 : country year health_exp mmr educ_fem)
* Version Stata : 19
*
* Modèle : mmr_it = alpha_i + beta*log(health_exp_it) + gamma*educ_fem_it + eps_it
*
* Principales corrections par rapport à la version précédente :
*   1. Ajout de l'importation des données (absente) et de contrôles d'intégrité
*   2. Installation automatique des commandes externes (xtscc, xttest3, xtserial, boottest)
*   3. encode (étiquettes pays) au lieu de egen group ; drapeau d'échantillon "touse"
*   4. Statistiques descriptives sur l'échantillon d'estimation (106 obs.) ET complet
*   5. Suppression des estimations/diagnostics dupliqués ; un seul bloc ordonné
*   6. Hausman robuste (Mundlak) en plus du Hausman classique (non valide si hétéro.)
*   7. Inférence fiable avec 7 clusters : bootstrap sauvage (Webb) via boottest
*   8. Robustesse : tendance commune, périodes, tendances par pays, log(MMR),
*      différences premières, "leave-one-country-out"
*==============================================================================
version 19
clear all
set more off

* --- Dossier de travail et dossier de sortie -----------------------------------
* Exécuter ce fichier depuis la racine du dépôt (cd chemin/vers/panel-uemoa-mortalite-maternelle)
capture mkdir "sorties"
capture log close
log using "sorties/journal_panel_UEMOA.log", replace text

* --- Commandes externes --------------------------------------------------------
foreach p in xtscc xttest3 xtserial boottest estout {
    capture which `p'
    if _rc ssc install `p', replace
}

*==============================================================================
* 1. IMPORTATION, CONTRÔLES ET VARIABLES
*==============================================================================
import excel "data/Data.xlsx", sheet("Feuil1") firstrow clear

isid country year                       // pas de doublon pays-année
assert _N == 152                        // 8 pays x 19 années (2005-2023)
assert health_exp > 0 & !missing(health_exp)
assert !missing(mmr)

gen log_health_exp = ln(health_exp)
label variable mmr            "Ratio de mortalité maternelle (/100 000 naissances vivantes)"
label variable health_exp     "Dépenses de santé par habitant (USD PPA constants)"
label variable log_health_exp "Log des dépenses de santé par habitant (PPA)"
label variable educ_fem       "Années moyennes de scolarisation, femmes 25+"

* Identifiant numérique AVEC étiquettes (BEN=1 BFA=2 CIV=3 GNB=4 MLI=5 NER=6 SEN=7 TGO=8)
encode country, gen(country_id)

* Échantillon d'estimation (TGO : éducation entièrement manquante => 7 pays, 106 obs.)
gen byte touse = !missing(mmr, log_health_exp, educ_fem)
label variable touse "1 = observation utilisée dans les estimations"
tab country touse
tab country if !missing(educ_fem), sum(year)

*==============================================================================
* 2. DÉCLARATION DU PANEL ET STATISTIQUES DESCRIPTIVES
*==============================================================================
xtset country_id year
xtsum mmr health_exp log_health_exp educ_fem
xtsum mmr health_exp log_health_exp educ_fem if touse
tabstat mmr health_exp educ_fem if touse, by(country) stat(n mean sd min max)

* Corrélation intra-pays avec le temps
levelsof country_id if touse, local(ids0)
foreach i of local ids0 {
    quietly correlate educ_fem year if country_id == `i' & touse
    local lab0 : label (country_id) `i'
    display "corr(educ_fem, année) " "`lab0'" " = " %5.2f r(rho)
}

*==============================================================================
* 3. CHOIX DE SPÉCIFICATION : MCO empilés vs FE vs RE
*==============================================================================
xtreg mmr log_health_exp educ_fem, fe
estimates store fe_std
xtreg mmr log_health_exp educ_fem, re
estimates store re_std
xttest0
hausman fe_std re_std
hausman fe_std re_std, sigmamore

* Hausman robuste (Mundlak)
foreach v in log_health_exp educ_fem {
    egen m_`v' = mean(`v') if touse, by(country_id)
}
regress mmr log_health_exp educ_fem m_log_health_exp m_educ_fem if touse, vce(cluster country_id)
test m_log_health_exp m_educ_fem

*==============================================================================
* 4. MODÈLE RETENU : EFFETS FIXES + DIAGNOSTICS
*==============================================================================
xtreg mmr log_health_exp educ_fem, fe
gen byte esample = e(sample)
assert esample == touse
xttest3
xtserial mmr log_health_exp educ_fem
xtcsd, pesaran abs

*==============================================================================
* 5. INFÉRENCE ROBUSTE
*==============================================================================
xtreg mmr log_health_exp educ_fem, fe vce(cluster country_id)
estimates store FE_cluster
boottest educ_fem, cluster(country_id) weighttype(webb) reps(9999) seed(20261211) nograph
boottest log_health_exp, cluster(country_id) weighttype(webb) reps(9999) seed(20261211) nograph
xtscc mmr log_health_exp educ_fem, fe lag(2)
estimates store FE_DK

*==============================================================================
* 6. ROBUSTESSE
*==============================================================================
xtreg mmr log_health_exp educ_fem i.year, fe vce(cluster country_id)
estimates store FE_year
boottest educ_fem, cluster(country_id) weighttype(webb) reps(9999) seed(20261211) nograph
quietly xtreg mmr log_health_exp educ_fem i.year, fe
testparm i.year

gen trend = year - 2005
xtreg mmr log_health_exp educ_fem trend, fe vce(cluster country_id)
estimates store FE_trend

gen period = 1 + (year > 2010) + (year > 2016)
xtreg mmr log_health_exp educ_fem i.period, fe vce(cluster country_id)
estimates store FE_period

xtreg mmr log_health_exp educ_fem i.country_id#c.trend, fe vce(cluster country_id)
estimates store FE_ctrend

gen log_mmr = ln(mmr)
xtreg log_mmr log_health_exp educ_fem, fe vce(cluster country_id)
estimates store FE_logmmr
xtreg log_mmr log_health_exp educ_fem trend, fe vce(cluster country_id)

regress D.mmr D.log_health_exp D.educ_fem, vce(cluster country_id)
estimates store FD

display _n "Pays exclu | b(educ) | se | p (t à G-2 d.d.l.)"
levelsof country_id if touse, local(ids)
foreach i of local ids {
    quietly xtreg mmr log_health_exp educ_fem if country_id != `i', fe vce(cluster country_id)
    local lab : label (country_id) `i'
    display "`lab'" _col(12) %8.2f _b[educ_fem] _col(24) %8.2f _se[educ_fem] ///
            _col(36) %6.3f 2*ttail(e(df_r), abs(_b[educ_fem]/_se[educ_fem]))
}

*==============================================================================
* 7. EXPORT DU TABLEAU DE RÉSULTATS
*==============================================================================
esttab re_std fe_std FE_cluster FE_DK FE_year FE_trend using "sorties/tableau_resultats.csv", ///
    replace b(2) se(2) star(* 0.10 ** 0.05 *** 0.01) ///
    keep(log_health_exp educ_fem trend _cons) ///
    mtitles("RE" "FE" "FE cluster" "FE DK" "FE+année" "FE+tendance") ///
    scalars("N Obs." "r2 R2 (intra)")
log close
