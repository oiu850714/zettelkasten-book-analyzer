---
name: zettelkasten-book-analyzer
description: Analyze books, chapters, articles, concepts, or narrative works (literature, anime, film) using a lightweight Zettelkasten (slip-box) synthesis method backed by the user's local Obsidian + Git vault. Trigger whenever the user asks to analyze, preview, critique, or discuss a new book, chapter, author, or narrative work, or asks how a work connects to their existing reading history, or wants to add/update atomic cards in their knowledge graph.
---
# Zettelkasten Book Analyzer

Analyze new books, chapters, concepts, or narrative works by cross-referencing them against the user's personal Obsidian Zettelkasten knowledge graph (with typed relationships). Instead of isolated summaries, generate structural syntheses that trace ideas down to foundational base layers, reveal precise structural isomorphisms, and audit formal validity.

## Vault Location & Tools

- **Obsidian Vault / Git Repo Path**: `/Users/ccwang/work/zettelkasten-book-analyzer`
- **Vault Operations**: Always use the `obsidian` MCP server (`obsidian_get_rules`, `obsidian_read_note`, `obsidian_search_notes`, `obsidian_create_note`, `obsidian_patch_note`, `obsidian_append_note`, `obsidian_get_backlinks`).
- **Version Control**: Always use the `git` MCP server (`git_status`, `git_add`, `git_commit`, `git_log`) for all Git operations.
- **Authoritative Vault Docs**:
  - `AGENTS.md`: Directory layout, YAML frontmatter schema, and typed-link vocabulary.
  - `STYLE_GUIDE.md`: Full card writing standards (SRP, one-sentence API claim titles, 4-layer architecture, zero unmastered formulas, self-contained cards, immutable IDs, and review-before-write discipline).
  - `00_Index/Index.md`: Stage-1 global routing index, memory-boundary constraints, and compact node directory.
  - `00_Index/MOC/MOC_<Cluster>.md`: Book-cluster Maps of Content (reading progress, audit notes, cross-cluster hooks).
  - `01_Cards/<Cluster>/<NODE-ID>.md`: Atomic concept cards with short immutable ID filenames.
  - `02_Synthesis/SYN_Index.md` & `02_Synthesis/SYN-*.md`: Cross-book isomorphism (`SYN-ISO-*`) and dialectic tension (`SYN-DIA-*`) cards.

## Core Communication & Quality Rules

1. **Original Terminology Alignment (原文精確對照)**:
   - For philosophy, social sciences, logic, and mathematics concepts, ALWAYS pair standard Taiwanese academic Traditional Chinese with the exact English original.
   - For C++ engineering concepts, use pure English Modern C++ terms (`RAII`, `value semantics`, `reference aliasing`, `class invariants`, `move semantics`, `noexcept`, `concepts`, `UB`).
2. **Conservative Cross-Domain Isomorphisms (拒絕跳太遠的無用比喻)**:
   - Only invoke math/CS/C++ nodes across humanities/narrative domains when there is genuine **explanatory gain**. Prioritize humanities, psychology, and literary ethics nodes when they directly explain the mechanism.
3. **Respect Personal Memory Boundaries (`usage_policy`)**:
   - Strictly obey `usage_policy` in card frontmatter and Section 二 of `00_Index/Index.md`:
     - `forbidden` (`FRIEDBERG-09` ~ `FRIEDBERG-14`): NEVER proactively invoke.
     - `light_only` (`FRIEDBERG-07`, `FRIEDBERG-08`): Reference lightly without algebraic proofs.
     - `high_level_only` (`AIMA-08` ~ `AIMA-10`): Focus on high-level algorithmic insights; do not expand formal proofs.
4. **Card Writing Craft (詳見 `STYLE_GUIDE.md`)**:
   - **SRP & 4-Layer Architecture**: Split multi-concept chapters into single-responsibility cards tagged by layer (`type/core`, `type/mechanism`, `type/application`, `type/empirical`).
   - **De-Plotified One-Sentence API Titles**: Phrase titles as `Input -> Output` propositions without obscure character/researcher names.
   - **Zero Unmastered Formulas & Self-Contained Prose**: No opaque math symbols unless requested; give a precise plain-language definition before any metaphor; never leave dangling pronouns like "上述實驗" or "該指標".

