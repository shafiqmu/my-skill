"""GitHub MCP Server implementation."""
from __future__ import annotations

import os
import urllib.parse
from typing import Any

import requests
from dotenv import load_dotenv
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

load_dotenv()

TOKEN = os.getenv("GITHUB_TOKEN", "")
BASE_URL = os.getenv("GITHUB_API_URL", "https://api.github.com")
HEADERS = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}

if not TOKEN:
    raise RuntimeError(
        "GITHUB_TOKEN is not set. "
        "Create a .env file next to this server or export it as an env var."
    )


def gh(method: str, path: str, **kwargs: Any) -> Any:
    url = urllib.parse.urljoin(BASE_URL, path)
    resp = requests.request(method, url, headers=HEADERS, timeout=30, **kwargs)
    if resp.status_code >= 400:
        raise RuntimeError(f"GitHub API error {resp.status_code}: {resp.text}")
    if resp.status_code == 204:
        return None
    return resp.json()


def owner_repo_from(repo: str) -> tuple[str, str]:
    parts = repo.strip("/").split("/")
    if len(parts) < 2:
        raise ValueError("repo must be owner/name format, eg shafiqmu/my-skill")
    return parts[-2], parts[-1]


server = Server("github-mcp-server")


@server.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="github_issues_list",
            description="List issues for a repo. Args: repo, state=open|closed|all, per_page=1-100, labels=comma-separated, since=ISO8601",
            input_schema={
                "type": "object",
                "properties": {
                    "repo": {"type": "string", "description": "owner/name"},
                    "state": {"type": "string", "enum": ["open", "closed", "all"], "default": "open"},
                    "per_page": {"type": "integer", "maximum": 100, "default": 100},
                    "labels": {"type": "string"},
                    "since": {"type": "string"},
                },
                "required": ["repo"],
            },
        ),
        Tool(
            name="github_issues_get",
            description="Get a single issue by number. Args: repo, issue_number",
            input_schema={
                "type": "object",
                "properties": {
                    "repo": {"type": "string"},
                    "issue_number": {"type": "integer"},
                },
                "required": ["repo", "issue_number"],
            },
        ),
        Tool(
            name="github_issues_create",
            description="Create a GitHub issue. Args: repo, title, body?, labels?, assignees?",
            input_schema={
                "type": "object",
                "properties": {
                    "repo": {"type": "string"},
                    "title": {"type": "string"},
                    "body": {"type": "string"},
                    "labels": {"type": "string"},
                    "assignees": {"type": "string"},
                },
                "required": ["repo", "title"],
            },
        ),
        Tool(
            name="github_issues_comments",
            description="List or add issue comments. Args: repo, issue_number, action=list|add, body?",
            input_schema={
                "type": "object",
                "properties": {
                    "repo": {"type": "string"},
                    "issue_number": {"type": "integer"},
                    "action": {"type": "string", "enum": ["list", "add"]},
                    "body": {"type": "string"},
                },
                "required": ["repo", "issue_number"],
            },
        ),
        Tool(
            name="github_prs_list",
            description="List PRs for a repo. Args: repo, state=open|closed|all, per_page=1-100",
            input_schema={
                "type": "object",
                "properties": {
                    "repo": {"type": "string"},
                    "state": {"type": "string", "enum": ["open", "closed", "all"], "default": "open"},
                    "per_page": {"type": "integer", "maximum": 100, "default": 100},
                },
                "required": ["repo"],
            },
        ),
        Tool(
            name="github_prs_get",
            description="Get a PR by number. Args: repo, pr_number",
            input_schema={
                "type": "object",
                "properties": {
                    "repo": {"type": "string"},
                    "pr_number": {"type": "integer"},
                },
                "required": ["repo", "pr_number"],
            },
        ),
        Tool(
            name="github_prs_create",
            description="Create a PR. Args: repo, title, head, base, body?, draft=false|true",
            input_schema={
                "type": "object",
                "properties": {
                    "repo": {"type": "string"},
                    "title": {"type": "string"},
                    "head": {"type": "string"},
                    "base": {"type": "string", "default": "main"},
                    "body": {"type": "string"},
                    "draft": {"type": "boolean", "default": False},
                },
                "required": ["repo", "title", "head", "base"],
            },
        ),
        Tool(
            name="github_prs_merge",
            description="Merge a PR. Args: repo, pr_number, method=merge|squash|rebase, commit_title?",
            input_schema={
                "type": "object",
                "properties": {
                    "repo": {"type": "string"},
                    "pr_number": {"type": "integer"},
                    "method": {"type": "string", "enum": ["merge", "squash", "rebase"], "default": "merge"},
                    "commit_title": {"type": "string"},
                },
                "required": ["repo", "pr_number"],
            },
        ),
        Tool(
            name="github_repo_get",
            description="Get repo metadata. Args: repo",
            input_schema={
                "type": "object",
                "properties": {"repo": {"type": "string"}},
                "required": ["repo"],
            },
        ),
        Tool(
            name="github_search",
            description="Search GitHub. Args: q, type=code|issues|prs|repos|users, per_page=1-100",
            input_schema={
                "type": "object",
                "properties": {
                    "q": {"type": "string"},
                    "type": {"type": "string", "enum": ["code", "issues", "prs", "repos", "users"], "default": "repos"},
                    "per_page": {"type": "integer", "maximum": 100, "default": 100},
                },
                "required": ["q", "type"],
            },
        ),
    ]


