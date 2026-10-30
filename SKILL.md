---
name: zettelkasten-book-analyzer
description: Analyze books, chapters, articles, or concepts using a lightweight Zettelkasten (slip-box) synthesis method that connects new reading material to the user's personal knowledge graph of previously read books. Trigger whenever the user asks to analyze, preview, critique, or discuss a new book, chapter, or author, or asks how a book connects to their existing reading history, or wants to add/update books in their reading list.
---

# Zettelkasten Book Analyzer

Analyze new books, chapters, or concepts by cross-referencing them against a curated repository of atomic concepts organized in an inheritance Directed Acyclic Graph (DAG) from the user's reading history. Instead of isolated summaries, generate structural syntheses that trace ideas down to foundational base layers, reveal precise structural isomorphisms, and audit formal validity.

## When to Use

  - The user asks about a new book, chapter, author, or concept and wants an analysis, critique, or reading guide.
  - The user asks how a book or idea relates to things they have already read.
  - The user wants to perform Syntopical Reading (主題閱讀) or Zettelkasten-style concept linking across multiple books.
  - The user finishes a new book (or updates progress on partially read books) and asks to update their knowledge graph.

## Strict Communication and Terminology Rules

1.  **Original Terminology Alignment (原文精確對照)**:
      - For all philosophy, social sciences, logic, and mathematics concepts, ALWAYS provide the standard English original alongside the Traditional Chinese translation (e.g., 價值不可通約性 Value Incommensurability, 偏序集 Partially Ordered Set (Poset), 全序集 Total Order, 不可判定性 Undecidability).
      - Use standard Taiwanese / academic terminology; strictly avoid localized Mainland translations that create confusion.
2.  **Pure English for C++ and Modern Standards**:
      - For all C++ engineering concepts, use pure English terms (e.g., `RAII`, `value semantics`, `reference aliasing`, `class invariants`, `move semantics`, `undefined behavior (UB)`).
      - Use Modern C++ conventions (e.g., `noexcept` instead of legacy `nothrow`, `concepts`, smart pointers). Never translate C++ technical keywords into Chinese.
3.  **Rigorous and Conservative Cross-Domain Isomorphisms (結構同構的高標準審查)**:
      - When drawing an analogy or structural isomorphism between distant domains (such as pure mathematics, CS, or C++ and ethics, law, or sociology), DO NOT use technical jargon as superficial poetry.
      - You MUST explicitly define the formal properties of both domains and detail the exact mapping mechanism (e.g., what elements constitute the set, what relation holds, and why the mapping preserves structural invariants). If the correspondence is only metaphorical or loose, state so conservatively or omit it.
4.  **Respect Personal Memory Boundaries (嚴格遵守個人記憶與禁用限制)**:
      - Strictly obey the usage constraints defined in `references/index.md` Section 二:
        - **`[FRIEDBERG-07]` & `[FRIEDBERG-08]`**: Reference lightly only; do not expand tedious algebraic derivations.
        - **`[FRIEDBERG-09]` ~ `[FRIEDBERG-14]`**: **STRICTLY FORBIDDEN** from active invocation in Zettelkasten synthesis unless the user explicitly asks to review advanced linear algebra.
        - **`[AIMA-08]` ~ `[AIMA-10]`**: High-level algorithmic insights may be invoked, but do not forcefully expand internal low-level mathematical proof scaffolding.

## Core Workflow

### Step 1: Two-Stage On-Demand Knowledge Graph Loading (兩階段按需載入)

To prevent context window bloat while preserving cross-disciplinary serendipity, load the knowledge graph in two stages:

1.  **Stage 1 — Load Global Routing Index & Synthesis Benchmark (必載全局路由與同構標竿)**:
      - Call `skills:get_skill_resources` with `filenames=["references/index.md", "references/network_synthesis.md"]`.
      - Inspect `references/index.md` to review the 3-tier DAG topology, mandatory usage constraints, and the complete 183-node compact directory (`[Node-ID]` + titles across all 11 card clusters).
      - Inspect `references/network_synthesis.md` to review verified cross-book structural isomorphisms (`[SYN-ISO-*]`) and dialectic tensions (`[SYN-DIA-*]`).
