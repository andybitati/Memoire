# Audit des remarques de l'encadreur — phase zéro

**Auditeur :** Claude (audit scientifique), protocole `revision_reports/CORRECTIONS_RESTANTES_JURY.md` v2.0, §2.
**Date :** 2026-11-25. **Branche :** `revision/corrections-jury-finales` (issue de `main` à `3948922`).
**Portée :** constat seulement. Aucun fichier du mémoire n'a été modifié.

## 0. Sources vérifiées et constats préalables

| Élément | Constat vérifié | Preuve |
|---|---|---|
| PDF annoté | `ARIEL_LOGMINER_MEMOIRE_FINAL/Memoire_Ariel_Logminer_Final - MOD VWK.pdf`, 148 pages, 22 annotations *Highlight* de Vianney Kambale, toutes avec commentaire. | Extraction PyMuPDF des annotations (texte surligné + commentaire). |
| Version annotée | C'est la rédaction du **23 septembre 2026** : même `CreationDate`, même nombre de pages que `Memoire_Ariel_Logminer_Final.pdf`. Seule la `ModDate` (2026-11-22) diffère. **Les remarques visent donc l'ancienne rédaction**, et leurs numéros (Table 1.1, 4.1, 7.12...) ne correspondent plus à la version actuelle. | `pdfinfo` sur les deux fichiers. |
| Version courante | `ARIEL_LOGMINER_MEMOIRE_FINAL/main.pdf` (143 p.) et `build/main.pdf` (143 p.) ont un **texte identique** (`pdftotext` + `cmp`) ; créés le 2026-11-12 23:03 à partir de `main.tex` (commit `37135ac`). | `pdfinfo`, `cmp`. |
| Anomalie de fichier | `main.pdf` a une `ModDate` du 2026-11-16 et `pdftotext` signale 5 flux *flate* corrompus. Le texte reste lisible et identique à `build/main.pdf`. | Sortie de `pdftotext`. |
| Sources | `main.tex` + `chapters/*.tex`, `frontmatter/*.tex`, `references.bib`, style `plain-fr-doi.bst` (BibTeX). | `main.tex` l. 425–426. |
| Compilation | Le dernier `main.log` : aucune référence ni citation indéfinie ; un seul `Overfull \hbox` de 2,71 pt (préexistant, noté dans HANDOFF). | `grep` sur `main.log`. |