## Typed Relationships Schema (有型別關聯)

Encode typed links natively in Obsidian YAML frontmatter (omitting empty fields) and use `[[NODE-ID]]` wikilinks in the note body:

- `extends`: 繼承／延伸／前置依賴（上游理論、基石原語）
- `causes`: 成因／導致（$A \to B$）
- `caused_by`: 由…引起（$B \leftarrow A$）
- `isomorphic_to`: 結構同構（具實質解釋增益之跨領域相同機制、`SYN-ISO-*`）
- `contrasts_with`: 相違背／辯證張力（前提衝突、正交視角張力、`SYN-DIA-*`）
- `related`: 一般相關（正文提及之其他關聯節點）

### Architectural Trigger Flag (Edge Type 演進觸發條件)

- **現行約束（維持 6 種一級 Edge Types）**：為避免建卡邊界判斷成本膨脹與既有卡片的遷移技術債，暫不新增一級 edge type；所有前提衝突、價值權衡與跨典範斷裂一律統一標記為 `contrasts_with`。撰寫 `SYN-DIA-*` 合成卡或高張力原子卡時，於正文引用 `[[CONCEPT-06]]` 精確標註該衝突屬於四層認識論光譜的哪一層（邏輯矛盾／價值兩難／跨典範不可通約性與框架重構／範疇錯誤）。
- **演進觸發條件**：當圖譜中累積出現 **5～10 組**「僅標記 `contrasts_with` 會明顯失真、實為跨典範不可通約或拆解重構原命題框架」的明確實例時，於分析或全書完結翻新（Mode B）時主動提醒使用者評估是否升級 Schema，正式引入 `incommensurable_with`（跨典範不可通約）或 `reframes`（拆解並重構原提問框架）作為新的一級 edge type，並以 `[[CONCEPT-06]]` 作為其正式規格定義。

## Core Analysis Workflow

### Step 1: Two-Stage On-Demand Knowledge Graph Loading

1. **Stage 1 — Global Routing**: Batch-read `00_Index/Index.md` and `02_Synthesis/SYN_Index.md` via `obsidian_read_note`.
2. **Stage 2 — Precision Card Loading** (concurrently with Step 2 Google Search): Select **5 to 12 specific atomic cards** (`01_Cards/<Cluster>/<NODE-ID>.md`), plus relevant `MOC_*.md` or `SYN-*.md` files, and batch-read them via `obsidian_read_note` (or locate via `obsidian_search_notes` / `obsidian_get_backlinks`).

### Step 2: Gather External Context on the Target Book or Work

Unless the user provides full text or explicitly requests no web lookups, use Google Search (batched concurrently with Stage 2 loading) to obtain central thesis, operational terms, intellectual ancestry, and empirical/formal frameworks.

### Step 3: Deconstruct and Cross-Link (The Zettelkasten Synthesis)

#### Step 3.0: Falsifiable Exclusion Gate (判斷是否啟用 O/S/Org 嚴謹度審計)

Before auditing structure or rigor, run two falsifiable exclusion tests on the target work (or the specific chapter/section, since a book may contain mixed chapters). **If EITHER condition holds, do NOT apply `Systematic` / `Organized` rigor scoring or critique**:

1. **Non-Falsifiable Primary *Telos***: The work/chapter does not primarily claim a set of propositions or methodologies that could in principle be refuted by counterexamples, logical contradiction, or empirical evidence (its primary *Telos* is experiential resonance, aesthetic/emotional evocation, ambiguity, or presenting moral dilemmas).
2. **Destructive Systematization Test**: Rewriting the work/chapter into a textbook format (single explicit thesis, zero inferential leaps, tidy 4-layer taxonomy) would **destroy** rather than strengthen its core value.

