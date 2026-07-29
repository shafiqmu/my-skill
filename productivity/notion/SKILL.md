---
name: notion
description: >
  Upgraded Notion skill: structured property-aware CRUD, page genealogy tracking,
  database query forensics, relation/rollup integrity, dupe detection, format
  preservation, and cross-database consistency rules.
  Use when creating, reading, updating, querying, or auditing Notion pages and databases.
category: research
tags:
  - notion
  - database
  - notes
  - productivity
  - crud
  - audit
  - km
  - knowledge-management
tools:
  - terminal
  - execute_code
  - read_file
  - write_file
  - web_search
  - web_extract
  - deep-reasoning
  - llm-wiki
  - ntn
---

# Notion — Upgraded Property-Aware CRUD & Consistency Engine

Skill ini tidak lagi hanya "tulis catatan di Notion". Ia adalah engine manajemen
pengetahuan terstruktur dengan:
- Property-aware operations
- Page genealogy + change history
- Duplicate detection
- Cross-database consistency enforcement
- Format preservation rules
- Audit trail

## When This Skill Activates

Use when:
- creating, updating, deleting Notion pages/databases
- querying Notion with filters/sorts
- syncing or migrating Notion data
- auditing Notion content for integrity
- building workflows on top of Notion as knowledge layer

## Upgrade: Page & Database Schema Awareness

Before any operation, inspect schema:

```yaml
database_schema:
  id: ...
  title: ...
  properties:
    - name: Title
      type: title
    - name: Status
      type: status
      options: [Todo, In Progress, Done]
    - name: Date
      type: date
    - name: Tags
      type: multi_select
    - name: Relation X
      type: relation
      related_db: ...
    - name: Rollup Y
      type: rollup
      relation: ...
      property: ...
      rollup: count_plus | show_original | ...
```

**Rules:**
- Never write to a database without first reading its current schema
- Respect property types; do not send string to date field
- Validate enum values against existing options before writing
- When creating new options in select/multi_select, use canonical casing
- When updating relations, verify related page exists first

## Upgrade: CRUD Operations with Evidence

### Create Page

```yaml
create_result:
  page_id: ...
  url: ...
  properties_written: [...]
  blocks_created: N
  relation_linked: [...]
  validation_errors: []
  warnings: []
```

Validation before create:
- Required fields identified ✓
- Property types match schema ✓
- Relation targets exist ✓
- Rollup formulas still valid after create ✓

### Read Page

```yaml
read_result:
  page_id: ...
  title: ...
  properties: {...}
  content_summary: "..."  # first 500 chars
  block_count: N
  relations: [...]
  last_edited_time: ...
  created_time: ...
  last_edited_by: ...
```

### Update Page

```yaml
update_result:
  page_id: ...
  properties_updated: [...]
  blocks_modified: [...]
  validation_errors: []
  warnings: [...]
  previous_version: {...}  # for rollback reference
```

Update rules:
- Partial updates only; do not overwrite unmodified properties
- Comment-style updates preferred over full replaces where possible
- Preserve formatting and layout structure
- When updating relations, batch within single request if possible

### Append Blocks

When appending content:
- Preserve existing block hierarchy
- Use appropriate block types for content (paragraph, heading, list, etc.)
- Limit batch size; split into batches of ≤100 blocks
- Record block IDs for future reference

## Upgrade: Query Protocol

### Database Query

```yaml
query:
  database_id: ...
  filter:
    property: Status
    condition: equals
    value: Done
  sorts:
    - property: Date
      direction: descending
  limit: 10
  start_cursor: <pagination>
  result:
    total_results: N
    pages: [...]
    has_more: true/false
    next_cursor: ...
```

### Cross-Database Query

When data spans multiple databases:
1. Identify each database + relationship property
2. Query source database
3. Extract relation IDs
4. Query target databases for related items
5. Join results with provenance markers

## Upgrade: Duplicate Detection Protocol

Before creating new page/database entry:

```python
# Search for duplicates across candidate fields
potential_duplicates = notion.query(
    database_id=...,
    filter={
        "or": [
            {"property": "Title", "contains": candidate_title},
            {"property": "Email", "equals": candidate_email},
            {"property": "URL", "contains": candidate_url},
        ]
    }
)
```

If duplicates found:
- Present to user with options: merge, create new with suffix, skip
- Do not auto-create duplicates without explicit confirmation

## Upgrade: Property Integrity Rules

| Property Type | Integrity Rule |
|---|---|
| title | Must be unique within database for human clarity |
| select/multi_select | Only existing options; add new only when user approves |
| relation | Verify target exists before linking |
| rollup | Recalculate on updates; verify formula still valid |
| date | ISO8601 format; timezone explicit |
| number | No trailing zeros / precision drift |
| url | Valid URL format; accessible if required |
| email | Valid email format |
| checkbox | Boolean only |
| formula | Read-only; never write |

## Upgrade: Rollback & Versioning

Notion has built-in page history. Use it:
- Before major updates, note current version timestamp
- If update fails or is wrong, guide user to page history
- For bulk operations, batch and checkpoint; partial rollback enabled

```yaml
rollback_plan:
  operation: bulk_update
  checkpoints:
    - batch_1_completed: true
    - batch_2_completed: false
  rollback_trigger: >30% error rate
  rollback_method: restore via Notion page history + manual re-sync
```

## Upgrade: Page Genealogy Tracking

Track parent-child relationships:

```yaml
page_genealogy:
  page_id: ...
  parent_id: ...
  parent_type: database | page
  children: [page_ids]
  siblings: [page_ids with same parent]
  relations: [...]
  backlinks: [...]
```

Use for:
- Detecting orphaned pages
- Ensuring database entries stay in intended database
- Finding unintended relationships

## Upgrade: Cross-Database Consistency

When databases have relations:
1. Query source DB with relations
2. Verify all relation targets exist
3. Flag dangling relations
4. Suggest cleanup: remove or recreate missing targets

When data is duplicated across databases:
- Flag high-duplication scenarios
- Suggest canonical source strategy
- Document flows that should sync

## Upgrade: Audit Trail

Log every write operation:

```yaml
audit_log_entry:
  timestamp: ...
  action: create | update | append | archive
  target_type: page | database | block
  target_id: ...
  properties_changed: [...]
  user_confirmed_fields: [...]
  source_path: "linked from ..."
```

Store audit logs in designated location.

## Upgrade: Security & Privacy

- Never share page/database URLs without user confirmation
- Flag public pages containing sensitive fields
- Flag databases with external collaborations
- Never expose API keys or tokens in page content
- Distinguish between personal and workspace-level access

## Upgrade: Integrations

- **llm-wiki**: Push Notion content summary into wiki for search/discovery
- **deep-reasoning**: Use for knowledge synthesis across Notion databases
- **todo**: Sync Notion tasks with Hermes todo system
- **airtable**: Cross-validate data between Notion databases and Airtable
