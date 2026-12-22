#!/usr/bin/env python3
"""Builds the website of Rico into dist/site, in English (/) and in French (/fr/): home, skills, commands, docs.

The content comes from the public repository of Rico (README.md, docs/*.md, assets/, package.json, config/tools.json),
found with RICO_SOURCE (default: ../rico). This repository holds what is specific to the site: this script, style.css
and fr/, the French translations of the README and the docs (same structure, section for section). A French page that
has no translation yet is built from the English text. Standard library only.
Usage: RICO_SOURCE=<folder of rico-agent> python3 site.py [output folder]
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent  # this repository: script, style, French translations
ROOT = Path(os.environ.get("RICO_SOURCE") or HERE.parent / "rico").resolve()  # the repository of Rico: what the site says
REPO = "https://github.com/rico-agency/rico-agent"
NPM = "https://www.npmjs.com/package/rico-agent"
SITE = "https://rico-agent.com/"  # the public address: canonical links, sitemap, llms.txt
DOCS = ["how-it-works", "commands", "ai-tools", "cli"]
LANGS = {"en": "", "fr": "fr/"}  # language -> its folder in the site
MOVED = {"docs/spec-driven-development/": "docs/how-it-works/", "spec-driven-development/": ""}  # pages that are gone -> where their old links lead
ROLES = ["po", "analyst", "architect", "dev", "dev-assistant", "reviewer", "qa", "publisher", "retro"]  # left to right in assets/roles.svg
# The guides: one page per question people type in a search engine ("Rico for Claude Code"…). Written here, in guides/<name>.md
# and fr/guides/<name>.md, with three header lines (title, description, nav) before the text. Check them when Rico changes.
GUIDES = ["claude-code", "opencode", "codex", "antigravity"]
GUIDE_ROLE = {"claude-code": "dev", "opencode": "architect", "codex": "reviewer", "antigravity": "qa"}
DOC_ROLE = {"how-it-works": "architect", "commands": "dev", "ai-tools": "dev-assistant", "cli": "analyst"}

T = {  # every sentence the site adds to what the README and the docs say
    "en": {
        "tagline": "A team of AI agents for your tickets, in the AI tool you already use.",
        "title": "Rico: a team of AI agents for Claude Code, OpenCode, Codex and Antigravity",
        "description": "Rico's agents analyze a ticket, plan it, code it step by step, review it and prepare the pull request, in the AI tool you already use. You validate at each stop.",
        "nav": ("Skills", "Commands", "Docs", "Install"), "github": "Rico on GitHub", "other": ("fr", "Français", "FR"),
        "theme": ("Theme: system", "Theme: light", "Theme: dark"),
        "footer": "early. MIT license.", "report": "Report a problem",
        "foot": ("Site", "Docs", "Project", "Changelog", "License", "Made for developers who want to keep the last word."), "copy": "Copy", "copied": "Copied",
        "pill": "nothing published without your yes", "skills": "skills", "agents": "agents", "agents_job": "agents, one job each", "tools": "AI tools supported",
        "h1": "A team of AI agents for your tickets, in the AI tool you <em>already use</em>.",
        "lead": "You give a ticket. Rico's agents analyze it, write a plan, code it step by step, review the code, test it and prepare the pull request. You validate at each stop.",
        "cta": ("See the skills", "Read the docs"), "run": "Example run", "run_alt": "Example run: four stops, each one waits for you", "penguin": "Rico, a penguin with a walkie-talkie",
        "gates": [("Plan", "analyst · PLAN.md · 5 steps", "Validated"), ("Code", "dev · step 3/5 · commit ready", "Your turn"),
                  ("Review", "reviewer · reads everything that changed", "Next"), ("Pull request", "publisher · nothing pushed yet", "Waits for your yes")],
        "way": ("Not a prompt. A way of working.", "Your repository stays yours.",
                'Rico works with <a href="{L}docs/ai-tools/">four AI tools</a>: Claude Code, OpenCode, Codex and Antigravity. It adds nothing to your repository that your team can see.'),
        "job": ("A team for the whole job", "From a vague idea to a pull request."),
        "tools_home": ("Your AI tool", "Four tools, so that each one gets checked.", "The same agents and commands install in each of them. Pick yours for its guide.",
                       {"claude-code": ("Agents and commands", "Subagents and slash commands; each agent runs on its Claude model."),
                        "opencode": ("Agents and commands", "Agents and commands, on the models of the provider you choose."),
                        "codex": ("Agents and skills", "Agents in TOML and commands as skills; each agent runs on its GPT model."),
                        "antigravity": ("Skills", "Each role becomes a skill, on the model of your session.")}),
        "steps": [("Before the code", "Frame the problem, describe the journeys, slice the work."), ("Do the ticket", "Analysis, plan, code step by step, review. A stop at each stage."),
                  ("Ship it", "Test against the ticket, write the pull request, handle the comments.")],
        "skills_home": ("The skills", "One skill per job. The agents do the work, and stop to ask.",
                        'You type a skill in your AI tool. A ticket can be a key from your ticket tool (Jira, Linear, GitHub issues…) or a sentence. <a href="{L}skills/">All the skills</a>.'),
        "crew": ("The agents", "Each agent has one job.", "The skills call them for you, and a badge in the terminal shows who is working.", "The agents of Rico, from the product owner to the retrospective"),
        "trust": ("When the AI writes the code", "You validate the scenarios. The AI writes the code. It can't quietly change the tests.", 'You check what matters, not every line. <a href="{L}docs/cli/#lock-the-expected-tests">How the lock works</a>.',
                  [("Tests locked before the code", "The qa agent writes the tests first, and you validate their scenarios. Rico then locks the files: they are read-only, and a change is caught before each commit."),
                   ("Tests that are tested", "Once the code passes, Rico puts fake mistakes in it, one at a time. A mistake the tests let through is a missing test."),
                   ("The few files to read yourself", "The review names at most five files where a mistake costs much and does not show on the screen: money, saved data, access. Each comes with the question to ask while reading.")]),
        "faq_head": ("Questions", "What people ask first."),
        "install": ("Install", "One command, then <code>/rico-init</code>.",
                    "You need macOS, Linux or Windows, Node, Python 3.9 or later, git, and at least one AI tool. Run it in the git repository of your project. Nothing is written before the final confirmation.",
                    "To remove everything: <code>npx rico-agent uninstall</code>. To keep a <code>rico</code> command: <code>npm install -g rico-agent</code>."),
        "skills_page": ("Rico skills: the slash commands for your AI tool", "Every skill of Rico, by moment: before the code, the ticket, the pull request. Each one stops and asks before anything is committed or pushed.",
                        "Every skill, by moment.", 'You type them in your AI tool, in the repository where you ran <code>rico install</code>. Each one stops and asks: "Validate", "Correct" or "Stop". <a href="{L}docs/commands/">Each skill in detail</a>.'),
        "commands_page": ("The rico command line · Rico", "The rico command in the terminal: install, update, status, integrations, AI tool, models, uninstall.",
                          "The <code>rico</code> command.", 'You type these in your terminal. They install Rico, keep it up to date and change its settings; the work on tickets happens in your AI tool, with the <a href="{L}skills/">skills</a>. <a href="{L}docs/cli/">All commands and options</a>.'),
        "guides": "Guides", "more_guides": "Other guides", "guide_install": "Install Rico",
        "docs": "Docs", "docs_suffix": "Rico docs", "prev": "Previous", "next": "Next",
        "about": {
            "how-it-works": "Where Rico keeps its files, how it builds its agents for each AI tool, and why your repository stays clean.",
            "commands": "Each Rico skill in detail: what it does, which agents it calls and where it stops to ask you.",
            "ai-tools": "The four AI tools Rico supports (Claude Code, OpenCode, Codex and Antigravity), and the checklist for a first run.",
            "cli": "The rico command in the terminal: install step by step, update, integrations, models, your own rules, uninstall.",
        },
        "faq": [
            ("What is Rico?", "Rico is an open source command-line tool that installs a team of AI agents in the AI coding tool you already use. You give a ticket: the agents analyze it, write a plan, code it step by step, review the code, test it and prepare the pull request. You validate at each stop."),
            ("Which AI tools does Rico work with?", "Four: Claude Code, OpenCode, Codex and Antigravity. The same agents and commands install in each of them."),
            ("Does Rico change my repository?", "No. Rico's files live in ~/.rico/, outside git. Your repository only gets links, hidden from git on your machine, so git status does not change and your team sees nothing."),
            ("Can Rico commit, push or open a pull request on its own?", "No. Commits, pushes, pull requests and comments all wait for your \"Validate\". Rico never installs a tool for you, never logs in and never stores a token."),
            ("Can the AI change the tests to make them pass?", "Not without you seeing it. Before any code, the qa agent writes the tests that say what the code must do, and you validate their scenarios. Rico then locks them: the files are read-only, and Claude Code, OpenCode and Antigravity are told to refuse to edit them. It is a lock, not a vault: a script made to get around it still can, so rico expect check compares each file with its fingerprint before every commit, and a test that changed stops the work until you decide. Once the code passes, rico expect selftest puts fake mistakes in it to check that the tests catch them. It is test-driven development where the agent that codes cannot rewrite the tests unnoticed."),
            ("Do I have to read all the code the AI writes?", "You decide. The reviewer agent reads everything that changed, then names at most five files to read yourself, because a mistake there costs much and does not show on the screen: money, saved data, access, what leaves, what cannot be undone. A file left out of the list can still hold a mistake: it helps you choose, it guarantees nothing."),
            ("How do I install Rico?", "Run npx rico-agent install in the git repository of your project. You need macOS, Linux or Windows, Python 3.9 or later, git and at least one AI tool. On Windows, turn on Developer Mode first."),
            ("Is Rico free?", "Yes. Rico is free and open source under the MIT license. It runs inside the AI tool you already have, with the models you choose."),
            ("How do I remove Rico?", "Run rico uninstall. Your project notes in ~/.rico/ are kept."),
        ],
    },
    "fr": {
        "tagline": "Une équipe d'agents IA pour vos tickets, dans l'outil IA que vous utilisez déjà.",
        "title": "Rico : une équipe d'agents IA pour Claude Code, OpenCode, Codex et Antigravity",
        "description": "Les agents de Rico analysent un ticket, le planifient, le codent étape par étape, relisent le code et préparent la pull request, dans l'outil IA que vous utilisez déjà. Vous validez à chaque arrêt.",
        "nav": ("Skills", "Commandes", "Docs", "Installer"), "github": "Rico sur GitHub", "other": ("en", "English", "EN"),
        "theme": ("Thème : système", "Thème : clair", "Thème : sombre"),
        "footer": "version jeune. Licence MIT.", "report": "Signaler un problème",
        "foot": ("Site", "Docs", "Projet", "Journal des versions", "Licence", "Fait pour les développeurs qui veulent garder le dernier mot."), "copy": "Copier", "copied": "Copié",
        "pill": "rien n'est publié sans votre accord", "skills": "skills", "agents": "agents", "agents_job": "agents, un métier chacun", "tools": "outils IA pris en charge",
        "h1": "Une équipe d'agents IA pour vos tickets, dans l'outil IA que vous <em>utilisez déjà</em>.",
        "lead": "Vous donnez un ticket. Les agents de Rico l'analysent, écrivent un plan, le codent étape par étape, relisent le code, le testent et préparent la pull request. Vous validez à chaque arrêt.",
        "cta": ("Voir les skills", "Lire la doc"), "run": "Exemple", "run_alt": "Exemple : quatre arrêts, chacun attend votre accord", "penguin": "Rico, un pingouin avec un talkie-walkie",
        "gates": [("Plan", "analyst · PLAN.md · 5 étapes", "Validé"), ("Code", "dev · étape 3/5 · commit prêt", "À vous"),
                  ("Revue", "reviewer · relit tout ce qui a changé", "Ensuite"), ("Pull request", "publisher · rien n'est poussé", "Attend votre accord")],
        "way": ("Pas un prompt. Une façon de travailler.", "Votre dépôt reste le vôtre.",
                'Rico fonctionne avec <a href="{L}docs/ai-tools/">quatre outils IA</a> : Claude Code, OpenCode, Codex et Antigravity. Il n\'ajoute à votre dépôt rien que votre équipe puisse voir.'),
        "job": ("Une équipe pour tout le travail", "D'une idée vague à la pull request."),
        "tools_home": ("Votre outil IA", "Quatre outils, pour que chacun soit vérifié.", "Les mêmes agents et les mêmes commandes s'installent dans chacun. Choisissez le vôtre pour son guide.",
                       {"claude-code": ("Agents et commandes", "Des sous-agents et des commandes slash ; chaque agent tourne sur son modèle Claude."),
                        "opencode": ("Agents et commandes", "Des agents et des commandes, sur les modèles du fournisseur que vous choisissez."),
                        "codex": ("Agents et skills", "Des agents en TOML et des commandes sous forme de skills ; chaque agent tourne sur son modèle GPT."),
                        "antigravity": ("Skills", "Chaque rôle devient un skill, sur le modèle de votre session.")}),
        "steps": [("Avant le code", "Cadrer le problème, décrire les parcours, découper le travail."), ("Faire le ticket", "Analyse, plan, code étape par étape, revue. Un arrêt à chaque étape."),
                  ("Livrer", "Tester par rapport au ticket, écrire la pull request, traiter les commentaires.")],
        "skills_home": ("Les skills", "Un skill par besoin. Les agents font le travail, et s'arrêtent pour demander.",
                        'Vous tapez un skill dans votre outil IA. Un ticket peut être une clé de votre outil de tickets (Jira, Linear, GitHub issues…) ou une phrase. <a href="{L}skills/">Tous les skills</a>.'),
        "crew": ("Les agents", "Chaque agent a un seul métier.", "Les skills les appellent pour vous, et un badge dans le terminal montre qui travaille.", "Les agents de Rico, du product owner à la rétrospective"),
        "trust": ("Quand l'IA écrit le code", "Vous validez les scénarios. L'IA écrit le code. Elle ne peut pas changer les tests en douce.", 'Vous vérifiez ce qui compte, pas chaque ligne. <a href="{L}docs/cli/#verrouiller-les-tests-attendus">Comment marche le verrou</a>.',
                  [("Des tests verrouillés avant le code", "L'agent qa écrit d'abord les tests, et vous validez leurs scénarios. Rico verrouille ensuite les fichiers : ils sont en lecture seule, et un changement est repéré avant chaque commit."),
                   ("Des tests eux-mêmes testés", "Une fois que le code passe, Rico y met de fausses erreurs, une à la fois. Une erreur que les tests laissent passer, c'est un test qui manque."),
                   ("Les quelques fichiers à lire vous-même", "La revue désigne cinq fichiers au plus, où une erreur coûte cher et ne se voit pas à l'écran : argent, données enregistrées, accès. Chacun vient avec la question à se poser en le lisant.")]),
        "faq_head": ("Questions", "Ce qu'on demande en premier."),
        "install": ("Installer", "Une commande, puis <code>/rico-init</code>.",
                    "Il faut macOS, Linux ou Windows, Node, Python 3.9 ou plus récent, git, et au moins un outil IA. Lancez-la dans le dépôt git de votre projet. Rien n'est écrit avant la confirmation finale.",
                    "Pour tout retirer : <code>npx rico-agent uninstall</code>. Pour garder une commande <code>rico</code> : <code>npm install -g rico-agent</code>."),
        "skills_page": ("Skills Rico : les commandes de votre outil IA", "Tous les skills de Rico, par moment : avant le code, le ticket, la pull request. Chacun s'arrête et demande avant tout commit ou push.",
                        "Tous les skills, par moment.", 'Vous les tapez dans votre outil IA, dans le dépôt où vous avez lancé <code>rico install</code>. Chacun s\'arrête et demande : « Valider », « Corriger » ou « Arrêter ». <a href="{L}docs/commands/">Chaque skill en détail</a>.'),
        "commands_page": ("La commande rico du terminal · Rico", "La commande rico dans le terminal : installer, mettre à jour, état, intégrations, outil IA, modèles, désinstaller.",
                          "La commande <code>rico</code>.", 'Vous les tapez dans votre terminal. Elles installent Rico, le tiennent à jour et changent ses réglages ; le travail sur les tickets se fait dans votre outil IA, avec les <a href="{L}skills/">skills</a>. <a href="{L}docs/cli/">Toutes les commandes et options</a>.'),
        "guides": "Guides", "more_guides": "Autres guides", "guide_install": "Installer Rico",
        "docs": "Docs", "docs_suffix": "Docs Rico", "prev": "Précédent", "next": "Suivant",
        "about": {
            "how-it-works": "Où Rico range ses fichiers, comment il construit ses agents pour chaque outil IA, et pourquoi votre dépôt reste propre.",
            "commands": "Chaque skill de Rico en détail : ce qu'il fait, quels agents il appelle et où il s'arrête pour vous demander.",
            "ai-tools": "Les quatre outils IA pris en charge par Rico (Claude Code, OpenCode, Codex et Antigravity), et la liste de contrôle du premier lancement.",
            "cli": "La commande rico dans le terminal : installation pas à pas, mise à jour, intégrations, modèles, vos propres règles, désinstallation.",
        },
        "faq": [
            ("Qu'est-ce que Rico ?", "Rico est un outil en ligne de commande open source qui installe une équipe d'agents IA dans l'outil de code IA que vous utilisez déjà. Vous donnez un ticket : les agents l'analysent, écrivent un plan, le codent étape par étape, relisent le code, le testent et préparent la pull request. Vous validez à chaque arrêt."),
            ("Avec quels outils IA Rico fonctionne-t-il ?", "Quatre : Claude Code, OpenCode, Codex et Antigravity. Les mêmes agents et les mêmes commandes s'installent dans chacun."),
            ("Rico modifie-t-il mon dépôt ?", "Non. Les fichiers de Rico sont dans ~/.rico/, hors de git. Votre dépôt ne reçoit que des liens, cachés de git sur votre machine : git status ne change pas et votre équipe ne voit rien."),
            ("Rico peut-il commiter, pousser ou ouvrir une pull request tout seul ?", "Non. Les commits, les push, les pull requests et les commentaires attendent tous votre « Valider ». Rico n'installe jamais d'outil à votre place, ne se connecte jamais et ne garde aucun jeton."),
            ("L'IA peut-elle modifier les tests pour les faire passer ?", "Pas sans que vous le voyiez. Avant tout code, l'agent qa écrit les tests qui disent ce que le code doit faire, et vous validez leurs scénarios. Rico les verrouille ensuite : les fichiers passent en lecture seule, et Claude Code, OpenCode et Antigravity ont pour règle de refuser de les modifier. C'est un verrou, pas un coffre-fort : un script fait pour le contourner le peut encore, donc rico expect check compare chaque fichier à son empreinte avant chaque commit, et un test modifié arrête le travail jusqu'à ce que vous décidiez. Une fois que le code passe, rico expect selftest y met de fausses erreurs pour vérifier que les tests les attrapent. C'est du développement piloté par les tests où l'agent qui code ne peut pas réécrire les tests sans que cela se voie."),
            ("Dois-je lire tout le code écrit par l'IA ?", "C'est vous qui décidez. L'agent relecteur lit tout ce qui a changé, puis désigne cinq fichiers au plus à lire vous-même, parce qu'une erreur y coûte cher et ne se voit pas à l'écran : argent, données enregistrées, accès, ce qui sort, ce qui ne s'annule pas. Un fichier absent de la liste peut quand même contenir une erreur : elle aide à choisir, elle ne garantit rien."),
            ("Comment installer Rico ?", "Lancez npx rico-agent install dans le dépôt git de votre projet. Il faut macOS, Linux ou Windows, Python 3.9 ou plus récent, git et au moins un outil IA. Sous Windows, activez d'abord le Mode développeur."),
            ("Rico est-il gratuit ?", "Oui. Rico est gratuit et open source, sous licence MIT. Il tourne dans l'outil IA que vous avez déjà, avec les modèles que vous choisissez."),
            ("Comment retirer Rico ?", "Lancez rico uninstall. Vos notes de projet dans ~/.rico/ sont conservées."),
        ],
    },
}


_ICON = '<svg class="{}" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
THEME_ICONS = (_ICON.format("auto", '<circle cx="12" cy="12" r="9"/><path d="M12 3v18"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/>')  # half and half: the system decides
               + _ICON.format("light", '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>')
               + _ICON.format("dark", '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>'))


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", text).lower()).strip("-")


def plain(text):
    return text.replace("`", "")


def inline(text, L):
    """Markdown inside a line: code, bold, links. Everything else is escaped. L: the home of the language, from the page."""
    kept = []

    def keep(m):
        kept.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00{len(kept) - 1}\x00"

    text = html.escape(re.sub(r"`([^`]+)`", keep, text), quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{link(m.group(2), L)}">{m.group(1)}</a>', text)
    return re.sub(r"\x00(\d+)\x00", lambda m: kept[int(m.group(1))], text)


def link(target, L):
    """A link of the repository, as a link of the site: a doc becomes its page, any other file goes to GitHub."""
    if re.match(r"[a-z]+:|#", target):
        return target
    path, _, anchor = target.partition("#")
    name = Path(path).name
    anchor = "#" + anchor if anchor else ""
    if path.startswith("guides/") and name[:-3] in GUIDES:
        return f"{L}{name[:-3]}/{anchor}"
    if name.endswith(".md") and name[:-3] in DOCS:
        return f"{L}docs/{name[:-3]}/{anchor}"
    if name == "README.md":
        return f"{L}{anchor}"
    return f"{REPO}/blob/master/{path.lstrip('./')}{anchor}"


def markdown(text, L, root):
    """The Markdown the docs of Rico use: headings, paragraphs, lists (nested), tables, fenced code, quotes."""
    lines, out, i = text.split("\n"), [], 0
    item = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append("<pre><code>" + html.escape("\n".join(lines[i + 1:j])) + "</code></pre>")
            i = j + 1
        elif m := re.match(r"^(#{1,4})\s+(.*)$", line):
            n, title = len(m.group(1)), inline(m.group(2), L)
            out.append(f'<h{n} id="{slug(title)}">{title}</h{n}>')
            i += 1
        elif line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|\s*$", lines[i + 1]):
            cells = lambda row: [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]
            table = ["<tr>" + "".join(f"<th>{inline(c, L)}</th>" for c in cells(line)) + "</tr>"]
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                table.append("<tr>" + "".join(f"<td>{inline(c, L)}</td>" for c in cells(lines[i])) + "</tr>")
                i += 1
            out.append("<table>" + "".join(table) + "</table>")
        elif item.match(line):
            items = []
            while i < len(lines) and (item.match(lines[i]) or (lines[i].startswith("  ") and lines[i].strip())):
                if m := item.match(lines[i]):
                    items.append([len(m.group(1)), "ol" if m.group(2)[0].isdigit() else "ul", m.group(3)])
                else:
                    items[-1][2] += " " + lines[i].strip()
                i += 1
            stack = []
            for indent, tag, body in items:
                while stack and indent < stack[-1][0]:
                    out.append(f"</li></{stack.pop()[1]}>")
                if stack and indent == stack[-1][0]:
                    out.append("</li>")
                else:
                    out.append(f"<{tag}>")
                    stack.append((indent, tag))
                out.append("<li>" + inline(body, L))
            out.extend(f"</li></{tag}>" for _, tag in reversed(stack))
        elif line.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(lines[i].lstrip("> "))
                i += 1
            out.append("<blockquote><p>" + inline(" ".join(quote), L) + "</p></blockquote>")
        elif line.startswith("<"):  # the few HTML lines of the docs (a centered image)
            out.append(re.sub(r'src="(?:\.\./)?assets/', f'src="{root}assets/', line))
            i += 1
        elif not line.strip() or line.strip() == "---":
            i += 1
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,4}\s|```|\||>|<)", lines[i]) and not item.match(lines[i]):
                para.append(lines[i].strip())
                i += 1
            out.append("<p>" + inline(" ".join(para), L) + "</p>")
    return "\n".join(out)


def sections(text):
    """The `## ` sections of a Markdown file, in order: [(title, body)]."""
    parts = re.split(r"^## (.*)\n", text, flags=re.M)[1:]
    return list(zip(parts[::2], parts[1::2]))


def rows(block):
    """The rows of the Markdown tables of a block, as lists of cells, without the header rows."""
    lines, found = block.split("\n"), []
    for k, line in enumerate(lines):
        sep = lambda l: bool(re.match(r"^\|[\s:|-]+\|\s*$", l))
        if line.startswith("|") and not sep(line) and not (k + 1 < len(lines) and sep(lines[k + 1])):
            found.append([c.strip() for c in line.strip().strip("|").split("|")])
    return found


def bullets(block):
    """The `- **Title.** text` items of a block: [(title, text)]."""
    return [m.groups() for m in (re.match(r"- \*\*(.+?)\*\* (.*)", l) for l in block.split("\n")) if m]


def char(role, root, cls="char"):
    """The penguin of a role: its part of the roles drawing, or Rico himself for a role that has no drawing."""
    if role not in ROLES:
        return f'<img class="{cls}" src="{root}assets/avatar.svg" alt="">'
    x = 150 + 222 * ROLES.index(role) - 111
    return f'<img class="{cls}" src="{root}assets/roles.svg#svgView(viewBox({x},168,222,256))" alt="">'


class Site:
    """One language of the site."""

    def __init__(self, lang, out):
        self.lang, self.t, self.out = lang, T[lang], out / LANGS[lang]
        src = ROOT if lang == "en" else HERE / lang
        own = lambda rel: (src / rel).read_text() if (src / rel).exists() else (ROOT / rel).read_text()  # no translation yet: the English text
        self.readme = dict(zip([title for title, _ in sections((ROOT / "README.md").read_text())], [body for _, body in sections(own("README.md"))]))
        self.docs = {name: own(f"docs/{name}.md") for name in DOCS}
        self.titles = {name: re.search(r"^# (.*)$", text, re.M).group(1) for name, text in self.docs.items()}
        self.guides = {}
        for name in GUIDES:
            f = HERE / ("" if lang == "en" else lang) / "guides" / f"{name}.md"
            head, _, text = (f if f.exists() else HERE / "guides" / f"{name}.md").read_text().partition("\n\n")
            self.guides[name] = dict(line.split(": ", 1) for line in head.splitlines()) | {"text": text}

    def page(self, path, title, description, body, here="", ld=()):
        t, depth = self.t, (LANGS[self.lang] + path).count("/")
        root = "../" * depth
        L = root + LANGS[self.lang]
        urls = {lang: SITE + folder + path for lang, folder in LANGS.items()}
        other, other_name, other_short = t["other"]
        on = lambda name: ' class="on"' if here == name else ""
        ld_tags = "".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>\n' for d in ld)
        # English is the default address: it sends a French browser to the French page, once, unless a language was chosen by hand
        switch = ("<script>(function(){try{var w=localStorage.getItem('rico-lang')||((navigator.language||'').toLowerCase().indexOf('fr')===0?'fr':'en');"
                  f"if(w==='fr')location.replace('{root}fr/{path}'+location.search+location.hash);}}catch(e){{}}}})();</script>\n") if self.lang == "en" else ""
        e = html.escape
        return f"""<!doctype html>