def _to_csv(value: str | None) -> str | None:
    if value is None:
        return None
    value = value.strip()
    return value or None


@server.call_tool()
async def call_tool(name: str, arguments: dict[str, Any]) -> list[TextContent]:
    try:
        if name == "github_issues_list":
            owner, name_ = owner_repo_from(arguments["repo"])
            params: dict[str, Any] = {
                "state": arguments.get("state", "open"),
                "per_page": int(arguments.get("per_page", 100)),
            }
            labels = _to_csv(arguments.get("labels"))
            since = arguments.get("since")
            if labels:
                params["labels"] = labels
            if since:
                params["since"] = since
            data = gh("GET", f"/repos/{owner}/{name_}/issues", params=params)
            return [TextContent(type="text", text=str(data))]

        if name == "github_issues_get":
            owner, name_ = owner_repo_from(arguments["repo"])
            data = gh("GET", f"/repos/{owner}/{name_}/issues/{arguments['issue_number']}")
            return [TextContent(type="text", text=str(data))]

        if name == "github_issues_create":
            owner, name_ = owner_repo_from(arguments["repo"])
            payload: dict[str, Any] = {"title": arguments["title"]}
            if "body" in arguments and arguments["body"]:
                payload["body"] = arguments["body"]
            labels = _to_csv(arguments.get("labels"))
            if labels:
                payload["labels"] = [s.strip() for s in labels.split(",") if s.strip()]
            assignees = _to_csv(arguments.get("assignees"))
            if assignees:
                payload["assignees"] = [s.strip() for s in assignees.split(",") if s.strip()]
            data = gh("POST", f"/repos/{owner}/{name_}/issues", json=payload)
            return [TextContent(type="text", text=str(data))]

        if name == "github_issues_comments":
            owner, name_ = owner_repo_from(arguments["repo"])
            issue = int(arguments["issue_number"])
            action = str(arguments.get("action", "list")).lower()
            if action == "add":
                body = arguments.get("body")
                if not body:
                    raise ValueError("body is required when action=add")
                data = gh("POST", f"/repos/{owner}/{name_}/issues/{issue}/comments", json={"body": body})
                return [TextContent(type="text", text=str(data))]
            data = gh("GET", f"/repos/{owner}/{name_}/issues/{issue}/comments", params={"per_page": int(arguments.get("per_page", 100))})
            return [TextContent(type="text", text=str(data))]

        if name == "github_prs_list":
            owner, name_ = owner_repo_from(arguments["repo"])
            params = {
                "state": arguments.get("state", "open"),
                "per_page": int(arguments.get("per_page", 100)),
            }
            data = gh("GET", f"/repos/{owner}/{name_}/pulls", params=params)
            return [TextContent(type="text", text=str(data))]

        if name == "github_prs_get":
            owner, name_ = owner_repo_from(arguments["repo"])
            data = gh("GET", f"/repos/{owner}/{name_}/pulls/{arguments['pr_number']}")
            return [TextContent(type="text", text=str(data))]

        if name == "github_prs_create":
            owner, name_ = owner_repo_from(arguments["repo"])
            payload = {
                "title": arguments["title"],
                "head": arguments["head"],
                "base": str(arguments.get("base", "main")),
                "draft": bool(arguments.get("draft", False)),
                "body": str(arguments.get("body", "")),
            }
            data = gh("POST", f"/repos/{owner}/{name_}/pulls", json=payload)
            return [TextContent(type="text", text=str(data))]

        if name == "github_prs_merge":
            owner, name_ = owner_repo_from(arguments["repo"])
            payload: dict[str, Any] = {"merge_method": str(arguments.get("method", "merge"))}
            if "commit_title" in arguments and arguments["commit_title"]:
                payload["commit_title"] = str(arguments["commit_title"])
            data = gh("PUT", f"/repos/{owner}/{name_}/pulls/{arguments['pr_number']}/merge", json=payload)
            return [TextContent(type="text", text=str(data))]

        if name == "github_repo_get":
            owner, name_ = owner_repo_from(arguments["repo"])
            data = gh("GET", f"/repos/{owner}/{name_}")
            return [TextContent(type="text", text=str(data))]

        if name == "github_search":
            query = str(arguments["q"])
            search_type = str(arguments["type"])
            type_map = {
                "code": "code",
                "issues": "issues",
                "prs": "pull-requests",
                "repos": "repositories",
                "users": "users",
            }
            params = {"q": query, "per_page": int(arguments.get("per_page", 100))}
            data = gh("GET", f"/search/{type_map[search_type]}", params=params)
            return [TextContent(type="text", text=str(data))]

        raise ValueError(f"Unknown tool: {name}")
    except Exception as exc:
        return [TextContent(type="text", text=f"Error: {exc}")]


async def main() -> None:
    async with stdio_server() as (r, w):
        await server.run(r, w, server.create_initialization_options())
