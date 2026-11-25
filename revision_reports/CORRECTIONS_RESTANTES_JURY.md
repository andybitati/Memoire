# ARIEL LOGMINER — PROTOCOLE DE RÉVISION SCIENTIFIQUE ET TECHNIQUE

**Version :** 2.0  
**Objet :** Finaliser les corrections du mémoire à partir des remarques de l'encadreur et de la version LaTeX actuelle.  
**Agents :** Claude (audit scientifique) et Codex (implémentation et vérification technique).

## 0. Mission et principes fondamentaux

Améliorer le mémoire Ariel Logminer sans dégrader sa rigueur scientifique, sans réécriture générale et sans introduire de données non justifiées.

Documents et sources de référence :

- `ARIEL_LOGMINER_MEMOIRE_FINAL/Memoire_Ariel_Logminer_Final.pdf` : rédaction initiale.
- `ARIEL_LOGMINER_MEMOIRE_FINAL/Memoire_Ariel_Logminer_Final - MOD VWK.pdf` : remarques de l'encadreur.
- `ARIEL_LOGMINER_MEMOIRE_FINAL/main.pdf` : version révisée de référence.
- `ARIEL_LOGMINER_MEMOIRE_FINAL/main.tex` et ses fichiers inclus : sources éditables.
- Scripts, configurations, manifestes, fichiers de résultats et artefacts expérimentaux du dépôt : sources des preuves numériques.

Ne pas considérer les chemins présumés comme nécessairement exacts : vérifier leur existence et retrouver les fichiers déplacés avant toute modification.

### Contraintes non négociables

1. Ne jamais inventer de résultats, métriques, citations, références, extraits de logs, configurations ou identifiants de campagnes.
2. Ne jamais transformer une observation exploratoire en hypothèse préenregistrée.
3. Ne jamais déclarer une exigence satisfaite sans preuve identifiable.
4. Ne pas modifier les scores, effectifs, partitions, règles de décision ou conclusions scientifiques sans vérifier les artefacts originaux.
5. Préserver les résultats négatifs et les limites documentées.
6. Ne pas confondre performance d'un mécanisme et avantage propre à l'architecture multi-agents.
7. Ne pas ajouter de nouvelles expériences sans instruction explicite de l'auteur.
8. Ne pas changer le titre, les cinq objectifs, la question centrale ou le cadrage E1/E2 sans justification et validation de l'auteur.
9. Éviter les modifications purement stylistiques sans lien avec une remarque réelle.
10. Toute correction doit être traçable, réversible et vérifiable.

En cas de contradiction entre une consigne ancienne et un résultat mieux établi dans la version actuelle, documenter le conflit au lieu d'écraser automatiquement la version actuelle.

## 1. Responsabilités des agents

### Claude — Auditeur scientifique

Responsable de :

- l'identification et la classification des remarques ;
- la vérification des liens entre objectifs, QR, exigences, hypothèses, campagnes et conclusions ;
- la distinction entre protocole exploratoire et confirmatoire ;
- l'analyse des preuves soutenant chaque affirmation ;
- la vérification des limites de validité ;
- la proposition de modifications rédactionnelles ciblées ;
- l'examen critique du travail effectué par Codex ;
- l'identification des risques scientifiques résiduels.

Claude produit des spécifications et des rapports de validation. Il n'édite pas simultanément les mêmes fichiers que Codex.

### Codex — Implémentation et assurance qualité

Responsable de :

- l'inspection de l'arborescence du dépôt ;
- l'identification des fichiers LaTeX et artefacts concernés ;
- la modification minimale des fichiers ;
- la création de scripts de contrôle lorsque nécessaire ;
- la correction du style bibliographique ;
- la validation des acronymes et références ;
- la compilation LaTeX ;
- la vérification des erreurs et avertissements ;
- l'inspection du PDF obtenu ;
- la production de diffs, commits et rapports de réalisation.

Codex ne décide pas seul de modifier le sens d'une conclusion scientifique.

## 2. Phase zéro — Inventaire et audit préalable

**Responsable :** Codex, puis Claude.

### Actions

1. Examiner l'arborescence du dépôt et son statut Git.
2. Identifier les fichiers sources de `main.pdf`.
3. Lire les remarques du PDF annoté, y compris les annotations PDF qui ne figurent pas dans le texte extrait.
4. Vérifier si les remarques concernent bien l'ancienne rédaction.
5. Comparer chaque remarque au texte courant.
6. Localiser les fichiers et sections réellement concernés.
7. Relever les mécanismes expérimentaux et les sources de résultats déjà disponibles.
8. Identifier les modifications susceptibles d'affecter plusieurs chapitres.

### Livrable

Créer `revision/audit_remarques.md`.

