# Révision stylistique ciblée — propositions (non appliquées)

**Auteur :** Claude, 2026-11-25. **Statut :** APPLIQUÉ (21/21) le 2026-11-25 à la demande de l'auteur (« procède à l'humanisation du texte »), interprétée comme l'application de ces propositions de lisibilité, sans viser les détecteurs d'IA. Seul écart : S-05 garde explicitement « la conservation des décisions » dans la chaîne (« de l'acquisition et du parsing jusqu'à la conservation des décisions, l'audit et la restitution à l'analyste »). Contrôles après application : compilation propre (146 pages, 0 indéfini), ordre bibliographique OK, réserves des QR 9/9 et des résumés 14/14, aucune nouvelle valeur perdue, 0 acronyme non développé, citations identiques et renvois conservés dans les quatre fichiers modifiés ; déclaration IA intacte.
**Branche de référence :** `codex-revision-v2-implementation-20261125`, commit `4fa0c4e` ou suivant. Les numéros de ligne renvoient à cet état.

## Mandat et règles (à respecter par tout agent qui reprendra ce travail)

Objectif : fluidité, clarté, correction grammaticale et naturel du français académique, sans réécriture générale.

1. Préserver la rigueur et le ton d'un mémoire d'ingénieur.
2. Ne modifier **aucun** chiffre, référence (`\cite`), identifiant de campagne, seuil, hypothèse, critère de décision, `\label` ou `\ref`.
3. Conserver tous les résultats négatifs, limites et nuances méthodologiques (« sous son critère préenregistré », « dans un seul processus », « non attribuable aux agents », etc.).
4. N'inventer ni expérience personnelle, ni opinion, ni justification.
5. **Ne pas chercher à contourner les détecteurs d'IA.** Le but est la lisibilité pour le jury, pas de rendre le texte « indétectable » ; une reprise par un autre agent doit garder ce même but.
6. Ne pas toucher à la déclaration d'utilisation des outils d'IA (`frontmatter/declaration_ia.tex`).
7. Résultats (chapitre 4) : seulement en cas de problème réel de lisibilité.
8. Après application : recompiler sur place (voir `revision_reports/HANDOFF.md`), puis relancer `revision/scripts/check_qr_answers.py`, `check_abstracts.py`, `check_removed_numbers.py 3948922` et `verify_bibliography_order.py`.

Catégories : **G** grammaire ou référence ambiguë ; **C** clarté (phrase surchargée, logique peu visible) ; **R** répétition ; **L** lexique (calque, terme flou) ; **F** fluidité (rythme, enchaînement).

## Synthèse

| ID | Section | Cat. | Priorité |
|---|---|---|---|
| S-01 | Introduction — question centrale | G | Haute |
| S-02 | Introduction — positionnement | R | Moyenne |
| S-03 | Problématique | F | Moyenne |
| S-04 | Problématique | C | Haute |
| S-05 | Introduction — contexte | C | Basse |
| S-06 | Introduction — contexte | F | Basse |
| S-07 | Introduction — contexte | C | Moyenne |
| S-08 | Introduction — définition de « légère » | R | Basse |
| S-09 | Introduction — origine des énoncés | C | Moyenne |
| S-10 | Introduction — contributions | C | Haute |
| S-11 | Introduction — organisation du mémoire | C | Moyenne |
| S-12 | Discussion 6.1 | R | Basse |
| S-13 | Discussion 6.2 | G | Haute |
| S-14 | Discussion 6.3, négociation | C | Haute |
| S-15 | Discussion 6.3, reprise | L | Basse |
| S-16 | Discussion 6.3, gouvernance | C | Moyenne |
| S-17 | Discussion 6.3, H3 | L | Basse |
| S-18 | Conclusion générale | F | Moyenne |
| S-19 | Conclusion générale | C | Moyenne |
| S-20 | Perspectives | G | Moyenne |
| S-21 | Résultats 4.2 | C | Basse |

## Propositions

### S-01 — Pronom sans antécédent (G, haute)
- **Emplacement :** `chapters/chapitre1_introduction.tex` l. 78.
- **Texte initial :** « Le travail ne cherche pas à établir la supériorité d'une architecture ; il cherche à attribuer chaque effet observé à sa cause. Elle se décline en cinq questions de recherche : »
- **Proposition :** « Le travail ne cherche pas à établir la supériorité d'une architecture ; il cherche à attribuer chaque effet observé à sa cause. La question centrale se décline en cinq questions de recherche : »
- **Justification :** « Elle » renvoie grammaticalement à « une architecture » ou à « sa cause », non à la question centrale, qui se trouve deux phrases plus haut.

