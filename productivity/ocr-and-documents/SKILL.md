---
name: ocr-and-documents
description: >
  Upgraded document intelligence skill: structured extraction with layout awareness,
  provenance logging, format preservation rules, cross-document consistency checks,
  and LLM-ready chunking for ingestion into research pipelines.
  Use when extracting text from PDFs, scans, office docs, or images, or when
  document analysis requires semantic extraction rather than raw OCR.
category: research
tags:
  - pdf
  - ocr
  - documents
  - extraction
  - pymupdf
  - marker-pdf
  - research
  - ingestion
  - parsing
  - llm-wiki
tools:
  - terminal
  - execute_code
  - read_file
  - write_file
  - web_extract
  - deep-reasoning
  - llm-wiki
  - arxiv
  - ocr-and-documents
---

# OCR & Documents — Upgraded Document Intelligence Protocol

Skill ini mengoperasikan ekstraksi dokumen bukan sebagai "ubah PDF jadi teks",
tapi sebagai pipeline inteligensi dokumen dengan:
- Layout-aware extraction
- Confidence scoring per page/section
- Provenance + audit trail
- Format preservation
- Cross-document consistency checks
- LLM-ready chunking

## When This Skill Activates

Use when:
- extracting text from PDFs, scans, images, or office documents
- analyzing PDF structure: sections, tables, figures, footnotes
- ingesting long documents into library/wiki
- comparing documents for contradictions or drift
- preparing documents for RAG/context loading
- detecting document metadata, author, version

## Upgrade: Extraction Protocol

### Step 1 — Document Intake & Classification

```yaml
document_profile:
  path: ...
  format: pdf | image | docx | pptx | xlsx | txt | md
  page_count: N
  file_size_mb: ...
  is_scanned: yes/no
  has_extractable_text: yes/no
  estimated_ocr_quality: high | medium | low | unknown
  recommended_tool: pymupdf | marker-pdf | tesseract | web_extract
```

Classification:
- **Text-native PDF**: mostly selectable text → `pymupdf` primary
- **Scanned/image PDF**: needs OCR → `marker-pdf` or `pymupdf` with OCR
- **Complex layout**: tables, multi-column, figures → `marker-pdf` for layout-aware
- **Simple image**: receipt, form, single-page → `pymupdf` + OCR fallback

### Step 2 — Extract with Confidence

```python
extraction_result = {
    "tool_used": "pymupdf" | "marker-pdf" | "web_extract",
    "pages_processed": N,
    "pages_failed": [...],
    "text_by_page": {
        1: {"text": "...", "confidence": 0.9, "method": "text"},
        2: {"text": "...", "confidence": 0.3, "method": "ocr"},
    },
    "sections_detected": [
        {"type": "heading", "text": "...", "page": 1, "confidence": 0.95},
        {"type": "table", "page": 3, "rows": 12, "confidence": 0.8},
        {"type": "figure", "page": 5, "caption": "...", "confidence": 0.6},
        {"type": "footnote", "page": 1, "text": "...", "confidence": 0.7},
    ],
    "metadata": {
        "title": ...,
        "authors": [...],
        "creation_date": ...,
        "modification_date": ...,
        "page_count": N,
        "is_encrypted": yes/no,
        "has_forms": yes/no,
    },
    "warnings": [
        "Page 4: low OCR confidence (0.3); text may be unreliable",
        "Page 7: form fields detected but not extracted",
    ],
}
```

### Step 3 — Cross-Page Consistency

Check for inconsistencies:
- Page references that don't exist (e.g., "see page 99" when only 80 pages)
- Numbered sections that skip or duplicate
- Tables whose headers contradict body
- Figures whose captions contradict content
- Bibliography entries that don't match in-text citations

Output to `cross_document_issues` array.

### Step 4 — Format Preservation Rules

| Element | Preservation Rule |
|---|---|
| Heading hierarchy | Preserve as Markdown headings (# ## ###) |
| Lists | Preserve as markdown lists (- / 1.) |
| Tables | Preserve as markdown tables; collapse if >10 columns to CSV |
| Figures | Extract caption; describe image briefly; link to asset |
| Footnotes | Convert to markdown footnotes or inline [^1] |
| Page breaks | Preserve with `---` or `[PAGE_BREAK]` markers |
| Bold/italic | Preserve via markdown emphasis |
| Code blocks | Preserve with ``` fences |
| Mathematical formulas | Convert to LaTeX/math notation if possible |

### Step 5 — LLM-Ready Chunking

For documents >10k words, chunk for LLM context:

```python
chunk_strategy = {
    "strategy": "semantic" | "page" | "section",
    "chunk_size_tokens": 2000,
    "overlap_tokens": 200,
    "preserve_sections": True,
    "include_page_markers": True,
    "chunk_metadata": {
        "source_document": "...",
        "page_range": "...",
        "section_title": "...",
        "extraction_confidence": "...",
    }
}
```

Rules:
- Break at section boundaries when possible
- Include provenance in each chunk
- Don't split tables mid-row
- Preserve figure + caption together
- Preserve footnotes with their reference

## Upgrade: Provenance & Audit

Every extraction gets logged:

```yaml
extraction_log:
  timestamp: ...
  document_path: ...
  tool: ...
  page_count: N
  pages_failed: [...]
  confidence_distribution: [high=N, medium=N, low=N]
  cross_document_issues: N
  output_path: ...
  output_format: markdown | json | txt | csv
  llm_chunks_created: N
  hash_of_output: sha256
```

## Upgrade: Integration with Other Skills

- **llm-wiki**: Feed extracted content into wiki for knowledge compilation
- **arxiv**: Extract full papers from PDF; link metadata to arXiv entry
- **deep-reasoning**: Use extracted text for evidence extraction from primary sources
- **ocr-and-documents**: Works with `pymupdf` and `marker-pdf` for extraction

## Upgrade: Quality Gates

| Gate | Check | Action |
|---|---|---|
| Extraction completeness | All pages processed | Flag failed pages |
| OCR quality threshold | Confidence >0.5 on key pages | Re-OCR with higher settings |
| Layout integrity | Tables/footnotes intact | Manual review if score <0.7 |
| Format conversion | Markdown renders correctly | Fix broken markdown |
| Provenance | All chunks linked to source | Add provenance markers |
