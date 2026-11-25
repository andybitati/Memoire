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
- **Commit :** `T-01 : ordonner la bibliographie par première citation` (commit de la présente étape).

