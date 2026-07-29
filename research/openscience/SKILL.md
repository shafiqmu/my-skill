---
name: openscience
description: >
  Upgraded to a full research-cycle skill: protocol design, hypothesis decomposition,
  experiment scaffolding, scientific-database querying, result analysis, provenance
  tracking, reproducibility checks, adversarial peer review, and write-up generation.
  Covers installation, launch, configuration, agent orchestration,
  local/remote model routing, plugin management, and debugging.
triggers:
  - "jurnal"
  - "penelitian"
  - "eksperimen"
  - "hipotesis"
  - "analisis data"
  - "data science"
  - "reproducibility"
  - "open science"
  - "sintesis ilmiah"
  - "review paper"
category: research
tools:
  - terminal
  - execute_code
  - web_search
  - web_extract
  - arxiv
  - blogwatcher
  - llm-wiki
  - deep-reasoning
---

# OpenScience — Upgraded Research Loop

Skill ini mengoperasikan OpenScience bukan sebagai "tool launch", tapi sebagai
**siklus penelitian terstruktur**: dari protokol, eksperimen, verifikasi,
hingga write-up yang bisa diaudit.

Perubahan utama dari versi dasar:
- research lifecycle yang eksplisit
- hypothesis decomposition sebelum menjalankan apapun
- reproducibility + provenance checklist
- adversarial self-review sebelum publish
- failure-mode catalog
- integration dengan deep-reasoning + llm-wiki

## When This Skill Activates

Use when the user:
- installs or launches OpenScience
- designs experiments or research protocols
- switches models/providers during a project
- queries scientific databases through agents
- analyzes experimental results
- asks for reproducibility checks or provenance review
- critiques papers or code
- writes research outputs
- asks for literature review with experimental context

## Install

```bash
# Global install
npm install -g @synsci/openscience

# Or one-shot
npx synsci
```

## Quickstart

```bash
export ANTHROPIC_API_KEY=sk-ant-...
openscience
# or target a project
openscience ~/code/my-project
```

## Upgrade: Research Lifecycle Protocol

OpenScience sekarang dijalankan melalui 7 fase terverifikasi:

### Fase 0 — Research Briefing
- Tentukan **research question** yang bisa diuji
- Identifikasi **domain** dan **stakes**
- Tentukan **success criteria** sebelum mulai

### Fase 1 — Protocol & Hypothesis Design

#### Hypothesis Template (REQUIRED before experiments)
```yaml
hypothesis_id: H-001
description: [one sentence]
null_hypothesis: H0: ...
alternative_hypothesis: H1: ...
independent_variables: [...]
dependent_variables: [...]
control_conditions: [...]
sample_size_plan: N = ...
statistical_test: [test name + assumptions]
significance_threshold: alpha = 0.05
success_criterion: ...
known_confounders: [...]
mitigation: [...]
```

#### Pre-registration Note
- Simpan hypothesis dalam `openscience.json` atau file terpisah
- Jika mengubah hipotesis setelah melihat data: label sebagai **exploratory**
- Jangan ever mereplace H0 dengan H1 tanpa penjelasan eksplisit

### Fase 2 — Literature Grounding

Gunakan kombinasi:
- `arxiv` untuk paper terkini
- `openscience` built-in scientific database tools
- `blogwatcher` untuk monitoring lab/blog publikasi terkait
- `deep-reasoning` untuk evidence table + contradiction checking

Output: **Evidence Matrix** — tabel paper + metodologi + kunci finding + relevance score.

### Fase 3 — Experiment / Analysis Scaffold

#### Code/Experiment Checklist
- [ ] Hadirkan **analysis plan** sebelum menjalankan
- [ ] Gunakan fixed random seeds
- [ ] Log environment: package versions, GPU/CPU, OS
- [ ] Capture raw output; jangan simpan hanya aggregated results
- [ ] Run negative controls
- [ ] For ML: run baseline comparison; dokumentasikan
- [ ] For surveys/statistics: report power analysis + confidence intervals

#### Reproducibility Artifacts
- `environment.yml` atau `requirements.txt`
- `run.sh` atau Makefile
- `config.yaml` dengan setiap hyperparameter readonly
- `seeds.json`

