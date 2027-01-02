# Public project board rules

Updated: 2027-01-02

## Workflow

Issues are tracked through a lean 5-column private board:

`Inbox -> Backlog -> In Progress -> Testing -> Done`

- New reports enter **Inbox**. Triage them, request missing details, and identify duplicates before prioritizing.
- **Testing** means code-complete and awaiting in-game verification.
- Move an issue to **Done** only after it has been verified in-game.
- Keep project updates factual. When posting a status comment, include the date (for example, `2027-01-02 - ...`) and a concise next step or verification result.
- Board synchronization is managed centrally from private automation. This public repository does not store project board tokens or PATs.

Use `gh` to inspect issues and post factual status comments:

```powershell
gh issue view 123
gh issue comment 123 --body "2027-01-02 - Code complete; awaiting in-game verification."
```

## Public hygiene

- This repository and its issue tracker are public. Keep all C++ source code, private branch names, private repository names, tokens, and paid testing binaries out of commits, comments, attachments, and project fields.
- Review screenshots, logs, and report bundles before attaching them; remove secrets and personal or unrelated information.
- Share only information needed to reproduce or verify the issue. Do not copy private development notes into public issues.
