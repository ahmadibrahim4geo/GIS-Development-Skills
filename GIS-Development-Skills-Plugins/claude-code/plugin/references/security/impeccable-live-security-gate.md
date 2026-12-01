# Impeccable Live-Mode Security Gate (`IMP-RT-01..06`)

> Mandatory security boundary audited cleanly against `pbakaus/impeccable` commit `d0a9235405a0e7878f6dc674679806d580fd5d8e`.

## 1. Audited Upstream Risk (`reference/live.md` & `hooks`)

Upstream `pbakaus/impeccable` (`Apache-2.0`) documents a convenience live-editing helper (`reference/live.md`) plus post-edit hooks (`hooks.md`). When invoked against an active local dev server:
- Live fallback paths may launch external `codex` / `claude` CLI subprocesses with bypass flags (`--dangerously-bypass-approvals-and-sandbox` / `--permission-mode bypassPermissions`).
- Injecting variants into production HTTPS origins or relaxing `Content-Security-Policy` headers compromises runtime origin security.

## 2. Non-Negotiable Repository Security Rules

1. **Hard Default Flag:** Enforce **`IMPECCABLE_LIVE_COPY_AGENT=off`** across all canonical docs, routing outputs (`contextual_routing.py`, `intent_router.py`), readiness checks (`skill_readiness.py`), security audits (`security_audit.py`), and generated plugin packages.
2. **Permitted Execution Channels:** Keep design critique, token generation, typography/layout refinement, and CSS/HTML edits strictly inside the active host conversation using inspected diffs and explicit host permissions.
3. **Production & CSP Immutability:** Never inject live DOM helpers into deployed/HTTPS origins (`http://localhost` / local dev checkout only when explicitly authorized) and never disable TLS, CSP, or sandbox checks to run visual tools.
4. **Static & Runtime Audit Gate:** Any `skills/*/SKILL.md` file referencing `IMPECCABLE_LIVE_COPY_AGENT=on|true|1` or invoking `--dangerously-bypass-approvals-and-sandbox` / `--permission-mode bypassPermissions` fails `security_audit.py` immediately (`critical`/`high` finding), while `skill_readiness.py` (`BLOCKED_PERMISSION`) and `contextual_routing.py` enforce `'off'` at runtime.
5. **Detector & Hook Boundaries:** External design detector rules or screenshots remain optional host checks; verify `playwright` / browser presence first and report absent visual/browser inspection honestly as `NOT_RUN`.
