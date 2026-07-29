---
name: airtable
description: >
  Upgraded Airtable skill: evidence-backed CRUD with schema introspection, batch
  operation safety, rate-limit handling, filter/sort forensics, duplicate detection,
  relation integrity, and cross-table consistency rules. Use when accessing Airtable
  REST API for research, operations, or data integration.
category: research
tags:
  - airtable
  - database
  - rest
  - api
  - crud
  - data
  - sync
  - audit
tools:
  - terminal
  - execute_code
  - read_file
  - write_file
  - web_search
  - web_extract
  - deep-reasoning
  - llm-wiki
  - notion
---

# Airtable — Upgraded Schema-Aware Data Operations

Skill ini mengoperasikan Airtable REST API dengan protokol yang lebih ketat:
- Schema introspection sebelum operasi
- Evidence-backed create/update
- Batch operation safety
- Duplicate prevention
- Conflict detection
- Cross-table integrity checks
- Audit trail

## When This Skill Activates

Use when user:
- creates, reads, updates, deletes Airtable records
- filters, sorts, or searches Airtable data
- needs to sync between Airtable and other tools
- asks for Airtable schema analysis
- mentions "Airtable", "base", "table", "records", "fields"

## Upgrade: Pre-Operation Schema Discovery

Before any write operation, fetch schema:

```bash
curl -s -H "Authorization: Bearer $AIRTABLE_API_KEY" \
  "https://api.airtable.com/v0/meta/bases/$BASE_ID/tables" | python3 -m json.tool
```

Output schema analysis:

```yaml
table_schema:
  table_id: ...
  table_name: ...
  fields:
    - id: fldXXX
      name: Title
      type: singleLineText
      required: true
      options: null
    - id: fldYYY
      name: Status
      type: singleSelect
      options: [Todo, In Progress, Done]
      required: false
  view_ids: [...]
```

Rules:
- **Never write without schema check** — prevents type errors
- **Never assume field IDs** — always confirm from schema
- **Respect required fields** — fail fast with clear message
- **Validate enum values** for select/checkbox fields against schema options

## Upgrade: CRUD Operations with Evidence

### List Records

```yaml
list_result:
  table: ...
  records_returned: N
  records_total: ...  # if known from offset
  filters_applied: [...]
  sorts_applied: [...]
  sample_records: [...]
```

Filter formatting:
- Use Airtable filterByFormula syntax correctly
- Escape single quotes with \\'
- Test formula syntax before batch operations

### Get Record

```yaml
get_result:
  record_id: ...
  fields: {...}
  created_time: ...
  last_modified_time: ...
  created_by: ...
  last_modified_by: ...
```

### Create Record

```yaml
create_result:
  record_id: ...
  fields_created: {...}
  validation_errors: []
  warnings: [...]
  created_time: ...
```

Validation:
- Required fields present ✓
- Field types match schema ✓
- Enum values valid for select fields ✓
- No fields outside schema (Airtable ignores, but log it)
- For linked records: verify linked record IDs exist

### Update Record

```yaml
update_result:
  record_id: ...
  fields_updated: [...]
  previous_fields: {...}  # for rollback reference
  validation_warnings: [...]
```

Update rules:
- Partial updates only
- Preserve fields not mentioned in update body
- For linked records: batch updates; avoid per-field API calls

### Batch Operations

For bulk creates/updates, use batch endpoint with chunking:
```python
def chunked_batch(records, chunk_size=10):
    for i in range(0, len(records), chunk_size):
        yield records[i:i+chunk_size]
```

Rules:
- Chunk size 10 per Airtable recommendation
- Rate limit tolerance: 5 req/sec per base
- Exponential backoff: 1s → 2s → 4s on 429
- Log all HTTP responses for audit

## Upgrade: Duplicate Detection

Before creating records, run duplicate check:

```yaml
duplicate_check:
  table: ...
  fields_to_check: [Title, Email, URL]
  matching_existing_records: [...]
  action: confirm_create | merge_with_existing | skip
```

Duplicate rules:
- For contact-like tables, check unique fields: email, phone, URL
- For transactional tables, check composite key: date + entity + type
- Present duplicates to user before creating new

## Upgrade: Cross-Table Integrity

When tables have relations:
1. Verify relation targets exist before linking
2. After batch delete, check for dangling references
3. After rollup changes, verify rollup fields still compute correctly
4. Flag tables with unusually high relation counts (possible design smell)

## Upgrade: Filter/Sort Forensics

When complex filters fail:
1. Test filter formula in Airtable UI first
2. Break complex formula into component tests
3. Document which field types behave unexpectedly with filters
4. Cache known-failing patterns for future reference

## Upgrade: Audit Trail

Log every operation:

```yaml
audit_entry:
  operation: create | update | delete | list | search
  timestamp: ...
  table: ...
  record_id: ...
  fields_affected: [...]
  request: {...}
  response_status: ...
  response_body: {...}
  confidence: 🟢🟡🔴⚪🔄
  user_decision_required: true/false
```

Store audit log; review periodically for:
- Unexpected field changes
- Failed operations that were retried silently
- Rate limit patterns that need optimization

## Upgrade: Integration with Other Tools

- **notion**: Sync selected Notion data to Airtable for relational views
- **google-workspace**: Import Sheets data to Airtable with schema validation
- **llm-wiki**: Record schema + sample data for long-term knowledge
- **deep-reasoning**: Analyze Airtable data for patterns + contradictions
