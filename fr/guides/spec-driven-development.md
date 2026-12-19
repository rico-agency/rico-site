title: Spec Driven Development avec des agents IA · Rico
description: Le Spec Driven Development avec des agents IA : une spec écrite, aux exigences numérotées, est la source de vérité, et chaque plan, ligne de code, revue et test y remonte.
nav: Spec Driven Development avec des agents IA

# Spec Driven Development avec des agents IA

Les agents IA écrivent du code vite. Le difficile, c'est de savoir, six mois plus tard, ce que le code devait faire et pourquoi. Le Spec Driven Development y répond : une spec écrite est la source de vérité, elle vit dans votre dépôt, et tout ce que les agents produisent remonte à l'une de ses exigences.

Rico est un outil gratuit et open source (MIT) qui installe cette façon de travailler dans l'outil d'IA que vous utilisez déjà : Claude Code, OpenCode, Codex et d'autres.

## Ce que veut dire Spec Driven Development

- **La spec vient en premier.** Elle dit ce que la fonctionnalité doit faire, sous forme d'exigences numérotées (`R-1`, `R-2`…). Chacune a des critères que vous pouvez vérifier sans lire le code.
- **La spec reste.** Elle est commitée avec le code, suit vos branches et arrive à votre équipe. Un ticket est jeté une fois livré ; la spec, non.
- **Tout est tracé.** Chaque étape d'un plan nomme les exigences qu'elle couvre. La revue se fait contre la spec. Les tests d'acceptation viennent de ses critères. La pull request liste les exigences livrées.

## Comment cela se passe avec Rico

1. `/rico-spec <feature>` : un agent écrit la spec, un autre la vérifie, et vous la validez.
2. `/rico-plan <ticket>` : chaque étape du plan nomme les exigences qu'elle couvre.
3. `/rico-do <ticket>` : les agents écrivent tout le code.
4. La revue se fait contre la spec, les tests viennent de ses critères, et la pull request liste ce qui a été livré.

Rien n'est commité, poussé ni publié sans votre accord, ici comme partout dans Rico.

## Une spec qui se souvient du pourquoi

Chaque spec se termine par son historique : une ligne par exigence ajoutée, modifiée ou retirée, avec la date, le ticket et la raison.

| Date | Ticket | Ce qui a changé | Pourquoi |
|---|---|---|---|
| 2026-03-02 | SHOP-212 | R-4 modifiée (avant : « un panier expire après 24 h ») | Le juridique a demandé 7 jours |
| 2026-01-15 | SHOP-180 | création : R-1 à R-5 | Première version |

Une ligne n'est écrite que lorsque vous validez le changement, et n'est jamais réécrite. Plus tard, elle répond à « pourquoi est-ce que ça marche comme ça ? » sans fouiller dans git.

## Vous avez déjà du code

La plupart des projets ne partent pas d'une page blanche. Rico a deux commandes pour cela :

- `/rico-spec import` donne une spec à une fonctionnalité qui existe déjà. Rico lit vos documents et votre code, montre où ils s'accordent et où ils se contredisent, et vous tranchez chaque contradiction. Vos documents ne sont jamais modifiés.
- `/rico-spec audit` vérifie que le code fait toujours ce que dit la spec, exigence par exigence. Pour chaque écart, vous décidez : corriger le code, changer la spec, ou plus tard.

## Les petits changements n'ont pas besoin de la spec

Posez-vous une question : après ce changement, la spec dit-elle encore la vérité sans être modifiée ? Une correction de bug, un refactoring ou une mise à jour de dépendance n'y touche pas : `/rico-quick` suffit. Si ce que la fonctionnalité doit faire change, commencez par `/rico-spec`. La revue vous protège : un petit changement qui se révèle modifier un comportement est bloqué et renvoyé vers la spec.

## Spec ou ticket : lequel pour vous

Rico travaille de deux façons, et vous choisissez à `rico install`. Vous pouvez changer plus tard avec `rico mode sdd` ou `rico mode agentic`.

| | Agentic workflow | Spec Driven Development |
|---|---|---|
| La source de vérité | le ticket | une spec écrite |
| Ce qui reste après la livraison | le code et les tests | le code, les tests et la spec |
| Ce qui va dans votre dépôt | rien | les specs, l'architecture et les règles, après votre validation |
| Convient quand | les tickets sont clairs et de courte durée | une fonctionnalité vit longtemps et doit rester documentée |

## Essayer

Installez Rico, choisissez « Spec Driven Development » quand il demande la façon de travailler, puis ouvrez votre outil d'IA et lancez `/rico-init`, puis `/rico-spec` sur une première fonctionnalité.

Pour aller plus loin : [les deux façons de travailler en détail](../docs/spec-driven-development.md), ou Rico pour [Claude Code](guides/claude-code.md), [OpenCode](guides/opencode.md) et [Codex](guides/codex.md).
