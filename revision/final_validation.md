# Validation finale — T-17

**Date :** 2026-11-25. **Auteur :** Claude. **Branche :** `codex-revision-v2-implementation-20261125` (non fusionnée, non poussée).
**PDF de référence de la révision :** `ARIEL_LOGMINER_MEMOIRE_FINAL/main.pdf`, compilé sur place (`pdflatex` → `bibtex` → `pdflatex` ×2).
**Base de comparaison :** commit `3948922` (version de `main` au début de la révision), recompilé à part à partir d'une extraction `git archive`.

> Ce rapport atteste de contrôles documentaires et techniques. Il ne vaut pas certification expérimentale : aucune campagne n'a été réexécutée.

## 1. Contrôles techniques

| Contrôle | Référence `3948922` | Version révisée | Verdict |
|---|---|---|---|
| Compilation | Réussie | Réussie, 0 erreur | OK |
| Pages | 143 | 146 | Attendu (voir §3) |
| Références ou citations indéfinies | 0 | 0 | OK |
| Libellés définis plusieurs fois | — | 0 | OK |
| « ?? » ou « [?] » dans le PDF | — | 0 | OK |
| Images ou fichiers introuvables | — | 0 | OK |
| Overfull | 1 (2,71 pt, `annexes.tex` l. 218) | 1, le même | Préexistant, toléré |
| Underfull | 252 | 271 | +19, cosmétiques (cellules étroites des nouveaux tableaux) ; pages concernées inspectées, sans défaut visible |
| Demande de relance | — | 0 | OK |
| Ordre bibliographique | Alphabétique (1re citation = [32]) | Ordre de première citation, vérifié dans le PDF : [1] NIST, [2] RFC 5424, [3] Denning | OK (`verify_bibliography_order.py`) |
| Citations multiples | Non triées | Triées et compressées (paquet `cite`) | OK |
| Acronymes | HIDS, SIEM, SOC, FIPA, CFP… non développés | 0 première occurrence non développée (`first_use_acronyms.py`) | OK |

## 2. Contrôles scientifiques