Codes de statut : **résolu**, **partiel**, **ouvert**, **obsolète** (la cible n'existe plus), **indéterminé**.
Risque scientifique : **élevé** (risque d'altérer une conclusion ou un statut), **moyen** (risque de surinterprétation ou de traçabilité), **faible** (forme).

## 1. Synthèse

| ID | Objet | Statut | Risque | Tâche |
|---|---|---|---|---|
| VWK-01 | Titre | Partiel (terme « légère » non défini) | Moyen | T-07 |
| VWK-02 | Résumé : structure et compacité | Partiel | Moyen | T-12 |
| VWK-03 | Paragraphe d'évaluation du résumé | Partiel (fusionné avec VWK-02) | Moyen | T-12 |
| VWK-04 | Phrase cassée « 89,8081 » | Résolu | — | — |
| VWK-05 | Numérotation de la conclusion | Résolu | — | — |
| VWK-06 | Ordre numérique des références | Ouvert | Faible | T-01 |
| VWK-07 | Acronymes à la première occurrence | Ouvert | Faible | T-02 |
| VWK-08 | Transitions de l'introduction | Partiel | Faible | T-08 |
| VWK-09 | Ponctuation | Obsolète à l'emplacement signalé ; reste une demande générale | Faible | T-03 |
| VWK-10 | Problème scientifique central, travaux récents | Partiel | Moyen | T-08 |
| VWK-11 | Correspondance objectifs–QR–hypothèses–expériences | Partiel | Moyen | T-05 |
| VWK-12 | Contribution scientifique originale | Résolu | Faible | — (voir VWK-15) |
| VWK-13 | Lisibilité de la Table 1.1 | Obsolète (tableau supprimé) ; préoccupation reportée sur les tableaux 3 et 5 | Faible | T-09 |
| VWK-14 | Analyse critique par critères communs | Partiel | Moyen | T-09 |
| VWK-15 | Matrice comparative avec 2–3 systèmes | Ouvert (régression : l'ancien tableau 1.3 a été supprimé) | Moyen | T-09 |
| VWK-16 | Critères d'acceptation des exigences fonctionnelles | Ouvert | Moyen | T-06 |
| VWK-17 | Exemple d'exécution de bout en bout | Ouvert ; artefacts disponibles | Moyen | T-10 |
| VWK-18 | Détails des protocoles par jeu de données | Partiel | Élevé | T-11 |
| VWK-19 | Dimension analytique de la discussion | Résolu en grande partie | Faible | T-13 (optionnelle) |
| VWK-20 | Réponses aux QR synthétiques et vérifiables | Partiel | Moyen | T-14 |
| VWK-21 | Perspectives hiérarchisées | Partiel | Faible | T-15 |
| VWK-22 | Formulation finale de la contribution, des limites et de ce qui reste à démontrer | Partiel (mineur) | Faible | T-16 |

Bilan : **2 résolues**, **1 résolue en grande partie**, **1 résolue sur le fond**, **2 obsolètes à l'emplacement visé**, **11 partielles**, **5 ouvertes**. Hors annotations, l'audit relève **6 risques** (section 3), dont un conflit de statut sur H2 à faire arbitrer par l'auteur.

## 2. Fiches par remarque

### VWK-01 — Titre
- **Origine :** p. 1 du PDF annoté, surlignage du titre.
- **Remarque :** titre long et chargé ; vérifier que « autonome », « distribué », « intelligent », « multitâche » correspondent à des propriétés démontrées ; formulation plus concise.
- **Exigence attendue :** titre dont chaque terme est démontré, plus concis.
- **Position actuelle :** `main.tex` l. 186–193 (page de garde) et l. 78 (`pdftitle`) : « Architecture multi-agents légère pour l'analyse de journaux système et réseau hétérogènes — Conception et évaluation en laboratoire d'Ariel Logminer ».
- **Statut :** **partiel**.
- **Preuve :** les quatre termes contestés ont disparu du titre et du source (`grep -i "multit[aâ]che|agents intelligents|Détection autonome"` : aucune occurrence). `chapitre1_introduction.tex` l. 42 annonce que le titre qualifie l'architecture de *multi-agents* et de *légère*, et les journaux d'*hétérogènes*. Les paragraphes suivants (l. 44–55) définissent « hétérogénéité », « agent », « autonomie », « distribué » et « anomalie », **mais pas « légère »**. La « sobriété opérationnelle » (`chapitre3_modele_propose.tex`, exigences non fonctionnelles, après le tableau 6) en est l'équivalent le plus proche, mais aucun texte ne fait le lien.
- **Fichiers :** `chapters/chapitre1_introduction.tex` l. 42–55.
- **Risque :** moyen. Le titre utilise un terme non défini. C'est exactement ce que la remarque reprochait aux anciens termes.
- **Correction minimale :** une phrase dans le paragraphe « Positionnement et définition opérationnelle des termes » qui définit « légère » par des propriétés vérifiées (exécution sur un hôte sans cluster, modèles classiques, Redis local) et renvoie à l'exigence de sobriété opérationnelle. Le titre ne change pas (contrainte 8).
- **Critère d'acceptation :** chaque qualificatif du titre (multi-agents, légère, hétérogènes, laboratoire) a une définition opérationnelle dans l'introduction, et chaque élément de cette définition s'appuie sur un fait déjà établi dans le mémoire.

### VWK-02 — Résumé : structure et compacité
- **Origine :** p. 6, surlignage « Résumé ».
- **Remarque :** résumé trop détaillé et trop chiffré ; le structurer autour de : contexte, problème, objectif, méthodologie, principaux résultats, contribution ; ne garder que les chiffres indispensables ; en faire un texte « compact ».
- **Position actuelle :** `main.tex` l. 276–298 (FR), 301–323 (EN), 326–389 (lingala).
- **Statut :** **partiel**.
- **Preuve :** le résumé a été réécrit, mais il compte encore **571 mots** en 5 paragraphes (FR, `sed -n 279,290p | wc -w`) et **527 mots** (EN). Il contient encore 9 valeurs numériques (0,4 ms ; 2 % ; 20 ms ; 6 % ; 1,25 ; 0,9951 ; 0,4374 ; deux à quatre / sept champs ; p implicite). Contexte, question et méthode sont au §1 ; les résultats occupent les §2 à §4 ; limites et contribution sont au §5. **L'objectif n'est pas énoncé séparément.**
- **Fichiers :** `main.tex` (trois résumés).
- **Risque :** moyen. En compressant, on risque de supprimer une réserve (H4 réfutée *sous son critère préenregistré* ; R1 partielle ; +25 % non confirmé) et de rendre le résumé plus affirmatif que les résultats.
- **Correction minimale :** voir T-12. Un seul bloc (ou deux paragraphes) de 250 à 300 mots, dans l'ordre contexte → problème → objectif → méthode → résultats → contribution et portée. Il garde au plus deux ou trois valeurs, toutes tirées du texte actuel. Les trois langues doivent rester alignées ; la version lingala doit être relue par un locuteur (décision D3 en attente).
- **Critère d'acceptation :** le FR et l'EN comptent ≤ 300 mots ; les six éléments sont identifiables ; chaque valeur conservée figure déjà au chapitre 4 ; ces réserves restent présentes : réfutation de H4 sous critère préenregistré, rattachement R1 partiel, absence d'avantage propre aux agents, validité limitée au laboratoire.

### VWK-03 — « Rends cette partie un texte compact »
- **Origine :** p. 6, surlignage du paragraphe d'évaluation (« L'évaluation met particulièrement en évidence... 0,995142 ± 0,001013, IC [0,993884 ; 0,996400]... »).
- **Position actuelle :** `main.tex` l. 286 (§ « En détection... »).
- **Statut :** **partiel**. Le paragraphe est réécrit et ne contient plus d'IC ni d'écart-type, mais il reste un paragraphe distinct et chiffré.
- **Preuve :** `main.tex` l. 286 (0,9951 → 0,4374).
- **Risque / correction / acceptation :** traitée avec VWK-02 (T-12).

### VWK-04 — Phrase cassée après « 89,8081 »
- **Origine :** p. 7.
- **Remarque :** information manquante après « 89,8081 » ; rétablir le pourcentage et vérifier la concordance avec les résultats BGL.
- **Position actuelle :** la phrase BGL a disparu des trois résumés. Le résultat figure en `chapitre5_resultats.tex` l. 157 et 166 (rendu PDF : « 17 879 événements, soit 89,81 % »).
- **Statut :** **résolu**.
- **Preuve :** (1) la cause (`%` non échappé, arbitrage A4 d'`INTEGRATION_CONFLICTS.md`) est corrigée : `grep -nE '[0-9]%'` sur `main.tex` et `chapters/*.tex` ne trouve rien. (2) Concordance vérifiée dans l'artefact `experiments/phase_dataset_strengthening/raw/ds_bgl_known_unknown_20260910T082706Z__bgl_group_metrics.csv` : Histogram F1 = 0,9136975, UnknownTemplateBaseline F1 = 0,2778848, groupe UNKNOWN_TEMPLATE n = 17 879 sur 19 908, soit 89,808 %.
- **Risque :** aucun.

### VWK-05 — Numérotation de la conclusion
- **Origine :** p. 18 (table des matières : « 7.11 Bilan... 7.17 »).
- **Position actuelle :** `chapters/chapitre6_conclusion.tex` l. 1–3 (`\chapter*` + `\addcontentsline`), sections `\section*`.
- **Statut :** **résolu**.
- **Preuve :** `main.toc` : « Conclusion générale et perspectives » (p. 96), puis Bilan, Réponse aux questions de recherche, Statut..., Limites, Perspectives, Conclusion générale, toutes sans numéro.
- **Risque :** aucun.

### VWK-06 — Ordre numérique des références
- **Origine :** p. 24, surlignage « [14] » ; commentaire : la première référence citée doit porter le numéro [1].
- **Position actuelle :** `main.tex` l. 425 `\bibliographystyle{plain-fr-doi}` ; `plain-fr-doi.bst` l. 1191–1193 (`ITERATE {presort}` puis `SORT`).
- **Statut :** **ouvert**.
- **Preuve :** `main.bbl` est trié alphabétiquement ([1] = `amershi2019software`, [2] = `kafka2026semantics`). La première citation du corps (`chapitre1_introduction.tex` l. 12, `nist80092`) porte le numéro **[32]**. Aucun `\cite` dans `main.tex` (résumés) ni dans `frontmatter/` ; aucun `\cite` dans une légende (la liste des tableaux et celle des figures ne contiennent aucune citation). Les 67 entrées de `references.bib` sont toutes citées.
- **Fichiers :** `main.tex` l. 425 ; nouveau style dérivé de `plain-fr-doi.bst`.
- **Risque :** faible, mais deux pièges : (a) un `\cite` dans une légende sans titre court remonterait dans la liste des tableaux, en tête de document ; (b) le passage d'un `.bst` trié à un `.bst` non trié change tous les numéros. Il faut donc vérifier qu'aucun texte ne cite « [n] » en dur.
- **Correction minimale :** voir T-01. Copier `plain-fr-doi.bst` en `unsrt-fr-doi.bst`, supprimer `ITERATE {presort}` et `SORT` (c'est la différence documentée entre `plain` et `unsrt`), puis pointer `\bibliographystyle` sur le nouveau fichier. Le style d'origine n'est pas modifié. Convention retenue : ordre de première apparition dans le flux du document. Comme les résumés et les pages liminaires ne contiennent aucune citation, [1] tombe dans l'introduction.
- **Critère d'acceptation :** dans `main.bbl`, `\bibitem{nist80092}` est le premier, `rfc5424` le deuxième, `denning1987intrusion` le troisième ; l'ordre des `\bibitem` est égal à l'ordre de première apparition dans les `.aux` ; aucune citation indéfinie ; aucun nombre « [n] » en dur ; le format des entrées (auteurs, DOI) est inchangé.

### VWK-07 — Acronymes développés à la première occurrence
- **Origine :** p. 24, surlignage « HIDS ou les SIEM ».
- **Position actuelle :** `chapitre1_introduction.tex` l. 14 : « les HIDS et les SIEM » non développés. La liste `frontmatter/acronymes.tex` (l. 68, 135) les définit.
- **Statut :** **ouvert**.
- **Preuve :** première occurrence de HIDS, SIEM et SOC (l. 22), FIPA et CFP (l. 55) sans forme développée. Dans le Bokuse (`main.tex` l. 349), MCC et PR-AUC apparaissent sans définition. Les autres acronymes de la liste (128 lignes) n'ont pas été vérifiés un par un : c'est l'objet de T-02.
- **Fichiers :** `chapitre1_introduction.tex`, `chapitre2_etat_art.tex`, `main.tex` (résumés), `frontmatter/acronymes.tex`.
- **Risque :** faible.
- **Correction minimale :** voir T-02. Développer chaque acronyme technique à sa première occurrence dans le corps (introduction), et dans chaque résumé où il apparaît. Ne pas développer les identifiants internes QR, H, R, EF, E1/E2, mais vérifier qu'ils sont définis avant leur premier usage.
- **Critère d'acceptation :** un script liste, pour chaque sigle de `acronymes.tex`, sa première occurrence dans l'ordre de lecture (résumé FR, puis EN, puis lingala, puis introduction et chapitres) ; chaque première occurrence porte la forme développée.

### VWK-08 — Transitions dans l'introduction
- **Origine :** p. 24, « Contexte général et justification du sujet ».
- **Position actuelle :** l'introduction suit l'ordre contexte → problématique → positionnement et termes → E1/E2 et question centrale → QR → hypothèses et exigences → objectifs → démarche → contributions → organisation (`chapitre1_introduction.tex` l. 8–170).
- **Statut :** **partiel**.
- **Preuve :** des transitions existent (l. 62 « La problématique conduit à opposer... » ; l. 84 « Ces questions n'appellent pas le même type de preuve » ; l. 117). En revanche, « Positionnement » (l. 42) et « Objectifs » (l. 134) commencent sans lien avec la section précédente. Les objectifs viennent **après** les hypothèses, ce qui est conforme au §6.2 du protocole.
- **Risque :** faible.
- **Correction minimale :** deux phrases de liaison seulement, une en tête de « Positionnement » et une en tête de « Objectifs ». Pas de phrase de transition systématique (§6.2).
- **Critère d'acceptation :** au plus deux phrases ajoutées ; aucune nouvelle affirmation ; la chaîne contexte → lacune → problématique → E1/E2 → QR → H → objectifs → méthode se lit sans rupture.

### VWK-09 — Ponctuation
- **Origine :** p. 25, surlignage « essentielle : ».
- **Position actuelle :** la phrase d'origine (« Elle impose cependant une prudence essentielle : ce qui est atypique... », `orig.txt` l. 856) n'existe plus. Le contenu est repris en `chapitre1_introduction.tex` l. 18 sous une autre forme.
- **Statut :** **obsolète** à l'emplacement signalé. La remarque générale (« petites erreurs de ponctuation ») reste **indéterminée** : aucun relevé systématique n'a été fait.
- **Risque :** faible.
- **Correction minimale :** voir T-03. Relevé automatique (doubles espaces, espace avant virgule ou point, ponctuation doublée, guillemets non français), puis correction des seules fautes démontrées. Avec `babel-french`, l'espace avant « : ; ! ? » est géré automatiquement et ne doit pas être modifié.
- **Critère d'acceptation :** liste des corrections avec fichier et ligne ; aucune modification de sens ; diff limité à la ponctuation.

### VWK-10 — Problème scientifique central, travaux récents
- **Origine :** p. 26, « Problématique ».
- **Remarque :** mieux identifier le problème scientifique central ; quelle limitation des approches existantes justifie l'architecture ; s'appuyer sur des travaux récents et représentatifs.
- **Position actuelle :** `chapitre1_introduction.tex` l. 29–35.
- **Statut :** **partiel**.
- **Preuve :** le problème central est désormais explicite (l. 33 : les propriétés sont « souvent attribuées à l'organisation en agents », alors que chacune « repose sur un mécanisme plus simple » ; « tant que ces deux explications ne sont pas départagées... »). Mais la problématique ne cite qu'un travail, `sommer2010outside` (2010). Les travaux récents qui fondent ce manque sont déjà dans la bibliographie et décrits au chapitre 1 (`hmimou2025multiagent` : « rôles fixés à la conception ; aucune comparaison de la politique d'allocation », tableau 5 ; `le2022logbased`, `arp2022dos`, `engelen2021troubleshooting`, `zhang2025aiops`), mais ne sont pas cités ici.
- **Risque :** moyen. Ajouter une caractérisation de travail cité que le chapitre 1 ne contient pas reviendrait à inventer une citation.
- **Correction minimale :** voir T-08. Deux phrases au plus, en l. 31 et 33, qui citent ces références existantes **avec exactement la caractérisation déjà donnée au chapitre 1**.
- **Critère d'acceptation :** aucune nouvelle entrée bibliographique ; chaque nouvelle citation de la problématique renvoie à une affirmation déjà présente au chapitre 1 (fichier et ligne indiqués dans le retour Codex).

### VWK-11 — Correspondance objectifs–QR–hypothèses–expériences
- **Origine :** p. 30, « Objectif général et objectifs spécifiques ».
- **Remarque :** dix objectifs spécifiques, périmètre trop large ; établir une correspondance explicite objectif → QR → hypothèse → expérience, pour vérifier l'atteinte des objectifs dans la conclusion.
- **Position actuelle :** `chapitre1_introduction.tex` l. 134–141 (**cinq** objectifs « alignés sur les questions de recherche ») ; tableau 1 `tab:qr-hypotheses` (l. 86–103 : QR → H/R → mesure) ; tableau 29 `tab:correspondance-hypotheses` (annexe : H/R → campagnes) ; tableau 26 `tab:statut-hypotheses` (conclusion).
- **Statut :** **partiel**.
- **Preuve :** le périmètre a été réduit de 10 à 5 objectifs. La correspondance objectif ↔ QR n'est qu'implicite (même rang). Aucun tableau ne relie l'objectif à la section de preuve. La conclusion ne dit pas explicitement si chaque objectif est atteint. L'objectif 5 (documentation des données, paramètres et artefacts) est transversal et n'a pas de QR propre.
- **Risque :** moyen. Il faut éviter d'inventer des liens : par exemple, l'objectif 2 « concevoir une architecture... de délégation » n'a pas de mesure de délégation propre en dehors des tests fonctionnels.
- **Correction minimale :** voir T-05. Ajouter une colonne « Objectif » (OS1–OS5) et une colonne « Preuve » (renvoi de section ou de tableau) au tableau 1, **sans nouveau tableau**. Les liens se trouvent dans `revision/traceability_matrix.md` §2. Dans la conclusion, une phrase par objectif ou une colonne au tableau 26 (au choix de l'auteur) suffit.
- **Critère d'acceptation :** chaque OS est relié à au moins une QR et à au moins un renvoi de preuve qui compile ; l'OS5 est déclaré transversal (preuves : annexe A.3–A.4) ; aucun lien absent de `traceability_matrix.md`.

### VWK-12 — Contribution scientifique originale
- **Origine :** p. 33, « Contributions du travail ».
- **Position actuelle :** `chapitre1_introduction.tex` l. 157–163 ; `chapitre6_discussion.tex` l. 136 sq. (`sec:nature-contribution`) ; `chapitre2_etat_art.tex` l. 245–247.
- **Statut :** **résolu**.
- **Preuve :** le texte distingue la réplication de critiques publiées (détection) et la « part propre » (comparaisons architecturales exécutées : idempotence transposée, moindre chargé, mémoire sous fiabilité hétérogène). Il précise aussi que la nouveauté tient à la mesure dans une même chaîne, non à un constat théorique.
- **Risque :** faible. La demande « quelles propriétés distinguent Ariel Logminer des solutions antérieures » se recoupe avec VWK-15 (matrice absente).

### VWK-13 — Lisibilité de la Table 1.1
- **Origine :** p. 57, « Table 1.1 — Comparaison des principales familles d'approches ».
- **Position actuelle :** ce tableau n'existe plus (`main.lot` : aucun titre correspondant).
- **Statut :** **obsolète**. La même préoccupation s'applique aux tableaux denses en `\scriptsize` du chapitre 1 : tableau 3 `tab:cadres-integres` (`chapitre2_etat_art.tex` l. 106–132, 4 colonnes) et tableau 5 `tab:travaux-representatifs` (l. 210–241).
- **Risque :** faible.
- **Correction minimale :** intégrée à T-09 (cellules courtes, notes, police ≥ `\footnotesize`).
- **Critère d'acceptation :** aucune cellule de plus de ~15 mots dans les tableaux modifiés ; les explications sont reportées dans le texte ou en note.

### VWK-14 — Analyse critique par critères communs
- **Origine :** p. 58, « Table 1.2 — Travaux représentatifs ».
- **Remarque :** comparaison trop descriptive ; analyser selon des critères communs (autonomie des agents, distribution, hétérogénéité des journaux, corrélation, robustesse, validation expérimentale) ; renforcer les travaux récents.
- **Position actuelle :** tableau 5 `tab:travaux-representatifs` (`chapitre2_etat_art.tex` l. 210–241), trois colonnes (Travail / Apport / Différence), sept lignes. Travaux postérieurs à 2020 : Hmimou et al. 2025, Le et Zhang 2022, Engelen et al. 2021, Liu et al. 2022, LogAI 2023.
- **Statut :** **partiel**. La colonne « Différence » est critique, mais aucune grille de critères communs n'existe.
- **Risque :** moyen. Remplir des cellules pour des travaux externes demande une source ; une cellule non documentée ne doit pas devenir un « non ».
- **Correction minimale :** voir T-09.

### VWK-15 — Matrice comparative avec deux ou trois systèmes proches
- **Origine :** p. 60, « Positionnement scientifique d'Ariel Logminer... ».
- **Position actuelle :** l'ancien tableau 1.3 « Positionnement scientifique d'Ariel Logminer » a été **supprimé** (`orig.txt`, liste des tableaux ; `main.lot`). Le texte de positionnement (`chapitre2_etat_art.tex` l. 243–249) et le tableau 3 (fonctions documentées de Wazuh, Elastic, OpenSearch, LogAI, Loglizer) restent, sans critères vérifiables communs.
- **Statut :** **ouvert** (régression par rapport à la version annotée).
- **Risque :** moyen. Selon le protocole §6.3, il faut distinguer comparaison conceptuelle, comparaison des fonctions documentées et comparaison expérimentale. Aucune comparaison expérimentale avec ces systèmes n'existe (le texte le dit l. 134).
- **Correction minimale :** voir T-09. Une seule matrice compacte (Ariel Logminer + 3 à 5 systèmes ou travaux déjà cités) × critères de VWK-14, avec une légende « fonctions documentées, sans comparaison expérimentale ». Valeurs autorisées : ✓, ✗, « partiel », « non documenté ». Chaque valeur d'un système externe doit s'appuyer sur une phrase déjà présente dans le chapitre 1 ou sur la source citée. Les valeurs d'Ariel Logminer reprennent les statuts vérifiés (distribution : deux VM, Redis central ; corrélation : corpus synthétiques seulement ; hétérogénéité : formats lus séparément).
- **Critère d'acceptation :** ≤ 1 page ; aucune cellule sans source ; la ligne Ariel Logminer est cohérente avec le tableau 26 et la section des limites ; la légende exclut toute lecture de supériorité.

### VWK-16 — Critères d'acceptation des exigences fonctionnelles
- **Origine :** p. 64, « Table 2.1 — Exigences fonctionnelles ».
- **Position actuelle :** tableau 6 `tab:exigences-fonctionnelles` (`chapitre3_modele_propose.tex` l. 15–34), colonnes ID / Fonction / Exigence. EF1–EF9 **ne sont citées nulle part ailleurs** (`grep EF[0-9]` : uniquement ce tableau).
- **Statut :** **ouvert**.
- **Preuve :** pas de critère d'acceptation, pas de renvoi aux preuves. Le paragraphe suivant (l. 36) indique seulement le type de preuve par fonction.
- **Risque :** moyen. Il ne faut pas confondre exigence fonctionnelle (EF) et exigence de réalisation (R1–R3) ou hypothèse (protocole §7). Plusieurs EF ne sont que partiellement démontrées (EF3, EF4, EF7, EF8).
- **Correction minimale :** voir T-06. Les liens EF → preuve → statut proposés sont en `traceability_matrix.md` §5.
- **Critère d'acceptation :** chaque EF a un critère vérifiable, une preuve (test, campagne ou capture) et un statut ; les statuts sont cohérents avec R1–R3 et la section des limites ; EF8 est déclarée « vérifiée fonctionnellement, utilisabilité non évaluée ».

### VWK-17 — Exemple d'exécution de bout en bout
- **Origine :** p. 96, « 3.13 Lien entre code et preuves ».
- **Remarque (facultative, « si tu as encore un peu de temps ») :** un exemple détaillé, du journal brut à l'anomalie candidate, avec transformations, messages, décisions et artefacts.
- **Position actuelle :** absent. `chapitre4_implementation.tex` l. 64–71 (§ Pipeline d'inférence) et `chapitre5_resultats.tex` l. 484–504 (§ 4.10) ne donnent que des agrégats.
- **Statut :** **ouvert**, mais **les artefacts nécessaires existent** (vérifié) :
  - Run cité au § 4.10 : `multisource_cnp_model_inference_20260911T003432Z` (latence H 0,03103 s = « 0,0310 s » du texte ; `experiments/phase_final_scientific_consolidation/aggregated/multisource_cnp_model_inference_summary.json`).
  - Trace par unité : `experiments/phase_final_scientific_consolidation/raw/multisource_cnp_model_inference_20260911T003432Z_unit_trace.csv`. Elle contient la condition, la famille routée, le modèle recommandé et le modèle chargé, `inference_executed`, l'empreinte du modèle, le score, `is_anomaly`, les champs normalisés (JSON), le nombre de propositions et de refus.
  - Messages : `..._cnp_messages.jsonl` du même run.
  - Exemple contrôlé dans le run de l'étude préalable `multisource_cnp_20260910T095810Z` : unité `windows_event` n° 151. Séquence complète : CFP (avec `raw_unit` EVTX et clé d'idempotence) → REFUSE `agent-network` (`capability_missing`) → PROPOSE `agent-security` (U = 0,842) et `agent-system` (U = 0,978573, composantes détaillées) → AWARD → ACCEPT → RESULT (champs normalisés, famille `windows`) → FEEDBACK → REJECT. L'anomalie candidate est persistée dans `experiments/phase_dataset_strengthening/processed/multisource_cnp_20260910T095810Z_candidate_anomalies.csv` (même `task_id`), et rattachée à l'incident `INC-000001` du fichier `..._candidate_incidents.csv` par hôte, source et fenêtre, **sans identifiant d'unité**.
- **Risque :** **moyen à élevé** si l'exemple est mal construit.
  1. Dans le run 003432Z, l'unité 151 est anomalie candidate **sous la condition H** (règle heuristique `severity_candidate_rule`, score 0,65, `fallback_used=True`), mais **pas sous la condition M** (Isolation Forest chargé, `inference_executed=True`, score −0,0515, `is_anomaly=0`). Présenter « le modèle routé a détecté l'anomalie » serait faux.
  2. Le corrélateur ne conserve pas l'identifiant d'unité (R1 partielle, E-R1-LINEAGE partie C). Le lien anomalie → incident est donc une reconstruction par clés, pas une trace.
  3. Dans ces runs, `M = A = L = 1` : l'utilité se réduit à un classement (introduction l. 53), et l'exemple doit le montrer tel quel.
- **Correction minimale :** voir T-10. Un encadré de ≤ 1,5 page dans le chapitre 3, construit **uniquement par extraction** des artefacts ci-dessus (aucune ré-exécution). Il montre les deux conditions pour la même unité et déclare explicitement les ruptures.
- **Critère d'acceptation :** chaque valeur affichée est retrouvée par un script d'extraction commité (sortie jointe au retour Codex) ; le run, le `task_id` et le `contract_id` sont cités ; la divergence H/M est montrée ; la rupture anomalie → incident est déclarée ; aucune donnée personnelle n'est exposée au-delà de ce qui figure déjà dans le mémoire (le SID utilisateur et le nom d'hôte `andy-aaron` doivent être masqués ou validés par l'auteur, cf. INTEGRATION_CONFLICTS §C).

### VWK-18 — Détails des protocoles par jeu de données
- **Origine :** p. 99, « Table 4.1 — Synthèse des protocoles expérimentaux ».
- **Remarque :** pour chaque jeu, préciser le nombre d'observations, la proportion des classes, la séparation entraînement/validation/test, les prétraitements et la sélection des hyperparamètres.
- **Position actuelle :** tableau 9 `tab:protocoles-experimentaux` (`chapitre5_resultats.tex` l. 13–31) : trois colonnes (Axe, Unité, Question) seulement. Les informations sont dispersées : CICIDS (l. 39), HDFS (l. 122 ; tableau 32 en annexe), BGL (l. 157 : 19 908 événements dont 2 885 positifs), CSE-CIC (tableau 14), etc.
- **Statut :** **partiel**.
- **Risque :** **élevé**. C'est la tâche la plus exposée à l'invention de cellules (tailles, proportions, hyperparamètres). La sélection des hyperparamètres n'est probablement pas documentée pour tous les jeux : par exemple, les cinq candidats CICIDS sont « choisis après coup » selon `E-CICIDS-HOLDOUT-FIX.md` l. 38.
- **Correction minimale :** voir T-11, en deux temps : (a) extraction depuis les manifestes et configurations vers `revision/numerical_audit.md`, avec « source non retrouvée » quand il le faut ; (b) après revue Claude, deux tableaux compacts (détection ; campagnes de mécanismes) qui remplacent ou complètent le tableau 9.
- **Critère d'acceptation :** chaque cellule renvoie à un fichier et à un champ ; les cellules sans source portent « non documenté » et sont listées pour arbitrage ; les effectifs concordent avec les valeurs déjà citées au chapitre 4 ; aucun tableau dépasse la largeur de page.

### VWK-19 — Dimension analytique de la discussion
- **Origine :** p. 123, « 6.2 Valeur de la spécialisation ».
- **Position actuelle :** `chapitre6_discussion.tex` (1 754 mots, sections 6.1–6.5).
- **Statut :** **résolu en grande partie**. La discussion cite 19 groupes de références (Sommer et Paxson, Arp et al., Engelen et al., Le et Zhang, Mitzenmacher, Winston, Goldstein (HBOS), Cuppens/Valeur, Sculley/Breck/NIST, ECS/OCSF, Kafka/Redis/Celery) et les confronte aux résultats (« conforme à », « confirme », l. 29, 80, 152). La « Valeur de la spécialisation » visée a été intégrée à la lecture en trois propositions de H3.
- **Résidu :** pas de synthèse explicite « confirme / nuance / apporte ».
- **Correction minimale (optionnelle) :** T-13, un paragraphe de synthèse en fin de 6.5, sans nouvelle citation.
- **Critère d'acceptation :** ≤ 120 mots ; chaque élément renvoie à une section existante ; aucune nouvelle affirmation.

### VWK-20 — Réponses aux QR synthétiques et vérifiables
- **Origine :** p. 133, « 7.12 Réponse aux questions de recherche ».
- **Remarque :** pour chaque QR, donner le résultat principal, la preuve expérimentale et la limite de validité ; ne pas répéter les chiffres du chapitre 4.
- **Position actuelle :** `chapitre6_conclusion.tex` l. 13–33.
- **Statut :** **partiel**. Les réponses renvoient aux sections, mais elles restent longues (QR5 ≈ 260 mots, QR2 ≈ 230 mots) et chiffrées (QR2 : 55 à 72×, 0,4 ms, 1,95 %, 6 %, 1,5 ms, 1,25, 2 520). Elles n'ont pas de structure Résultat / Preuve / Limite / Statut.
- **Risque :** moyen. En raccourcissant, on risque de supprimer des réserves (« sous la politique d'origine », « dans un seul processus », « sous son critère préenregistré »).
- **Correction minimale :** voir T-14. Pour chaque QR, quatre items courts : **Réponse** (1–2 phrases), **Preuve décisive** (section ou tableau + identifiant de campagne), **Portée et limite**, **Statut**. Les réserves listées en T-14 sont conservées mot pour mot.
- **Critère d'acceptation :** ≤ 120 mots par QR ; au plus 2 valeurs numériques par QR ; chaque statut est identique au tableau 26 ; les réserves de la liste T-14 sont présentes.

### VWK-21 — Perspectives hiérarchisées
- **Origine :** p. 136, « 7.16 Perspectives ».
- **Position actuelle :** `chapitre6_conclusion.tex` l. 73–80 : trois paragraphes (deux « questions qui décident de la portée » ; comparaisons et validations ouvertes ; passage vers la production).
- **Statut :** **partiel**. Le regroupement existe de fait, mais il n'est ni nommé ni ordonné par importance et dépendance.
- **Correction minimale :** voir T-15. Trois groupes titrés (§6.4 du protocole) : (1) consolidation scientifique ; (2) extension fonctionnelle ; (3) industrialisation, chacun ordonné par dépendance. Aucune perspective n'est ajoutée ni retirée.
- **Critère d'acceptation :** toutes les perspectives actuelles se retrouvent dans un groupe (liste de contrôle dans le retour Codex) ; l'industrialisation n'est pas présentée comme validée.

### VWK-22 — Formulation finale de la contribution
- **Origine :** p. 137, « 7.17 Conclusion générale ».
- **Position actuelle :** `chapitre6_conclusion.tex` l. 83–88.
- **Statut :** **partiel (mineur)**. La contribution et le résultat négatif sont explicites (l. 88 : « Ce résultat négatif est la connaissance que produit le travail »), et la distinction entre implémentation et validation est nette. En revanche, ce qui **reste à démontrer** n'est pas résumé dans la conclusion finale : seul « le routage reste non tranché » y figure.
- **Correction minimale :** voir T-16, une phrase finale qui énumère ce qui reste à démontrer (routage contre chaîne sans routage ; bénéfice de l'analyse conjointe des sources ; négociation sous défaillances et à plus grande échelle ; corrélation sur incidents authentifiés), en reprenant les perspectives existantes.
- **Critère d'acceptation :** une phrase, aucune nouvelle perspective, cohérente avec T-15.

## 3. Risques scientifiques hors annotations

| ID | Risque | Preuve | Gravité | Traitement |
|---|---|---|---|---|
| RS-1 | **Conflit de statut sur H2 (Contract Net).** Le protocole préenregistré d'E-H5-MEMORY-RELIABILITY prévoit, pour `gain_conditionnel` : « Le statut de H5 devient NON TRANCHÉE... H5 n'est pas déclarée soutenue ». Le manuscrit déclare « H2, Contract Net : soutenue conditionnellement » et « la seule soutenue, H2 ». La règle visait l'ancienne H5, qui regroupait mémoire et promotion ; H5 a ensuite été scindée en H2 (mémoire) et R3 (promotion). La raison de « non tranchée » (promotion non éprouvée) ne s'applique plus à H2, mais le libellé « soutenue » n'est pas celui de la règle. | `revision_reports/chantier_20261105/agent_5/protocoles/E-H5-MEMORY-RELIABILITY.md` l. 44–49 ; `chapitre6_conclusion.tex` l. 56, 88 ; tableau 29 (H2 = H5a). | Élevé | **BLOCKED : arbitrage de l'auteur.** Deux lectures documentées en `traceability_matrix.md` §6. Ne rien modifier sans décision. |
| RS-2 | Terme « légère » du titre non défini. | VWK-01. | Moyen | T-07. |
| RS-3 | Exemple de bout en bout : divergence H/M et rupture anomalie → incident. | VWK-17. | Moyen | Spécifié dans T-10. |
| RS-4 | « Le module du noyau multi-agent comprend **onze** scénarios », alors que `tests/test_true_multi_agent.py` contient **17** fonctions `test_`. Des tests ont pu être ajoutés pendant la révision (par exemple ceux du repli corrigé, E-CNP-RECFP). | `chapitre4_implementation.tex` l. 147 ; `grep -c 'def test_'`. | Faible | T-04 (vérification, puis correction du nombre ou de la formulation). |
| RS-5 | Identifiants de données personnelles (nom d'hôte, SID Windows) dans les artefacts réutilisables pour l'exemple. | `..._unit_trace.csv`, colonne `normalized_fields_json` ; INTEGRATION_CONFLICTS §C. | Moyen | Masquage dans T-10, ou validation explicite de l'auteur. |
| RS-6 | `main.pdf` de référence altéré après compilation (ModDate 2026-11-16, flux corrompus). | §0. | Faible | Régénérer le PDF de référence à partir des sources à la fin (déjà prévu par le protocole §9). |

Points vérifiés **sans anomalie** : H1 « réfutée » (règle : réduction des échecs sans perte de débit > 5 % ; observé : `aucun_avantage` sur s1–s4, rapport de débit 0,848–0,876) ; H4 « réfutée sous critère préenregistré » (E-CICIDS-HOLDOUT-FIX.md l. 37, décision `aucun_modele_ne_bat_la_regle`) ; H3 « non tranchée » (borne inférieure CICIDS −0,0190 < marge −0,01 ; comparateur sans routage non exécuté) ; R3 (`R3_verifiee`, second cycle conçu après lecture du premier, déclaré) ; R1 (`R1_rattachement_partiel`) ; BGL 0,9137 / 0,2779 / 89,81 %.

## 4. Modifications susceptibles d'affecter plusieurs chapitres

- **T-01 (bibliographie) :** tous les numéros de citation changent dans tout le document.
- **T-05 / T-14 (objectifs, QR) :** introduction (tableau 1) et conclusion (tableau 26) doivent rester alignées.
- **T-12 (résumés) :** trois langues ; le lingala exige une relecture par un locuteur (D3).
- **RS-1 (H2) :** si l'auteur choisit la lecture stricte, il faut modifier le résumé FR/EN/lingala, la conclusion (Bilan, QR3, tableau 26, conclusion générale) et la discussion.