### S-02 — Double annonce (R, moyenne)
- **Emplacement :** `chapitre1_introduction.tex` l. 42–44.
- **Texte initial :** « Les termes du titre doivent être fixés avant de formuler la question qui les met en jeu. ¶ Le titre qualifie l'architecture de \textit{multi-agents} et de \textit{légère}, et les journaux d'\textit{hétérogènes}. Ces termes couvrent des réalités très différentes ; leur sens est fixé ici dans le cadre exact du travail. »
- **Proposition :** « Le titre qualifie l'architecture de \textit{multi-agents} et de \textit{légère}, et les journaux d'\textit{hétérogènes}. Ces termes couvrent des réalités très différentes ; leur sens doit être fixé dans le cadre exact du travail avant de formuler la question qui les met en jeu. »
- **Justification :** la phrase de liaison ajoutée en T-08 et la phrase suivante disent deux fois que les termes sont « fixés ». Une seule phrase garde la transition demandée par l'encadreur (VWK-08).

### S-03 — Ouverture vague de la problématique (F, moyenne)
- **Emplacement :** `chapitre1_introduction.tex` l. 29.
- **Texte initial :** « Plusieurs difficultés de l'analyse de journaux ne peuvent pas être traitées séparément. La première tient à la représentation des données : »
- **Proposition :** « L'analyse de journaux pose plusieurs difficultés liées entre elles. La première tient à la représentation des données : »
- **Justification :** formulation négative et abstraite ; la version affirmative annonce plus directement l'énumération qui suit.

### S-04 — Enchaînement rompu autour de la citation ajoutée (C, haute)
- **Emplacement :** `chapitre1_introduction.tex` l. 33.
- **Texte initial :** « Une architecture multi-agents va plus loin : elle confie l'attribution des tâches à une négociation entre agents, la reprise à des agents qui conservent leur état, l'adaptation à une mémoire de leurs succès et de leurs échecs. Une architecture multi-agents récente fixe les rôles de ses agents à la conception, sans comparer sa politique d'allocation à une alternative \cite{hmimou2025multiagent}. Ces propriétés sont souvent attribuées à l'organisation en agents elle-même. »
- **Proposition :** « Une architecture multi-agents va plus loin : elle confie l'attribution des tâches à une négociation entre agents, la reprise à des agents qui conservent leur état, l'adaptation à une mémoire de leurs succès et de leurs échecs. Ces propriétés sont souvent attribuées à l'organisation en agents elle-même, sans comparaison à une alternative plus simple : une architecture multi-agents récente fixe ainsi les rôles de ses agents à la conception, sans confronter sa politique d'allocation à une autre \cite{hmimou2025multiagent}. »
- **Justification :** la phrase sur Hmimou et al. s'intercale entre la liste des propriétés et « Ces propriétés », qui ne renvoie plus clairement à la liste. Déplacée, elle illustre directement le manque scientifique. La caractérisation du travail cité reste celle du tableau 5.

### S-05 — Énumération longue (C, basse)
- **Emplacement :** `chapitre1_introduction.tex` l. 20.
- **Texte initial :** « une détection exploitable s'insère dans une chaîne où coopèrent acquisition, parsing, normalisation, routage, détection, corrélation, conservation des décisions, audit et restitution à l'analyste. »
- **Proposition :** « une détection exploitable s'insère dans une chaîne qui va de l'acquisition et du parsing jusqu'à l'audit et à la restitution à l'analyste, en passant par la normalisation, le routage, la détection et la corrélation. »
- **Justification :** neuf noms juxtaposés ; la reformulation montre l'ordre de la chaîne sans en retirer un maillon (la conservation des décisions est couverte par l'audit, ce que l'auteur doit confirmer ; sinon, conserver l'énumération d'origine).

### S-06 — Formulation familière (F, basse)
- **Emplacement :** `chapitre1_introduction.tex` l. 16.
- **Texte initial :** « et conserver de quoi permettre une vérification humaine. »
- **Proposition :** « et conserver les éléments nécessaires à une vérification humaine. »
- **Justification :** « de quoi permettre » relève du registre oral.

