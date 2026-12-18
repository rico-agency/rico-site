# rico-site

The website of [Rico](https://github.com/rico-agency/rico-agent), published at https://rico-agent.com/.

- `site.py` builds the pages. The words come from the public repository of Rico (README, `docs/`, `assets/`), found with `RICO_SOURCE`.
- `style.css` is the style.
- `fr/` holds the French translations of the README and of `docs/`, section for section.

```sh
git clone https://github.com/rico-agency/rico-agent ../rico
RICO_SOURCE=../rico python3 site.py        # builds dist/site
```

The workflow (`.github/workflows/pages.yml`) publishes on GitHub Pages at each push here, every day, and on demand
(Actions → pages → Run workflow). The domain is set in Settings → Pages; there is no `CNAME` file.
