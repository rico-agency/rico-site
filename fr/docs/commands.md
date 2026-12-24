# Les commandes en détail

Vous tapez ces commandes dans votre outil d'IA, dans le dépôt où vous avez lancé `rico install`.

Trois choses valent pour toutes :

- **Une commande s'arrête et demande.** À chaque arrêt, vous avez le choix entre « Valider », « Corriger » et « Arrêter », et vous pouvez toujours taper votre propre réponse.
- **Rien n'est public sans votre accord.** Aucun push, pull request ou commentaire ne part tout seul, et aucun commit non plus, sauf les commits locaux du mode [`auto`](#le-laisser-travailler-seul-auto), que vous demandez. `rico guard` fait poser la question par l'outil d'IA lui-même avant un push ou une pull request, quand il a une telle règle ([détails](cli.md#demander-avant-un-push)).
- **Vous pouvez partir et revenir.** Le travail est enregistré dans des fichiers. `/rico-status` vous dit où vous en êtes.

Perdu ? `/rico-help` dit quoi faire maintenant et liste les commandes. Posez-lui aussi une question : `/rico-help comment relire une pull request ?`.

Un `<ticket>` est une clé de votre outil de tickets (`PROJ-123`) ou une phrase.

## Réaliser un ticket

### `/rico-build <ticket>`

Le parcours complet, du ticket à la pull request. Les agents écrivent, la commande `rico` vérifie, vous décidez :

<p align="center"><img src="../assets/workflow.fr.svg" alt="Vous, les agents et la commande rico, du plan à la pull request" width="720"></p>

