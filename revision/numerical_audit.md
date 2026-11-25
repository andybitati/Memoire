# Audit numérique des protocoles — T-11a (extraction)

**Auteur :** Claude (reprise après l'arrêt de Codex), 2026-11-25. **Aucune modification du mémoire dans cette tâche.**
**Méthode :** lecture seule des artefacts par `revision/scripts/extract_protocol_params.py`. La sortie brute est dans `revision/protocol_params_raw.txt`. Les campagnes de mécanismes sont complétées à partir du registre `revision_reports/chantier_20261105/PROTOCOLES_PREENREGISTRES.md` (section « Écarts », qui consigne chaque exécution). « Source non retrouvée » signifie que la valeur n'apparaît dans aucun artefact consulté ; elle n'est pas remplacée.

Légende des statuts : **V** = vérifiée dans l'artefact cité ; **M** = présente seulement dans le manuscrit ; **NR** = source non retrouvée.

## 1. Protocoles de détection

| Champ | CICIDS2017 aléatoire | CICIDS2017 temporel | CICIDS2017 holdout par scénario (CSV d'origine) | CICIDS2017 corrigé (WTMC 2021) | HDFS (test complet) | BGL (protocole principal) | CSE-CIC-IDS2018 (15 → 16 févr.) |
|---|---|---|---|---|---|---|---|
| Jeu et version | CSV `MachineLearningCVE` (CIC) | Idem | Idem, 8 fichiers (SHA-256 dans `run_metadata.json`) **V** | `CICIDS2017-WTMC2021/csv`, 5 fichiers journaliers **V** ; 2 100 814 flux **M** | `HDFS_1/HDFS.log` (SHA-256 `07830961…`) + `anomaly_label.csv` **V** | `bgl_feature_bundle.npz` (SHA-256 `5a0758c5…`) **V** | Fichiers du 15 et du 16 février (SHA-256 `fa2947a8…` pour le 15) **V** |
| Unité | Flux | Flux | Flux | Flux | Bloc (`block_id`) **V** | Événement / template **V** | Flux |
| Effectifs train / val / test | **NR** (n = 5 graines seulement, `cicids_protocol_comparison.csv`) | Train 20 000, test 20 000 par graine **V** (pools de 50 000 par classe, puis 10 000 par classe) | Plafonds : 8 000 par classe à l'entraînement, 4 000 par classe au test **V** (`train_per_class`, `test_per_class`) ; composition réelle par scénario et par graine dans `sample_composition.csv` (364 lignes) **V** | Mêmes plafonds **V** (`sample_composition.csv`, 247 lignes) | 345 036 / 115 012 / 115 013 blocs **V** ; 6 000 blocs d'entraînement tirés par graine **V** | Validation 17 764, test 19 908 événements **V** ; entraînement 49 999 **M** | Partie 1 : 10 000 par classe et par graine ; partie 2 : 50 000 lignes d'entraînement, test = échantillon de 157 366 lignes du 16 **V** |
| Proportion des classes | **NR** | Test et train équilibrés (prévalence 0,5) **V** ; fichier complet du test : 414 322 bénins, 128 027 DDoS, 158 930 PortScan, 1 966 Bot **V** | Variable selon le scénario (plafond atteint ou non ; Infiltration : 36 attaques **M**) | Idem | Train 3,23 % (11 158 positifs), val 3,48 % (4 001), test 1,46 % (1 679) **V** | Validation 45,7 % (8 126), test 14,5 % (2 885) **V** | Partie 1 : 0,5 ; partie 2 : prévalence observée, 5,0 % le 15 et 57,1 % le 16 **V** |
| Séparation | Aléatoire stratifiée sur les premières lignes de chaque fichier **M** | Lundi–jeudi → vendredi (fichiers listés) **V** | Fichier d'attaque tenu à l'écart **V** | Idem, identifiants retirés **V** (`features`) | Ordre de première occurrence du `block_id`, 60/20/20 **V** | Templates connus/inconnus (`drain_cluster_id_nonzero`) **V** ; découpage temporel **M** | Journée et scénario d'attaque tenus à l'écart **V** |
| Prétraitements ajustés sur le train | **NR** | Non-finis → 0 ; écrêtage ±1e12 ; `StandardScaler` dans le pipeline LR, ajusté sur le train **V** | **NR** dans `run_metadata.json` (voir le runner commité en `c6000ca`) | **NR** | Drain3 ajusté sur l'échantillon d'entraînement seulement, inférence `match_only`, 0 mise à jour **V** | Seuil sur la validation seulement **V** ; parsing **M** | `StandardScaler` dans LR **V** |
| Hyperparamètres | **NR** | RF : 120 arbres, profondeur 28, `min_samples_leaf` 2, `class_weight` balanced ; LR : lbfgs, `max_iter` 1 000, balanced **V** | 5 modèles (RF, ExtraTrees, HGB, LR, SGDLogistic) **V** ; valeurs **NR** dans `run_metadata.json` | Idem | Histogram (HBOS) ; paramètres : tableau 32 en annexe **M** | Histogram **V** ; paramètres **NR** | RF : 120 arbres, profondeur 28, leaf 2, balanced ; LR balanced, `max_iter` 1 000 **V** |
| Sélection des hyperparamètres | **NR** | Aucune sélection documentée (valeurs fixes) **V** (runner) | Candidats « choisis après coup » (`E-CICIDS-HOLDOUT-FIX.md` l. 38) ; aucune recherche sur validation documentée | Inchangés par rapport au précédent **M** | Agrégateur choisi sur la validation parmi maximum, moyenne et `abnormal_ratio` → moyenne **V** | **NR** | `selection_on_test = False` **V** ; aucune recherche documentée |
| Seuil de décision | **NR** | `predict` par défaut (0,5) **V** | **NR** dans les métadonnées | **NR** | Sur la validation : F1 maximal, puis FPR minimal, MCC maximal, seuil maximal ; 1,2729 **V** | Validation seulement ; 10,8198 **V** | 0,5 **V** |
| Baseline | — | — | Prédiction systématiquement positive **V** | Idem **V** | Surprise moyenne des templates, etc. (E-H4-HDFS-BLOCK-BASELINES) **V** | `UnknownTemplateBaseline` **V** | Variable `Dst Port` seule **V** |
| Graines | 5 **V** | 42–46 **V** | 42–46 × 5 scénarios = 25 évaluations par modèle **V** | Idem **V** | 42–46, résultat identique **V** | Une exécution **V** | 42–46 **V** |
| Règle de décision | — | — | Battre le tout positif en F1 moyen **et** gagner au moins 4 scénarios sur 5 (`min_scenarios_won = 4`) **V** | Idem **V** | Avantage d'au moins 0,01 sur la meilleure baseline (registre, E-H4-HDFS-BLOCK-BASELINES) **V** | Aucune (référence construite après lecture) **M** | Aucune (après lecture) **M** |
| Run / source | `cicids_protocol_comparison.csv` | `cicids_temporal_20260910T083015Z` | E-CICIDS-HOLDOUT-FIX | E-CICIDS-WTMC2021-HOLDOUT (+ ATTEMPTED-BENIGN) | `agent2_hdfs_full_20261104T131314Z` | `ds_bgl_known_unknown_20260910T082706Z` | `agent4_csecic_shortcut_20261104T144738Z` |

### Valeurs du manuscrit recontrôlées

| Valeur citée | Artefact | Statut |
|---|---|---|
| RF aléatoire 0,995142 ; temporel 0,437429 ; LR temporel 0,556615 | `cicids_protocol_comparison.csv` (0,9951423 ; 0,4374292 ; 0,5566145) | V |
| Holdout corrigé : tout positif 0,473652 ; aucun modèle ne bat la règle | `E-CICIDS-HOLDOUT-FIX/decision.json` (0,4736519 ; `any_model_beats_rule = False`) | V |
| WTMC : tout positif 0,3411 ; modèles 0,2003–0,2270 | `E-CICIDS-WTMC2021-HOLDOUT/decision.json` (0,3410758 ; RF 0,2005914 … LR −0,1141 d'écart, soit 0,2269563) | V |
| HDFS F1 0,868373 ; seuil 1,2729 | `agent2_hdfs_full…__result.json` (0,8683734 ; 1,2729429) | V |
| BGL 0,9137 / 0,2779 ; 89,81 % de templates inconnus | `ds_bgl_known_unknown…` (0,9136975 ; 0,2778848 ; `unknown_template_rate` 0,8980812) | V |
| Exemple tracé : utilités 0,842 et 0,97964 | `multisource_cnp_model_inference_20260911T003432Z_cnp_messages.jsonl` | V |

## 2. Campagnes de mécanismes (registre des protocoles, section « Écarts »)

| Campagne | Unité | Taille | Répétitions | Comparateur | Règle / décision | Statut |
|---|---|---|---|---|---|---|
| E-R2-AGENTS-NO-STORE | Tâche avec panne injectée | 80 exécutions | 10 graines | A, B, A+I, B+I, C−I, D−I | `absence_de_doublon_due_au_magasin` | V |
| E-CNP-RECFP-LEAST-LOADED | Tâche | 450 exécutions | Graines appariées, 4 scénarios | Moindre chargé, table | `aucun_avantage` (débit 0,848–0,876) | V |
| E-H5-MEMORY-RELIABILITY | Tâche simulée | **NR** (nombre d'exécutions) | p = 0,3 ; 0,6 ; 0,9 | Mémoire on/off dans CN | `gain_conditionnel` (p = 0,9) | V |
| E-H2-MEMORY-CENTRAL | Tâche simulée | 270 exécutions | 3 niveaux | Mémoire on/off, moindre chargé | `gain_general` | V |
| E-QR2-REAL-INFERENCE | Tâche d'inférence | 160 exécutions | 1 et 3 workers | A–D | `indetermine` (C et D) | V |
| E-QR2-OVERHEAD-DIRECT | Tâche | 60 exécutions | — | A, C, D | `surcout_additif_confirme` | V |
| E-MULTIVM-DYNAMIC-ALLOCATION | Tâche | 2 520 tâches par bras | 3 répétitions par débit | Historique, charge, moindre chargé | `allocation_dynamique_non_confirmee` (1 échec) | V |
| E-MULTIVM-SATURATION-DIAG | Tâche | **NR** (nombre de tâches) | 3 répétitions | Deux VM, Debian seule, Ubuntu seule | `goulot_agent_serie_confirme` | V |
| E-R1-LINEAGE | Unité | 7 001 unités | 1 | — | `R1_rattachement_partiel` | V |
| E-R3-GOVERNANCE-CYCLE / -B | Décision de promotion | 25 décisions chacune | 5 graines | Modèle courant | `cycle_non_exerce` / `R3_verifiee` | V |
| Routeur open-set | Fichier | 20 inconnus (16 schémas), 46 connus | 1 | — | Aucune règle préfixée | M |
| Corrélation | Paire d'anomalies | 16 anomalies, 6 incidents ; puis 20 graines × 80 incidents | 20 graines | Hôte et fenêtre ; fenêtre seule | Aucune règle préfixée | M |

## 3. Écarts et lacunes à arbitrer (pour T-11b)

1. **CICIDS2017, protocole temporel :** le mémoire ne dit pas que le test est **rééquilibré à 50/50** (10 000 lignes par classe et par graine), alors que le fichier du vendredi contient 414 322 flux bénins pour 288 923 attaques. Le F1 de 0,4374 s'interprète à prévalence 0,5. **Proposition :** l'indiquer dans le tableau des protocoles et dans `sec:cicids-resultats`.
2. **CICIDS2017, séparation aléatoire :** effectifs, prétraitements, hyperparamètres et seuil non retrouvés (le résultat provient d'un fichier « historique », `docs/memoire/pack_redaction_final/…`). **Proposition :** écrire « non documenté » dans le tableau, ou retrouver l'artefact d'origine. Arbitrage de l'auteur.
3. **Hyperparamètres des cinq candidats du holdout par scénario :** absents de `run_metadata.json`. Ils sont lisibles dans le runner commité (`c6000ca`) ; à extraire si le tableau doit les afficher.
4. **BGL :** la stratégie de séparation (temporelle) et la taille d'entraînement (49 999) ne figurent que dans le manuscrit, pas dans l'artefact consulté.
5. **E-H5-MEMORY-RELIABILITY et E-MULTIVM-SATURATION-DIAG :** nombres d'exécutions ou de tâches non relevés dans le registre ; à lire dans leurs `summary.json`.
6. **Comparabilité :** les F1 des colonnes du tableau du §1 ne sont pas comparables entre eux (unités, prévalences et partitions différentes : 0,5 pour le temporel et la partie 1 de CSE-CIC ; 1,46 % pour HDFS ; 14,5 % pour BGL). Le futur tableau doit le dire.

## 4. Mise à jour du 2026-11-25 — paramètres CICIDS2017 retrouvés et intégrés

Les cellules **NR** des colonnes CICIDS2017 du §1 sont résolues :

| Champ | Valeur | Source (V) |
|---|---|---|
| Séparation aléatoire : échantillonnage | Réserve équilibrée de 12 000 lignes par classe tirée de tous les fichiers (au plus 2 blocs de 100 000 lignes par fichier, soit les 200 000 premières lignes), graine de réserve 2026, puis découpage stratifié 2/3 – 1/3 par graine | `docs/memoire/final_experiments_2026/configs/cicids_final_protocol.json` (`sampling.random_control`, `chunksize`, `max_chunks_per_file`, `random_pool_seed`) |
| Séparation aléatoire : effectifs | 16 000 / 8 000, prévalence 0,5 / 0,5, 78 variables, graines 42–46 | `data/processed/final_experiments_2026/cicids_random_multiseed_raw.csv` ; `phase_1/e1_random_stratified_seed42.json` |
| Hyperparamètres (5 candidats) | RF : 100 arbres, profondeur 28, feuille ≥ 2, balanced ; ExtraTrees : 140, profondeur 32, feuille ≥ 2, balanced ; HGB : 120 itérations, taux 0,08, 31 feuilles, L2 0,05 ; LR : `StandardScaler`, lbfgs, 1 000 itérations, balanced ; SGD : log_loss, alpha 1e-4, 1 500 itérations, balanced | `scripts/evaluate_cicids_model_candidates.py` (`_candidate_models`), repris par `run_e_cicids_holdout_fix.py` |
| Sélection des hyperparamètres | Aucune recherche : valeurs fixées dans la configuration | Même configuration |
| Seuil | `predict` par défaut (0,5) | Docstring de `run_e_cicids_holdout_fix.py` |
| Prétraitement | Colonnes numériques sauf Label, Flow ID, adresses, Timestamp, SimillarHTTP ; non-finis → 0 ; écrêtage ±1e12 ; `StandardScaler` ajusté sur l'entraînement | `cicids_final_protocol.json` (`features`) ; `evaluate_supervised_strict_splits._network_features` |
| Version corrigée : variables | 77 (identifiants retirés) | `E-CICIDS-WTMC2021-HOLDOUT/run_metadata.json` |

**Intégration dans le mémoire :** tableau `tab:cicids-parametres` (tableau 13) dans `sec:cicids-resultats`, avec la phrase qui déclare l'équilibrage 50/50 des tests aléatoire et temporel (lacune 1 du §3, résolue). Les lacunes 2 et 3 du §3 sont résolues. Restent les lacunes 4 et 5 (BGL ; nombres d'exécutions d'E-H5 et d'E-MULTIVM-SATURATION-DIAG) et l'intégration des autres jeux (T-11b).

## 5. Mise à jour du 2026-11-25 — HDFS, BGL et CSE-CIC-IDS2018 intégrés

Tableau `tab:parametres-hdfs-bgl-csecic` ajouté dans le « Cadre de lecture » du chapitre 4, avec renvoi au tableau CICIDS2017 et à l'annexe HDFS (`tab:hdfs-parametres-annexe`, déjà complète).

| Jeu | Valeurs nouvellement vérifiées | Source |
|---|---|---|
| BGL (lacune 4 résolue) | Trois fenêtres de lignes contiguës et disjointes, choisies sans les étiquettes (`selection_uses_labels = false`) : lignes 1 399 389–1 449 388 (3–4 juillet 2005), 3 313 574–3 333 573 (1er–3 septembre), 4 263 167–4 283 166 (22–25 novembre) ; 49 999 / 17 764 / 19 908 événements ; positifs 0 / 8 126 / 2 885 ; Drain3 0.9.11, similarité 0,4, profondeur 4, 100 enfants, ajusté sur l'entraînement seul, 7 templates, 0 mise à jour ; statistiques de templates sur l'entraînement normal ; seuil sur la validation (F1 max, puis FPR min, MCC max, seuil le plus élevé) | `data/processed/final_experiments_2026/phase_3/prepared/bgl_preparation.json` ; `phase_3/e3_strict_bgl_seed42_histogram.json` |
| HDFS | Positifs par partition : 11 158 / 4 001 / 1 679 ; Drain3 0,4 / 4 / 100 ; agrégateur choisi sur la validation ; même règle de seuil | `agent2_hdfs_full_20261104T131314Z__result.json` ; annexe |
| CSE-CIC-IDS2018 | Partie équilibrée : 10 000 lignes par classe et par graine, seuil 0,5 ; prévalence observée : tirage de Bernoulli à 15 % par journée (graines 7000/7001), 50 000 lignes d'entraînement, test = échantillon de la journée (157 366 lignes pour le 16) ; RF 120 arbres, profondeur 28, feuille ≥ 2, balanced ; LR `StandardScaler` + lbfgs, balanced ; `selection_on_test = False` | `agent4_csecic_shortcut_20261104T144738Z__result.json` |

Il ne reste que la lacune 5 du §3 (nombres d'exécutions d'E-H5 et d'E-MULTIVM-SATURATION-DIAG), qui ne concerne pas les jeux de détection.
