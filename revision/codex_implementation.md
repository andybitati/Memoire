# Implémentation Codex — protocole de révision V2

Branche de travail : `codex-revision-v2-implementation-20261125`, créée depuis `revision/corrections-jury-finales` à `6758cdb`. Aucune fusion vers `main`.

## T-01 — Ordre numérique des références

- **Statut Codex :** `VERIFIED`.
- **Fichiers modifiés :** `ARIEL_LOGMINER_MEMOIRE_FINAL/main.tex` ; nouveau `ARIEL_LOGMINER_MEMOIRE_FINAL/unsrt-fr-doi.bst` ; nouveau `revision/scripts/verify_bibliography_order.py`.
- **Résumé du diff :** copie du style historique sans sa phase `presort`/`SORT`, sélection du nouveau style dans `main.tex`, commentaire sur l'ordre de première citation et ajout d'un contrôle automatisé. `plain-fr-doi.bst` et `references.bib` restent inchangés.
- **Preuves consultées :** `build/main.aux`, les fichiers `.aux` inclus et `build/main.bbl`. Le contrôle lit 67 premières citations et 67 `\bibitem`, dans un ordre identique ; les trois premières clés sont `nist80092`, `rfc5424`, `denning1987intrusion`. La recherche `\[[0-9]+\]` dans `main.tex` et `chapters/*.tex` ne retourne aucun numéro de citation écrit en dur.
- **Compilation :** cycle `pdflatex` → `bibtex build/main` → `pdflatex` ×2 réussi. PDF : `ARIEL_LOGMINER_MEMOIRE_FINAL/build/main.pdf`, 143 pages, 4 977 483 octets. Aucune référence/citation indéfinie et aucune demande de relance dans le journal final.
- **Avertissements :** seul `Overfull \hbox (2.71071pt too wide)` à `chapters/annexes.tex:218`, préexistant et toléré. Les messages MiKTeX `log4cxx ... Accès refusé` concernent son journal utilisateur et n'empêchent ni la compilation ni la production du PDF.
- **Contrôle PDF :** inspection textuelle et visuelle de la première page de bibliographie (page PDF 137, page imprimée 116) : ordre `[1]` à `[11]`, petites capitales, DOI cliquables et présentation conservés.
- **Écart à la spécification :** aucun. Le premier lancement depuis la racine a écrit des auxiliaires ignorés au mauvais emplacement ; le cycle d'acceptation a été repris intégralement depuis `build/`, avec BibTeX lancé depuis la racine sur `build/main` afin qu'il trouve le style local.
- **Problèmes non résolus :** aucun pour T-01.
- **Commit :** `a1f76ea` — `T-01 : ordonner la bibliographie par première citation`.

## T-02 — Développement des acronymes à la première occurrence

- **Statut Codex :** `VERIFIED`.
- **Fichiers modifiés :** `ARIEL_LOGMINER_MEMOIRE_FINAL/main.tex` ; `chapters/chapitre1_introduction.tex` à `chapters/chapitre5_resultats.tex` ; nouveaux `revision/scripts/first_use_acronyms.py` et `revision/acronyms_first_use.md`.
- **Résumé du diff :** ajouts parenthétiques uniquement aux premières occurrences concernées dans les résumés français, anglais et Bokuse, puis dans le corps du mémoire. Les identifiants internes (`EF1`–`EF9`, `QR`) et les noms propres de jeux de données (`BGL`, `CICIDS2017`, `HDFS`) sont explicitement exemptés. Le Bokuse n'a subi aucune réécriture linguistique : seules des formes anglaises/françaises entre parenthèses ont été ajoutées conformément à T-02.
- **Preuves consultées :** `revision/scripts/first_use_acronyms.py` lit la table des acronymes, parcourt les trois résumés puis les chapitres dans l'ordre d'inclusion et régénère `revision/acronyms_first_use.md`. Le rapport final conclut à **0 première occurrence non développée**. `FIPA` et `CFP`, exigés par T-02 mais absents de la table historique, sont couverts par deux définitions complémentaires déclarées dans le script.
- **Intégrité scientifique :** aucun score, protocole, critère, statut d'hypothèse, résultat ou conclusion n'a été modifié. Les valeurs TP/FP/TN/FN et les autres mesures sont inchangées ; seuls leurs sigles ont reçu une expansion textuelle.
- **Compilation :** cycle `pdflatex` → `bibtex build/main` → `pdflatex` ×2 réussi. PDF : `ARIEL_LOGMINER_MEMOIRE_FINAL/build/main.pdf`, 143 pages, 4 996 022 octets. Aucune référence/citation indéfinie et aucune demande de relance dans le journal final.
- **Avertissements :** seul `Overfull \hbox (2.71071pt too wide)` à `chapters/annexes.tex:218`, préexistant. Aucun nouvel avertissement de mise en page attribuable à T-02.
- **Contrôle PDF :** inspection textuelle et visuelle des résumés FR/EN/Bokuse, de la première page de l'introduction et des pages de schémas du chapitre 3. Les expansions sont rendues, lisibles et sans chevauchement ; les fichiers image temporaires de contrôle ont été supprimés.
- **Artefacts :** `revision/acronyms_first_use.md` est le rapport d'acceptation versionné ; `build/main.pdf` et `build/main.log` sont les artefacts locaux de compilation.
- **Problèmes non résolus :** aucun pour T-02. La relecture linguistique générale du Bokuse reste hors périmètre et bloquée selon le protocole V2.
- **Commit :** `bf816d1` — `T-02 : développer les acronymes à leur première occurrence`.

## T-03 — Relevé de ponctuation