Pour chaque remarque, renseigner :

- identifiant unique ;
- page ou annotation d'origine ;
- texte ou sens exact de la remarque ;
- exigence attendue ;
- position correspondante dans la version actuelle ;
- statut : résolu, partiel, ouvert, obsolète ou indéterminé ;
- preuve de ce statut ;
- fichiers éventuellement concernés ;
- risque scientifique ;
- correction minimale proposée.

Ne jamais classer une remarque comme résolue uniquement parce qu'une phrase similaire existe dans le manuscrit.

### Validation

Claude vérifie la matrice avant le début des modifications.

## 3. Phase scientifique — Cohérence des objectifs et des preuves

**Priorité critique.**

### 3.1 Matrice de traçabilité

Inspecter les cinq objectifs spécifiques, les questions QR1–QR5, les exigences R1–R3 et EF1–EF9, ainsi que les hypothèses H1–H4.

Vérifier les énoncés exacts et leur cohérence dans le manuscrit. Ne pas inventer de relation lorsqu'elle n'existe pas.

Pour chaque élément, renseigner :

| Champ | Contenu |
|---|---|
| ID | Identifiant stable |
| Énoncé | Formulation actuelle |
| Question associée | QR concernée |
| Type | Objectif, exigence ou hypothèse |
| Critère de décision | Condition réellement employée |
| Protocole | Campagne associée |
| Preuve | Tableau, figure, run ID ou artefact |
| Résultat | Observation justifiée |
| Statut | Satisfait, partiel, réfuté ou non tranché |
| Limite | Domaine de validité |

Réutiliser les matrices existantes. Ne créer un nouveau tableau que si les correspondances nécessaires sont absentes.

Conserver une version compacte dans le corps du mémoire et, si nécessaire, une matrice détaillée en annexe.

### 3.2 Intégrité des hypothèses

Pour H1–H4 :

- vérifier la chronologie réelle des protocoles ;
- identifier les critères préenregistrés ;
- distinguer les analyses conçues après les résultats ;
- vérifier la direction des comparaisons ;
- confronter chaque décision finale à sa règle ;
- conserver la mention des hypothèses réfutées.

Une différence numérique observée ne suffit pas automatiquement à satisfaire un critère préenregistré.

### 3.3 Questions de recherche

Conserver QR1–QR5.

Pour chacune :

1. Énoncer directement le résultat scientifique.
2. Donner la preuve expérimentale décisive.
3. Indiquer la portée réelle du résultat.
4. Mentionner le statut de la réponse.

Réduire les répétitions, mais conserver les informations nécessaires à l'interprétation.

### Critère d'acceptation

Aucune contradiction non expliquée entre objectifs, hypothèses, exigences, résultats et conclusion.

## 4. Phase expérimentale — Audit des protocoles et des données

**Priorité critique.**

### 4.1 Protocoles

Auditer les évaluations CICIDS2017, HDFS, BGL, CSE-CIC-IDS2018, multiformat, routage, spécialisation, comparaisons architecturales, Contract Net, mémoire de fiabilité, idempotence et gouvernance, selon leur présence effective dans le manuscrit.

Pour chaque protocole, rechercher :

- jeu de données et version ;
- unité d'analyse ;
- taille effectivement utilisée ;
- effectifs par classe, lorsqu'ils existent ;
- stratégie de séparation ;
- prétraitements ajustés sur l'entraînement ;
- hyperparamètres et méthode de sélection ;
- seuil de décision ;
- baseline ;
- nombre de répétitions ou graines ;
- métriques calculées ;
- identifiants de campagne ;
- sources des résultats.

Ne pas présenter des cellules non vérifiables comme des informations établies.

**Format recommandé :**

- tableau synthétique dans le chapitre méthodologique ou expérimental ;
- protocoles complets dans les sections de résultats ou en annexes ;
- références vers les scripts, configurations et manifestes disponibles.

Éviter un tableau unique trop large et illisible.

### 4.2 Contrôle des résultats numériques

Créer `revision/numerical_audit.md`.

Pour chaque résultat important :

- valeur dans le manuscrit ;
- source de preuve ;
- protocole ;
- unité ;
- règle d'agrégation ;
- statut de vérification.

Ne pas comparer directement des scores issus de partitions, unités ou métriques différentes sans le signaler.

Contrôler notamment les affirmations relatives :

- à CICIDS2017 et aux attaques non vues ;
- aux baselines triviales ;
- aux scores HDFS et BGL ;
- aux coûts de coordination ;
- aux gains de débit et de capacité ;
- à l'idempotence ;
- à Contract Net et au répartiteur au moindre chargé ;
- aux tests de mémoire de fiabilité ;
- au cycle de promotion/rejet des modèles.

