---
name: obsidian
description: >
  Upgraded Obsidian vault skill: vault governance with link integrity, tag taxonomy
  enforcement, atomic note principles, contradiction tracking between notes, frontmatter
  schema linting, embedded attachment hygiene, and cross-vault search consistency.
  Use when reading, searching, creating, editing, or auditing Obsidian vault notes.
category: research
tags:
  - obsidian
  - vault
  - notes
  - knowledge-management
  - zettelkasten
  - links
  - taxonomy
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
  - airtable
  - codebase-inspection
---

# Obsidian — Upgraded Vault Governance & Knowledge Audit Protocol

Skill ini mengoperasikan vault Obsidian bukan sebagai "catatan pribadi", tapi sebagai
**sistem pengetahuan terstruktur yang diaudit**:
- Link integrity + provenance
- Tag taxonomy enforcement
- Atomic note verification
- Contradiction tracking
- Frontmatter linting
- Attachment hygiene
- Cross-vault consistency

## When This Skill Activates

Use when user:
- reads, searches, creates, edits, or audits Obsidian vault notes
- asks to organize, link, or restructure notes
- needs knowledge synthesis across vault notes
- mentions "obsidian", "vault", "zettelkasten", "backlinks", "knowledge graph"
- needs to ensure notes remain coherent as vault grows

## Upgrade: Vault Governance

### Vault Inventory

```yaml
vault_profile:
  vault_path: ...
  vault_name: ...
  note_count: N
  total_word_count: N
  attachment_count: N
  avg_words_per_note: N
  avg_links_per_note: N
  tag_count: N
  folder_structure:
    - folder: ...
      note_count: N
      depth: N
  orphaned_notes: [...]
  isolated_notes: [...]
  large_notes: [...]
  media_attachments: [...]
  link_integrity_issues: [...]
```

Generate vault_profile on demand or after bulk operation.

### Link Integrity Rules

Orphan detection: notes with no incoming backlinks
- Suggest where to link from
- Do not delete without user confirmation

Isolated detection: notes with no outgoing links
- Suggest linking to related notes
- Relevant for atomic note architecture

Broken links:
- Internal links pointing to non-existent notes
- External links with 4xx/5xx or dead domains
- Embedded images that no longer exist

```yaml
link_integrity_issues:
  - type: broken_internal_link
    from: "Notes/Science/A.md"
    target: "Notes/Science/B.md"
    suggestion: "Notes/Science/C.md"
  - type: external_link_rot
    from: "Notes/Science/D.md"
    url: "https://..."
    status: 404
    suggestion: "Archive this URL or find replacement"
  - type: orphan
    note: "Notes/Misc/Lonely.md"
    suggestion: [...]
```

### Tag Taxonomy Enforcement

```yaml
tag_map:
  #moc:
    usage_count: N
    notes: [...]
    accepted: yes/no
  #concept:
    usage_count: N
    notes: [...]
    accepted: yes/no
  #reference:
    usage_count: N
    notes: [...]
    accepted: yes/no
  orphan_tags:
    - #random-tag
      usage_count: N
      suggestion: merge into #moc/... or remove
```

Rules:
- Maintain lowercase tags
- Use hierarchical tags: `#moc`, `#concept/ai`, `#reference/book`
- Never create new top-level tag without first checking if similar exists
- Merge synonyms during reorganization with redirect note

### Frontmatter Schema Linting

Standardize frontmatter across vault:

```yaml
expected_frontmatter:
  - aliases
  - created
  - last_updated
  - tags
  - parent_note: optional
  - type: note|moc|reference|synthesis|question
  - confidence: 🟢🟡🔴⚪🔄
  - sources: [list]
  - status: draft | in_review | published | archived
```

Lint rules:
- `last_updated` must be ISO8601
- `type` must match known taxonomy
- Outgoing links must not reference draft/private notes from published notes
- Orphan backlinks flagged for review

### Atomic Note Verification

Core principle: each note expresses one idea.

```yaml
atomicity_check:
  note: "Notes/Science/Quantum.md"
  idea_count: N
  sections: [...]
  suggestion: "Split into [suggestion 1] and [suggestion 2]"
  approved: yes/no
```

For notes with >3 sections: flag for decomposition.

### Contradiction Tracking

Track contradictions across notes:

```yaml
contradictions:
  - claim_1:
      note: "Notes/Science/Med-A.md"
      quote: "..."
      confidence: 🟢
    claim_2:
      note: "Notes/Science/Med-B.md"
      quote: "..."
      confidence: 🟡
    severity: high | medium | low
    resolution: [update_note A | update_note B | create_synthesis_note |
                 mark_as_debated | leave_with_flag]
```

Store contradiction log in `meta/contradiction-map.md`.

### Attachment Hygiene

```yaml
attachment_audit:
  total: N
  by_type:
    image: N
    pdf: N
    audio: N
    video: N
    excerpt: N
  orphans: [files not referenced by any note]
  large_files: [files > 10MB]
  duplicates: [by hash or similar name]
  suggested_moves: [...]
```

## Upgrade: Cross-Tool Consistency

With llm-wiki:
- Markdown note conventions map to wiki schema
- Wiki sources reference vault notes as provenance
- Contradiction graph shared between vault + wiki

With notion/airtable:
- Consolidated views of vault metadata in Notion/Airtable
- Frontmatter values synced for governance dashboards
- Link verification performance tracked

## Upgrade: Audit Trail

Every vault operation:

```yaml
vault_audit:
  timestamp: ...
  operation: create_note | update_note | delete_note | move | rename | reorganize
  note_path: ...
  changes: [...]
  validation_issues: [...]
  user_confirmed: true/false
```