- **Statut Codex :** `VERIFIED`, sans correction du manuscrit.
- **Fichiers contrôlés :** `ARIEL_LOGMINER_MEMOIRE_FINAL/main.tex` et `ARIEL_LOGMINER_MEMOIRE_FINAL/chapters/*.tex`.
- **Relevé automatique :** recherche des doubles espaces en milieu de ligne, espaces avant virgule ou point, doubles points hors `\ldots`, doubles virgules, guillemets droits et lignes `\item`. Aucun défaut avéré n'a été trouvé.
- **Faux positifs préservés :** les doubles espaces de `chapitre4_implementation.tex:99` et `:105` alignent un bloc de pseudocode ; les guillemets droits et `...` de `annexes.tex:10-16` appartiennent à un exemple JSON ; le `...` de `main.tex:417` est dans un commentaire. Les listes utilisent de façon cohérente points, points d'interrogation, ou points-virgules avec un point au dernier item.
- **Corrections (avant → après) :** aucune. Le protocole demande de ne corriger que les fautes avérées ; aucun diff de ponctuation n'a donc été introduit.
- **Compilation :** après un premier essai non probant lancé depuis `build/` (chemins relatifs introuvables, PDF incomplet de 21 pages immédiatement remplacé), le cycle d'acceptation a été repris depuis `ARIEL_LOGMINER_MEMOIRE_FINAL/` avec `-output-directory=build` : `pdflatex` → `bibtex build/main` → `pdflatex` ×2 réussi. PDF final : 143 pages, 4 996 242 octets.
- **Avertissements :** aucune référence/citation indéfinie, aucune demande de relance ; seul `Overfull \hbox (2.71071pt too wide)` à `chapters/annexes.tex:218`, préexistant.
- **Contrôle PDF :** `pdfinfo` confirme un PDF A4 de 143 pages, non chiffré, avec les métadonnées attendues. Comme le manuscrit n'a pas changé pendant T-03, aucun contrôle visuel différentiel supplémentaire n'était requis.
- **Artefacts :** `ARIEL_LOGMINER_MEMOIRE_FINAL/build/main.pdf` et `build/main.log` (locaux, non versionnés).
- **Problèmes non résolus :** aucun pour T-03.
- **Commit :** `2875c1d` — `T-03 : consigner le relevé de ponctuation`.

## T-04 — Nombre de tests du noyau multi-agent

- **Statut Codex :** `VERIFIED`.
- **Fichier modifié :** `ARIEL_LOGMINER_MEMOIRE_FINAL/chapters/chapitre4_implementation.tex:147`.
- **Correction :** « onze scénarios » → « dix-sept tests ». Aucun résultat scientifique, protocole ou critère n'a été modifié.
- **Preuve historique :** `git log --follow -- tests/test_true_multi_agent.py` et les diffs des commits montrent 7 tests initiaux (`3f2005b`), 1 test Redis multi-VM (`1b641b5`), 3 tests d'objectifs bornés (`35da3a9`, total historique 11), 3 tests de re-CFP (`420ec61`) et 3 tests d'allocation dynamique (`899e8e5`), soit 17 aujourd'hui.
- **Liste explicite des 17 tests :** `test_agent_pursues_and_persists_a_bounded_multistep_goal` ; `test_goal_delegates_an_unsupported_follow_up` ; `test_goal_stops_when_the_action_budget_is_exhausted` ; `test_redis_contract_net_reassigns_after_failed_award` ; `test_redis_historical_policy_keeps_utility_then_agent_id` ; `test_redis_utility_load_uses_load_only_between_equal_utilities` ; `test_redis_least_loaded_can_choose_lower_utility` ; `test_agent_message_contract_stays_at_seven_fields` ; `test_reliability_uses_laplace_smoothing` ; `test_contract_net_emits_proposal_refusal_award_and_result` ; `test_failed_award_solicits_agents_busy_at_cfp_time` ; `test_frozen_fallback_policy_keeps_historical_behaviour` ; `test_fallback_does_not_retry_an_agent_twice` ; `test_fail_message_is_emitted_when_no_agent_proposes` ; `test_all_standard_refusal_reasons_are_reachable` ; `test_memory_switch_changes_or_neutralizes_historical_component` ; `test_post_processing_pre_ack_recovery_does_not_repeat_effect`.
- **Test exécuté :** `.venv\Scripts\python.exe -m pytest tests/test_true_multi_agent.py -q` → `17 passed, 1 warning in 4.45s`. `pytest` a été installé uniquement dans l'environnement virtuel local, après échec attendu de l'interpréteur global qui ne le contenait pas.
- **Avertissement de test :** `PytestRemovedIn10Warning` dans le plugin tiers préinstallé `anyio.pytest_plugin` (`CallSpec2` renommé). Il ne provient ni du noyau multi-agent ni du fichier testé et n'affecte pas les 17 réussites.
- **Compilation :** cycle `pdflatex` → `bibtex build/main` → `pdflatex` ×2 réussi. PDF : 143 pages, 4 996 239 octets.
- **Avertissements LaTeX :** aucune référence/citation indéfinie, aucune demande de relance ; seul `Overfull \hbox (2.71071pt too wide)` à `chapters/annexes.tex:218`, préexistant.
- **Contrôle PDF :** inspection textuelle et visuelle de la page PDF 69 (page imprimée 48), section 3.12 : « dix-sept tests » est présent, lisible et sans débordement.
- **Artefacts :** `build/main.pdf`, `build/main.log` et la sortie pytest sont locaux ; les rendus de contrôle temporaires ont été supprimés.
- **Problèmes non résolus :** aucun pour T-04.
- **Commit :** `f45177e` — `T-04 : actualiser le nombre de tests multi-agents`.

## T-02b — Correctifs issus de la revue Claude

