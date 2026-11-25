# Revue Claude des tâches implémentées par Codex

**Date :** 2026-11-25, 03:10. **Branche examinée :** `codex-revision-v2-implementation-20261125` (base `6758cdb`).
**Méthode :** lecture des diffs commit par commit, nouvelle exécution des contrôles de Codex, vérification ponctuelle dans les sources. Fichier non commité, car Codex était encore actif au moment de la revue.

| ID | Commit | Statut Codex | Statut Claude | Résumé |
|---|---|---|---|---|
| T-01 | `a1f76ea` | VERIFIED | **REVIEWED** | Conforme. |
| T-02 | `bf816d1` | VERIFIED | **REVIEWED avec réserves** (correctif T-02b) | Conforme sur le fond ; deux formulations ambiguës. |
| T-03 | `2875c1d` | VERIFIED | **REVIEWED** | Aucune correction ; relevé plausible. |
| T-04 | `f45177e` | VERIFIED | **REVIEWED** | Conforme. |

## T-01 — Ordre des références
- `diff plain-fr-doi.bst unsrt-fr-doi.bst` : seules la fonction `presort`, `ITERATE {presort}` et `SORT` sont supprimées. `plain-fr-doi.bst` et `references.bib` sont intacts.
- Nouvelle exécution de `revision/scripts/verify_bibliography_order.py` (depuis `ARIEL_LOGMINER_MEMOIRE_FINAL/`) : 67 citations = 67 entrées, ordre identique ; `build/main.bbl` commence par `nist80092`, `rfc5424`, `denning1987intrusion`.
- `build/main.log` : 0 « undefined » ; seul l'Overfull préexistant de 2,71 pt.
- Remarque mineure : le script dépend du répertoire courant (il échoue depuis la racine du dépôt avec `FileNotFoundError: build\main.aux`). Ce n'est pas bloquant ; il faudra l'indiquer dans l'en-tête du script ou résoudre le chemin par rapport au fichier.

## T-02 — Acronymes
Constat : le diff ne contient que des ajouts parenthésés, et aucun chiffre ni statut ne change (vérifié par `git diff --word-diff`). L'ordre de lecture a été vérifié à la main pour JSON (ch. 2 l. 219), API (l. 362), CSV (ch. 3 l. 147), NIST (ch. 1 l. 11), FPR et LR : les développements sont bien à la première occurrence.

**Réserves (correctif T-02b, priorité basse, à faire par Codex) :**
1. `chapitre5_resultats.tex` l. 39 : « Les attaques du vendredi (DDoS, \textit{Distributed Denial of Service}, PortScan, Bot) » se lit comme une liste de **quatre** attaques. Remplacer par « (DDoS, pour \textit{Distributed Denial of Service} ; PortScan ; Bot) » ou par une formulation équivalente sans ambiguïté.
2. Même ligne : « diffusés par le CIC (\textit{Canadian Institute for Cybersecurity}, \texttt{MachineLearningCVE}) » mélange le nom de l'institut et celui du répertoire de données. Proposition : « diffusés par le CIC (\textit{Canadian Institute for Cybersecurity}) dans le répertoire \texttt{MachineLearningCVE} ».
3. Facultatif : dans `chapitre3_modele_propose.tex`, « \textbf{topologie multi-VM (\textit{Virtual Machine} -- machine virtuelle) de laboratoire} » place le développement en gras au milieu du syntagme. Ce serait plus lisible après le syntagme.

Critère d'acceptation de T-02b : sens inchangé ; `first_use_acronyms.py` rend toujours 0 première occurrence non développée ; compilation propre.

## T-03 — Ponctuation
Aucune modification du manuscrit. Les faux positifs déclarés (pseudocode, JSON, commentaire) sont crédibles. Pas d'objection.

## T-04 — Nombre de tests
- Nouvelle exécution : `.venv/Scripts/python.exe -m pytest tests/test_true_multi_agent.py -q` → `17 passed, 1 warning`.
- L'historique fourni (7 + 1 + 3 + 3 + 3) explique l'ancien nombre 11. La nouvelle formulation, « dix-sept tests », est exacte et ne change rien de scientifique.
- Écart de forme : le retour indique « Commit prévu » alors que le commit `f45177e` existe. À corriger dans `codex_implementation.md`.

## Points ouverts sans changement
- RS-1 (statut de H2) : toujours BLOCKED, en attente de l'auteur.
- Les fichiers `graphify-out/` modifiés ne sont pas commités ; c'est attendu (consigne d'`AGENTS.md`).