### S-07 — Incise qui coupe la phrase (C, moyenne)
- **Emplacement :** `chapitre1_introduction.tex` l. 22.
- **Texte initial :** « Un prototype local offre en revanche, dans un contexte universitaire où une infrastructure de type SOC (\textit{Security Operations Center} -- centre opérationnel de sécurité) n'est pas disponible, un environnement contrôlé où chaque mécanisme de la chaîne peut être isolé, mesuré et confronté à une alternative plus simple. »
- **Proposition :** « Dans un contexte universitaire où aucune infrastructure de type SOC (\textit{Security Operations Center} -- centre opérationnel de sécurité) n'est disponible, un prototype local offre en revanche un environnement contrôlé : chaque mécanisme de la chaîne peut y être isolé, mesuré et confronté à une alternative plus simple. »
- **Justification :** le complément circonstanciel, long, sépare le verbe de son complément ; placé en tête, il laisse la proposition principale se lire d'un trait. Le développement de SOC est conservé (T-02).

### S-08 — Renvoi dupliqué (R, basse)
- **Emplacement :** `chapitre1_introduction.tex` l. 50.
- **Texte initial :** « Dans ce mémoire, \textit{légère} qualifie une chaîne dont les fonctions essentielles s'exécutent sur une machine locale, sans grappe (section~\ref{sec:erreurs-topologies}), qui privilégie des modèles d'apprentissage classiques aux modèles profonds (chapitre~\ref{chap:etat-art}) et dont le transport distribué repose sur un Redis unique (section~\ref{sec:erreurs-topologies}) ; ce terme ne signifie pas « rapide ». »
- **Proposition :** « Dans ce mémoire, \textit{légère} qualifie une chaîne dont les fonctions essentielles s'exécutent sur une machine locale, sans grappe, et dont le transport distribué repose sur un Redis unique (section~\ref{sec:erreurs-topologies}) ; elle privilégie en outre des modèles d'apprentissage classiques aux modèles profonds (chapitre~\ref{chap:etat-art}). Ce terme ne signifie pas « rapide ». »
- **Justification :** le même renvoi apparaît deux fois dans une phrase de trois membres ; regroupés, les deux faits topologiques partagent un seul renvoi.

### S-09 — Apposition imbriquée (C, moyenne)
- **Emplacement :** `chapitre1_introduction.tex` l. 132.
- **Texte initial :** « H2 précise l'hypothèse initiale sur la mémoire, qui réunissait aussi la priorisation des anomalies, jamais mesurée et donc non retenue comme hypothèse, et la gouvernance des modèles, devenue R3. H1 n'appartient pas au programme initial : elle a été formulée après la comparaison de Contract Net à une table statique. »
- **Proposition :** « H2 précise l'hypothèse initiale sur la mémoire. Celle-ci réunissait aussi la priorisation des anomalies, jamais mesurée et donc non retenue comme hypothèse, et la gouvernance des modèles, devenue R3. H1, absente du programme initial, a été formulée après la comparaison de Contract Net à une table statique. »
- **Justification :** trois niveaux d'apposition dans une phrase ; la coupure rend la chronologie lisible. « H1 n'appartient pas au programme initial » redisait en partie la phrase en gras qui précède.

### S-10 — Phrase de plus de 80 mots (C, haute)
- **Emplacement :** `chapitre1_introduction.tex` l. 168.
- **Texte initial :** « Les comparaisons architecturales (idempotence transposée aux architectures sans agents, répartiteur au moindre chargé, mémoire sous fiabilité hétérogène) sont exécutées dans ce travail et en constituent la part propre ; leur issue reste conforme à ce que laissent attendre la documentation des transports à remise au moins une fois et la théorie de l'équilibrage de charge, si bien que leur nouveauté tient à la mesure de ces effets dans une même chaîne intégrée, non à un constat théorique (section~\ref{sec:nature-contribution}). »
- **Proposition :** « Les comparaisons architecturales (idempotence transposée aux architectures sans agents, répartiteur au moindre chargé, mémoire sous fiabilité hétérogène) sont exécutées dans ce travail et en constituent la part propre. Leur issue reste conforme à ce que laissent attendre la documentation des transports à remise au moins une fois et la théorie de l'équilibrage de charge : leur nouveauté tient donc à la mesure de ces effets dans une même chaîne intégrée, non à un constat théorique (section~\ref{sec:nature-contribution}). »
- **Justification :** une seule phrase porte la part propre, la conformité aux attentes et la nature de la nouveauté ; deux phrases séparent l'apport de sa portée.

### S-11 — Description périmée du chapitre 6 (C, moyenne)
- **Emplacement :** `chapitre1_introduction.tex` l. 177.
- **Texte initial :** « Le \textbf{chapitre 6} distingue ce qui est implémenté, testé et effectivement supérieur à l'alternative simple, et répond à la question centrale. »
- **Proposition :** « Le \textbf{chapitre 6} distingue ce qui est implémenté, testé et effectivement supérieur à l'alternative simple, puis confronte les résultats à l'état de l'art. »
- **Justification :** depuis T-13, le chapitre 6 se termine par la synthèse « confirme / nuance / apport » ; la réponse à la question centrale est donnée dans la conclusion générale.