- **Statut Codex :** `VERIFIED`, en réponse à `revision/claude_review.md`.
- **Fichiers modifiés :** `chapters/chapitre5_resultats.tex`, `chapters/chapitre3_modele_propose.tex`, `revision/scripts/verify_bibliography_order.py`, rapport régénéré `revision/acronyms_first_use.md`.
- **Corrections demandées :** séparation explicite du CIC et du répertoire `MachineLearningCVE` ; liste d'attaques reformulée en « DDoS, pour Distributed Denial of Service ; PortScan ; Bot » ; développement de VM déplacé après le syntagme gras pour améliorer la lecture.
- **Amélioration T-01 signalée par Claude :** les chemins par défaut du vérificateur bibliographique sont désormais résolus depuis l'emplacement du script. Exécuté depuis la racine du dépôt, il confirme 67 citations, 67 entrées et l'ordre `nist80092`, `rfc5424`, `denning1987intrusion`.
- **Contrôle T-02 :** `first_use_acronyms.py` régénère le rapport avec **0 première occurrence non développée**.
- **Intégrité scientifique :** sens, scores, protocoles, critères, résultats et conclusions inchangés ; seules deux ambiguïtés rédactionnelles et une disposition typographique sont corrigées.
- **Compilation :** cycle `pdflatex` → `bibtex build/main` → `pdflatex` ×2 réussi. PDF : 143 pages, 4 980 574 octets.
- **Avertissements :** aucune référence/citation indéfinie, aucune demande de relance ; seul `Overfull \hbox (2.71071pt too wide)` à `chapters/annexes.tex:218`, préexistant.
- **Contrôle PDF :** page PDF 71 (page imprimée 50) inspectée textuellement et visuellement ; formulations lisibles, sans chevauchement ni nouveau débordement.
- **Artefacts :** `revision/claude_review.md` conserve la revue reçue ; les rendus temporaires ont été supprimés.
- **Problèmes non résolus :** aucun pour T-02b. RS-1 reste bloqué.
- **Commit :** `d2099ee` — `T-02b : appliquer les réserves de la revue Claude`.

## T-07 — Définition de « légère »

- **Statut Codex :** `VERIFIED`.
- **Fichier modifié :** `ARIEL_LOGMINER_MEMOIRE_FINAL/chapters/chapitre1_introduction.tex`.
- **Correction :** ajout d'une phrase de 43 mots hors commandes LaTeX dans « Positionnement et définition opérationnelle des termes ».
- **Définition et preuves :** exécution des fonctions essentielles sur une machine locale sans grappe et transport distribué par un Redis unique renvoient à `sec:erreurs-topologies` ; préférence pour les modèles d'apprentissage classiques plutôt que profonds renvoie à `chap:etat-art`.
- **Réserve explicite :** la phrase précise que « légère » ne signifie pas « rapide » ; aucune revendication de performance et aucune valeur numérique n'ont été ajoutées.
- **Intégrité scientifique :** titre, protocoles, mesures, critères, résultats et conclusions inchangés.
- **Compilation :** cycle `pdflatex` → `bibtex build/main` → `pdflatex` ×2 réussi. PDF : 143 pages, 4 981 531 octets.
- **Avertissements :** aucune référence/citation indéfinie, aucune demande de relance ; seul `Overfull \hbox (2.71071pt too wide)` à `chapters/annexes.tex:218`, préexistant.
- **Contrôle PDF :** page PDF 24 (page imprimée 3) inspectée textuellement et visuellement ; les deux renvois à la section 2.7 et le renvoi au chapitre 1 sont résolus, la phrase est lisible et sans débordement.
- **Artefacts :** `build/main.pdf` et `build/main.log` locaux ; rendu temporaire supprimé.
- **Problèmes non résolus :** aucun pour T-07.
- **Commit :** `bcde9f8` — `T-07 : définir le caractère léger de l'architecture`.

## T-08 — Transitions et ancrage de la problématique

- **Statut Codex :** `VERIFIED`.
- **Fichier modifié :** `ARIEL_LOGMINER_MEMOIRE_FINAL/chapters/chapitre1_introduction.tex`.
- **Diff :** quatre phrases ajoutées ou modifiées au total : transition vers le positionnement ; ajout de `le2022logbased` à la phrase sur la fragilité des scores ; phrase sur les rôles multi-agents fixés ; transition des QR/hypothèses vers les objectifs.
- **Preuves de caractérisation :** Le et Zhang sont déjà décrits à `chapitre2_etat_art.tex:100` comme montrant l'effet de la sélection aléatoire ou chronologique sur le F1 ; Hmimou et al. sont déjà décrits à `chapitre2_etat_art.tex:141` et `:225-227` comme une architecture à rôles fixés sans comparaison de politique d'allocation.
- **Préservation :** aucune nouvelle entrée bibliographique, aucune autre transition, aucun résultat ou statut scientifique modifié.
- **Compilation :** cycle complet réussi ; PDF 143 pages, 4 982 296 octets. Aucune référence/citation indéfinie ni demande de relance ; seul l'Overfull préexistant de 2,71071 pt subsiste.
- **Contrôle PDF :** pages PDF 23, 24 et 28 inspectées visuellement ; citations, transitions et objectifs sont lisibles sans débordement.
- **Problèmes non résolus :** aucun pour T-08.
- **Commit :** `5b72730` — `T-08 : relier la problématique au positionnement et aux objectifs`.

## T-05 — Matrice OS–QR–preuves et statut des objectifs

