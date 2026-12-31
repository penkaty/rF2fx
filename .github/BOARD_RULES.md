# Public project board rules

Updated: 2026-12-31

## Workflow

Keep issues moving through these columns in order:

`Inbox -> Backlog -> Up Next -> In Progress -> Testing -> Done`

- New reports enter **Inbox**. Triage them, request missing details, and identify duplicates before prioritizing.
- **Testing** means code-complete and awaiting in-game verification.
- Move an issue to **Done** only after it has been verified in-game.
- Keep project updates factual. When posting a status comment, include the date (for example, `2026-12-31 — ...`) and a concise next step or verification result.

Use `gh` to inspect issues and the board, then update the matching project item:

```powershell
gh issue view 123
gh project item-list $env:GITHUB_PROJECT_NUMBER --owner penkaty
gh issue comment 123 --body "2026-12-31 — Code complete; awaiting in-game verification."
gh project item-edit --id ITEM_ID --project-id PROJECT_ID --field-id STATUS_FIELD_ID --single-select-option-id OPTION_ID
```

Confirm the project, status field, and option IDs before changing an item.

## Public hygiene

- This repository and its issue tracker are public. Keep all C++ source code, private branch names, and paid testing binaries out of commits, comments, attachments, and project fields.
- Review screenshots, logs, and report bundles before attaching them; remove secrets and personal or unrelated information.
- Share only information needed to reproduce or verify the issue. Do not copy private development notes into public issues.