### Fase 4 — Execution & Monitoring

- Jalankan dengan logging enabled
- Capture stdout/stderr ke file
- Jika ada crash/failure: dokumentasikan, jangan langsung retry silently
- Setiap kali model/provider diganti, catat di `CHANGELOG.md` inside project

### Fase 5 — Result Analysis

#### Analysis Protocol
1. Load raw results first — jangan langsung processed
2. Check distributions, outliers, missing data
3. Run planned statistical tests
4. Check **multiple comparison problem** if >1 test
5. Report effect sizes, bukan hanya p-values
6. Visualize before concluding

#### Reporting Mandatory Fields
| Field | Required? | Format |
|---|---|---|
| N | always | integer |
| Effect size | always | Cohen's d / r / eta-squared |
| Confidence interval | always | 95% CI |
| p-value | when applicable | exact value |
| Test name | always | e.g., "two-tailed Welch's t-test" |
| Assumptions checked | always | normality, homoscedasticity, etc. |
| Multiple comparison correction | if applicable | Bonferroni / FDR / none |
| Power | strongly recommended | 1-beta = ... |

### Fase 6 — Adversarial Review & Write-up

Sebelum publish atau share, jalankan **3-pass review**:

#### Pass 1: Methodological Self-Critique
- Apakah ada alternative explanation?
- Apakah sample representative?
- Apakah sotk bias dalam instrument?
- Apakah analysis direction tanpa pr-registration?
- Apakah missing data handled explicitly?
- Apakah confidence intervals reported?

#### Pass 2: Falsification Attempt
- Tuliskan **minimal evidence yang bisa meruntuhkan kesimpulan**
- Coba temukan atau simulirkan data that would falsify
- Jika menemukan: revise conclusion; dokumentasikan perubahan

#### Pass 3: External Validation
- Compare dengan paparan terkini di `arxiv` + `openscience` database tools
- Periksa apakah ada paper baru yang kontradiksi
- Periksa retraction status untuk cited works
- Verifikasi authorita sumber jangan cuma karena familiar

#### Write-up Template

```markdown
# [Title]

## Abstract
[SCQA: Situation, Complication, Question, Answer — max 150 words]

## 1. Introduction
### 1.1 Research Gap
### 1.2 Prior Art
### 1.3 Contributions

## 2. Methods
### 2.1 Research Question & Hypotheses
### 2.2 Data & Sample
### 2.3 Experimental Design
### 2.4 Statistical Analysis
### 2.5 Reproducibility Artifacts
[list environment.yml, run.sh, config.yaml, seeds.json]

## 3. Results
### 3.1 Descriptive Statistics
### 3.2 Inferential Statistics
[table per Fase 5]
### 3.3 Robustness Checks
### 3.4 Negative Controls

## 4. Discussion
### 4.1 Interpretation
### 4.2 Limitations
### 4.3 Threats to Validity
[list internal + external validity threats]
### 4.4 Comparison to Prior Work
### 4.5 Falsification Statement
"The conclusion would change if [specific evidence] were observed."

## 5. Conclusion
[What is established, what is not, what to study next]

## Appendix
### A. Full Results Table
### B. Provenance Log
### C. Rebuttal to Anticipated Criticisms
```

### Fase 7 — Compounding (Integrasi dengan Wiki)

-Upload findings ke `llm-wiki` dalam folder yang benar:
- Make dataset pages in `compiled/datasets/`
- Make method pages in `compiled/methods/`
- Link entities/concepts from findings ke `compiled/entities/` + `compiled/concepts/`
- Update `meta/contradiction-map.md` jika ada konflik dengan knowledge existing
- Log di `CHANGELOG.md`

## Scientific Database Tooling

### Built-in OpenScience Database Tools
Gunakan tanpa extra setup:
- UniProt, PDB, Ensembl, ChEMBL, PubChem — biology/chemistry
- arXiv, OpenAlex, Semantic Scholar — papers/citations
- ~30 additional sources via OpenScience agents

### Ad-Hoc Database Queries (curl)

