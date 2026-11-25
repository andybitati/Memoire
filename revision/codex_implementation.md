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
- **Commit prévu :** `T-03 : consigner le relevé de ponctuation`.