- **Statut Codex :** `VERIFIED`.
- **Fichiers modifiés :** `ARIEL_LOGMINER_MEMOIRE_FINAL/chapters/chapitre1_introduction.tex` et `ARIEL_LOGMINER_MEMOIRE_FINAL/chapters/chapitre6_conclusion.tex`.
- **Diff :** le tableau `tab:qr-hypotheses` conserve ses mesures et reçoit une colonne `OS` en tête et une colonne `Preuve` en fin. Les cinq objectifs sont numérotés OS1 à OS5. La ligne R3 est rattachée à `OS5 (proposé)` avec le commentaire source `% A VALIDER`, sans l'assimiler à une question de recherche.
- **Preuves :** les renvois ajoutés ciblent les éléments existants de la matrice de traçabilité : `sec:r1-lineage`, `fig:couverture-multiformat`, `tab:benchmark-debit`, `sec:cnp-multivm`, `sec:panne-appariee`, `sec:e-cnp-moindre`, `sec:e-h5`, `fig:routeur-open-set`, `sec:e-h3b`, `tab:baselines-par-jeu`, `sec:r3-cycle` et `tab:statut-model-update`. Tous sont résolus dans le PDF final.
- **Conclusion :** après le tableau 26, les statuts recopiés de `revision/traceability_matrix.md` sont : OS1 `Atteint partiellement`, OS2 `Atteint`, OS3 `Atteint`, OS4 `Partiellement atteint (comparaison sans routage non exécutée)`, OS5 `Atteint`.
- **Intégrité scientifique :** aucune mesure, aucun score, protocole, critère, statut d'hypothèse ou conclusion n'a été changé. Le rattachement de R3 à OS5 reste explicitement proposé et à valider.
- **Compilation :** cycle `pdflatex` → `bibtex build/main` → `pdflatex` ×2 réussi. PDF : 144 pages, 4 986 488 octets. Aucune référence/citation indéfinie et aucune demande de relance.
- **Avertissements :** l'Overfull préexistant de 2,71071 pt à `chapters/annexes.tex:218` subsiste. Les messages `Infinite glue shrinkage` concernent la coupure de longues tables existantes dans les acronymes et les annexes ; aucun ne touche les deux fichiers modifiés.
- **Contrôle PDF :** page PDF 27 (page imprimée 6) inspectée : tableau complet, lisible, contenu dans la largeur et sur une page. Page PDF 122 (page imprimée 101) inspectée : les cinq statuts sont lisibles et sans collision. Les rendus temporaires ont été supprimés.
- **Décision auteur connexe :** le 2026-11-25, l'auteur a explicitement autorisé la révision du Bokuse/lingala pour T-12. Cette autorisation lève le blocage d'implémentation mais ne vaut pas relecture linguistique indépendante.
- **Problème non résolu :** validation scientifique du rattachement proposé de R3 à OS5.
- **Reprise Claude (2026-11-25, Codex arrêté par sa limite de débit avant le commit) :** relecture du diff ; libellés harmonisés (« Partiellement atteint » pour OS1 et OS4) ; OS1 précisé « (rattachement R1 partiel) » ; OS5 précisé « avec un résultat défavorable (H4 réfutée sous son critère préenregistré) », suivi d'une phrase qui distingue objectif atteint et hypothèse soutenue ; colonnes étroites du tableau 1 alignées à gauche (espaces de justification supprimés). Recompilation : 144 pages, 0 référence/citation indéfinie, seul l'Overfull préexistant de 2,71 pt ; page PDF 27 contrôlée en image.
- **Commit :** `T-05 : relier objectifs, questions et preuves`.


## T-08b — Fidélité de la citation ajoutée en T-08 (Claude)

- **Statut :** `VERIFIED` (implémenté par Claude, revue scientifique faite).
- **Problème :** T-08 écrivait « Des architectures multi-agents récentes fixent les rôles... » en ne citant qu'un seul travail (`hmimou2025multiagent`) : pluriel non soutenu.
- **Correction :** `chapitre1_introduction.tex` l. 33 : « Une architecture multi-agents récente fixe les rôles de ses agents à la conception, sans comparer sa politique d'allocation à une alternative \cite{hmimou2025multiagent}. » Caractérisation identique au tableau 5 (« Rôles fixés à la conception ; aucune comparaison de la politique d'allocation »).
- **Compilation :** voir T-05 (même cycle, 144 pages, sans référence indéfinie).

## Correctif de la chaîne de compilation (Claude, 2026-11-25)

- **Constat :** avec `-output-directory=build`, `build/main.aux` contient `\@input{chapters/<chapitre>.aux}`. pdflatex et BibTeX, lancés depuis `ARIEL_LOGMINER_MEMOIRE_FINAL/`, lisaient alors les `.aux` **périmés** de `chapters/` et `frontmatter/` dans le dossier source (créés à 02:24 par le premier essai de T-01 depuis la racine), au lieu de ceux de `build/chapters/`. Conséquences : (1) un nouveau `\label` restait indéfini (constaté avec `tab:verification-ef`) ; (2) BibTeX calculait l'ordre de première citation sur l'état du texte à 02:24, ce qui aurait été faux pour toute citation déplacée depuis (T-08 a ajouté `le2022logbased` dans la problématique).
- **Correction :** les `.aux` périmés (non suivis, ignorés par `.gitignore`) ont été déplacés hors du dépôt (sauvegarde dans le scratchpad de session) ; BibTeX est désormais lancé depuis `build/` : `cd build && bibtex --include-directory=.. main`.
- **Cycle de référence :** dans `ARIEL_LOGMINER_MEMOIRE_FINAL/` : `pdflatex -interaction=nonstopmode -output-directory=build main.tex` ; `(cd build && bibtex --include-directory=.. main)` ; puis `pdflatex` ×2 comme la première commande.
- **Vérification :** `bibtex` sans erreur (`The style file: unsrt-fr-doi.bst`, `Database file #1: references.bib`) ; `verify_bibliography_order.py` : 67 citations = 67 entrées, ordre identique, `nist80092`, `rfc5424`, `denning1987intrusion` en tête. Ne plus lancer `pdflatex` depuis la racine du dépôt ni depuis `build/`.

## T-06 — Vérification des exigences fonctionnelles (Claude)