| Contrôle | Méthode | Résultat |
|---|---|---|
| Aucun chiffre perdu ou altéré | `revision/scripts/check_removed_numbers.py 3948922` : nombres de la référence absents de la version courante | 3 : `204854155` et `8425529344` (octets, retirés à la demande de l'auteur) ; `0,07` (largeur de colonne `0.07\textwidth`, mise en page). Aucune valeur scientifique perdue |
| Nouveaux chiffres sourcés | Chaque valeur ajoutée (tableaux EF, matrice, exemple tracé, paramètres des protocoles) est rattachée à un artefact | `revision/codex_implementation.md`, `revision/numerical_audit.md` §1, §4, §5 |
| Statuts des hypothèses et exigences | Comparaison du tableau des statuts | Inchangés ; H2 : libellé conservé avec phrase de transparence (RS-1, lecture B choisie par l'auteur) |
| Réserves des réponses aux QR | `check_qr_answers.py` | 9/9 présentes |
| Réserves des résumés | `check_abstracts.py` | 7/7 en FR et en EN |
| Cohérence objectifs–QR–H–R–EF | `revision/traceability_matrix.md` ; tableau 1 (OS → QR → preuve) ; tableau EF | Pas de contradiction relevée ; R3 rattachée à OS5 « proposé » (`% A VALIDER`) |
| Fichiers non modifiés | `git diff --stat 3948922` | Déclaration IA, `references.bib`, `plain-fr-doi.bst`, limites consolidées, validité scientifique, spécification de l'utilité : intacts |

## 3. Comparaison des PDF (pagination)

| Partie | Référence | Révisée | Écart et cause |
|---|---|---|---|
| Pages liminaires | i–xviii | i–xv | −3 : résumés condensés à une page chacun |
| Introduction | 1–9 | 1–10 | +1 : tableau 1 (colonnes OS et Preuve) |
| Chap. 1 État de l'art | 10–24 | 11–26 | +1 : matrice de positionnement ; police des tableaux 3 et 5 agrandie |
| Chap. 2 Modèle proposé | 25–38 | 27–40 | 0 |
| Chap. 3 Implémentation | 39–48 | 41–52 | +2 : tableau EF, exemple tracé |
| Chap. 4 Résultats | 49–83 | 53–89 | +2 : tableaux de paramètres (CICIDS2017 ; HDFS, BGL, CSE-CIC) |
| Chap. 5 Validité | 84–90 | 90–96 | 0 |
| Chap. 6 Discussion | 91–95 | 97–101 | 0 |
| Conclusion | 96–101 | 102–107 | 0 (ajouts compensés par la condensation) |
| Annexes, bibliographie | 102–… | 108–… | 0 |

**Pages inspectées visuellement** (rendu image) : résumé (p. PDF 6), tableau 1 (27), tableau 5 et matrice (45–46), tableau EF (71), exemple tracé (68–69), tableau CICIDS2017 (73), tableau HDFS/BGL/CSE-CIC (72–73), réponses aux QR (122–123), perspectives (125), synthèse de la discussion et citations triées (119). Aucun changement inattendu.

## 4. Statut final des 22 remarques de l'encadreur

| ID | Objet | Statut |
|---|---|---|
| VWK-01 | Titre | Résolu (titre déjà changé ; « légère » défini, T-07) |
| VWK-02, 03 | Résumé compact et structuré | Résolu (T-12 : 298 / 275 / 291 mots) ; Bokuse non relu par un locuteur |
| VWK-04 | Phrase « 89,8081 » | Résolu (avant la révision) |
| VWK-05 | Numérotation de la conclusion | Résolu (avant la révision) |
| VWK-06 | Ordre des références | Résolu (T-01, plus la correction de la compilation) |
| VWK-07 | Acronymes | Résolu (T-02, T-02b, T-02c) |
| VWK-08 | Transitions de l'introduction | Résolu (T-08) |
| VWK-09 | Ponctuation | Relevé sans faute avérée (T-03) ; révision stylistique proposée (`revision/style_review.md`) |
| VWK-10 | Problème central, travaux récents | Résolu (T-08, T-08b) |
| VWK-11 | Correspondance objectifs–QR–H–preuves | Résolu (T-05) ; rattachement de R3 à OS5 à valider |
| VWK-12 | Contribution originale | Résolu ; renforcé par la synthèse de la discussion (T-13) |
| VWK-13 | Lisibilité des tableaux | Résolu (tableaux 3 et 5) |
| VWK-14, 15 | Analyse critique, matrice comparative | Résolu (T-09) ; relecture de l'auteur souhaitée |
| VWK-16 | Critères d'acceptation EF | Résolu (T-06) |
| VWK-17 | Exemple de bout en bout | Résolu (T-10) |
| VWK-18 | Détails des protocoles | Résolu (T-11a, T-11b) |
| VWK-19 | Discussion analytique | Résolu (T-13) |
| VWK-20 | Réponses aux QR | Résolu (T-14) |
| VWK-21 | Perspectives hiérarchisées | Résolu (T-15) |
| VWK-22 | Ce qui reste à démontrer | Résolu (T-16) |

## 5. Points résiduels

1. **Bokuse :** aligné par Claude sur autorisation de l'auteur ; relecture par un locuteur du lingala toujours souhaitable.
2. **Audit numérique, lacune 5 :** nombre d'exécutions d'E-H5-MEMORY-RELIABILITY et d'E-MULTIVM-SATURATION-DIAG non relevé (sans incidence sur le texte).
3. **Validations de l'auteur demandées :** rattachement de R3 à OS5 ; matrice de positionnement (T-09) ; condensations de T-12, T-14 et de la conclusion.
4. **Dossier `build/` :** obsolète depuis le retour à la compilation sur place ; son `main.pdf` est périmé. Le dossier contient aussi la présentation de soutenance (`.pptx`) et n'a donc pas été supprimé.
5. **Underfull :** 19 de plus qu'à la référence, sans effet visible.
6. **Fusion vers `main` :** non faite ; décision de l'auteur.