<html lang="{self.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>try{{var m=localStorage.getItem("rico-theme");if(m==="light"||m==="dark")document.documentElement.dataset.theme=m;}}catch(e){{}}</script>
{switch}<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{urls[self.lang]}">
{"".join(f'<link rel="alternate" hreflang="{lang}" href="{url}">' + chr(10) for lang, url in urls.items())}<link rel="alternate" hreflang="x-default" href="{urls["en"]}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Rico">
<meta property="og:locale" content="{"fr_FR" if self.lang == "fr" else "en_US"}">
<meta property="og:url" content="{urls[self.lang]}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:image" content="{SITE}assets/social.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(t["penguin"])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(description)}">
<meta name="twitter:image" content="{SITE}assets/social.png">
<link rel="alternate" type="text/plain" href="{SITE}llms.txt" title="Rico for language models">
{ld_tags}<link rel="icon" href="/favicon.ico" sizes="32x32 48x48">
<link rel="icon" href="/assets/favicon-48.png" type="image/png" sizes="48x48">
<link rel="icon" href="/assets/favicon-96.png" type="image/png" sizes="96x96">
<link rel="icon" href="/assets/icon-192.png" type="image/png" sizes="192x192">
<link rel="icon" href="/assets/avatar.svg" type="image/svg+xml" sizes="any">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="{L}"><img src="{root}assets/avatar.svg" alt=""> Rico</a>
  <nav>
    <a href="{L}skills/"{on("skills")}>{t["nav"][0]}</a>
    <a href="{L}commands/"{on("commands")}>{t["nav"][1]}</a>
    <a href="{L}docs/how-it-works/"{on("docs")}>{t["nav"][2]}</a>
    <a class="x" href="{L}#install">{t["nav"][3]}</a>
    <a class="lang" href="{root}{LANGS[other]}{path}" hreflang="{other}" lang="{other}" data-lang="{other}" title="{other_name}">{other_short}</a>
    <button class="theme" type="button" data-labels="{e("|".join(t["theme"]))}" aria-label="{e(t["theme"][0])}" title="{e(t["theme"][0])}">{THEME_ICONS}</button>
    <a class="code" href="{REPO}" aria-label="{t["github"]}" title="{t["github"]}"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m8 7-5 5 5 5"/><path d="m16 7 5 5-5 5"/><path d="m14 4-4 16"/></svg></a>
  </nav>
