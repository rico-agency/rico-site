# La commande `rico`

`rico` est ce que vous tapez dans le terminal. Elle installe Rico dans un projet et le garde à jour. Le travail sur les tickets se passe ailleurs : dans votre outil d'IA, avec les [commandes](commands.md).

## Toutes les commandes

| Commande | Ce qu'elle fait |
|---|---|
| `rico install` | Installe Rico dans le dépôt où vous vous trouvez. Là où Rico est déjà installé, il propose d'abord de mettre à jour en gardant vos choix (le défaut, comme `rico update`) ou de répondre de nouveau à toutes les questions. |
| `rico install --yes` | Là où Rico est déjà installé : met à jour, sans poser de questions. |
| `rico update` | Reconstruit et réinstalle. À lancer après une mise à jour de Rico ou la modification d'un agent. |
| `rico status` | Liste vos projets, leurs outils d'IA et leurs tickets en cours. |
| `rico tickets` | Liste les dossiers de tickets du projet : étapes faites, fusionné ou non, rétro faite ou non. |
| `rico clean <ticket>…` ou `rico clean --merged` | Supprime des dossiers de tickets. Voir [Nettoyer les tickets](#nettoyer-les-tickets). |
| `rico connect` | Règle votre hébergeur de code, votre outil de tickets et votre outil de design. |
| `rico guard` | Fait demander vos outils d'IA avant un push, une pull request ou un commentaire public. Proposé aussi à la fin de `rico install`. |
| `rico expect lock <KEY> <file>...` | Verrouille les tests attendus d'un ticket. `rico expect check <KEY>` dit ensuite si l'un d'eux a changé, et `rico expect selftest <KEY> --run "<command>"` s'ils attrapent les erreurs. `rico expect unlock <KEY>` ouvre le verrou. |
| `rico trace check <KEY>` | Vérifie le suivi d'un ticket : chaque règle a son étape du plan et son scénario. `rico trace files <KEY>` vérifie que chaque fichier modifié est nommé par le plan. [Détails](#v-rifier-le-suivi-d-un-ticket). |
| `rico extend <name>` | Ajoute vos propres règles à un agent ou à une commande. |
| `rico tool [tool]` | Fait passer le projet à un autre outil d'IA : sauvegarde le dossier du projet dans un fichier, retire les liens de l'ancien outil, installe le nouveau. `--yes` ne demande rien. |
| `rico provider [provider]` | Change le fournisseur des modèles qui font tourner les agents (`claude`, `gpt`, `gemini`…), pour l'outil qui vous laisse choisir : OpenCode. |
| `rico model <level\|agent> <model>` | Change le modèle d'un niveau (`strong`, `standard`, `fast`) ou d'un seul agent, puis reconstruit. Un tiret à la place du modèle rétablit la valeur par défaut. Sans arguments : identique à `rico models choose`. |
| `rico models [tool]` | Affiche les modèles que Rico connaît pour chaque outil d'IA. |
| `rico models choose [project]` | Redemande le modèle et l'effort des agents, puis reconstruit. Sans nom : le projet du dossier courant. |
| `rico set <project> <agent> <tool> <model> [effort]` | Fixe le modèle d'un seul agent. |
| `rico link <project> <folder>` | Relie un worktree git à un projet. |
| `rico backup [file.tgz]` | Sauvegarde vos dossiers de projet dans un seul fichier. |
| `rico restore <file.tgz>` | Les remet à partir de ce fichier, sur une nouvelle machine ou après une perte. Voir [Sauvegarder et restaurer](#sauvegarder-et-restaurer). |
| `rico uninstall [project]` | Retire Rico d'un projet. Vos notes sont conservées. |
| `rico --version` | Affiche la version. |

`update`, `connect`, `tool`, `provider`, `model` et `uninstall` prennent le projet du dossier où vous vous trouvez quand vous n'en nommez aucun.

## `rico install`, question par question

Appuyez sur Entrée pour garder une valeur par défaut. Rien n'est écrit avant le récapitulatif final.

Les choix sont des listes où vous vous déplacez avec les flèches. Là où le terminal ne peut pas les dessiner (un script, un tube), Rico demande à la place des numéros sur une ligne.

1. **Langue** : anglais ou français. Les agents vous répondent et écrivent leurs fichiers dans cette langue.
2. **Projet** : Rico trouve le dépôt et propose un nom.
3. **Outil d'IA** : une liste où vous en choisissez un. L'outil trouvé sur votre machine est déjà sélectionné : déplacez-vous avec les flèches, confirmez avec Entrée. Sans terminal où dessiner (un script, un tube), Rico affiche à la place des numéros à taper, et vous pouvez alors donner plusieurs outils.
4. **Modèles** : OpenCode donne accès aux modèles de plusieurs éditeurs. Rico demande donc d'abord lesquels se trouvent derrière : Claude, GPT, Gemini, GitHub Copilot, DeepSeek, Mistral, Grok, OpenRouter ou un autre fournisseur. Choisissez-en un, ou le modèle de votre session. Le modèle de chaque niveau de travail est ensuite proposé parmi ceux de ce fournisseur : vous le gardez, vous en choisissez un autre ou vous en tapez un. Puis, pour chaque outil d'IA, un tableau des agents avec leur modèle et leur effort. Entrée les garde tous. Pour en changer certains, cochez-les avec Espace, puis choisissez le modèle et l'effort de chacun dans une liste où la valeur recommandée est signalée. Vous pouvez aussi taper le nom d'un modèle que Rico ne connaît pas.
5. **Portée** : `project` installe dans ce dépôt seulement ; `global` rend les agents disponibles dans tous vos projets.
6. **Récapitulatif et confirmation.** Puis Rico installe.
7. **Worktrees** : Rico propose un hook git qui relie tout seul les nouveaux worktrees. Un projet à qui la question n'a jamais été posée, installé avant elle, la reçoit à son prochain `rico update` dans un terminal ; un non n'est pas redemandé.
8. **Vos outils** : hébergeur de code, outil de tickets, outil de design. Voir « Connecter vos outils » ci-dessous.
9. **Les règles qui demandent avant un push** : voir « Demander avant un push » ci-dessous.
10. **Vos outils d'IA dans le dossier du projet** : `.rico` est un lien vers un dossier hors de votre dépôt, et un outil d'IA demande avant de modifier un fichier hors du dépôt. Rico propose les règles qui laissent chaque outil écrire dans le dossier du projet, et seulement là, à côté de vos règles et après une sauvegarde :
    - Claude Code : dans `.claude/settings.local.json` (masqué pour git), le dossier comme dossier de travail et quatre règles pour y modifier et y écrire.
    - OpenCode : dans `~/.config/opencode/opencode.json`, une règle `external_directory` pour ce dossier. Rien n'est ajouté quand OpenCode est déjà ouvert à tous les dossiers.
    - Antigravity : dans `~/.gemini/antigravity-cli/settings.json`, une règle pour lire et une règle pour écrire dans ce dossier.
    - Codex : Rico ne change pas ses réglages. Si son bac à sable demande ou refuse, lancez-le avec `codex --add-dir ~/.rico/<project>`.

    Un projet installé avant cette question est interrogé à son prochain `rico update` dans un terminal ; un non n'est pas redemandé. Les règles d'OpenCode et d'Antigravity viennent de leur documentation et n'ont pas été vérifiées en conditions réelles.

`rico install` ne lit pas votre code : il faut pour cela votre outil d'IA. Il se termine donc en vous indiquant l'étape suivante, l'examen de l'architecture. Ouvrez votre outil d'IA dans le projet et lancez `/rico-init` une fois. Il lit votre code et soumet à votre approbation :

- l'architecture : les parties du projet, les couches, les décisions qui tiennent le code ensemble ;
- la fiche projet et les règles de chaque partie ;
- des agents dev propres à votre code, un par partie distincte (par exemple `rico-dev-mobile` pour une application Flutter et `rico-dev-api` pour un service Go), quand le projet en compte plusieurs.

## Ce que `rico install` installe

- Un dossier pour le projet dans `~/.rico/`, hors de tout dépôt.
- Tous les agents et toutes les commandes de Rico, chacun nommé `rico-<name>` (`/rico-build`, `rico-reviewer`…). Ainsi, aucun ne prend le nom d'une commande que votre outil d'IA possède déjà, comme `/plan` ou `/review`. Il n'y a rien à choisir.
- Des liens vers ce dossier dans votre dépôt, un par fichier, chacun masqué pour git sur votre machine. Rico les ajoute à côté de vos propres fichiers et n'en remplace jamais un.
- Là où un dossier de votre outil d'IA (`.opencode`, `.claude`…) est lui-même un lien vers un dossier que vous partagez entre projets, Rico demande avant d'y ajouter ses liens, à côté de vos fichiers. Tous les projets qui utilisent ce dossier voient alors les commandes de Rico. Si ce dossier est dans un dépôt git à lui (vos dotfiles), les liens de Rico y sont aussi masqués pour git. Répondez non, ou installez avec `--yes`, et Rico n'y écrit rien.
- Si vous l'acceptez, un hook git qui relie tout seul les nouveaux worktrees.
- Si vous les acceptez, les règles de vos outils d'IA qui demandent avant un push, et celles qui les laissent écrire dans le dossier du projet.

`rico uninstall` retire tout cela et rien d'autre.

## Connecter vos outils

```sh
rico connect
```

Pour votre hébergeur de code (GitHub, GitLab, Bitbucket…), votre outil de tickets (Jira, Linear, Notion, issues…) et votre outil de design (Figma…), Rico cherche un moyen de l'atteindre, dans cet ordre :

1. **Une connexion que vous avez déjà** dans l'un de vos outils d'IA : Rico la réutilise et propose de l'ajouter à vos autres outils.
2. **Le connecteur officiel de l'outil** (un serveur MCP) : Rico le propose et ne l'ajoute qu'avec votre accord, après une sauvegarde du fichier de configuration.
3. **Un outil en ligne de commande ou un jeton d'API** : Rico vous indique seulement les options. Il n'installe rien et ne se connecte jamais à un compte. Faites le réglage vous-même, puis relancez `rico connect`.

Les jetons restent dans votre profil de shell ou votre trousseau, jamais dans les fichiers de Rico. Un outil qui n'est pas encore réglé est signalé comme tel : les agents vous posent alors la question au lieu d'essayer de l'installer.

## Demander avant un push

```sh
rico guard
```

Les commandes de Rico s'arrêtent et demandent avant toute action publique. Mais un modèle peut ignorer une consigne écrite. Une règle de permission de l'outil d'IA ne peut pas être ignorée : c'est l'outil lui-même qui vous pose la question, quoi que le modèle ait décidé. `rico guard` ajoute de telles règles pour `git push`, pour la création, la fusion, le commentaire et la revue d'une pull request avec `gh` ou `glab`, et pour les outils du connecteur de votre hébergeur de code qui font la même chose. Il couvre aussi `rico expect unlock` : ouvrir le verrou des [tests attendus](#verrouiller-les-tests-attendus), c'est à vous de le décider.

Pour chaque outil d'IA du projet, Rico montre le fichier et le nombre de règles, et n'écrit qu'avec votre accord :

| Outil d'IA | Fichier | Portée |
|---|---|---|
| OpenCode | `~/.config/opencode/opencode.json` | tous vos projets |
| Claude Code | `.claude/settings.local.json` | ce projet, masqué pour git |
| Codex | `~/.codex/rules/rico.rules` | un fichier propre à Rico, tous vos projets |
| Antigravity | `~/.gemini/antigravity-cli/settings.json` | tous vos projets |

- Dans un fichier de réglages qui est à vous, Rico ajoute ses règles à côté des vôtres, après une sauvegarde, et n'en remplace aucune. La sauvegarde d'un fichier du dépôt va dans le dossier du projet, dans `~/.rico/` : git ne voit rien.
- Rico ne touche pas à un fichier, et le dit, quand il contient des commentaires, ne peut pas être lu, est versionné dans git, ou se trouve dans un dossier d'outil qui est un lien vers un dossier partagé avec d'autres projets.
- Une règle pour ce projet seulement est proposée par défaut. Une règle qui touche tous vos projets, c'est à vous de l'ouvrir : Entrée, et `--yes`, répondent non.
- `rico uninstall` retire exactement les règles que Rico a ajoutées, et rien de ce qui est à vous.

## Verrouiller les tests attendus

```sh
rico expect lock PROJ-42 test/discount_test.dart test/fixtures/cart.json
rico expect check PROJ-42
```

Des tests écrits avant le code disent ce que le code doit faire. Un modèle qui n'arrive pas à en faire passer un peut modifier le test au lieu du code. `rico expect lock` garde une empreinte de chaque fichier que vous nommez dans `.rico/tickets/<KEY>/EXPECT.lock`, hors de git, et `rico expect check` compare les fichiers avec elle. C'est la commande qui vérifie, pas un agent.

<p align="center"><img src="../assets/expected-tests.fr.svg" alt="De rico expect lock à rico expect selftest : ce que fait la commande" width="720"></p>

- `check` se termine avec le code 0 et dit « Inchangé » quand chaque fichier correspond. Il se termine avec le code 1 et nomme chaque fichier modifié ou absent, avec son diff : par rapport à la version verrouillée quand les fichiers étaient commités au moment du verrou, sinon par rapport au dernier commit. Il se termine avec le code 2 quand il n'y a pas de verrou ou que la clé est invalide.
- Nommez aussi les fichiers dont les tests dépendent : fixtures, mocks, configuration des tests, images de référence.
- Un chemin hors du dépôt, un dossier ou un fichier absent est refusé, et rien n'est écrit.
- Seuls les fichiers que vous nommez sont verrouillés. Le code de l'application reste libre.
- Le projet est celui du dossier où vous êtes, le dépôt principal ou un worktree relié ; sinon, nommez-le en dernier.
- Le verrou garde une ligne datée par déverrouillage, et par fichier modifié, retiré ou ajouté.

### Ce qui arrête l'IA

| | Claude Code | OpenCode | Antigravity | Codex |
|---|---|---|---|---|
| Écrire dans le fichier : une redirection, un script qui l'ouvre | fichier en lecture seule | fichier en lecture seule | fichier en lecture seule | fichier en lecture seule |
| Les outils d'édition, qui mettent un nouveau fichier à la place | refusé par une règle | refusé par une règle | refusé par une règle | pas toujours arrêté |
| `sed -i` sur le fichier | refusé par une règle | refusé par une règle | pas arrêté | pas arrêté |
| `chmod`, `rm`, `mv` sur le fichier | refusé par une règle | refusé par une règle | pas arrêté | pas arrêté |
| `rico expect unlock` | l'outil vous demande | l'outil vous demande | l'outil vous demande | l'outil vous demande |

Ce qui n'est pas arrêté est tout de même vu : `rico expect check` le montre avant le commit.

- **Où sont les règles** : avec celles de `rico guard`, ou pour OpenCode dans `.opencode/opencode.json` du projet, caché de git. Rico les ajoute à chaque verrouillage, pour ces fichiers seulement, et les retire au déverrouillage.
- **Elles ont besoin de `rico guard`** (ou de la même question de `rico install`). Sans lui, les fichiers sont seulement en lecture seule. Dans un projet installé avant cette version, lancez-le une fois.
- **OpenCode** : ouvrez-le à la racine du dépôt. Ses règles nomment un fichier par son chemin depuis le dossier où il est ouvert.
- **Essayé en vrai** : OpenCode 2.3.0 a refusé de modifier un test verrouillé, même avec `--auto`. Les règles de Claude Code et d'Antigravity suivent leur documentation ; elles n'ont pas encore été vérifiées en conditions réelles.
- **Codex** n'a pas de règle pour un seul fichier que Rico pourrait ajouter sans modifier votre `config.toml`.

C'est un verrou, pas un coffre-fort. L'IA tourne avec vos droits : un script fait pour le contourner (changer les droits, puis réécrire le fichier) le peut encore. C'est le rôle de `rico expect check` : il compare les empreintes avant chaque commit et montre le diff.

Pour modifier exprès un test verrouillé :

```sh
rico expect unlock PROJ-42 --reason "limit moved to 99"
# change the test, then
rico expect lock PROJ-42 test/discount_test.dart test/fixtures/cart.json
```

Tant que le verrou est ouvert, `check` se termine avec le code 1. `rico clean`, une fois le ticket fusionné, et `rico uninstall` rendent les fichiers modifiables. D'ici là, votre propre éditeur les voit aussi en lecture seule.

### Les tests attrapent-ils les erreurs ?

Un test verrouillé peut encore laisser passer une erreur. Une fois que le code fait passer les tests, `rico expect selftest` met de fausses erreurs dans le code, une à la fois, et lance les tests : chacune doit les faire échouer. Ces fausses erreurs sont ce que le test de mutation appelle des **mutants** : un mutant que les tests laissent passer révèle un test qui manque.

Chaque fausse erreur est un fichier de `.rico/tickets/<KEY>/fakes/`, nommé d'après l'erreur qu'il introduit :

```
file: lib/cart.dart
-   if (amount > 100)
+   if (amount >= 100)
```

```sh
rico expect selftest PROJ-42 --run "flutter test test/discount_test.dart"
```

- D'abord, les tests tournent sur le code tel qu'il est : ils doivent passer, sinon rien n'est jugé (code 2).
- Puis, pour chaque fausse erreur : le texte exact est remplacé, les tests tournent, et le fichier revient à l'octet près, même après une erreur ou un Ctrl-C. `✓ caught` : les tests ont échoué. `✗` : ils sont passés avec l'erreur dans le code, il manque donc un test.
- Un selftest tué en plein milieu (terminal fermé, coupure de courant) laisse une erreur dans le code. L'original est d'abord copié dans le dossier du ticket : la commande `rico expect` suivante le remet et le dit. Si vous avez modifié le fichier entre-temps, elle ne touche à rien et vous montre les deux.
- Une fausse erreur dont le texte n'est pas exactement une fois dans le fichier, ou qui vise un test verrouillé, n'est pas applicable : une fausse erreur modifie le code, jamais les tests.
- `--timeout <minutes>` (10 par défaut) limite chaque lancement ; un lancement trop long n'est pas jugé.
- Code 0 quand chaque fausse erreur est attrapée, 1 sinon. À la fin, `git status` et le verrou doivent être comme avant.

### Les idées derrière

Aucune n'est nouvelle. Rico les réunit pour un cas où celui qui écrit le code peut aussi être tenté de changer les tests.

| Nom connu | Dans Rico |
|---|---|
| Scénarios « étant donné, quand, alors » (développement piloté par le comportement, BDD) | l'agent qa les écrit à partir du ticket, et vous les validez |
| Tests avant le code (développement piloté par les tests, TDD) | les tests attendus, qui doivent d'abord échouer |
| Empreintes de fichiers | `rico expect lock` et `rico expect check` |
| Mutants (test de mutation) | les fausses erreurs, et `rico expect selftest` |

Un outil de test de mutation (Stryker, PIT…) fabrique seul beaucoup de mutants, à partir de petits changements du code : `>` devient `>=`. Dans Rico, l'agent qa en écrit quelques-uns pour le ticket, proches de ses règles : « la remise s'applique aussi en dessous de 100 € ». Un bon résultat vaut donc pour ces erreurs-là, pas pour toutes les erreurs possibles. Si votre projet a déjà un tel outil, gardez-le : les deux se complètent.

## Vérifier le suivi d'un ticket

```bash
rico trace check PROJ-42
rico trace files PROJ-42
```

Un ticket est découpé en règles, numérotées `C-1`, `C-2`… Chacune est suivie dans un tableau, `TRACE.md` : son étape du plan, son code, son test. Ce sont les agents qui écrivent ce tableau. Ces deux commandes le vérifient, pour que « chaque règle est couverte » soit dit par la commande, pas par un agent.

`rico trace check` lit trois fichiers du ticket et les compare :

- chaque règle a une étape, et cette étape existe dans le plan ;
- le plan et le tableau nomment les mêmes règles, étape par étape ;
- une fois les scénarios écrits, chaque règle en a un dans `SCENARIOS.md`, ou une ligne qui dit pourquoi elle n'en a pas.

`rico trace files` compare ce que git dit avoir changé depuis la validation du plan avec les fichiers que le plan nomme. Un fichier que personne n'a prévu est l'endroit où l'IA a improvisé : il est nommé, et vous décidez s'il reste.

```text
✗ C-3: no plan step in TRACE.md. An item without a step is not built.
✗ config.py: changed since the plan was validated, and no step of the plan names it.
```

- **Quand** : `/rico-plan` lance la première après le plan et avant le verrou des tests attendus ; `/rico-do` lance la première avant de coder et la seconde avant chaque commit ; la revue lance les deux.
- **Code 0** quand tout tient, **1** quand un lien manque ou qu'un fichier est hors du plan, **2** quand un fichier du ticket manque. Une ligne que la commande ne sait pas lire compte comme un problème, jamais comme un succès.
- **Rien n'est écrit, et aucune IA n'est interrogée.** Les commandes ne font que lire. Elles n'empêchent pas l'IA d'écrire un fichier : elles le voient après coup, avant le commit.
- **Ce qu'elles ne vérifient pas** : que le test nommé pour une règle vérifie bien cette règle. Cela reste la lecture du relecteur, puis le travail des mutants.
- Un test attendu verrouillé compte comme prévu. Un fichier que vous acceptez hors du plan est écrit dans le plan avec votre raison, et la commande passe.

## Ajouter vos propres règles

```sh
rico extend reviewer            # for this project
rico extend reviewer --global   # for all your projects
```

Cette commande crée un fichier et affiche son chemin (et l'ouvre dans votre éditeur quand `EDITOR` est défini). Écrivez-y vos règles en mots simples, par exemple « toujours vérifier les migrations de base de données ». L'agent ou la commande les lit à chaque exécution. Vos règles s'ajoutent à celles de Rico : elles ne peuvent pas retirer une règle de sécurité, comme demander avant un push.

Ne modifiez pas un fichier que Rico a installé (`.claude/skills/rico-quick/SKILL.md`…) : c'est un lien vers ce que Rico a construit, et le prochain `rico update` le reconstruit. Si vous l'avez fait, rien n'est perdu : avant de reconstruire, Rico copie chaque fichier que vous avez modifié ou ajouté dans `~/.rico/<project>/edited/`, les liste, et vous rappelle `rico extend`.

## Nettoyer les tickets

Chaque ticket garde ses fichiers de travail dans `~/.rico/<project>/tickets/<KEY>/`. Une fois le ticket fusionné, vous n'en avez plus besoin, sauf pour une chose : la rétro les lit.

```sh
rico tickets                 # chaque ticket : étapes faites, fusionné ou non, rétro faite ou non
rico clean --merged          # supprime les tickets fusionnés dont la rétro est faite
rico clean SHOP-1            # supprime un ticket
```

Dans votre outil d'IA, `/rico-clean` fait tout dans l'ordre : il liste les tickets, propose la rétro de chaque ticket fusionné, puis demande avant de supprimer.

- **Fusionné** veut dire que chaque commit des étapes du plan est dans la branche cible (celle par défaut du dépôt distant, sinon `main` ou `master`). Rico ne fait pas de fetch : lancez `git fetch` d'abord. Une fusion en squash ne laisse aucune trace de ces commits : Rico ne voit pas le ticket comme fusionné, et vous le nommez avec `--force`.
- **La rétro d'abord.** Sans le `RETRO.md` que `/rico-retro` laisse dans le dossier, `rico clean` refuse. `--no-retro` supprime sans elle ; ses leçons sont alors perdues.
- **Rien n'est supprimé sans un nom.** `rico clean` seul ne fait rien. Il liste ce qu'il supprime, demande, et dit que c'est irréversible. `--yes` saute la question.
- **Seul le dossier du ticket part.** La mémoire, les règles, vos agents et les dossiers des pull requests et des recettes restent.

## Mettre à jour et retirer

```sh
npm update -g rico-agent   # a new version of Rico
rico update                # then, in each project
```

```sh
rico uninstall             # removes the links and the hook
```

Votre dossier de projet dans `~/.rico/` est conservé.

## Sauvegarder et restaurer

Le travail en cours de vos tickets (analyses, plans, verrous), la mémoire, les règles et vos agents sont dans `~/.rico/`, hors de git : une nouvelle machine ne les reçoit pas avec un `git clone`.

```sh
rico backup                        # ~/rico-backup-<date>.tgz
rico backup ~/Dropbox/rico.tgz     # or where you say: a synced folder, a USB key
```

Sur la nouvelle machine, une fois Rico installé :

```sh
rico restore rico.tgz              # the project folders come back in ~/.rico/
cd my-project && rico install      # in each repository: Rico finds the folder and links it here
```

- **Rien n'est remplacé sans un oui.** Un projet déjà présent est gardé ; si vous dites oui, celui qui était là est d'abord sauvegardé dans un fichier à part. `--yes` garde tous les projets déjà présents.
- **Le dépôt peut être ailleurs.** `rico install` rattache le dossier restauré au dépôt où vous le lancez, et propose de nouveau ce qui appartient à la machine : le hook, les règles de vos outils d'IA. Donnez au projet le même nom qu'avant.
- **Hors de la sauvegarde** : votre code et les tests verrouillés, qui sont dans git, et ce qui est construit à partir du reste et reconstruit. Les jetons ne sont jamais dans `~/.rico/`.
- `rico restore` n'écrit que des fichiers et des dossiers dans `~/.rico/` : un lien ou un chemin du fichier qui mène ailleurs est laissé de côté.

---

Retour au [README](../README.md).