En l'absence d'un artefact, marquer la valeur « source non retrouvée » et demander un arbitrage. Ne pas la remplacer.

### 4.3 Exemple réel de bout en bout

Localiser une exécution traçable dans les artefacts existants.

Présenter :

1. ligne brute ou unité d'entrée ;
2. adaptateur exécuté ;
3. champs disponibles et champs absents ;
4. représentation normalisée ;
5. famille détectée et routage ;
6. traitement réellement choisi ;
7. messages de négociation, s'ils sont présents dans cette exécution ;
8. résultat calculé et règle de décision ;
9. sortie persistée ;
10. identifiant ou chemin de traçabilité.

Si tous les éléments ne peuvent pas être reliés à une même unité, ne pas fabriquer un parcours continu. Présenter uniquement la portion démontrée et déclarer les ruptures.

### Critère d'acceptation

Chaque résultat scientifique important est rattaché à une source vérifiable ; aucune fausse continuité expérimentale n'est créée.

## 5. Phase bibliographique et terminologique

**Priorité obligatoire.**

### 5.1 Bibliographie

Identifier le moteur bibliographique et les styles réellement utilisés.

Mettre les références citées dans l'ordre de première apparition lorsque cela est compatible avec les exigences institutionnelles.

Privilégier une solution standard maintenable. Ne pas modifier directement un fichier `.bst` si un style existant satisfait le besoin.

Contrôler :

- la première citation numérique du corps principal ;
- l'ordre des nouvelles références à leur première occurrence ;
- les citations multiples ;
- les citations en tableaux et légendes ;
- les entrées non citées éventuelles ;
- les références indéfinies ;
- les DOI et métadonnées déjà présents.

Tenir compte du fait qu'une citation située dans un résumé, une annexe ou un élément non numéroté peut influencer l'ordre de première apparition. Définir explicitement la convention retenue.

### 5.2 Acronymes

Auditer le premier usage dans le corps du mémoire et dans les résumés en français, anglais et lingala lorsqu'ils sont concernés.

Vérifier notamment :

- HIDS ;
- SIEM ;
- PR-AUC ;
- termes liés aux protocoles et aux modèles ;
- sigles techniques nouvellement ajoutés.

Distinguer les acronymes techniques des identifiants internes de recherche : QR, H, R et EF.

Ne pas développer artificiellement des identifiants qui doivent simplement être définis.

### 5.3 Qualité linguistique

Corriger les fautes démontrées :

- accords ;
- prépositions ;
- ponctuation ;
- typographie ;
- termes techniques incohérents ;
- formulations incomplètes.

Conserver le sens des affirmations et les conventions scientifiques.

### Critère d'acceptation

Bibliographie conforme, acronymes définis, aucune citation cassée, et aucune modification involontaire du sens scientifique.

## 6. Phase rédactionnelle — Correction minimale

**Responsable :** Claude pour les propositions ; Codex pour leur intégration.

### 6.1 Titre

Conserver par défaut le titre actuel.

Ne proposer une nouvelle formulation que si un terme est scientifiquement injustifié ou si une contrainte institutionnelle l'impose.

### 6.2 Introduction

Vérifier l'enchaînement :

contexte → lacune scientifique → problématique → E1/E2 → questions → hypothèses → objectifs → méthodologie.

Ne pas ajouter une phrase de transition à chaque section par automatisme.

### 6.3 État de l'art

Conserver les comparaisons existantes. Renforcer seulement les liens insuffisamment établis avec les travaux cités.

Distinguer :

- comparaison conceptuelle ;
- comparaison des fonctions documentées ;
- comparaison expérimentale directe.

Ne pas déduire de supériorité expérimentale d'un simple tableau descriptif.

### 6.4 Perspectives

Regrouper les perspectives en trois niveaux :

1. Consolidation scientifique : validité externe, nouveaux contrôles, réplications.
2. Extension fonctionnelle : sources, corrélation inter-sources, gouvernance et hétérogénéité.
3. Industrialisation : sécurité, disponibilité, déploiement et supervision.

Dans chaque groupe, classer les travaux selon leur dépendance scientifique et technique. Ne pas présenter l'industrialisation comme une conséquence déjà validée du prototype.

### 6.5 Tableaux

Auditer les tableaux longs ou très denses.

Préférer :

- colonnes courtes ;
- cellules lisibles ;
- notes explicatives ;
- séparation en tableaux plus petits lorsque nécessaire.

### Critère d'acceptation

Le manuscrit est plus lisible sans perte de précision ni déplacement de son périmètre scientifique.

## 7. Exigences fonctionnelles EF1–EF9

Vérifier leur formulation réelle.

Pour chaque exigence fonctionnelle, préciser :