</div></header>
{body}
<footer>
  <div class="wrap foot">
    <div class="about">
      <a class="brand" href="{L}"><img src="{root}assets/avatar.svg" alt=""> Rico</a>
      <p>{e(t["tagline"])}</p>
      <div class="install"><code>npx rico-agent install</code><button type="button" data-copy="npx rico-agent install">{t["copy"]}</button></div>
    </div>
    <div class="col"><p class="h">{t["foot"][0]}</p>
      <a href="{L}skills/">{t["nav"][0]}</a><a href="{L}commands/">{t["nav"][1]}</a><a href="{L}#faq">{t["faq_head"][0]}</a><a href="{L}#install">{t["nav"][3]}</a></div>
    <div class="col"><p class="h">{t["foot"][1]}</p>
      {"".join(f'<a href="{L}docs/{n}/">{inline(self.titles[n], L)}</a>' for n in DOCS)}</div>
    <div class="col"><p class="h">{t["guides"]}</p>
      {"".join(f'<a href="{L}{n}/">{e(g["nav"])}</a>' for n, g in self.guides.items())}</div>
    <div class="col"><p class="h">{t["foot"][2]}</p>
      <a href="{REPO}">GitHub</a><a href="{NPM}">npm</a><a href="{REPO}/blob/master/CHANGELOG.md">{t["foot"][3]}</a><a href="{REPO}/blob/master/LICENSE">{t["foot"][4]}</a><a href="{REPO}/issues">{t["report"]}</a></div>
  </div>
  <div class="wrap lineup"><img src="{root}assets/crew.svg#svgView(viewBox(1149,150,666,268))" alt="{e(t["crew"][3])}"></div>
  <div class="wrap base">
    <span>Rico {VERSION}, {t["footer"]} {t["foot"][5]}</span>
    <span class="langs">{"".join(f'<a href="{root}{folder}{path}" hreflang="{lang}" data-lang="{lang}"{" class=on" if lang == self.lang else ""}>{lang.upper()}</a>' for lang, folder in LANGS.items())}</span>
  </div>
