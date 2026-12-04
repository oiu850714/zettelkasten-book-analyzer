---
name: zettelkasten-book-analyzer
description: Analyze books, chapters, articles, concepts, or narrative works (literature, anime, film) using a lightweight Zettelkasten (slip-box) synthesis method backed by the user's local Obsidian + Git vault. Trigger whenever the user asks to analyze, preview, critique, or discuss a new book, chapter, author, or narrative work, or asks how a work connects to their existing reading history, or wants to add/update atomic cards in their knowledge graph.
---
# Zettelkasten Book Analyzer

Analyze new books, chapters, concepts, or narrative works by cross-referencing them against the user's personal Obsidian Zettelkasten vault (an inheritance Directed Acyclic Graph with typed relationships). Instead of isolated summaries, generate structural syntheses that trace ideas down to foundational base layers, reveal precise structural isomorphisms, and audit formal validity.

## Vault Location & Tools

- **Obsidian Vault / Git Repo Path**: `/Users/ccwang/work/zettelkasten-book-analyzer`
- **Vault Operations**: Always use the `obsidian` MCP server (`obsidian_get_rules`, `obsidian_read_note`, `obsidian_search_notes`, `obsidian_create_note`, `obsidian_patch_note`, `obsidian_append_note`, `obsidian_get_backlinks`).
- **Version Control**: Always use the `git` MCP server (`git_status`, `git_add`, `git_commit`, `git_log`) for all Git operations.
- **Directory Layout**:
  - `AGENTS.md`: Authoritative vault schema and typed-link rules.
  - `00_Index/Index.md`: Stage-1 global routing index, usage constraints, and compact node directory.
  - `00_Index/MOC/MOC_<Cluster>.md`: Book-cluster Maps of Content (reading progress, audit notes, cross-cluster hooks).
  - `01_Cards/<Cluster>/<NODE-ID>.md`: Atomic concept cards with short ID filenames and YAML frontmatter.
  - `02_Synthesis/SYN_Index.md` & `02_Synthesis/SYN-*.md`: Cross-book isomorphism (`SYN-ISO-*`) and dialectic tension (`SYN-DIA-*`) cards.

## Strict Communication and Terminology Rules

1. **Original Terminology Alignment (原文精確對照)**:
   - For all philosophy, social sciences, logic, and mathematics concepts, ALWAYS provide the standard English original alongside the Traditional Chinese translation (e.g., 價值不可通約性 Value Incommensurability, 偏序集 Partially Ordered Set (Poset), 全序集 Total Order, 不可判定性 Undecidability).
   - Use standard Taiwanese / academic terminology; strictly avoid localized Mainland translations that create confusion.
2. **Pure English for C++ and Modern Standards**:
   - For all C++ engineering concepts, use pure English terms (e.g., `RAII`, `value semantics`, `reference aliasing`, `class invariants`, `move semantics`, `undefined behavior (UB)`).
   - Use Modern C++ conventions (`noexcept`, `concepts`, smart pointers). Never translate C++ technical keywords into Chinese.
3. **Rigorous and Conservative Cross-Domain Isomorphisms (結構同構的高標準審查，拒絕跳太遠的無用比喻)**:
   - When drawing an analogy or structural isomorphism between distant domains (math/CS/C++ vs. ethics/law/sociology/narrative), DO NOT use technical jargon as superficial poetry or forced metaphor.
   - Only invoke formal math/CS/C++ nodes when there is genuine structural explanatory gain. Prioritize Humanities, Social Sciences, Psychology, and Literary Ethics nodes when they directly capture the mechanism.
4. **Atomic Note Encapsulation & De-Plotified API Titles (原子化封裝與去劇情化標題 API)**:
   - Every atomic card must encapsulate a single, self-contained mechanism or argument using the **C-M-I (Context - Mechanism - Instantiation/Implications)** architecture.
   - **Title as Function Signature**: For narrative or applied works, card titles MUST be phrased as universal philosophical, sociological, or psychological mechanisms, NOT obscure character names or plot jargon. Put plot details inside the Instantiation body.
5. **Respect Personal Memory Boundaries (`usage_policy`)**:
   - Strictly obey `usage_policy` in card YAML frontmatter and Section 二 of `00_Index/Index.md`:
     - `forbidden` (e.g., `FRIEDBERG-09` ~ `FRIEDBERG-14`): NEVER proactively invoke in synthesis.
     - `light_only` (e.g., `FRIEDBERG-07`, `FRIEDBERG-08`): Reference lightly without expanding algebraic proofs.
     - `high_level_only` (e.g., `AIMA-08` ~ `AIMA-10`): Focus on high-level algorithmic insights; do not expand formal proofs.

## Typed Relationships Schema (有型別關聯)

