# Tâches de révision — transfert Claude → Codex

**Émetteur :** Claude (audit scientifique), 2026-11-25. **Base :** `revision/audit_remarques.md`, `revision/traceability_matrix.md`.
**Branche :** `revision/corrections-jury-finales`. Ne pas fusionner dans `main` sans l'accord de l'auteur.

## Règles communes à toutes les tâches

1. Une tâche = un commit dont le message commence par l'ID (`T-01 : ...`). Ne pas regrouper.
2. Après chaque tâche qui touche le mémoire : `pdflatex` → `bibtex` → `pdflatex` ×2 dans `ARIEL_LOGMINER_MEMOIRE_FINAL/` (voir `COMMANDES_COMPILATION_LATEX.txt` et les pièges d'environnement dans `revision_reports/HANDOFF.md`). Accepté seulement si : aucune référence ni citation indéfinie ; aucun nouvel `Overfull` (le débordement préexistant de 2,71 pt est toléré).
3. N'écrire dans le retour que des valeurs lues dans un artefact. Une valeur introuvable s'écrit « source non retrouvée » et la tâche passe en `BLOCKED`.
4. Ne modifier ni `revision/audit_remarques.md` ni `revision/traceability_matrix.md` (fichiers de Claude). Le retour se fait dans `revision/codex_implementation.md` (format §10 du protocole : ID, fichiers modifiés, résumé du diff, compilation, preuves consultées, écarts à la spécification, problèmes non résolus, commit).
5. Ne changer aucun statut (tableau 26), score, effectif ni règle de décision. Ne toucher ni au titre, ni aux cinq objectifs, ni aux QR, ni à E1/E2.
6. Statut maximal posé par Codex : `VERIFIED`. Claude passe en `REVIEWED` ; l'auteur clôt en `DONE`.
7. Mettre à jour `revision_reports/HANDOFF.md` après chaque tâche (consigne d'`AGENTS.md`).

## Ordre d'exécution (dépendances)

```
Niveau 0 (indépendantes, mécaniques) : T-01  T-02  T-03  T-04
Niveau 1 (introduction)              : T-07  T-08
Niveau 2 (tableaux, après niveau 0)  : T-05  T-06  T-09  T-10  T-11a
Niveau 3 (conclusion)                : T-15  T-16  T-14
Niveau 4 (en dernier)                : T-12 (FR/EN/Bokuse)   puis T-17 (contrôle final)
Bloquées                             : T-11b (revue Claude de T-11a), RS-1 (arbitrage auteur), T-13 (optionnelle)
```

T-01 vient en premier : il renumérote toutes les citations, et les tâches suivantes doivent être relues sur la nouvelle numérotation. T-12 vient en dernier : le résumé doit refléter l'état final de la conclusion.

## Tableau de suivi

| ID | Remarque | Priorité | Statut | Dépend de |
|---|---|---|---|---|
| T-01 | VWK-06 | Obligatoire | REVIEWED (`a1f76ea`, Codex) | — |
| T-02 | VWK-07 | Obligatoire | REVIEWED (`bf816d1`, `d2099ee` T-02b, `26969b3` T-02c) | — |
| T-03 | VWK-09 | Basse | REVIEWED (`2875c1d`, aucune faute trouvée) | — |
| T-04 | RS-4 | Basse | REVIEWED (`f45177e`) | — |
| T-07 | VWK-01 / RS-2 | Moyenne | VERIFIED (`bcde9f8`, Codex) | — |
| T-08 | VWK-08, VWK-10 | Moyenne | VERIFIED (`5b72730`, Codex ; correctif `2892860` T-08b, Claude) | T-01 |
| T-05 | VWK-11 | Haute | VERIFIED (`1ef28a4`, Codex + finalisation Claude) | T-01 |
| T-06 | VWK-16 | Haute | VERIFIED (`7d6825d`, Claude) | — |
| T-09 | VWK-13, 14, 15 | Haute | VERIFIED (`a833db7`, Claude ; revue de l'auteur souhaitée) | T-01 |
| T-10 | VWK-17 / RS-3, RS-5 | Moyenne | VERIFIED (`6a675f7`, Claude) | — |
| T-11a | VWK-18 (extraction) | Haute | VERIFIED (Claude, `revision/numerical_audit.md`) | — |
| T-11b | VWK-18 (intégration) | Haute | VERIFIED (`26a3b7a` CICIDS2017, `52c36ae` HDFS/BGL/CSE-CIC) | T-11a |
| T-15 | VWK-21 | Moyenne | VERIFIED (`e0f6457`, Claude) | — |
| T-16 | VWK-22 | Basse | VERIFIED (`ce58489`, Claude) | T-15 |
| T-14 | VWK-20 | Haute | VERIFIED (`f6ea739`, Claude) | T-05 |
| T-12 | VWK-02, 03 | Haute | VERIFIED (`9543842`, Claude ; Bokuse aligné sans relecture par un locuteur) | T-14, T-16 |
| T-13 | VWK-19 | Optionnelle | VERIFIED (`acc4336`, demandée par l'auteur ; avec condensation de la conclusion `e4052a0` et tri des citations `15f61c0`) | — |
| T-17 | Contrôle final | Obligatoire | VERIFIED (`revision/final_validation.md`) | toutes |
| RS-1 | Statut de H2 | Critique | VERIFIED (`142cb2b`, lecture B choisie par l'auteur) | — |

---

## T-01 — Ordre numérique des références
- **Priorité :** obligatoire.
- **Problème :** le style `plain-fr-doi` trie par auteur ; la première citation (`nist80092`, `chapitre1_introduction.tex` l. 12) porte le numéro [32].
- **Source :** VWK-06 ; `main.tex` l. 425 ; `plain-fr-doi.bst` l. 1191–1193.
- **Correction attendue :** copier `plain-fr-doi.bst` en `unsrt-fr-doi.bst`. Dans la copie seulement, supprimer `ITERATE {presort}` et `SORT` (et la fonction `presort` si elle n'est plus utilisée). Remplacer `\bibliographystyle{plain-fr-doi}` par `\bibliographystyle{unsrt-fr-doi}`. Ajouter en commentaire dans `main.tex` : « ordre de première citation ; les résumés et pages liminaires ne contiennent aucune citation ».
- **Fichiers :** `ARIEL_LOGMINER_MEMOIRE_FINAL/main.tex`, nouveau `unsrt-fr-doi.bst`.
- **À préserver :** `plain-fr-doi.bst` intact ; format des entrées (petites capitales, DOI, « Consulté le ») ; `references.bib` intact.
- **Preuves nécessaires :** comparaison de l'ordre des `\bibitem` de `main.bbl` avec l'ordre de première apparition des clés dans les `.aux` (script commité dans `revision/scripts/`). Recherche de numéros en dur : `grep -nE '\[[0-9]+\]' chapters/*.tex main.tex`.
- **Acceptation :** `nist80092` = [1], `rfc5424` = [2], `denning1987intrusion` = [3] ; le script confirme l'égalité des deux ordres ; 67 entrées ; aucune citation indéfinie ; inspection visuelle de la page de bibliographie (le format d'une entrée avec DOI est inchangé).

## T-02 — Acronymes développés à la première occurrence
- **Priorité :** obligatoire.
- **Problème :** HIDS, SIEM (`chapitre1_introduction.tex` l. 14), SOC (l. 22), FIPA, CFP (l. 55) et MCC, PR-AUC dans le Bokuse (`main.tex` l. 349) apparaissent sans forme développée à leur première occurrence.
- **Correction attendue :** (1) écrire `revision/scripts/first_use_acronyms.py`, qui lit les sigles de `frontmatter/acronymes.tex` et donne, dans l'ordre de lecture (résumé FR, EN, Bokuse, puis l'ordre des `\include` de `main.tex`), la première occurrence de chacun (fichier, ligne, forme développée présente ou non). Sortie : `revision/acronyms_first_use.md`. (2) Ajouter la forme développée à chaque première occurrence non développée : une fois dans le corps (première occurrence à partir de l'introduction), et une fois dans chaque résumé qui utilise le sigle. Utiliser le développement de `acronymes.tex`, éventuellement suivi d'une glose française entre parenthèses, comme dans la liste.
- **Fichiers :** `main.tex`, `chapters/*.tex`.
- **À préserver :** identifiants internes QR, H, R, EF, E1/E2, OS (non développés) ; noms propres de jeux de données (CICIDS2017, HDFS, BGL) ; le lingala, où l'on ne fait que mettre la forme développée (anglaise ou française) entre parenthèses, sans traduction.
- **Acceptation :** après correction, le rapport du script ne contient aucune première occurrence non développée ; le diff ne contient que des ajouts de formes développées.

## T-03 — Relevé de ponctuation
- **Priorité :** basse.
- **Problème :** demande générale de l'encadreur (VWK-09) ; la phrase d'origine n'existe plus.
- **Correction attendue :** relevé automatique dans `main.tex` et `chapters/*.tex` : doubles espaces dans le texte, espace avant `,` ou `.`, `..` hors `\ldots`, `,,`, guillemets droits `"` dans le texte français, phrase d'item sans ponctuation finale dans une liste où les autres items en ont une. Corriger uniquement les fautes avérées.
- **À préserver :** espaces avant `: ; ! ?` (gérés par `babel-french`) ; code, chemins, `\texttt`.
- **Acceptation :** `revision/codex_implementation.md` liste chaque correction (fichier, ligne, avant, après) ; diff limité à la ponctuation.

## T-04 — Nombre de scénarios de tests
- **Priorité :** basse.
- **Problème :** `chapitre4_implementation.tex` l. 147 annonce « onze scénarios » pour le module du noyau multi-agent ; `tests/test_true_multi_agent.py` contient 17 fonctions `test_`.
- **Correction attendue :** exécuter `python -m pytest tests/test_true_multi_agent.py -q` et consigner la sortie. Déterminer quels tests sont des « scénarios du noyau » : par exemple, `git log` sur le fichier pour voir lesquels ont été ajoutés pendant la révision (E-CNP-RECFP, E-MULTIVM-DYNAMIC). Corriger le nombre, ou reformuler (« dix-sept tests, dont... ») selon ce que montre le fichier.
- **Acceptation :** le nombre écrit correspond à une liste explicite de tests jointe au retour, et tous ces tests passent. Si certains échouent, ne rien modifier et passer en `BLOCKED` avec la sortie.

## T-07 — Définition de « légère »
- **Priorité :** moyenne.
- **Problème :** `chapitre1_introduction.tex` l. 42 annonce qu'il va définir *légère*, mais ne le fait pas (RS-2).
- **Correction attendue :** une phrase insérée après l. 46 ou en fin de l. 55. Elle définit « légère » par trois faits déjà établis dans le mémoire : exécution des fonctions essentielles sur une machine locale, sans cluster (exigence de sobriété opérationnelle, `chapitre3_modele_propose.tex`, paragraphe après le tableau 6) ; modèles d'apprentissage classiques plutôt que modèles profonds (`chapitre2_etat_art.tex` l. 96–98, « le travail privilégie des mécanismes légers ») ; transport par un Redis unique. Renvoyer à la section correspondante.
- **À préserver :** le titre ; aucune revendication de performance (« léger » ne veut pas dire « rapide » : le monolithe est 55–72 fois plus rapide sur microtâches).
- **Acceptation :** une phrase de ≤ 50 mots ; chaque élément a un renvoi vérifiable ; aucune valeur numérique nouvelle.

## T-08 — Transitions et ancrage de la problématique
- **Priorité :** moyenne. **Dépend de :** T-01.
- **Problème :** VWK-08 (sections « Positionnement » l. 42 et « Objectifs » l. 134 sans liaison) ; VWK-10 (la problématique ne cite qu'un travail de 2010).
- **Correction attendue :**
  1. Une phrase de liaison en tête de « Positionnement » (l. 42), par exemple : les termes du titre doivent être fixés avant de formuler la question qui les met en jeu.
  2. Une phrase de liaison en tête de « Objectifs » (l. 134), qui rattache les objectifs aux QR et aux hypothèses.
  3. Problématique, l. 31 et l. 33 : ajouter au plus deux citations de références **déjà présentes** dans `references.bib`, avec **la caractérisation déjà donnée au chapitre 1**. Candidats : `le2022logbased`, `arp2022dos`, `engelen2021troubleshooting` (l. 31, fragilité des scores selon le protocole, ch. 1 l. 96–100 et tableau 5) ; `hmimou2025multiagent` (l. 33 : architectures multi-agents récentes à rôles fixés à la conception, sans comparaison de la politique d'allocation ; tableau 5, ligne Hmimou et al.).
- **À préserver :** pas d'autre transition ; aucune nouvelle entrée bibliographique ; aucune affirmation sur un travail cité qui ne figure pas déjà au chapitre 1.
- **Preuves nécessaires :** pour chaque citation ajoutée, fichier et ligne du chapitre 1 où la même caractérisation apparaît.
- **Acceptation :** ≤ 4 phrases ajoutées ou modifiées en tout ; les preuves de caractérisation figurent dans le retour.

## T-05 — Correspondance objectifs → QR → preuves
- **Priorité :** haute. **Dépend de :** T-01.
- **Problème :** VWK-11 ; le lien objectif → QR → preuve est implicite.
- **Correction attendue :** dans le tableau 1 (`tab:qr-hypotheses`, `chapitre1_introduction.tex` l. 86–103), ajouter une colonne « OS » en tête et une colonne « Preuve » avec des renvois `\ref`, d'après `revision/traceability_matrix.md` §1, colonnes OS, QR, Énoncés et Preuve décisive. Numéroter les objectifs OS1–OS5 dans la liste l. 135–141 (par exemple `label=\textbf{OS\arabic*.}`). Pour la ligne R3 : `OS5 (proposé)`, à valider par l'auteur (marquer `% A VALIDER` en commentaire dans le source). Dans `chapitre6_conclusion.tex`, ajouter une phrase après le tableau 26 qui indique, pour chaque OS, s'il est atteint, d'après la colonne « Statut » de la matrice §2.
- **À préserver :** colonne « Mesure » ; aucun nouveau tableau ; libellés des objectifs inchangés.
- **Acceptation :** le tableau tient dans la largeur (`\small` ou `\footnotesize`) ; tous les `\ref` résolus ; la phrase de conclusion reprend exactement « Atteint », « Atteint partiellement » ou « Partiellement atteint » de la matrice §2 ; OS4 est bien « partiellement atteint (comparaison sans routage non exécutée) ».

## T-06 — Critères d'acceptation des exigences fonctionnelles
- **Priorité :** haute.
- **Problème :** VWK-16 ; EF1–EF9 n'ont ni critère ni preuve.
- **Correction attendue :** ajouter dans `chapitre4_implementation.tex`, § Validation fonctionnelle (l. 145 sq.), un tableau compact « Vérification des exigences fonctionnelles », colonnes : ID | Critère d'acceptation | Preuve | Statut. Contenu : `revision/traceability_matrix.md` §5, colonnes du même nom, en cellules courtes. Les précisions « Non testé » vont en note sous le tableau. Ajouter dans `chapitre3_modele_propose.tex`, après le tableau 6, une phrase de renvoi vers ce nouveau tableau. Vérifier au préalable les deux points listés à la fin du §5 de la matrice (provenance de la capture du tableau de bord ; existence de `correlation_synthetic_summary.json`, que Claude a déjà confirmée).
- **À préserver :** le tableau 6 lui-même ; la distinction EF (fonction) / R (réalisation) / H (hypothèse).
- **Acceptation :** 9 lignes ; chaque preuve est un `\ref` ou un identifiant de campagne présent dans le tableau 28 ; les statuts EF3, EF4 et EF7 sont « partiellement satisfaite », EF6 « satisfaite sur corpus synthétiques », EF8 « vérifiée fonctionnellement ; utilisabilité non évaluée » ; aucune contradiction avec le tableau 26 (R1 partielle ⇔ EF3 et EF7 partielles).

## T-09 — Matrice comparative de l'état de l'art
- **Priorité :** haute. **Dépend de :** T-01. **Revue Claude obligatoire** avant `VERIFIED`.
- **Problème :** VWK-14 et VWK-15 (aucune grille de critères ; l'ancien tableau de positionnement a été supprimé) ; VWK-13 (lisibilité des tableaux 3 et 5).
- **Correction attendue :**
  1. Ajouter un tableau dans `chapitre2_etat_art.tex` § Positionnement et synthèse, après le tableau 5. Lignes : Wazuh, OpenSearch Security Analytics, LogAI, Hmimou et al., AAFID, Ariel Logminer. Colonnes : autonomie des agents ; allocation des tâches ; distribution ; hétérogénéité des formats ; corrélation ; robustesse/reprise ; validation expérimentale contrôlée. Valeurs : ✓, ✗, partiel, n.d. (non documenté).
  2. Chaque cellule d'un système externe s'appuie sur une phrase **déjà présente** dans le chapitre 1 (l. 104, 113–131, 219–237) ou sur la source citée, consultée et nommée dans le retour. Sinon : n.d.
  3. Ligne Ariel Logminer, à partir des statuts vérifiés seulement : autonomie bornée (ch1 l. 46) ; allocation Contract Net (sans avantage sur le moindre chargé) ; distribution « partiel » (2 VM, Redis central) ; hétérogénéité « formats lus séparément » ; corrélation « corpus synthétiques » ; reprise ✓ (via le magasin d'idempotence) ; validation contrôlée ✓ (ablations versionnées).
  4. Légende obligatoire : « Fonctions documentées dans les sources citées ; aucune comparaison expérimentale n'est réalisée avec ces systèmes. » Ajouter une phrase d'analyse critique sous le tableau, sans conclusion de supériorité.
  5. Tableaux 3 et 5 : raccourcir les cellules de plus de ~15 mots et reporter les précisions dans le texte. Ne supprimer aucune information.
- **À préserver :** les tableaux 2, 3, 4 et 5 ; aucune nouvelle entrée bibliographique sans validation de l'auteur.
- **Preuves nécessaires :** dans `revision/codex_implementation.md`, pour chaque cellule externe, la source (fichier et ligne du chapitre 1, ou URL de la documentation citée).
- **Acceptation :** ≤ 1 page ; aucune cellule sans source ; la ligne Ariel Logminer est cohérente avec le tableau 26 et la section `sec:limites` ; Claude a passé la tâche en `REVIEWED`.

## T-10 — Exemple d'exécution tracé de bout en bout
- **Priorité :** moyenne (remarque facultative de l'encadreur, mais les artefacts existent).
- **Problème :** VWK-17 ; risques RS-3 (divergence H/M, rupture incident) et RS-5 (données personnelles).
- **Correction attendue :**
  1. Écrire `revision/scripts/extract_e2e_example.py`. Il **lit seulement** (aucune ré-exécution) : `experiments/phase_final_scientific_consolidation/raw/multisource_cnp_model_inference_20260911T003432Z_unit_trace.csv` et `..._cnp_messages.jsonl` du même run. Il sélectionne l'unité `windows_event` n° 151 pour les conditions H et M, puis extrait : l'unité brute (champ `raw_unit` du CFP), l'adaptateur, les champs normalisés (remplis ou vides), la famille routée, le modèle recommandé et le modèle chargé, `inference_executed`, le score, `is_anomaly`, les messages (CFP, REFUSE, PROPOSE avec les composantes d'utilité, AWARD, ACCEPT, RESULT, FEEDBACK, REJECT), le `task_id`, le `contract_id` et la clé d'idempotence. Vérifier que les messages des contrats de l'unité 151 existent bien dans le jsonl du run 003432Z (Claude ne l'a vérifié que pour le run `multisource_cnp_20260910T095810Z`). Si ce n'est pas le cas, utiliser ce run-là pour les messages, sans le mélanger au run 003432Z, et l'écrire.
  2. Ajouter dans `chapitre4_implementation.tex`, après § Pipeline d'inférence, un paragraphe ou un encadré « Exemple tracé » (≤ 1,5 page), structuré selon les dix points du protocole §4.3.
  3. Montrer la divergence : sous H, la règle `severity_candidate_rule` produit une anomalie candidate (score 0,65) ; sous M, l'Isolation Forest chargé ne la signale pas (score −0,0515). Dire que l'exemple illustre la traçabilité, non la qualité de détection.
  4. Déclarer les ruptures : le lien anomalie → incident n'est reconstruit que par hôte, source et fenêtre, car les incidents ne portent pas d'identifiant d'unité (renvoi `sec:r1-lineage`) ; dans ces runs, M = A = L = 1 (renvoi ch1 l. 53).
  5. Masquer le nom d'hôte et le SID utilisateur (par exemple `<hôte>`, `S-1-5-21-…-1001`), sauf validation explicite de l'auteur.
- **À préserver :** aucune valeur absente des artefacts ; aucun parcours continu fabriqué.
- **Acceptation :** la sortie du script est jointe au retour, et chaque valeur de l'encadré s'y retrouve ; run, `task_id` et `contract_id` cités ; divergence H/M et rupture déclarées ; identifiants personnels masqués.

## T-11a — Extraction des paramètres de protocole (audit numérique, partie 1)
- **Priorité :** haute.
- **Problème :** VWK-18 ; le tableau 9 ne donne ni tailles, ni proportions, ni séparations, ni prétraitements, ni sélection des hyperparamètres.
- **Correction attendue :** créer `revision/numerical_audit.md` (protocole §4.2). Pour chaque axe du tableau 9 (CICIDS2017 aléatoire, temporel, holdout par scénario, version corrigée ; HDFS ; BGL ; CSE-CIC-IDS2018 ; routeur ; spécialisation ; multiformat ; multi-agent ; multi-VM ; corrélation), relever depuis les manifestes, configurations, `summary.json` et `PROTOCOLE.md` : jeu et version ; unité ; effectifs train/validation/test ; positifs par partition ; stratégie de séparation ; prétraitements ajustés sur l'entraînement ; hyperparamètres et méthode de sélection ; seuil ; baseline ; graines/répétitions ; métriques ; run ID ; fichier source. Pour chaque valeur : chemin et champ. Une valeur absente s'écrit « source non retrouvée ». **Aucune modification du mémoire dans cette tâche.**
- **Acceptation :** chaque cellule a une source ou porte « source non retrouvée » ; les effectifs déjà cités au chapitre 4 (par exemple BGL 19 908 / 2 885, CICIDS corrigé 2 100 814 flux) concordent ou l'écart est signalé.

## T-11b — Intégration des protocoles détaillés
- **Statut :** BLOCKED jusqu'à la revue de T-11a par Claude, puis l'arbitrage de l'auteur sur les cellules « source non retrouvée ».
- **Spécification provisoire :** remplacer ou compléter le tableau 9 par deux tableaux compacts (détection ; campagnes de mécanismes), sans dépasser la largeur, avec les protocoles complets renvoyés aux sections du chapitre 4 et à l'annexe.

## T-15 — Perspectives hiérarchisées
- **Priorité :** moyenne.
- **Problème :** VWK-21.
- **Correction attendue :** réorganiser `chapitre6_conclusion.tex` l. 76–80 en trois groupes titrés (`\paragraph`) :
  1. **Consolidation scientifique** : comparaison avec et sans routage (H3) ; négociation sous défaillances et à plus grande échelle ; corrélation sur incidents authentifiés ; extension des protocoles temporels et open-set ; BGL avec anomalies sur templates connus ; futures campagnes à données corrigées et règles préfixées.
  2. **Extension fonctionnelle** : analyse conjointe système et réseau avec ECS ou OCSF ; gouvernance avec candidats issus des retours de l'analyste.
  3. **Industrialisation** : réplication du transport, partition et basculement, chiffrement, contrôle d'accès, secrets, observabilité.

  Dans chaque groupe, l'ordre suit la dépendance. Garder la phrase « Ces expériences ne garantissent pas un résultat favorable... » et la phrase finale sur la traçabilité.
- **À préserver :** toutes les perspectives actuelles, sans ajout ni retrait. Le classement de la négociation distribuée en « consolidation » est un choix de l'auditeur, que l'auteur peut changer.
- **Acceptation :** une liste de contrôle « perspective d'origine → groupe » est jointe au retour et couvre 100 % des perspectives ; l'industrialisation est présentée comme non validée.

## T-16 — Ce qui reste à démontrer
- **Priorité :** basse. **Dépend de :** T-15.
- **Correction attendue :** une phrase à la fin du dernier paragraphe de `chapitre6_conclusion.tex` (l. 88), qui énumère ce qui reste à démontrer en reprenant le groupe « Consolidation scientifique » de T-15 (routage contre chaîne sans routage ; bénéfice de l'analyse conjointe ; négociation sous défaillances ; corrélation sur incidents réels).
- **Acceptation :** une phrase, ≤ 50 mots, aucune nouvelle perspective.

## T-14 — Réponses aux QR synthétiques
- **Priorité :** haute. **Dépend de :** T-05.
- **Problème :** VWK-20.
- **Correction attendue :** pour chaque QR de `chapitre6_conclusion.tex` l. 16–33, quatre items courts : **Réponse** ; **Preuve décisive** (`\ref` + identifiant de campagne, d'après `traceability_matrix.md` §3) ; **Portée et limite** ; **Statut**. Au plus deux valeurs numériques par QR. Les détails chiffrés restent au chapitre 4 et sont rappelés par renvoi.
- **Réserves à conserver mot pour mot ou presque :** « sous la politique d'attribution d'origine » ; « la correction n'est pas confirmée selon la règle préenregistrée » ; « réfutée dans un seul processus » ; « sous un protocole conçu après lecture du premier » ; « non attribuable aux agents » ; « la comparaison avec la même chaîne sans routage n'a pas été exécutée » ; « réfutée sous son critère préenregistré... et n'est pas établie ailleurs » ; « il ne constitue pas une découverte ».
- **À préserver :** le libellé actuel de H2 (ne pas anticiper RS-1) ; statuts identiques au tableau 26.
- **Acceptation :** ≤ 120 mots par QR ; toutes les réserves de la liste sont présentes ; aucun statut modifié ; tous les `\ref` résolus.

## T-12 — Résumés compacts (FR, EN, Bokuse)
- **Priorité :** haute. **Dépend de :** T-14, T-16. **Bokuse : READY** sur autorisation explicite de l'auteur le 2026-11-25 ; l'alignement par Codex ne vaut pas relecture linguistique indépendante par un locuteur.
- **Problème :** VWK-02 et VWK-03 ; 571 mots (FR) et 527 (EN), cinq paragraphes, neuf valeurs.
- **Correction attendue :** réécrire le résumé FR, puis l'abstract EN en traduction fidèle. Un ou deux paragraphes, 250–300 mots, dans l'ordre : contexte → problème (E1/E2) → objectif → méthodologie (alternatives simples, protocoles versionnés, un ou deux hôtes) → principaux résultats → contribution et portée. Valeurs conservées : au plus trois, prises parmi celles déjà présentes (proposition : 0,9951 → 0,4374 pour CICIDS2017 ; « environ 2 % » de surcoût intra-tâche). Aucune nouvelle valeur.
- **Réserves obligatoires :** H4 réfutée *sous son critère préenregistré* ; rattachement unité par unité *partiel* ; aucun avantage mesuré propre à l'organisation en agents ; reprise due au magasin d'idempotence ; validité limitée au laboratoire et aux sources analysées séparément ; corrélation évaluée sur scénarios synthétiques.
- **À préserver :** mots-clés ; libellé actuel de H2 tant que RS-1 n'est pas arbitré.
- **Acceptation :** FR et EN ≤ 300 mots (`wc -w` sur le source sans commandes) ; les six éléments sont identifiables (liste dans le retour avec la phrase qui porte chacun) ; toutes les réserves obligatoires sont présentes ; le FR et l'EN contiennent les mêmes affirmations ; le Bokuse est aligné sur ces mêmes affirmations, avec mention explicite de l'absence de relecture linguistique indépendante.

## T-13 — Synthèse « confirme / nuance / apporte » (optionnelle)
- **Statut :** TODO (non transmise). Seulement si l'auteur la demande : un paragraphe de ≤ 120 mots en fin de `sec:nature-contribution`, sans nouvelle citation.

## T-17 — Contrôle final
- **Statut :** TODO. Quand toutes les tâches transmises sont `VERIFIED` : compilation propre ; liste des avertissements ; comparaison des pages modifiées avec `build/main.pdf` actuel (143 p.) ; régénération du PDF de référence (RS-6) ; rapport dans `revision/final_validation.md`.

## RS-1 — Statut de H2 (arbitrage de l'auteur)
- **Statut :** BLOCKED. Ne rien modifier. Les deux lectures sont décrites dans `revision/traceability_matrix.md` §6. Une fois la décision prise, Claude rédigera une spécification T-18.