</footer>
<script>
document.querySelectorAll("[data-copy]").forEach(function (b) {{
  b.addEventListener("click", function () {{
    navigator.clipboard.writeText(b.dataset.copy).then(function () {{
      var t = b.textContent; b.textContent = "{t["copied"]}"; setTimeout(function () {{ b.textContent = t; }}, 1400);
    }});
  }});
}});
(function () {{  // on a small screen the menu is one scrolling row: bring the current page into view
  var on = document.querySelector(".side a.on");
  if (on && on.parentNode.scrollWidth > on.parentNode.clientWidth) on.parentNode.scrollLeft = on.offsetLeft - on.parentNode.offsetLeft - 24;
}})();
(function () {{  // the menu of a doc shows the section being read
  var links = document.querySelectorAll(".side .sub a"), heads = [];
  links.forEach(function (a) {{ var h = document.getElementById(decodeURIComponent(a.hash.slice(1))); if (h) heads.push([h, a]); }});
  if (!heads.length) return;
  function mark() {{
    var now = heads[0][1];
    heads.forEach(function (x) {{ if (x[0].getBoundingClientRect().top < 140) now = x[1]; }});
    links.forEach(function (a) {{ a.classList.toggle("now", a === now); }});
  }}
  addEventListener("scroll", mark, {{ passive: true }}); mark();
}})();
(function () {{  // the theme: system, then light, then dark, kept for the next visit
  var b = document.querySelector("button.theme"), root = document.documentElement, modes = ["", "light", "dark"], labels = b.dataset.labels.split("|");
  function show() {{ var k = Math.max(0, modes.indexOf(root.dataset.theme || "")); b.title = labels[k]; b.setAttribute("aria-label", labels[k]); }}
  b.addEventListener("click", function () {{
    var next = modes[(modes.indexOf(root.dataset.theme || "") + 1) % 3];
    if (next) root.dataset.theme = next; else delete root.dataset.theme;
    try {{ if (next) localStorage.setItem("rico-theme", next); else localStorage.removeItem("rico-theme"); }} catch (e) {{}}
    show();
  }});
  show();
}})();
document.querySelectorAll("[data-lang]").forEach(function (a) {{
  a.addEventListener("click", function () {{ try {{ localStorage.setItem("rico-lang", a.dataset.lang); }} catch (e) {{}} }});
}});
</script>
</body>
</html>
"""

    def write(self, path, *args, **kwargs):
        target = self.out / path / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(self.page(path, *args, **kwargs))

    def install_box(self, command="npx rico-agent install"):
        return f'<div class="install"><code>{command}</code><button type="button" data-copy="{command}">{self.t["copy"]}</button></div>'

    def crumbs(self, *steps):
        return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": k + 1, "name": name, "item": SITE + LANGS[self.lang] + path} for k, (name, path) in enumerate(steps)]}

    def skill_cards(self, L):
        """The skills of the README, group by group, each card linked to its part of the detailed page."""
        anchors = {h: slug(inline(h, L)) for h in re.findall(r"^### (.*)$", self.docs["commands"], re.M)}
        parts = re.split(r"^\*\*(.+?)\*\*$", self.readme["The commands"], flags=re.M)[1:]
        out, count = [], 0
        for name, block in zip(parts[::2], parts[1::2]):
            out.append(f'<h3 class="group">{html.escape(name)}</h3><div class="grid">')
            for cmd, use in rows(block):
                word = re.search(r"/rico-[a-z-]+", cmd).group(0)
                anchor = next((a for h, a in anchors.items() if word + " " in h + " " or word + "`" in h), "")
                out.append(f'<a class="card" href="{L}docs/commands/{"#" + anchor if anchor else ""}"><h3>{inline(cmd, L)}</h3><p>{inline(use, L)}</p></a>')
                count += 1
            out.append("</div>")
        return "\n".join(out), count

    def home(self, tools):
        t, root, L = self.t, "../" * LANGS[self.lang].count("/"), ""
        cards, count = self.skill_cards(L)
        agents = rows(self.readme["The agents"])
        role = lambda cell: re.search(r"`([^`]+)`", cell).group(1)
        crew = "\n".join(f'<div class="card who">{char(role(a), root)}<div><h3><code>{role(a)}</code></h3><p>{inline(job, L)}</p></div></div>' for a, job in agents)
        two = lambda pairs: "".join(f'<div class="card"><h3>{inline(a.rstrip("."), L)}</h3><p>{inline(b, L)}</p></div>' for a, b in pairs)
        gates = "".join(f'<div class="gate{" now" if k == 1 else ""}">{char(r, root, "char sm")}<div class="t"><strong>{name}</strong><span>{what}</span></div>'
                        f'<span class="tag {("ok", "you", "wait", "wait")[k]}">{tag}</span></div>'
                        for k, (r, (name, what, tag)) in enumerate(zip(("analyst", "dev", "reviewer", "publisher"), t["gates"])))
        codes = (("/rico-discover", "/rico-design", "/rico-refinement"), ("/rico-build", "/rico-quick", "/rico-review"), ("/rico-acceptance-testing", "/rico-pr"))
        steps = "".join(f'<div class="card">{char(r, root, "char lg")}<span class="n">0{k + 1}</span><h3>{name}</h3><p>{what}</p>{"".join(f"<code>{c}</code>" for c in codes[k])}</div>'
                        for k, (r, (name, what)) in enumerate(zip(("po", "dev", "publisher"), t["steps"])))
        fill = lambda s: s.replace("{L}", L)
        tool_cards = "".join(f'<a class="card" href="{n}/"><span class="kind">{html.escape(kind)}</span><h3>{html.escape(self.guides[n]["nav"].split(" ", 2)[-1])}</h3><p>{html.escape(what)}</p></a>'
                             for n, (kind, what) in t["tools_home"][3].items())
        body = f"""<main class="wrap">
