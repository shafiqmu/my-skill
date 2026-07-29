# GitHub MCP Server

Server MCP ringan untuk GitHub: issues, PRs, repos, search.

## Install

```bash
pip install -e .
```

## Config

Buat `.env` di folder ini:

```env
GITHUB_TOKEN=ghp_...
```

Token butuh scope minimal **`repo`**. Kalau cuma read-only, pakai `public_repo`.

## Pakai di Cline / VS Code

Contoh `cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "github": {
      "command": "github-mcp-server",
      "args": [],
      "cwd": "C:\\Users\\Pongo\\exported-skills\\github-mcp-server",
      "env": {
        "GITHUB_TOKEN": "ghp_..."
      }
    }
  }
}
```

Kalau path-nya sudah di-`pip install`, `cwd` bisa diabaikan.

## Tools

- `github_issues_list` — list issues
- `github_issues_get` — get by number
- `github_issues_create` — create issue
- `github_issues_comments` — list / add comment
- `github_prs_list` — list PRs
- `github_prs_get` — get PR
- `github_prs_create` — create PR
- `github_prs_merge` — merge PR
- `github_repo_get` — repo metadata
- `github_search` — search code/issues/PRs/repos/users

## Catatan

- Bisa diakses dari `http://localhost:20128` atau via `gh` auth helper
- 9Router/kiro auth bisa di-handle lewat skill `llm-account-router-troubleshooting`