### S-12 — Conclusion de section redondante (R, basse)
- **Emplacement :** `chapters/chapitre6_discussion.tex` l. 36–38.
- **Texte initial :** « Chaque mécanisme est implémenté, et la plupart sont testés ; aucun ne montre d'avantage général sur l'alternative simple qui lui est opposée. Les propriétés observées du prototype s'expliquent par des mécanismes simples qu'il embarque, et non par l'organisation en agents. »
- **Proposition :** « Chaque mécanisme est implémenté, et la plupart sont testés ; aucun ne montre d'avantage général sur l'alternative simple qui lui est opposée, ce qui oriente la lecture des sections suivantes. »
- **Justification :** la seconde phrase énonce la conclusion du mémoire, reprise dans la conclusion générale ; ici, la section n'a qu'à introduire la discussion.

### S-13 — Relative obscure (G, haute)
- **Emplacement :** `chapitre6_discussion.tex` l. 52–53.
- **Texte initial :** « et Histogram suit le principe de HBOS \cite{goldstein2012hbos}, dont la référence qui l'égale est une version réduite. »
- **Proposition :** « et Histogram suit le principe de HBOS \cite{goldstein2012hbos} ; la référence qui l'égale sur HDFS en est une version réduite. »
- **Justification :** « dont la référence qui l'égale » enchaîne deux relatives au sens incertain (la référence de HBOS ? qui égale quoi ?). La proposition précise que la référence égale Histogram, sur HDFS, comme le disent les résultats.

### S-14 — Lien logique inversé (C, haute)
- **Emplacement :** `chapitre6_discussion.tex` l. 69–72.
- **Texte initial :** « Le répartiteur lit toutefois l'état des agents sans coût de communication ni information périmée : sur deux machines virtuelles, sous des utilités égales et sans défaillance injectée, la négociation n'apporte pas davantage qu'un répartiteur qui lit la charge des agents dans Redis ; la comparaison sous défaillances, en exécution répartie, reste à faire. »
- **Proposition :** « Dans un seul processus, ce répartiteur lit toutefois l'état des agents sans coût de communication ni information périmée. Sur deux machines virtuelles, où il lit la charge des agents dans Redis, la négociation ne lui apporte pas davantage, sous des utilités égales et sans défaillance injectée ; la comparaison sous défaillances, en exécution répartie, reste à faire. »
- **Justification :** les deux-points présentent l'expérience sur deux machines comme une illustration de « sans coût de communication », alors qu'elle en est la réponse partielle (lecture via Redis). Le sens et toutes les réserves sont conservés.

### S-15 — Calque (L, basse)
- **Emplacement :** `chapitre6_discussion.tex` l. 79–80.
- **Texte initial :** « Kafka rappelle que l'exactement-une-fois dépend du périmètre transactionnel \cite{kafka2026semantics}. »
- **Proposition :** « Kafka rappelle que la livraison « exactement une fois » dépend du périmètre transactionnel \cite{kafka2026semantics}. »
- **Justification :** « l'exactement-une-fois » est un calque substantivé de *exactly-once*, peu naturel en français.

### S-16 — Valeur sans grandeur (C, moyenne)
- **Emplacement :** `chapitre6_discussion.tex` l. 114.
- **Texte initial :** « Avec un seuil de 0,02, un modèle initial déjà à 0,99 ne peut plus être remplacé, »
- **Proposition :** « Avec un gain minimal exigé de 0,02, un modèle initial dont le F1 de validation atteint déjà 0,99 ne peut plus être remplacé, »
- **Justification :** « seuil » et « à 0,99 » ne disent pas de quelle grandeur il s'agit ; il s'agit de $\delta_{\min}$ et du F1 de validation (E-R3-GOVERNANCE-CYCLE : 0,9913 à 0,9931). Aucun chiffre modifié.

### S-17 — Formule de prudence (L, basse ; décision de l'auteur)
- **Emplacement :** `chapitre6_discussion.tex` l. 105.
- **Texte initial :** « L'énoncé initial était sans doute trop large pour être tranché par une seule campagne. »
- **Proposition :** « L'énoncé initial réunissait trop de propositions pour être tranché par une seule campagne. »
- **Justification :** « sans doute » introduit une appréciation ; la version proposée s'appuie sur le constat qui précède (trois propositions). À garder tel quel si l'auteur souhaite conserver la nuance.