<div class="hero">
  <div>
    <div class="pills"><span class="pill"><b>●</b> {count} {t["skills"]} · {len(agents)} {t["agents"]}</span><span class="pill">{t["pill"]}</span></div>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <div class="cta"><a class="btn main" href="skills/">{t["cta"][0]}</a><a class="btn" href="docs/how-it-works/">{t["cta"][1]}</a></div>
    {self.install_box()}
  </div>
  <div class="run" aria-label="{html.escape(t["run_alt"])}">
    <img class="penguin" src="{root}assets/logo.svg" alt="{html.escape(t["penguin"])}">
    <p class="label">{t["run"]} · /rico-build PROJ-123</p>
    {gates}
  </div>
</div>
<div class="stats">
  <div class="stat"><b>{count}</b><span>{t["skills"]}</span></div>
  <div class="stat"><b>{len(agents)}</b><span>{t["agents_job"]}</span></div>
  <div class="stat"><b>{tools}</b><span>{t["tools"]}</span></div>
</div>

<section>
  <p class="eyebrow">{t["trust"][0]}</p>
  <h2>{t["trust"][1]}</h2>
  <p class="sub">{fill(t["trust"][2])}</p>
  <div class="grid">{two(t["trust"][3])}</div>
</section>

<section>
  <p class="eyebrow">{t["tools_home"][0]}</p>
  <h2>{t["tools_home"][1]}</h2>
  <p class="sub">{t["tools_home"][2]}</p>
  <div class="grid tools">{tool_cards}</div>
