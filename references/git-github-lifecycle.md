# Git & GitHub Repository Lifecycle Engineering (`GIT-01..GIT-30`)

> Canonical guide for `skills/git-github-repository-engineering/SKILL.md`. Designed for **any** developer project (web, mobile, backend, ML, or desktop/GIS), while preventing sensitive leaks and oversized spatial binaries in Git history.

## 1. Dirty-Tree Inspection & 9-Class File Classification (`GIT-01..08`)

Always run NUL-safe read-only status inspection first (`git status --porcelain=v1 -z -uall`, `git rev-parse --abbrev-ref HEAD`, `git rev-list --left-right --count HEAD...@{u}` when upstream exists) and classify every changed/untracked path before staging:

| Class | Examples | Default Handling |
|---|---|---|
| `SOURCE` | `src/`, `skills/`, `references/`, `tests/`, `.github/`, docs | Review diff -> stage intentionally in atomic commits |
| `LOCAL` | `.vscode/`, `.idea/`, `testing results/`, scratch notes | Keep excluded via `.gitignore`; never commit developer noise |
| `SENSITIVE` | `.env*`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `credentials.json`, API tokens | **HARD BLOCK** — never `git add`; add to `.gitignore` and rotate if ever committed |
| `GENERATED` | `dist/`, `node_modules/`, `__pycache__/`, `coverage/`, `.pytest_cache/` | Keep untracked or rebuild deterministically when tracked bundles are deliberate |
| `RELEASE` | Versioned plugin packages (`GIS-Development-Skills-Plugins/`), `CHANGELOG.md`, release tags | Regenerate atomically from canonical sources and parity-check before commit |
| `REVIEW` | `reports/`, audit JSONs, DoneProof bundles | Commit only intentionally reviewed public-safe reports (zero PII/tokens) |
| `LFS_CANDIDATE` | Large `.tif`, `.laz`, `.copc`, `.gpkg`, `.shp`, `.mbtiles`, video/models (`> 10 MB`) | Never commit raw binary bloat into `.git`; route to `git-lfs`, cloud object storage, or external release assets |
| `UNCHANGED` / `DELETED` | Clean tracked files vs deliberate removals | Verify accidental deletion vs intentional cleanup before staging |

## 2. Commits, Branches, PRs, Releases & CI Security (`GIT-09..30`)

- **Atomic Commits & Hygiene:** Prefer focused commits scoped by logical boundary; never run `git add -A` or `git add .` blindly when untracked/local/secret files exist (`GIT-09..12`). Pair cleanly with `commitlint` (`05bb3dac`), `lefthook` (`fc1d0324`), or `pre-commit` (`ba5c4209`).
- **Destructive Action Guard (`I3`):** Never run `git reset --hard`, `git clean -fd`, branch deletions, `git filter-repo` history rewrites (`d7b75aca`), or `git push --force` without explicit owner authorization + backup ref.
- **Release & Changelog Consistency:** Synchronize `VERSION`, `CHANGELOG.md`, SemVer tags, or `changesets` / `semantic-release` / `release-please` / `git-cliff`, keeping local commits separate from remote pushes (`I3`).
- **GitHub Actions & Pages Safety:** Pin workflow `uses:` actions to immutable 40-char commit SHAs (`zizmor`, `actionlint` when available — mark `NOT_RUN` if absent), lock minimal `GITHUB_TOKEN` `permissions`, and enforce project-subpath (`./`) URL resolution on GitHub Pages.
- **Optional GitHub CLI / MCP Adapters:** Inspect `gh` CLI (`gh skill`) or `github/github-mcp-server` availability rather than assuming connected authentication; report `NOT_INSTALLED` / `NOT_RUN` when absent.