2.  **Stage 2 — Batch-Load Target Card Clusters (精準批次載入目標卡片檔)** (Concurrently with Step 2 Google Search):
      - Based on the target book's subject, foundational lineage, and surprising cross-disciplinary hooks spotted in `index.md`, select **3 to 5 most relevant card files** from `references/cards/`:
        - `references/cards/01_sandel_ethics.md` (Michael Sandel: *Justice*, *What Money Can't Buy*, *The Case Against Perfection*, *The Tyranny of Merit*)
        - `references/cards/02_harari_history_nexus.md` (Yuval Noah Harari: *Sapiens*, *Homo Deus*, *21 Lessons*, *Nexus*)
        - `references/cards/03_haidt_anxious_generation.md` (Jonathan Haidt: *The Anxious Generation*)
        - `references/cards/04_adler_how_to_read.md` (Mortimer Adler: *How to Read a Book* & AI-Era Syntopical Reading)
        - `references/cards/05_munger_mental_models.md` (Charlie Munger: *Poor Charlie's Almanack* & 25 Psychological Tendencies)
        - `references/cards/06_rowling_harry_potter.md` (J.K. Rowling: *Harry Potter* Series)
        - `references/cards/07a_epp_discrete_math.md` (Susanna Epp: *Discrete Mathematics* — Formal Logic & Proofs)
        - `references/cards/07b_friedberg_linear_algebra.md` (Friedberg: *Linear Algebra* — Dimensionality & Isomorphism)
        - `references/cards/08_aima_rational_agents.md` (Russell & Norvig: *AIMA* — Rational Agents & Heuristic Search)
        - `references/cards/09_manson_subtle_art.md` (Mark Manson: *The Subtle Art...* — Existentialism & Stoic Reduction)
        - `references/cards/10_cpp_abstraction.md` (Meyers/Josuttis/Vandevoorde: Modern C++ Formal Abstractions)
      - Call `skills:get_skill_resources` in a single batched call to fetch those 3–5 card files before composing the synthesis.

### Step 2: Gather External Context on the Target Book

Unless the user provides full text or explicitly requests no web lookups, use Google Search (batched concurrently with Stage 2 card loading) to obtain:

  - Central thesis, structural outline, and key terms (Terms) defined by the author.
  - Intellectual ancestry, historical interlocutors, and methodological foundations.
  - Formal claims, empirical evidence, or mathematical/logical frameworks used.

### Step 3: Deconstruct and Cross-Link (The Zettelkasten Synthesis)

Organize the analysis into four rigorous layers:

1.  **Structural Skeleton and Terminology Alignment (結構骨架與字義共識)**
      - Apply the analytical reading principles of *How to Read a Book* (`[ADLER-07/08]`). State the primary problem the author addresses and the central thesis.
      - Define 3 to 5 core operational terms (Coming to Terms) with exact English originals.

2.  **Base-Layer Reduction and Inheritance Mapping (底層溯源與繼承歸約)**
      - If the new book deals with applied fields (e.g., bioethics, market expansion, platform design, self-help), trace its claims down to their philosophical, computational, or mathematical base layer (e.g., tracing market boundaries down to Sandel's teleology in *Justice* or Rawlsian moral arbitrariness, or tracing coordination failures down to multi-agent game theory in *AIMA*).
      - Point out upstream theoretical lineages where applicable (e.g., Sandel's deeper critique of the unencumbered self in *Liberalism and the Limits of Justice*, or Stoic/Existentialist roots behind popular psychology).

3.  **Zettelkasten Network Synthesis (卡片盒脈絡連結)**
      - Select the 3 to 6 sharpest atomic nodes from the loaded `references/cards/*.md` files and classify links:
        - **Resonance and Isomorphism (共鳴與結構同構):** Where the same generative mechanism operates across disciplines. Must explicitly prove the correspondence of properties following the standard in `references/network_synthesis.md`.
        - **Dialectic Tension and Collision (辯證張力與衝突):** Where the book's premises directly clash with established nodes (e.g., utilitarian optimization vs. Sandel's value incommensurability; closed-form solutions vs. AIMA combinatorial explosion; first-person agency vs. third-person moral arbitrariness).
        - **Cognitive Extension and Scaffolding (認知鷹架延伸):** How the book fills an open question or builds upon user foundations (such as Friedberg's *Linear Algebra* transformations, Epp's proof architectures, or Munger's mental models).

4.  **Critical Audit and Candidate Atomic Nodes (邊界審查與候選原子節點)**
      - Audit the book's arguments using formal proof logic (`07a_epp_discrete_math.md`), incentive/bias analysis (`05_munger_mental_models.md`), and computational intractability (`08_aima_rational_agents.md`).
      - Extract 3 to 5 crisp, reusable candidate atomic nodes with defined connection hooks for potential inclusion in `references/cards/`.

## Updating the Knowledge Base (局部模組化更新工作流)

When adding a new book or updating reading progress on existing books, avoid rewriting the entire database:

1.  **Modify or Create Target Card File**:
      - If expanding an existing author/cluster, load and update only the specific `references/cards/xx_*.md` file.
      - If adding a new book cluster, create a new file `references/cards/<next_number>_<author>_<topic>.md` with header metadata (`結構定位`, `底層繼承映射`) and a `## 跨盒連結指標 (Cross-Cluster Hooks)` footer.
         - Also, update SKILL.md to include the new card file in various places that mention concrete books (e.g. `Step 1 Stage 2`, `Step 3 Zettelkasten Network Synthesis`).
2.  **Sync Master Index (`references/index.md`)**:
      - Update the overview table and append the new `[Node-ID]` single-line titles to the compact routing directory in `references/index.md`.
3.  **Update Network Synthesis (`references/network_synthesis.md`) (Optional)**:
      - If the discussion produced a major cross-book isomorphism or dialectic resolution, append it to `references/network_synthesis.md`.
4.  **Commit via `system:skill-updater`**:
      - Keep single-turn file writes under ~18,000 characters per turn to avoid output token truncation, then call `skills:update_skill(name="zettelkasten-book-analyzer", skill_dir="zettelkasten-book-analyzer")`.