</section>

<section>
  <p class="eyebrow">{t["way"][0]}</p>
  <h2>{t["way"][1]}</h2>
  <p class="sub">{fill(t["way"][2])}</p>
  <div class="grid">{two(bullets(self.readme["What Rico does to your project"])[:3])}</div>
</section>

<section>
  <p class="eyebrow">{t["job"][0]}</p>
  <h2>{t["job"][1]}</h2>
  <div class="grid steps">{steps}</div>
</section>

<section>
  <p class="eyebrow">{t["skills_home"][0]}</p>
  <h2>{t["skills_home"][1]}</h2>
  <p class="sub">{fill(t["skills_home"][2])}</p>
  {cards}
</section>

<section>
  <p class="eyebrow">{t["crew"][0]}</p>
  <h2>{t["crew"][1]}</h2>
  <p class="sub">{t["crew"][2]}</p>
  <img class="strip" src="{root}assets/roles.svg#svgView(viewBox(0,110,2076,390))" alt="{html.escape(t["crew"][3])}">
  <div class="grid crew">{crew}</div>
</section>

<section id="faq">
  <p class="eyebrow">{t["faq_head"][0]}</p>
  <h2>{t["faq_head"][1]}</h2>
  <div class="faq">{"".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in t["faq"])}</div>
</section>

<section class="end" id="install">
  <img class="wave" src="{root}assets/logo.svg" alt="">
  <p class="eyebrow">{t["install"][0]}</p>
  <h2>{t["install"][1]}</h2>
  <p class="sub">{t["install"][2]}</p>
  {self.install_box()}
  <p class="sub">{t["install"][3]}</p>