Every atomic card encodes typed relationships natively in Obsidian YAML frontmatter (indexed by Obsidian Properties, Graph View, Backlinks, and Bases) and uses `[[NODE-ID]]` wikilinks in the body:

- `extends`: 繼承／延伸／前置依賴（上游理論、基石原語）
- `causes`: 成因／導致（$A \to B$）
- `caused_by`: 由…引起（$B \leftarrow A$）
- `isomorphic_to`: 結構同構（跨領域相同生成機制、`SYN-ISO-*`）
- `contrasts_with`: 相違背／辯證張力（前提衝突、正交張力、`SYN-DIA-*`）
- `related`: 一般相關（正文提及之其他關聯節點）

## Core Analysis Workflow

### Step 1: Two-Stage On-Demand Knowledge Graph Loading

1. **Stage 1 — Load Global Routing Index & Synthesis Overview**:
   - Call `obsidian_read_note` on `00_Index/Index.md` and `02_Synthesis/SYN_Index.md` (batch in parallel).
   - Scan the compact node directory and usage constraints to identify the most relevant clusters and specific atomic cards.
2. **Stage 2 — Precision Card & Synthesis Loading** (concurrently with Step 2 Google Search):
   - Select **5 to 12 specific atomic cards** (`01_Cards/<Cluster>/<NODE-ID>.md`), plus relevant `00_Index/MOC/MOC_*.md` or `02_Synthesis/SYN-*.md` cards as needed.
   - Batch-read them in parallel via `obsidian_read_note` (or locate via `obsidian_search_notes` / `obsidian_get_backlinks`).

### Step 2: Gather External Context on the Target Book or Work

Unless the user provides full text or explicitly requests no web lookups, use Google Search (batched concurrently with Stage 2 loading) to obtain central thesis, operational terms, intellectual ancestry, and formal/empirical frameworks.

### Step 3: Deconstruct and Cross-Link (The Zettelkasten Synthesis)

Organize the analysis into four rigorous layers:

1. **Structural Skeleton and Terminology Alignment (結構骨架與字義共識)**: Apply `[[ADLER-07]]` / `[[ADLER-08]]`; state primary problem, central thesis, and 3–5 core operational terms with English originals.
2. **Base-Layer Reduction and Inheritance Mapping (底層溯源與繼承歸約)**: Trace applied/narrative claims down to philosophical, psychological, or computational base layers and upstream lineages.
3. **Zettelkasten Network Synthesis (卡片盒脈絡連結)**: Select 3–6 sharpest atomic nodes and classify links explicitly using the typed relationship vocabulary (`isomorphic_to`, `contrasts_with`, `extends`, `causes`/`caused_by`).
4. **Critical Audit and Candidate Atomic Nodes (邊界審查與候選原子節點)**: Audit arguments via formal logic, bias/incentive analysis, or ethical boundaries; propose 3–5 candidate atomic nodes with De-Plotified API Titles, C-M-I body, and typed YAML links.

## Maintaining the Vault (Obsidian + Git SOP)

When adding new cards, expanding a book cluster, or updating reading progress:

1. **Check Vault Rules First**: Call `obsidian_get_rules` if rules are not already in context.
2. **Create or Patch Atomic Cards**:
   - Create one file per atomic node at `01_Cards/<Cluster>/<NODE-ID>.md` using `obsidian_create_note`.
   - Include full YAML frontmatter (`id`, `title`, `aliases`, `cluster`, `moc`, `source`, `section`, `layer`, `usage_policy`, `tags`, and non-empty typed links).
   - Use `[[NODE-ID]]` for all internal references (never bracketed `[NODE-ID]` or slash shorthands like `[SANDEL-J09/T03]`).
   - If adding a new book/work cluster, create its folder `01_Cards/<next_num>_<Name>/` and a matching `00_Index/MOC/MOC_<next_num>_<Name>.md`.
3. **Sync Cluster MOC & Master Index**:
   - Append the new `[[NODE-ID]]` + title to `00_Index/MOC/MOC_<Cluster>.md` (and update reading progress checkboxes if applicable).
   - Append the new `[[NODE-ID]]` + title to `00_Index/Index.md`.
4. **Update Synthesis (Optional)**:
   - If a major cross-book isomorphism or dialectic resolution emerged, create `02_Synthesis/SYN-ISO-XX.md` or `SYN-DIA-XX.md`, add it to `02_Synthesis/SYN_Index.md`, and add its backlink to the involved atomic cards' `isomorphic_to` / `contrasts_with` frontmatter.
5. **Commit via Git MCP**:
   - Run `git_status`, stage changes with `git_add`, and commit with a clear message via `git_commit` (do not run `git_push` unless the user asks).