### S-18 — Énumération hétérogène (F, moyenne)
- **Emplacement :** `chapitre6_conclusion.tex`, Conclusion générale, premier paragraphe.
- **Texte initial :** « Le prototype projette plusieurs formats, inégalement, dans un schéma commun ; il oriente les sources connues et rejette les inconnues du corpus, attribue, délègue et reprend des tâches, et conserve les traces nécessaires à leur audit. »
- **Proposition :** « Le prototype projette plusieurs formats, inégalement, dans un schéma commun. Il oriente les sources connues et rejette les inconnues du corpus ; il attribue, délègue et reprend des tâches ; il conserve enfin les traces nécessaires à leur audit. »
- **Justification :** sept verbes à objets différents dans une seule proposition ; trois groupes parallèles se lisent mieux.

### S-19 — « Respectivement » à longue portée (C, moyenne)
- **Emplacement :** `chapitre6_conclusion.tex`, Conclusion générale, second paragraphe.
- **Texte initial :** « Pour la reprise, l'attribution des tâches, l'adaptation à la fiabilité et la détection, les expériences attribuent l'effet observé à un mécanisme plus simple que l'organisation en agents ne fait qu'embarquer : respectivement le magasin d'idempotence, la prise en compte de la charge, un compteur de succès et d'échecs et, pour la détection, une règle triviale sous le critère préenregistré ; seul le routage reste non tranché. »
- **Proposition :** « Les expériences attribuent chaque effet observé à un mécanisme plus simple que l'organisation en agents ne fait qu'embarquer : la reprise au magasin d'idempotence, l'attribution des tâches à la prise en compte de la charge, l'adaptation à la fiabilité à un compteur de succès et d'échecs, et la détection, sous le critère préenregistré, à une règle triviale. Seul le routage reste non tranché. »
- **Justification :** « respectivement » oblige le lecteur à apparier deux listes de quatre éléments ; les couples explicites suppriment cet effort. La réserve « sous le critère préenregistré » est conservée.

### S-20 — Formule ambiguë (G, moyenne)
- **Emplacement :** `chapitre6_conclusion.tex`, Perspectives, première phrase.
- **Texte initial :** « Les perspectives sont classées en trois niveaux, du plus nécessaire à la validité des résultats actuels au plus éloigné ; dans chaque niveau, un travail ne précède que ceux qu'il conditionne. »
- **Proposition :** « Les perspectives sont classées en trois niveaux, du plus nécessaire à la validité des résultats actuels au plus éloigné ; dans chaque niveau, chaque travail est placé avant ceux qui en dépendent. »
- **Justification :** « ne précède que ceux qu'il conditionne » se lit comme une restriction, non comme un principe d'ordre.

### S-21 — Paragraphe de protocole très dense (C, basse ; résultats)
- **Emplacement :** `chapters/chapitre5_resultats.tex`, § 4.2, paragraphe « Les fichiers utilisés sont les CSV d'origine… ».
- **Texte initial (extrait) :** « La séparation aléatoire stratifiée mélange les scénarios : ses lignes sont tirées parmi les premières lignes de chaque fichier, puis rééchantillonnées. Le holdout par scénario réserve au test un fichier d'attaque entier. »
- **Proposition :** « La séparation aléatoire stratifiée mélange les scénarios ; ses lignes sont tirées parmi les premières lignes de chaque fichier, puis rééchantillonnées (tableau~\ref{tab:cicids-parametres}). Le holdout par scénario réserve au test un fichier d'attaque entier. »
- **Justification :** depuis l'ajout du tableau 13, le lecteur peut être renvoyé au détail chiffré ; la phrase garde son contenu, le point-virgule évite deux deux-points voisins. Seul cas retenu dans les résultats : le reste du chapitre 4 n'a pas montré de problème réel de lisibilité.

## Points examinés sans proposition

- **Résumés FR, EN et Bokuse :** déjà réécrits et contrôlés en T-12 ; pas de nouvelle modification proposée.
- **Réponses aux QR :** structure Réponse / Preuve / Portée / Statut récente (T-14) ; contraintes de longueur et de réserves vérifiées par script.
- **Déclaration d'utilisation des outils d'IA :** exclue du mandat.
- **Termes anglais conservés** (*holdout*, *baseline*, *worker*) : définis en introduction ; à garder.

## Application (après validation de l'auteur)

Pour chaque entrée acceptée : remplacer exactement le texte initial par la proposition (outil d'édition, pas de script shell : le shell réduit `\\` à `\`), puis compiler et relancer les contrôles du point 8 des règles. Noter les entrées refusées ici avec la raison.