</section>
</main>"""
        home = SITE + LANGS[self.lang]
        ld = [{"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Rico", "alternateName": "rico-agent", "description": t["tagline"], "url": home,
               "inLanguage": self.lang, "applicationCategory": "DeveloperApplication", "operatingSystem": "macOS, Linux, Windows", "softwareVersion": VERSION,
               "license": "https://opensource.org/licenses/MIT", "downloadUrl": NPM, "codeRepository": REPO, "sameAs": [REPO, NPM], "image": SITE + "assets/avatar.png",
               "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "author": {"@type": "Organization", "name": "rico-agency", "url": "https://github.com/rico-agency"}},
              {"@context": "https://schema.org", "@type": "Organization", "name": "Rico", "alternateName": ["rico-agent", "Rico Agent"], "url": SITE,
               "logo": SITE + "assets/icon-512.png", "sameAs": [REPO, NPM, "https://github.com/rico-agency"]},
              {"@context": "https://schema.org", "@type": "WebSite", "name": "Rico", "alternateName": ["Rico Agent", "rico-agent"], "url": home, "description": t["tagline"], "inLanguage": self.lang},
              {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": self.lang,
               "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}]
        self.write("", t["title"], t["description"], body, ld=ld)

    def lists(self):
        """The skills page (what you type in the AI tool) and the commands page (what you type in the terminal)."""
        t, L = self.t, "../"
        title, description, h1, sub = t["skills_page"]
        cards, _ = self.skill_cards(L)
        body = f'<main class="wrap"><section style="border:0"><p class="eyebrow">{t["skills_home"][0]}</p><h1>{h1}</h1><p class="sub">{sub.replace("{L}", L)}</p>{cards}</section></main>'
        self.write("skills/", title, description, body, "skills", [self.crumbs(("Rico", ""), (t["nav"][0], "skills/"))])

        title, description, h1, sub = t["commands_page"]
        found = re.findall(r"^(rico[^#\n]*?)\s+#\s*(.+)$", self.readme["In the terminal"], re.M)
        cards = "".join(f'<a class="card" href="{L}docs/cli/"><h3><code>{html.escape(cmd)}</code></h3><p>{html.escape(what[0].upper() + what[1:])}.</p></a>' for cmd, what in found)
        body = (f'<main class="wrap"><section style="border:0"><p class="eyebrow">{t["nav"][1]}</p><h1>{h1}</h1><p class="sub">{sub.replace("{L}", L)}</p>'
                f'{self.install_box()}<div class="grid" style="margin-top:28px">{cards}</div></section></main>')
        self.write("commands/", title, description, body, "commands", [self.crumbs(("Rico", ""), (t["nav"][1], "commands/"))])

    def sidebar(self, L, here, text):
        """The menu on the left of a doc or a guide: every page, and under the current one its `## ` sections."""
        def entry(key, href, label):
            if key != here:
                return f'<a href="{href}">{label}</a>'
            heads = re.findall(r"^## (.*)$", re.sub(r"^```.*?^```", "", text, flags=re.S | re.M), re.M)
            parts = "".join(f'<a href="#{slug(inline(h, L))}">{inline(h, L)}</a>' for h in heads)
            return f'<a class="on" href="{href}" aria-current="page">{label}</a>' + (f'<div class="sub">{parts}</div>' if parts else "")
        docs = "".join(entry(f"docs/{n}", f"{L}docs/{n}/", inline(self.titles[n], L)) for n in DOCS)
        guides = "".join(entry(n, f"{L}{n}/", html.escape(g["nav"])) for n, g in self.guides.items())
        return (f'<aside class="side"><nav aria-label="{self.t["docs"]}"><p class="h">{self.t["docs"]}</p>{docs}'
                f'<p class="h">{self.t["guides"]}</p>{guides}</nav></aside>')

    def doc_pages(self):
        t, L = self.t, "../../"
        root = L + "../" * LANGS[self.lang].count("/")
        for k, (name, text) in enumerate(self.docs.items()):
            title, _, rest = text.partition("\n")
            rest = re.sub(r"\n---\n+[^\n]*README[^\n]*\n*\Z", "\n", rest)  # the "back to the README" line means nothing on the site
            before = f'<a href="{L}docs/{DOCS[k - 1]}/"><span>{t["prev"]}</span>{inline(self.titles[DOCS[k - 1]], L)}</a>' if k else "<span></span>"
            after = f'<a class="next" href="{L}docs/{DOCS[k + 1]}/"><span>{t["next"]}</span>{inline(self.titles[DOCS[k + 1]], L)}</a>' if k + 1 < len(DOCS) else ""
            body = (f'<main class="wrap docs">{self.sidebar(L, f"docs/{name}", rest)}'
                    f'<article><div class="dochead">{char(DOC_ROLE[name], root, "char lg")}<h1>{inline(title.lstrip("# "), L)}</h1></div>'
                    f'{markdown(rest, L, root)}<nav class="pager">{before}{after}</nav></article></main>')
            head, about = plain(self.titles[name]), t["about"][name]
            self.write(f"docs/{name}/", f"{head} · {t['docs_suffix']}", about, body, "docs", [
                self.crumbs(("Rico", ""), (t["docs"], "docs/how-it-works/"), (head, f"docs/{name}/")),
                {"@context": "https://schema.org", "@type": "TechArticle", "headline": head, "description": about, "url": f"{SITE}{LANGS[self.lang]}docs/{name}/",
                 "inLanguage": self.lang, "isPartOf": {"@type": "WebSite", "name": "Rico", "url": SITE}, "about": {"@type": "SoftwareApplication", "name": "Rico"}}])
            (self.out / "docs" / f"{name}.md").write_text(text)  # the same page as Markdown, for language models
        (self.out / "docs/index.html").write_text('<!doctype html><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=how-it-works/"><a href="how-it-works/">Docs</a>')


    def guide_pages(self):
        t, L = self.t, "../"
        root = L + "../" * LANGS[self.lang].count("/")
        for name, g in self.guides.items():
            title, _, rest = g["text"].partition("\n")
            head = plain(title.lstrip("# "))
            others = "".join(f'<a class="card" href="{L}{n}/"><h3>{html.escape(o["nav"])}</h3><p>{html.escape(o["description"])}</p></a>'
                             for n, o in self.guides.items() if n != name)
            body = (f'<main class="wrap docs">{self.sidebar(L, name, rest)}<article><div class="dochead">{char(GUIDE_ROLE[name], root, "char lg")}<h1>{inline(title.lstrip("# "), L)}</h1></div>'
                    f'{markdown(rest, L, root)}<h2 id="install">{t["guide_install"]}</h2>{self.install_box()}'
                    f'<h2>{t["more_guides"]}</h2><div class="grid guides">{others}</div></article></main>')
            self.write(f"{name}/", g["title"], g["description"], body, "", [
                self.crumbs(("Rico", ""), (g["nav"], f"{name}/")),
                {"@context": "https://schema.org", "@type": "TechArticle", "headline": head, "description": g["description"], "url": f"{SITE}{LANGS[self.lang]}{name}/",
                 "inLanguage": self.lang, "isPartOf": {"@type": "WebSite", "name": "Rico", "url": SITE}, "about": {"@type": "SoftwareApplication", "name": "Rico"}}])


def last_changed(*files, repo=None):
    """Date (YYYY-MM-DD) of the last commit that touched one of these files (of the Rico repository, or of `repo`); "" when git cannot say."""
    try:
        out = subprocess.run(["git", "-C", str(repo or ROOT), "log", "-1", "--format=%cs", "--", *files], capture_output=True, text=True, timeout=30).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""
    return out if re.fullmatch(r"\d{4}-\d{2}-\d{2}", out) else ""


def build(out):
    global VERSION
    VERSION = json.loads((ROOT / "package.json").read_text())["version"]
    tools = len(json.loads((ROOT / "config/tools.json").read_text()))
    if out.exists():
        shutil.rmtree(out)
    (out / "assets").mkdir(parents=True)
    for name in ("logo.svg", "avatar.svg", "avatar.png", "roles.svg", "workflow.svg", "workflow.fr.svg", "expected-tests.svg", "expected-tests.fr.svg"):
        shutil.copy(ROOT / "assets" / name, out / "assets" / name)
    shutil.copy(HERE / "assets/social.png", out / "assets/social.png")  # 1200x630, the preview of a shared link
    # The icon a search engine shows next to the site: Google wants a square of 48 pixels or a multiple, at a stable address,
    # and looks for /favicon.ico first. Made once from assets/avatar.png of Rico; make them again if the avatar changes.
    for name in ("favicon-48.png", "favicon-96.png", "icon-192.png", "icon-512.png", "apple-touch-icon.png"):
        shutil.copy(HERE / "assets" / name, out / "assets" / name)
    shutil.copy(HERE / "assets/favicon.ico", out / "favicon.ico")
    shutil.copy(HERE / "style.css", out / "style.css")
    crew = (ROOT / "assets/roles.svg").read_text()  # the same penguins without their backdrop, labels and arrows, to stand on the page itself
    crew = re.sub(r'\n  <rect x="6"[^\n]*\n  <path d="M12 400[^\n]*', "", crew)
    crew = re.sub(r'\n  <g font-family=.*?</g>', "", crew, flags=re.S)
    crew = re.sub(r'\n  <use xlink:href="#next"[^\n]*', "", crew)
    assert "#bfe6f5" not in crew.split("</defs>")[1].split("<!--")[0] and "<text" not in crew, "the roles drawing changed: review the backdrop removal"
    (out / "assets/crew.svg").write_text(crew)
    (out / ".nojekyll").write_text("")
    sites = {lang: Site(lang, out) for lang in LANGS}
    for site in sites.values():
        site.home(tools)
        site.lists()
        site.doc_pages()
        site.guide_pages()
        for old, new in MOVED.items():
            folder, to = LANGS[site.lang], SITE + LANGS[site.lang] + new
            (out / folder / old).mkdir(parents=True)
            (out / folder / old / "index.html").write_text(f'<!doctype html><title>Rico</title><meta name="robots" content="noindex"><link rel="canonical" href="{to}"><meta http-equiv="refresh" content="0; url={to}"><a href="{to}">Rico</a>')

    paths = ["", "skills/", "commands/"] + [f"docs/{n}/" for n in DOCS] + [f"{n}/" for n in GUIDES]
    alt = lambda p: "".join(f'<xhtml:link rel="alternate" hreflang="{lang}" href="{SITE}{folder}{p}"/>' for lang, folder in LANGS.items())
    dates = {p: last_changed(f"docs/{p.split('/')[1]}.md" if p.startswith("docs/") else "README.md") for p in paths}  # the page follows its source
    dates.update({f"{n}/": last_changed(f"guides/{n}.md", f"fr/guides/{n}.md", repo=HERE) for n in GUIDES})
    lastmod = lambda p: f"<lastmod>{dates[p]}</lastmod>" if dates[p] else ""
    (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
                                     + "".join(f"  <url><loc>{SITE}{folder}{p}</loc>{lastmod(p)}{alt(p)}</url>\n" for folder in LANGS.values() for p in paths) + "</urlset>\n")
    key = (HERE / "indexnow.key").read_text().strip()  # IndexNow: the file named after the key proves the site is ours
    (out / f"{key}.txt").write_text(key + "\n")
    (out / "robots.txt").write_text(f"# Everyone is welcome, search engines and AI assistants alike.\nUser-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
    en = sites["en"]
    skills = "\n".join(f"- `{c.strip('`')}`: {u}" for c, u in rows(en.readme["The commands"]))
    commands = "\n".join(f"- `{c}`: {w}" for c, w in re.findall(r"^(rico[^#\n]*?)\s+#\s*(.+)$", en.readme["In the terminal"], re.M))
    (out / "llms.txt").write_text(f"""# Rico