- précondition ;
- comportement attendu ;
- observation ou artefact ;
- test ou campagne ;
- résultat ;
- statut.

Une exigence est satisfaite si son comportement spécifié est démontré dans les conditions prévues.

Une hypothèse scientifique est évaluée par son critère expérimental. Ne pas confondre les deux.

Si une exigence n'est validée que partiellement, indiquer exactement ce qui est testé et ce qui ne l'est pas.

## 8. Protocole Git et gestion des modifications

Créer une branche, par exemple :

`revision/corrections-jury-finales`

Ne pas modifier directement la branche principale.

Créer le dossier :

`revision/`

Fichiers de suivi :

- `audit_remarques.md`
- `traceability_matrix.md`
- `numerical_audit.md`
- `tasks.md`
- `claude_review.md`
- `codex_implementation.md`
- `final_validation.md`

Pour chaque tâche :

1. Relever le comportement ou texte actuel.
2. Définir le changement attendu.
3. Faire une modification minimale.
4. Examiner le diff.
5. Compiler et tester les éléments concernés.
6. Faire valider le changement scientifique.
7. Produire un commit spécifique.
8. Actualiser les rapports de suivi.

Ne pas supprimer ou écraser des modifications préexistantes non liées à la tâche.

Ne pas fusionner dans la branche principale sans accord de l'auteur.

## 9. Contrôles automatisés et manuels

### Contrôles techniques

- Compilation LaTeX réussie.
- Aucune référence indéfinie.
- Aucune citation indéfinie.
- Aucune nouvelle erreur de compilation.
- Analyse des avertissements existants et nouveaux.
- Aucune image ou table manquante.
- Vérification des liens internes.
- Vérification des conventions de numérotation.
- Inspection des pages et tableaux modifiés.

### Contrôles scientifiques

- Correspondance objectifs–QR–H–R–EF.
- Cohérence des nombres.
- Respect des unités.
- Distinction des différents protocoles.
- Respect des critères de décision.
- Absence de résultats inventés.
- Aucune généralisation abusive.
- Reconnaissance des limites.
- Consistance résumé–résultats–discussion–conclusion.

### Contrôles documentaires

Comparer le PDF final au PDF de référence, en vérifiant les pages impactées et les changements inattendus.

Le simple succès de compilation ne prouve pas la validité scientifique du document.

## 10. Contrat de collaboration Claude–Codex

### Statuts autorisés

- `TODO` : tâche identifiée.
- `READY` : spécification suffisamment claire.
- `IN_PROGRESS` : modification en cours.
- `IMPLEMENTED` : modification terminée techniquement.
- `VERIFIED` : contrôles techniques réussis.
- `REVIEWED` : validation scientifique effectuée.
- `BLOCKED` : preuve ou décision manquante.
- `DONE` : acceptée et clôturée.

Codex peut faire passer une tâche jusqu'à `VERIFIED`.

Claude peut la faire passer à `REVIEWED` après inspection de la preuve et du diff.

L'auteur garde le contrôle des arbitrages scientifiques de fond et de la clôture finale.

### Format de transfert Claude vers Codex

Chaque tâche doit inclure :

- ID ;
- priorité ;
- problème observé ;
- source et localisation ;
- correction attendue ;
- fichiers concernés ;
- éléments à préserver ;
- preuves nécessaires ;
- conditions d'acceptation.

### Format de retour Codex vers Claude

Chaque tâche implémentée doit inclure :

- ID ;
- fichiers modifiés ;
- résumé du diff ;
- compilation et tests ;
- preuves consultées ;
- différences par rapport à la spécification ;
- problèmes non résolus ;
- commit associé, lorsqu'il existe.

### Gestion des désaccords

En cas de désaccord, ne pas écraser l'analyse précédente.

Documenter :

- les deux interprétations ;
- les preuves disponibles ;
- leurs limites ;
- les conséquences des choix ;
- l'arbitrage à demander à l'auteur.

## 11. Critères d'acceptation finale

La révision est terminée lorsque :

1. Toutes les remarques connues ont un statut explicite.
2. Chaque correction a été vérifiée.
3. Les problèmes scientifiques critiques sont résolus ou clairement signalés.
4. Les résultats numériques n'ont pas été altérés sans preuve.
5. Les hypothèses et conclusions restent cohérentes.
6. La bibliographie et les acronymes sont conformes.
7. La compilation est reproductible.
8. Le PDF final a été inspecté visuellement.
9. Le rapport final liste les corrections, preuves et limites résiduelles.
10. L'auteur a validé les décisions scientifiques nécessitant un arbitrage.

**Livrable final :** une version PDF prête pour revue de dépôt, les sources LaTeX correspondantes et un rapport de validation indépendant, sans prétendre qu'une vérification purement documentaire vaut certification expérimentale.