# GitHub Quick-Read When Web Tools Are Blocked

Use this recipe when `web_extract`/`web_search` cannot fetch a GitHub page.

## Steps

1. Check reachability:
   `git ls-remote https://github.com/<owner>/<repo>.git HEAD`

2. Repo metadata:
   `curl -sL -H 'Accept: application/vnd.github+json' https://api.github.com/repos/<owner>/<repo>`

3. File tree:
   `curl -sL https://api.github.com/repos/<owner>/<repo>/git/trees/<default_branch>?recursive=1`

4. README content:
   `curl -sL https://api.github.com/repos/<owner>/<repo>/contents/README.md`
   Base64-decode `content` field with `base64.b64decode(obj['content'])`.

5. Recent releases:
   `curl -sL https://api.github.com/repos/<owner>/<repo>/releases?per_page=10`

## Notes

- GitHub API has stricter rate limits without auth; cache results.
- Use `python3 -m json.tool` or equivalent immediately after curl so malformed JSON is visible.
- For Windows/MSYS bash, `curl` works; `python3 -` heredoc works too.