0. **Estimation.** Avant qu'aucun agent ne tourne, Rico évalue la taille du ticket à partir de son texte et d'un rapide coup d'œil à ce qu'il touche, puis propose un parcours (`/rico-quick` pour un petit, le plan complet, ou d'abord un affinage pour un gros ou un flou) et l'effort avec lequel les agents travailleront. **Arrêt : vous choisissez.**
1. **Analyse et plan.** L'analyste lit le ticket et le code, puis écrit le plan : de petites étapes, un commit pour chacune. Le relecteur, qui ne l'a pas écrit, le vérifie point par point : chaque règle a son étape, l'ordre tient, les décisions d'architecture sont respectées, les tests sont prévus. `rico trace check` vérifie ensuite, sans agent, que chaque règle a son étape ([détails](cli.md#v-rifier-le-suivi-d-un-ticket)). **Arrêt : vous validez le plan, avec ce verdict sous les yeux.**
2. **Les tests attendus, si vous les voulez.** Avant tout code, l'agent qa écrit les tests qui disent ce que le code doit faire, ses scénarios regroupés par critère, chacun en trois lignes courtes : étant donné un panier de 200 €, quand je passe commande, alors je paie 180 €. Il se demande aussi ce qu'un écran juste ne montre pas : ce qui doit être enregistré, et qui ne doit pas y avoir accès. Le relecteur vérifie qu'aucune règle, aucune limite ni aucun cas d'erreur ne manque, et que les tests échouent sans le code. **Arrêt : vous validez les scénarios**, par leur numéro (« corrige le 2 : c'est 5,90 € »). Ils sont aussi écrits dans un fichier que vous pouvez rouvrir plus tard, `.rico/tickets/<ticket>/SCENARIOS.md`. Rico commite les tests et les verrouille avec `rico expect lock` : les fichiers passent en lecture seule, et les outils d'IA qui ont une règle pour cela refusent de les modifier. Pendant le code, `rico expect check` tourne avant chaque commit : si un test verrouillé a changé, Rico s'arrête et vous montre le diff, et vous seul pouvez l'accepter. Après la revue, l'agent qa écrit des erreurs plausibles et `rico expect selftest` met chacune dans le code : une erreur que les tests laissent passer est un test qui manque, que vous pouvez ajouter.
3. **Code.** Vous choisissez comment :
   - `step` : une étape à la fois. **Arrêt après chaque étape : vous validez le commit.**
   - `auto` : toutes les étapes à la suite, avec des commits locaux, puis la suite sans question, jusqu'à la pull request prête à envoyer ([détails](#le-laisser-travailler-seul-auto)). Il s'arrête au premier problème et ne fait jamais de push.
   - `me` : vous écrivez le code, un assistant vous guide et vérifie votre diff.
4. **Revue.** Le relecteur lit tout ce qui a changé. Les problèmes sont corrigés, puis relus, jusqu'à ce qu'il n'en reste aucun. Il trie aussi les fichiers par risque : cinq au plus à lire vous-même, parce qu'une erreur y coûte cher et ne se voit pas à l'écran (argent, données enregistrées, accès, ce qui sort, ce qui ne s'annule pas), chacun avec la question à se poser en le lisant. La visite guidée des fichiers commence par eux.
5. **Ensuite, chacun vous est proposé :** une visite guidée des fichiers modifiés, la recette, la pull request.

Si une partie du travail est déjà faite (un affinage, un plan validé), `/rico-build` repart de là.

### `/rico-quick <ticket or sentence>`

Le parcours court, pour une petite correction.

1. Si vous êtes sur la branche principale, Rico propose la branche du ticket et la crée avec votre accord. Rien n'est poussé.
2. L'analyste vérifie qu'elle est vraiment petite et écrit un plan court. **Arrêt : vous validez.**
3. Le code est écrit d'une traite, puis relu.
4. **Arrêt : vous validez le commit**, avec les fichiers sensibles à lire vous-même, s'il y en a. La pull request vous est proposée.

Si la correction grossit (un fichier hors du plan, une deuxième partie du code, un comportement que personne n'a décrit), Rico le dit et vous renvoie vers `/rico-build`.

### Le laisser travailler seul : `auto`

Ajoutez `auto` à la fin de l'une ou l'autre commande : `/rico-build PROJ-42 auto`, `/rico-quick PROJ-42 auto`.

- **Vous décidez au début.** Le parcours, le plan et, dans `/rico-build`, les scénarios des tests attendus.
- **Ensuite Rico avance sans poser de question.** Le code avec ses commits locaux, la revue, les corrections qui n'ont qu'une réponse claire (deux tours au plus), les mutants, le brouillon de la pull request.
- **Il ne s'arrête que pour un problème.** Un test encore rouge après une correction, un test verrouillé qui a changé, un fichier hors du plan, un comportement que personne n'a décrit. Vous répondez, et il reprend.
- **Vous décidez à la fin.** Rico montre ce qui a été fait, ce qui reste, ce qui n'a pas été vérifié et les fichiers à lire vous-même. Rien n'est poussé avant votre accord.

Ce qu'il ne fait jamais seul : déverrouiller un test, choisir une règle métier, pousser. La visite guidée et la recette ne sont pas lancées : elles vous sont proposées à la fin. Ce que la revue n'a pas pu corriger seule, et les mutants que les tests ont laissé passer, y sont listés aussi, pas cachés.

Votre outil d'IA peut encore poser ses propres questions de permission, pour lancer une commande ou modifier un fichier : elles viennent de ses réglages, pas de Rico.

### `/rico-plan <ticket>` et `/rico-do <ticket>`

Les deux moitiés de `/rico-build`, quand vous les voulez séparées.

- `/rico-plan` écrit l'analyse et le plan, et fait vérifier le plan par le relecteur. Puis il propose les tests attendus, verrouillés une fois que vous les validez. Rien n'est codé.
- `/rico-do` code un plan validé et reprend à la première étape qui n'est pas faite. Sans plan, il propose d'en faire un. Sur la branche principale, il propose d'abord la branche du ticket. Une fois toutes les étapes faites, si le ticket a des tests verrouillés, il lance les mutants : l'agent qa écrit des erreurs plausibles et `rico expect selftest` vérifie que les tests attrapent chacune.
- **Pas à pas**, chaque étape se termine par un arrêt : le résumé du diff et les vérifications. Rico vous demande alors si vous voulez relire les fichiers de l'étape un par un. Si oui, vous voyez un tableau des fichiers, puis chaque fichier avec ce qui a été fait et pourquoi, son diff et ce qui mérite votre regard, et vous validez, corrigez ou arrêtez après chacun. Si non, vous passez directement à la question du commit.

## Avant le code

### `/rico-discover <idea>`

Pour une idée qui n'est pas encore un ticket.

1. Le pm met par écrit le problème et le résultat que vous voulez. **Arrêt.**
2. Vous l'explorez ensemble, dans la conversation.
3. Le pm propose trois à cinq options, chiffrées par l'analyste, avec une recommandation. **Arrêt : vous choisissez.**
4. Le pm écrit la décision : ce qui en fait partie, ce qui n'en fait pas partie, comment vous saurez que cela a marché. **Arrêt.**

Le résultat est un brief. À partir de là : des brouillons de tickets à affiner ou à réaliser.

### `/rico-design <topic or ticket>`

Trois usages, tous écrits dans un seul fichier que les autres agents lisent :

- `journeys` : le designer décrit les parcours utilisateur, les écrans, les états et les textes. Aucune maquette n'est nécessaire.
- `mockup` : le designer lit une maquette avec votre outil de design (Figma ou tout autre outil que vous avez connecté) et liste ce dont le code a besoin. Vous pouvez donner le lien.
- `review` : le designer compare ce qui a été construit avec la maquette.

Le designer ne modifie jamais rien dans votre outil de design.

### `/rico-epics <topic>`

Pour un sujet plus gros qu'un ticket.

1. Le pm propose des epics, l'analyste les chiffre et les ordonne, le pm décide. **Arrêt.**
2. Le po découpe chaque epic en premières stories. **Arrêt.**

Vous créez vous-même les epics et les stories dans votre outil de tickets. Chacune est ensuite affinée ou réalisée.

### `/rico-refinement <ticket>`

Pour un ticket gros ou flou.

1. Le po met par écrit le besoin et ses critères.
2. L'analyste regarde le code : ce qui est touché, les risques, ce à quoi personne n'a pensé.
3. Le po découpe le ticket et liste les questions ouvertes.

`/rico-slice` suit les mêmes étapes pour un besoin ou un epic.

## Relire et livrer

### `/rico-review`

Relit un diff local, une branche ou une pull request. Le relecteur ne modifie jamais le code. Après les corrections, il relit.

- **Quatre regards**, l'un après l'autre : les cas limites, ce qu'aucun test n'attraperait, les règles et les décisions d'architecture de votre projet, et la sécurité sur ce que le changement touche.
- **Il lance les vérifications** : le contrôle du format, l'analyse statique et les tests des parties touchées. Ce qu'il n'a pas pu lancer est écrit dans les angles morts ; il ne dit jamais que les tests passent sans les avoir lancés.
- **Il remet en cause ses propres remarques** avant de les montrer. Celle qu'il peut réfuter est retirée ; chaque remarque gardée porte `confirmed` ou `to check`. Un problème qui existait déjà avant le changement est listé à part.

### `/rico-acceptance-testing`

Teste ce qui a été construit par rapport au ticket. Le qa propose les cas, puis vous choisissez qui les joue : le qa, vous avec des cas de test écrits, ou les deux. Vous recevez un rapport avec les preuves.

### `/rico-pr`

Tout ce qui tourne autour d'une pull request, avec le publisher. Rico regarde la pull request de la branche et dit quel parcours il prend ; une instruction le choisit à sa place : `/rico-pr description`, `/rico-pr feedback`, `/rico-pr review 123`, `/rico-pr follow 123`.

- **Pas encore de pull request.** Le publisher écrit le titre et la description, en suivant le modèle de votre projet. Si vous corrigez la structure de la description, Rico propose de l'enregistrer comme modèle.
  - **Arrêt : faire le push ?** Les vérifications passent d'abord. Jamais de push forcé.
  - **Arrêt : créer ou mettre à jour la pull request ?**
- **Votre pull request a des commentaires.** Pour chaque commentaire, l'analyste propose une correction, ou une réponse quand il en faut une. Vous validez, corrigez, passez ou arrêtez. Les corrections sont codées, commitées, puis poussées. Un fil appartient au relecteur : Rico ne le résout jamais et ne répond jamais « Fait ».
- **La pull request de quelqu'un d'autre.** Le relecteur lit le code et propose un commentaire simple par constat. Vous les validez un par un, puis la revue est publiée. Relancez-la plus tard pour suivre votre revue : ce qui est corrigé, ce qui manque encore.

## Garder le projet en bon état

### `/rico-init`

Une fois par projet. Plus tard, `/rico-architecture verify` vérifie que ce qu'il a écrit correspond toujours au code. Rico lit le code et écrit la fiche projet, les règles de chaque partie du code et les décisions d'architecture. Il peut proposer des agents dev qui connaissent une partie de votre projet.

### `/rico-architecture`

Enregistre une décision d'architecture, ou en révise une. Une décision remplacée est marquée, jamais supprimée. Vous validez chaque changement.

`/rico-architecture verify` vérifie que ce que Rico a écrit à `/rico-init` correspond toujours au code : chaque décision, les couches et les flux, la fiche projet (zones, commandes, outils), les règles de chaque partie, et les changements de structure qu'aucun document ne mentionne, comme un nouveau service ou une bibliothèque remplacée. Lancez-la quand le code a changé en dehors de Rico, par exemple après le travail de collègues. L'architecte n'écrit rien : il liste chaque écart avec une correction, et vous les validez, corrigez ou ignorez un par un. Quand le code enfreint une décision, rien n'est changé ici : c'est un ticket.

### `/rico-retro`

Après un ticket : ce qui s'est bien passé, ce qui s'est mal passé, ce qu'il faut retenir. Vous choisissez ce qui est gardé. Les tickets suivants le lisent.

- **Elle travaille sur des faits.** Elle compare les fichiers nommés par le plan aux fichiers réellement modifiés, lit ce que la revue et les tests ont trouvé, et écarte ce qu'elle ne peut pas appuyer sur une ligne du ticket, un commit ou un fil de discussion.
- **Elle vérifie ce qui était déjà écrit.** Pour chaque note, règle et décision qui s'appliquait au ticket : suivie, pas suivie, ou fausse. Une note qui n'a pas empêché le problème est reformulée ou déplacée, pas répétée.
- **Chaque leçon va là où elle sera lue.** Une règle d'une partie du code va dans les règles de cette partie, une habitude d'un agent dans son extension, un fait du projet dans la fiche du projet, un changement d'architecture dans une décision, et le reste dans une note de mémoire qui dit quand elle s'applique.

### `/rico-clean`

Range les dossiers de tickets une fois les tickets fusionnés. Il les liste, dit lesquels sont fusionnés et lesquels ont eu leur rétro, propose la rétro de chaque ticket fusionné (les leçons sont tirées du dossier, donc elle passe d'abord), puis demande avant de supprimer. La suppression elle-même est [`rico clean`](cli.md#nettoyer-les-tickets) ; rien d'autre n'est touché.

### `/rico-status`

Dit où en est un ticket, ce qui le bloque et quelle commande lancer ensuite. Il ne fait que lire : aucun agent ne tourne, rien ne change.

### `/rico-help [question]`

Dit quoi faire maintenant : `/rico-init` si le projet n'a pas encore été scanné, le ticket en cours, ou comment en commencer un. Puis elle liste les commandes par moment du travail. Avec une question, elle répond par la commande qui le fait. Elle ne fait que lire, comme `/rico-status`, vers laquelle elle renvoie pour le détail d'un ticket.

## Trois garde-fous

**La traçabilité.** Pour chaque ticket, un tableau suit chaque règle énoncée par le ticket : l'étape du plan qui la couvre, le code, le test, la revue, le résultat de la recette. La description de la pull request dit ce qui n'est pas couvert.

**Le contrôle avant de coder.** Avant la première ligne de code, `/rico-do` vérifie que le plan est prêt : aucune question ouverte dont dépend une étape, chaque règle a une étape, chaque étape a ses fichiers et ses tests. S'il manque quelque chose, rien n'est codé et Rico propose une correction pour chaque manque. Vous pouvez les appliquer, les modifier, arrêter, ou coder quand même (les manques sont alors écrits dans la pull request).

**Un changement en cours de route.** Si un comportement que personne n'a décrit apparaît pendant le code, rien n'est codé pour lui. Rico propose la règle à ajouter. Avec votre accord, seule cette règle est ajoutée au plan et le travail reprend. Vous pouvez aussi l'écarter comme hors périmètre.

---

Les fichiers derrière tout cela : [contrats](../contracts/README.md). Retour au [README](../README.md).