```bash
# Semantic Scholar
curl -s "https://api.semanticscholar.org/graph/v1/paper/search?query=TOPIC&fields=title,authors,year,citationCount,abstract" | python3 -m json.tool

# OpenAlex
curl -s "https://api.openalex.org/works?search=TOPIC&per-page=10" | python3 -m json.tool

# Europe PMC
curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/SEARCH?query=TOPIC&resulttype=core&format=json" | python3 -m json.tool

# CrossRef
curl -s "https://api.crossref.org/works?query=TOPIC&rows=10" | python3 -m json.tool
```

## Configuration

### Global
`~/.config/openscience/openscience.json`

### Project
`openscience.json` atau `.openscience/` di project root.

Fields:
```json
{
  "provider": "anthropic | openai | google | custom",
  "model": "model-name",
  "research_domain": "ai-ethics",
  "default_hypothesis_template": "path/to/template.yaml",
  "artifact_storage": "./openscience-artifacts",
  "reproducibility": {
    "seed_logging": true,
    "environment_capture": true,
    "result_archival": true
  }
}
```

## Model Routing

- Per-request routing tanpa ubah project config
- Local models: Ollama, LM Studio, llama.cpp, vLLM
- Managed models: Anthropic, OpenAI, Google Gemini, Atlas

## Plugin & Extension

- Custom agents: `backend/cli/src/agents/`
- Custom skills: `~/.config/openscience/skills/`
- MCP servers: daftar di `openscience.json`
- TypeScript SDK: `tooling/sdk/js`

## Agent Types

| Agent | Use case |
|---|---|
| `research` | Default — orchestrates full cycle |
| `biology` | Molecular/clinical with DB tools |
| `physics` | Computational physics |
| `ml` | Training/evaluation/inference loops |
| `critic` | Adversarial review mode |
| `reviewer` | Literature review mode |
| `planner` | Protocol design only, no execution |

## Upgrade: Failure Mode Catalog

Known pitfalls + mitigations:

| Failure | Symptom | Mitigation |
|---|---|---|
| HARKing | Hypothesizing After Results Known | Pre-register; freeze H0 before running |
| p-hacking | Multiple tests without correction | Pre-specify tests; apply Bonferroni/FDR |
| Confounders | Uncontrolled variable explains effect | Explicit confound table; run controls |
| Overfitting | Model memorizes; fails out-of-sample | Hold-out set; cross-validation; baseline |
| File-drawer | Only positive results published | Explicitly search null-result literature |
| Reproducibility gap | Cannot replicate own result | Log exact software/hardware/seed |
| Sunk cost | Continuing failed line of inquiry | Pre-define stopping criteria |
| Funding bias | Results favor funder | Declare funding; weight down in evidence |
| Time-lag bias | Citing only recent papers | Explicitly search older seminal work |
| Scope creep | Expanding question mid-study | Return to briefing; re-scope formally |

## Upgrade: Provenance Everywhere

Every artifact gets a provenance header:

```yaml
---
artifact_id: EXP-2026-07-08-001
created: 2026-07-08T10:00:00Z
created_by: agent research
hypothesis_targets: [H-001, H-003]
model: claude-3.7-sonnet / provider: anthropic
experiment_seed: 42
environment: python 3.11, torch 2.3, cuda 12.1
config_hash: <sha256 of config.yaml>
result_hash: <sha256 of result output>
replicable: yes/no
---
```

## Upgrade: Reproducibility Checklist

Before claiming a result is established:
- [ ] Exact code + dependencies available
- [ ] Random seeds logged
- [ ] Environment documented
- [ ] Raw data accessible or described
- [ ] Analysis plan documented before seeing results
- [ ] Negative controls show expected null
- [ ] At least one independent replication exists OR limitation is stated
- [ ] Statistical assumptions tested + reported

## Integration Contract

- **`deep-reasoning`** feeds evidence tables + contradiction maps into wiki
- **`llm-wiki`** stores long-term memory of experiments and findings
- **`arxiv`** provides literature grounding during protocol design
- **`blogwatcher`** monitors preprints and lab blogs for emerging results
- **`openscience`** executes the cycle

Output at the end of every session:
1. Hypothesis status table
2. Results summary with confidence labels
3. Wiki update manifest
4. Next-step recommendation