- **Statut :** `VERIFIED` (implémenté par Claude après l'arrêt de Codex).
- **Fichiers modifiés :** `chapters/chapitre4_implementation.tex` (§ Validation fonctionnelle : paragraphe de renvoi + tableau `tab:verification-ef`, 9 lignes, colonnes ID / Critère d'acceptation / Preuve / Statut, note « Non testé ») ; `chapters/chapitre3_modele_propose.tex` l. 37 (phrase de renvoi après le tableau 6).
- **Contenu :** repris de `revision/traceability_matrix.md` §5. Statuts : EF1, EF2, EF9 satisfaites dans le périmètre testé ; EF3, EF4, EF7 partiellement satisfaites ; EF5 satisfaite comme fonction ; EF6 satisfaite sur corpus synthétiques seulement ; EF8 vérifiée fonctionnellement.
- **Vérifications préalables (§5 de la matrice) :** `data/processed/final_experiments_2026/correlation_synthetic_summary.json` existe ; la capture `dashboard_vue_ensemble.png` est légendée « Source : prototype local » et ne provient d'aucune campagne identifiée, ce que dit la note ; l'instantané `experiments/phase_final_scientific_consolidation/aggregated/multisource_cnp_model_api_dashboard_snapshot.json` existe.
- **Cohérence :** R1 partielle ⇔ EF3 et EF7 partielles ; EF9 = R3 ; aucune valeur nouvelle (7 001/7 001, 20/20, 3/46, 1 400/1 401 déjà au chapitre 4).
- **Compilation :** cycle de référence ci-dessus ; 145 pages ; 0 référence ou citation indéfinie ; seul l'Overfull préexistant de 2,71 pt. Page PDF 71 (tableau 9) contrôlée en image.
- **Incident corrigé en cours de route :** une insertion par script avait réduit les fins de ligne de tableau doublées (deux barres obliques inverses) à une seule et transformé `\ref` en retour chariot (l'outil shell réduit les barres obliques inverses doublées) ; corrigé et vérifié (aucun retour chariot isolé dans les `.tex` modifiés).
- **Commit :** `T-06 : vérifier les exigences fonctionnelles`.

## T-09 — Matrice de positionnement et lisibilité des tableaux de l'état de l'art (Claude)

- **Statut :** `VERIFIED` (implémenté par Claude ; Claude étant aussi le relecteur prévu, la revue scientifique devra être confirmée par l'auteur).
- **Fichier modifié :** `chapters/chapitre2_etat_art.tex` (§ Positionnement et synthèse).
- **Diff :** (1) nouveau tableau `tab:matrice-positionnement` (6 systèmes × 7 critères : agents, allocation, distribution, formats, corrélation, reprise, validation contrôlée), avec une phrase d'introduction, une note « n.d. = non documenté dans les sources citées », la mention « fonctions documentées ; aucune comparaison expérimentale » et un paragraphe d'analyse critique qui ne conclut à aucune supériorité ; (2) tableaux 3 (`tab:cadres-integres`) et 5 (`tab:travaux-representatifs`) passés de `\scriptsize` à `\footnotesize` (VWK-13). Aucune cellule de ces tableaux ne dépassait ~15 mots : rien n'a été raccourci.
- **Source de chaque cellule externe (chapitre 1 = `chapitre2_etat_art.tex`) :** Wazuh : « agents de collecte… déploiements en grappe » (§ Cadres intégrés et tableau 3). OpenSearch SA : « organise les journaux par types… moteur de corrélation entre types de journaux ». LogAI : « modèle de données OpenTelemetry » ; « Pas d'allocation négociée » (tableau 3) ; « cadre plus large pour comparer les méthodes ». AAFID : « Distribution de la détection d'intrusion entre agents » ; « pas de pipeline multiformat » (tableau 5). Hmimou et al. : « Agents spécialisés et composant central de corrélation » ; « Rôles fixés à la conception ; aucune comparaison de la politique d'allocation » (tableau 5). Toute autre cellule externe : n.d. Aucune nouvelle source n'a été consultée ni ajoutée.
- **Ligne Ariel Logminer :** objectifs bornés (ch1 l. 46) ; Contract Net sans avantage sur le moindre chargé (H1, tableau 26) ; deux VM et Redis central (ch1 l. 55) ; huit sources lues séparément (QR1) ; corrélation sur corpus synthétiques (`sec:correlation-resultats`) ; reprise par le magasin d'idempotence (R2) ; ablations versionnées (§ préenregistrement).
- **Compilation :** cycle de référence ; 146 pages ; 0 référence ou citation indéfinie ; seul l'Overfull préexistant de 2,71 pt (les débordements de 7 à 17 pt de la première version de la matrice ont été supprimés : coupure autorisée en début de cellule, `\tabcolsep` à 3 pt). Pages PDF 45 et 46 contrôlées en image.
- **Points laissés à T-17 :** le placement `[H]` du tableau 6 laisse une demi-page blanche après le tableau 5 (page imprimée 24) ; dans les citations multiples, les numéros ne sont pas triés (« [54, 24] »). Un paquet `cite` corrigerait ce second point, mais il touche tout le document : décision de l'auteur.
- **Commit :** `T-09 : ajouter la matrice de positionnement`.

## T-10 — Exemple tracé d'une unité (Claude)

- **Statut :** `VERIFIED` (implémenté par Claude).
- **Fichiers :** `chapters/chapitre4_implementation.tex` (nouvelle sous-section `sec:exemple-trace` à la fin de § Pipeline d'inférence, tableau `tab:exemple-trace`, flottant `[htbp]`) ; nouveau script `revision/scripts/extract_e2e_example.py` (lecture seule, aucune ré-exécution).
- **Preuves :** run `multisource_cnp_model_inference_20260911T003432Z` (celui du § 4.10 : latence H 0,03103 s) ; `experiments/phase_final_scientific_consolidation/raw/..._unit_trace.csv` et `..._cnp_messages.jsonl` ; `processed/..._H_candidate_anomalies.csv` (ligne de l'unité, avec `task_id`), `processed/..._M_candidate_anomalies.csv` (0 occurrence du `task_id` M), `processed/..._H_candidate_incidents.csv` (`INC-000001`, 7 anomalies, du 22:43:55.240263 au 22:43:56.037674, événements 1008, 1018, 1022, 1023, sans identifiant de tâche) ; manifeste du run (`data/samples/Application.evtx`, SHA-256 `7585ee27…`) ; code de la règle (`scripts/run_multisource_cnp_e2e_strengthening.py` l. 113–114 : sévérité WARNING ou plus grave → candidate, score 0,65) et de l'Isolation Forest (`scripts/run_multisource_cnp_model_inference.py` l. 142–147 : étiquette = `predict`, score = −`decision_function`).
- **Sortie du script (valeurs masquées) :** unité `windows_event` n° 151 ; H : `task_id` fb4c0717…, `contract_id` b6485e9b…, règle `severity_candidate_rule`, score 0,65, `is_anomaly` 1, `fallback_used` True ; M : `task_id` 1f39007d…, `contract_id` afc86b0f…, `isolation_forest` chargé (empreinte 64f87318…), score −0,05153, `is_anomaly` 0 ; 9 messages par contrat (CFP, REFUSE agent-network `capability_missing`, PROPOSE agent-security 0,842, PROPOSE agent-system 0,97964 (H) / 0,976253 (M), AWARD, ACCEPT, RESULT, FEEDBACK, REJECT) ; composantes `model` = `availability` = `load` = 1. Contrôle manuel : 0,30×0,94 + 0,20×0,993421 + 0,20 + 0,15 + 0,10 + 0,05×0,979119 = 0,97964.
- **Données personnelles (RS-5) :** nom d'hôte et SID masqués dans le mémoire ; la sortie brute du script, qui les contient, n'est pas versionnée (la régénérer avec `python -I revision/scripts/extract_e2e_example.py`).
- **Ruptures déclarées :** divergence H/M (anomalie candidate pour la règle, normale pour le modèle recommandé) ; lien incident → unité reconstruit par hôte, source et fenêtre, non tracé.
- **Compilation :** cycle de référence ; 147 pages ; 0 référence ou citation indéfinie ; seul l'Overfull préexistant. Pages PDF 68 et 69 contrôlées en image (le tableau a été rendu flottant pour supprimer une demi-page blanche).
- **Commit :** `T-10 : ajouter l'exemple tracé d'une unité`.

## T-15 — Perspectives hiérarchisées (Claude)

- **Statut :** `VERIFIED` (implémenté par Claude).
- **Fichier :** `chapters/chapitre6_conclusion.tex`, section Perspectives : phrase d'annonce du classement, puis trois `\paragraph` (Consolidation scientifique ; Extension fonctionnelle ; Industrialisation), chacun ordonné par dépendance.
- **Liste de contrôle (perspective d'origine → groupe) :** (1) négociation en exécution réellement distribuée, sous défaillances et à plus grande échelle → Consolidation ; (2) bénéfice de l'hétérogénéité par l'analyse conjointe, schéma ECS/OCSF → Extension ; (3) même chaîne avec et sans routage (H3) → Consolidation ; (4) corrélation sur incidents authentifiés → Consolidation ; (5) gouvernance avec candidats issus des retours de l'analyste → Extension ; (6) extension temporelle et open-set, BGL avec anomalies sur templates connus → Consolidation ; (7) règles pour les futures campagnes (données corrigées, seuils, règles fixées, test des chargeurs) → Consolidation, en tête car elle conditionne les autres ; (8) « Ces expériences ne garantissent pas un résultat favorable… » → conservée en fin de Consolidation ; (9) réplication, partition et basculement, chiffrement, contrôle d'accès, secrets, observabilité, et principe de traçabilité → Industrialisation. Couverture : 9/9 ; aucune perspective ajoutée ni retirée.
- **Ajouts de forme :** phrase d'annonce du classement ; « Aucun de ces points n'est validé par le prototype » (industrialisation) ; ordre explicite (« d'abord… puis… ensuite… enfin ») ; « elle suppose d'abord une projection vers un schéma reconnu ». Choix de l'auditeur que l'auteur peut changer : la négociation distribuée classée en consolidation.
- **Compilation :** cycle de référence ; 147 pages ; 0 indéfini ; seul l'Overfull préexistant. Page PDF 125 contrôlée en image.
- **Commit :** `T-15 : hiérarchiser les perspectives`.

## T-16 — Ce qui reste à démontrer (Claude)

- **Statut :** `VERIFIED` (implémenté par Claude).
- **Fichier :** `chapters/chapitre6_conclusion.tex`, dernière phrase de la conclusion générale (41 mots) : routage contre chaîne sans routage ; négociation sous défaillances et à plus grande échelle ; corrélation sur incidents authentifiés ; analyse conjointe des sources. Les quatre éléments reprennent les perspectives de T-15 ; aucun n'est nouveau.
- **Compilation :** cycle de référence ; 147 pages ; 0 indéfini ; seul l'Overfull préexistant.
- **Commit :** `T-16 : énoncer ce qui reste à démontrer`.

## T-14 — Réponses aux QR synthétiques (Claude)

- **Statut :** `VERIFIED` (implémenté par Claude).
- **Fichier :** `chapters/chapitre6_conclusion.tex`, section « Réponse aux questions de recherche » : chaque QR a quatre rubriques à la ligne (*Réponse*, *Preuve* avec renvois et identifiants de campagne, *Portée*, *Statut*). Les détails chiffrés (55 à 72×, 0,4 ms, 1,95 %, 1,5 ms, 1,25, 2 520, p = 0,3/0,6) sont renvoyés au chapitre 4 et au tableau de statut.
- **Contrôle automatique :** `revision/scripts/check_qr_answers.py` → QR1 96 mots, QR2 108, QR3 120, QR4 95, QR5 116 ; au plus deux valeurs numériques par QR (QR2 : 2 % et 6 % ; QR3 : p = 0,9) ; les 9 réserves obligatoires de la spécification sont présentes (OK 9/9).
- **Statuts :** identiques au tableau 26 ; libellé de H2 inchangé (« soutenue conditionnellement dans Contract Net et généralement dans le répartiteur centralisé, non attribuable aux agents »), dans l'attente de RS-1.
- **Choix de condensation à valider par l'auteur :** QR5 résume HDFS et BGL par « une règle simple égale ou dépasse le détecteur » (HDFS : surprise moyenne des templates 0,8724 contre 0,8684 ; BGL : égalité avec la règle « sévérité absente de l'entraînement ») ; QR3 ne mentionne plus la correction de la liste de repli, qui reste dans `sec:e-cnp-moindre`.
- **Compilation :** cycle de référence ; 147 pages ; 0 indéfini ; seul l'Overfull préexistant. Pages PDF 122 et 123 contrôlées en image.
- **Commit :** `T-14 : structurer les réponses aux questions de recherche`.

## T-12 — Résumés compacts FR, EN et Bokuse (Claude)

- **Statut :** `VERIFIED` (implémenté par Claude). **Le Bokuse a été aligné par Claude, sur autorisation de l'auteur du 2026-11-25 ; ce n'est pas une relecture linguistique indépendante par un locuteur du lingala.**
- **Fichier :** `ARIEL_LOGMINER_MEMOIRE_FINAL/main.tex` (trois résumés ; mots-clés inchangés).
- **Structure (les six éléments et la phrase qui porte chacun) :** contexte et problème (« Les architectures multi-agents proposées pour analyser… sans que l'on sache si elles tiennent à l'organisation en agents ou à des mécanismes plus simples… ») ; objectif (« Ce mémoire a pour objectif de concevoir et d'évaluer… afin d'attribuer chaque propriété au mécanisme qui la produit ») ; méthodologie (« Chaque mécanisme est confronté, sur un ou deux hôtes, à une alternative plus simple, selon des protocoles versionnés avant leur exécution ») ; résultats (deuxième paragraphe, jusqu'à « Aucun avantage mesuré n'est donc propre à l'organisation en agents ») ; contribution (« La contribution est méthodologique et d'ingénierie… ») ; portée (« Ces résultats valent pour un prototype de laboratoire… »).
- **Valeurs conservées (3, toutes déjà au chapitre 4 et dans l'ancien résumé) :** 2 % ; 0,9951 ; 0,4374. Supprimées du résumé, conservées dans le corps : 0,4 ms, 20 ms, 6 %, 1,25, deux à quatre champs sur sept.
- **Contrôle automatique :** `revision/scripts/check_abstracts.py` → Résumé 298 mots, Abstract 275, Bokuse 291 (avant : 571, 527, ≈ 500) ; 7/7 réserves obligatoires présentes en FR et en EN. `first_use_acronyms.py` → 0 première occurrence non développée (F1 développé dans les trois résumés ; MCC et PR-AUC ne figurent plus dans le Bokuse).
- **Bokuse :** réécrit à partir des tournures lingala existantes (phrases E1/E2, magasin d'idempotence, moindre charge, F1 CICIDS2017, H4 réfutée, « litomba », « eanalyser séparément ») ; tournures nouvelles à faire relire : « ekomamaki liboso ya komeka » (versionnés avant l'exécution), « Prototype esalaka mobimba », « résultat moko na moko ezongaka na unité na yango kaka ndambo », « Organisation ya ba agents ememi litomba moko te oyo emekami », « Ba résultats etali kaka prototype ya laboratoire ».
- **H2 (RS-1) :** les résumés disent seulement que « la mémoire de fiabilité produit aussi son effet dans un répartiteur centralisé », formulation neutre qui reste vraie quelle que soit la décision de l'auteur.
- **Compilation :** cycle de référence ; 144 pages (chaque résumé tient désormais sur une page) ; 0 indéfini ; ordre bibliographique vérifié ; seul l'Overfull préexistant. Page PDF 6 contrôlée en image.
- **Commit :** `T-12 : condenser les résumés français, anglais et lingala`.

## T-02c — Acronymes introduits par T-09 et T-10 (Claude)

- `chapitre2_etat_art.tex` (matrice) : « Deux VM » → « Deux machines virtuelles » (VM n'était pas encore défini) ; `chapitre4_implementation.tex` (exemple tracé) : EVTX développé à sa première occurrence avec la formulation de la liste des acronymes. `revision/acronyms_first_use.md` régénéré : 0 première occurrence non développée.

## Corrections demandées par l'auteur le 2026-11-25 (Claude)

1. **Numérotation des références qui persistait dans le PDF.** Cause : `-output-directory=build` faisait lire à pdflatex les fichiers périmés du dossier source (`main.bbl` alphabétique du 12 novembre, `main.toc`, `main.lof`, `main.lot`) au lieu de ceux de `build/`. `build/main.bbl` était correct, mais le PDF utilisait l'ancien ; le contrôle de Codex, comme le mien, vérifiait `build/main.bbl` et non le PDF. **Correction :** retour à la compilation sur place, conforme à l'historique du dépôt (`main.toc`, `main.lof`, `main.lot` sont suivis) : dans `ARIEL_LOGMINER_MEMOIRE_FINAL/`, `pdflatex main` → `bibtex main` → `pdflatex main` ×2. Le PDF de référence est de nouveau `ARIEL_LOGMINER_MEMOIRE_FINAL/main.pdf` ; `build/` n'est plus utilisé. `verify_bibliography_order.py` lit désormais `main.aux` et `main.bbl`. Contrôle dans le PDF : l'introduction cite [1] (NIST SP 800-92), [2] (RFC 5424), [3] (Denning) ; la bibliographie commence par Kent et Souppaya.
2. **Détails de vérification de fichiers retirés** (sans intérêt pour le lecteur) : § 4.5 (« fichiers retéléchargés… empreintes SHA-256 identiques… ») ; § 4.5 (« fichiers vérifiés… sans remettre en cause sa provenance ») ; § matériel (« 8 425 529 344 octets de mémoire (7,8 Gio) » → « 7,8 Gio de mémoire ») ; annexe A.4 (« provenance vérifiée par retéléchargement et identité des SHA-256 » ; « somme des tailles des quatre fichiers : 204 854 155 octets, égale à la taille déclarée par Kaggle »). Conservés, car ils portent un résultat de méthode : l'empreinte de l'état Drain3 (absence de mise à jour du parseur), les contrôles d'intégrité de R3, le principe de traçabilité de l'état de l'art. Les modifications du chapitre 5 sont dans le commit `26a3b7a` (même fichier que le tableau CICIDS).
3. **Paramètres CICIDS2017** : voir `revision/numerical_audit.md` §4 et le tableau `tab:cicids-parametres`.

## RS-1 — Statut de H2 : lecture B appliquée (décision de l'auteur, 2026-11-25)

- **Décision :** l'auteur retient la lecture B (`revision/traceability_matrix.md` §6) : le libellé « soutenue conditionnellement » est conservé, accompagné d'une phrase de transparence.
- **Modifications :** `chapitre6_conclusion.tex`, paragraphe sous le tableau des statuts : le libellé a été choisi après l'exécution ; la règle préfixée d'E-H5 visait l'hypothèse initiale (mémoire + promotion) et concluait à « non tranchée » pour un gain à un seul niveau, faute d'avoir éprouvé la promotion ; cette composante est devenue R3 ; résultat inchangé. `annexes.tex`, tableau de correspondance, ligne H2 : mention de la règle préfixée et du libellé fixé après la scission.
- **Inchangé :** aucun chiffre, aucun autre statut ; les résumés, déjà neutres sur H2, ne sont pas touchés.
- **Compilation :** sur place ; 0 indéfini ; seul l'Overfull préexistant.

## T-11b — Paramètres de HDFS, BGL et CSE-CIC-IDS2018 (Claude, 2026-11-25)

- **Modification :** `chapitre5_resultats.tex`, « Cadre de lecture » : phrase de renvoi (CICIDS2017 → tableau dédié ; HDFS → annexe ; hyperparamètres fixés d'avance, seul le seuil et l'agrégateur HDFS choisis sur la validation) et tableau flottant `tab:parametres-hdfs-bgl-csecic` (unité, séparation, effectifs, part des positifs, éléments ajustés sur l'entraînement, modèles, seuil, graines, référence simple).
- **Preuves :** `revision/numerical_audit.md` §5. Pourcentages recalculés (11 158 / 345 036 = 3,2 % ; 4 001 / 115 012 = 3,5 % ; 1 679 / 115 013 = 1,5 %).
- **Compilation :** sur place ; 146 pages ; 0 indéfini ; seul l'Overfull préexistant. Pages PDF 72 et 73 contrôlées en image (tableau rendu flottant pour éviter une demi-page blanche).

## Synthèses contre les répétitions (Claude, 2026-11-25, demande de l'auteur)

- **Mesure :** `revision/scripts/count_claims.py` (reformulations des constats clés par fichier) et `revision/scripts/find_repetitions.py` (phrases proches entre fichiers, trigrammes, seuil 0,3). Constat : la conclusion concentrait les redites (H4 ×6, routage non tranché ×5, moindre chargé ×5, idempotence ×4) ; la contribution était énoncée presque à l'identique dans l'introduction, l'état de l'art et la discussion.
- **Conclusion** (`chapitre6_conclusion.tex`, 2 506 → 2 180 mots) : le Bilan ne réénumère plus les quatre mécanismes (renvoi aux réponses aux QR) ; la définition « réfutée / non tranchée », reprise mot pour mot de l'introduction, est remplacée par un renvoi ; le paragraphe qui redisait le tableau des statuts (R1, R2, R3, H1, H3, H4) ne garde que la précision propre à H2 (les deux lignes ne se cumulent pas) ; la conclusion générale ne redétaille plus le remplissage du schéma (déjà dans QR1). Corrige aussi l'espace manquante « simulation :dans » introduite par l'édition RS-1. Message final, réserves des QR (9/9) et statuts inchangés.
- **T-13, discussion** (`chapitre6_discussion.tex`) : la section « Nature de la contribution », renommée « Apport au regard de l'état de l'art » (label `sec:nature-contribution` conservé), devient la synthèse en trois groupes « confirme / nuance / propre à ce travail » ; elle ne répète plus la liste des cadres (renvoi au tableau `tab:matrice-positionnement`). Toutes les citations y figuraient déjà dans le mémoire ; la nuance sur la table statique reprend `chapitre5_resultats.tex` l. 497 et 531.
- **État de l'art** (`chapitre2_etat_art.tex`) : retrait des deux phrases dupliquées (« ne propose ni algorithme… », « ne revendique ni la supériorité… »), conservées dans l'introduction et la discussion.
- **Citations multiples** (`main.tex`) : ajout du paquet standard `cite` (tri et compression : « [8, 21, 22, 9] » devient « [8,9,21,22] », « [52, 53, 54] » devient « [52–54] »). Ordre bibliographique toujours vérifié.
- **Effet :** paires de phrases quasi identiques entre fichiers 26 → 19 ; les recoupements restants sont voulus (limites consolidées, rappel de chronologie au § 5.5, citation de l'énoncé de H3 en discussion).
- **Compilation :** sur place ; 146 pages ; 0 indéfini ; seul l'Overfull préexistant. Page PDF 119 contrôlée en image.