> {en.t["tagline"]} You give a ticket: Rico's agents analyze it, write a plan, code it step by step, review the code, test it and prepare the pull request. You validate at each stop: nothing is committed, pushed or published without your yes.

Rico is a free, open source (MIT) command-line tool, version {VERSION}. Install: `npx rico-agent install` in a git repository (or `npm install -g rico-agent`, then `rico install`). It needs macOS, Linux or Windows, Python 3.9 or later and git. It works with four AI tools: Claude Code, OpenCode, Codex and Antigravity. Its files live in `~/.rico/`, outside git. This site also exists in French, under {SITE}fr/.

## Docs

""" + "".join(f"- [{plain(en.titles[n])}]({SITE}docs/{n}.md): {en.t['about'][n]}\n" for n in DOCS) + f"""
## Guides

""" + "".join(f"- [{g['nav']}]({SITE}{n}/): {g['description']}\n" for n, g in en.guides.items()) + f"""
## Skills (typed in the AI tool)

{skills}

## Commands (typed in the terminal)

{commands}

## Questions

""" + "".join(f"- **{q}** {a}\n" for q, a in en.t["faq"]) + f"""
## Links

- [Source code]({REPO})
- [npm package]({NPM})
- [Everything in one file]({SITE}llms-full.txt)
""")
    (out / "llms-full.txt").write_text((ROOT / "README.md").read_text() + "".join(f"\n\n---\n\n{en.docs[n]}" for n in DOCS))
    lost = '<main class="wrap"><section class="end" style="border:0"><img class="wave" src="/assets/logo.svg" alt=""><h1>Nothing here.</h1><p class="sub">This page does not exist. <a href="/">Back to Rico</a>.</p></section></main>'
    absolute = en.page("", "Page not found · Rico", "This page does not exist.", lost).replace('content="index, follow', 'content="noindex, follow')
    absolute = re.sub(r"<script>\(function\(\)\{try.*?</script>\n", "", absolute)  # no language switch from a page that does not exist
    (out / "404.html").write_text(re.sub(r'(href|src)="(?![a-z]+:|/|#)', r'\1="/', absolute))
    return out


if __name__ == "__main__":
    target = build(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE / "dist/site")
    print(f"Site built in {target} ({len(list(target.rglob('index.html')))} pages)")