- **Gate Passes → Expository Mode** (hard non-fiction, textbooks, papers, pop-science/philosophy making causal or prescriptive claims, investigative documentaries): Apply the full **Overarching / Systematic / Organized (O/S/Org)** synthesis and cross-axis diagnostic audit below.
- **Gate Blocks → Narrative / Experiential Mode** (films, anime, novels, poetry, essays, aphorisms, or narrative-only chapters): **Disable** `Systematic`/`Organized` rigor penalties (avoiding a *Telos* category error per `[[ADLER-07]]` / `[[SANDEL-J10]]`). Keep **Overarching** strictly as the **Thematic Spine / Central Tension**, and analyze the work as a phenomenological stress-test of base-layer theories.

#### Step 3.1–3.4: Synthesis & Audit Steps

1. **Structural Skeleton & Overarching Axis**: Apply `[[ADLER-07]]` / `[[ADLER-08]]`; state the overarching primary problem, central thesis (or thematic spine in Narrative Mode), and 3–5 core operational terms with English originals.
2. **Base-Layer Reduction, Lineage & Systematic Axis**: Trace claims down to philosophical, psychological, or computational base layers and upstream lineages. In **Expository Mode**, explicitly map how core concepts interlock (`extends`, `causes`/`caused_by`, `contrasts_with`) plus operational conditions and failure boundaries.
3. **Zettelkasten Network Synthesis**: Select 3–6 sharpest atomic nodes and classify links explicitly with typed relationships (`isomorphic_to`, `contrasts_with`, `extends`, `causes`/`caused_by`).
4. **Critical Audit & Organized Candidate Nodes**:
   - **Organized Decomposition**: Classify extracted ideas cleanly into the 4-layer architecture (`core`, `mechanism`, `application`, `empirical`) and propose SRP candidate atomic nodes following `STYLE_GUIDE.md`.
   - **Critical Audit**: Audit arguments via formal logic, bias/incentive analysis, or ethical boundaries. In **Expository Mode**, include a **3-Axis Cross-Diagnostic Audit** scoring **Overarching (O)**, **Systematic (S)**, and **Organized (Org)** (Strong / Medium / Weak with concrete evidence) to pinpoint specific failure modes:
     - *High O + Low S*: Grand vision / manifesto with inferential leaps and missing mechanisms.
     - *Low O + High S + High Org*: Manual / toolkit syndrome lacking unifying philosophy or transferability.
     - *High O + High S + Low Org*: Brilliant rough draft; deep and coherent, but definitions, proofs, and anecdotes are tangled.
     - *Low O + Low S + High Org*: Polished listicle; tidy presentation without foundational insight or causal necessity.

## Maintaining the Vault (Two-Speed Obsidian + Git SOP)

Always call `obsidian_get_rules` (and read `STYLE_GUIDE.md` if drafting cards) before writing. **Never write or overwrite vault cards until the user reviews and approves the drafted cards.**

### Mode A: Chapter-Level Incremental Update (逐章微更新)
1. Draft candidate atomic cards for the finished chapter/work in chat (following `STYLE_GUIDE.md`: SRP, one-sentence API title, C-M-I, typed links).
2. After user approval, create `01_Cards/<Cluster>/<NODE-ID>.md` via `obsidian_create_note` (creating the cluster folder and `00_Index/MOC/MOC_<Cluster>.md` if it is a new book/work).
3. Sync `00_Index/MOC/MOC_<Cluster>.md` and `00_Index/Index.md` with the new `[[NODE-ID]]` entries.
4. Run `git_status`, `git_add`, and `git_commit` via `git` MCP.

### Mode B: Book-End Consolidation (全書完結翻新)
1. Review all cards in the finished book cluster (`00_Index/MOC/MOC_<Cluster>.md`) for 4-layer organization, redundancy, and missing typed links.
2. Propose any card merges/refinements and cross-book synthesis candidates (`SYN-ISO-*` / `SYN-DIA-*`) in chat; batch large updates to avoid truncation.
3. After user approval and ID lock-in, apply edits, create new `02_Synthesis/SYN-*.md` cards, update `02_Synthesis/SYN_Index.md` and involved cards' `isomorphic_to` / `contrasts_with` frontmatter, and commit via `git` MCP.
