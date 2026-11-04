---
name: zettelkasten-book-analyzer
description: Analyze books, chapters, articles, concepts, or narrative works (literature, anime, film) using a lightweight Zettelkasten (slip-box) synthesis method that connects new material to the user's personal knowledge graph of previously read books and analyzed works. Trigger whenever the user asks to analyze, preview, critique, or discuss a new book, chapter, author, or narrative work, or asks how a work connects to their existing reading history, or wants to add/update items in their reading list and knowledge graph.
---

# Zettelkasten Book Analyzer

Analyze new books, chapters, concepts, or narrative works by cross-referencing them against a curated repository of atomic concepts organized in an inheritance Directed Acyclic Graph (DAG) from the user's reading and analysis history. Instead of isolated summaries, generate structural syntheses that trace ideas down to foundational base layers, reveal precise structural isomorphisms, and audit formal validity.

## When to Use

  - The user asks about a new book, chapter, author, concept, or narrative work and wants an analysis, critique, or reading guide.
  - The user asks how a book, work, or idea relates to things they have already read.
  - The user wants to perform Syntopical Reading (主題閱讀) or Zettelkasten-style concept linking across multiple books and works.
  - The user finishes a new book or work (or updates progress on partially read books) and asks to update their knowledge graph.

## Strict Communication and Terminology Rules

1.  **Original Terminology Alignment (原文精確對照)**:
      - For all philosophy, social sciences, logic, and mathematics concepts, ALWAYS provide the standard English original alongside the Traditional Chinese translation (e.g., 價值不可通約性 Value Incommensurability, 偏序集 Partially Ordered Set (Poset), 全序集 Total Order, 不可判定性 Undecidability).
      - Use standard Taiwanese / academic terminology; strictly avoid localized Mainland translations that create confusion.
2.  **Pure English for C++ and Modern Standards**:
      - For all C++ engineering concepts, use pure English terms (e.g., `RAII`, `value semantics`, `reference aliasing`, `class invariants`, `move semantics`, `undefined behavior (UB)`).
      - Use Modern C++ conventions (e.g., `noexcept` instead of legacy `nothrow`, `concepts`, smart pointers). Never translate C++ technical keywords into Chinese.
3.  **Rigorous and Conservative Cross-Domain Isomorphisms (結構同構的高標準審查，拒絕跳太遠的無用比喻)**:
      - When drawing an analogy or structural isomorphism between distant domains (such as pure mathematics, CS, or C++ and ethics, law, sociology, or narrative symbolism), DO NOT use technical jargon as superficial poetry or forced metaphor (e.g., do NOT map narrative sacrifice to C++ `move semantics` or social exclusion to linear algebra `null space` or romantic trade-offs to discrete math Posets / `AIMA` state-space search when humanities/psychology models already explain the mechanism directly).
      - Only invoke formal math/CS/C++ nodes when there is genuine structural explanatory gain. When Humanities, Social Sciences, Psychology, and Literary Ethics nodes (e.g., Sandel, Harari, Manson, Munger, Harry Potter, Penguindrum, Chazelle) naturally and directly capture the mechanism, prioritize them.
4.  **Atomic Note Encapsulation & De-Plotified API Titles (原子化封裝與去劇情化標題 API)**:
      - Every atomic card must encapsulate a single, self-contained mechanism or argument using the **C-M-I (Context - Mechanism - Instantiation/Implications)** architecture.
      - **Title as Function Signature (標題即通用 API 簽章)**: For narrative or applied works, card titles MUST be phrased as universal philosophical, sociological, or psychological mechanisms (e.g., `高壓育兒（Hyper-Parenting）與過度主宰欲對「無條件接納之愛」的吞噬`), NOT obscure character names or plot jargon (e.g., avoid `渡瀨真悧的盒子理論` or `空之穴圖書館` in the primary title), so the user can immediately grasp the concept a year later without recalling plot specifics. Concrete plot details and characters belong inside the **Narrative Instantiation** body of the card.
5.  **Respect Personal Memory Boundaries (嚴格遵守個人記憶與禁用限制)**:
      - Strictly obey the usage constraints defined in `references/index.md` Section 二:
          - **`[FRIEDBERG-07]` & `[FRIEDBERG-08]`**: Reference lightly only; do not expand tedious algebraic derivations.
          - **`[FRIEDBERG-09]` \~ `[FRIEDBERG-14]`**: **STRICTLY FORBIDDEN** from active invocation in Zettelkasten synthesis unless the user explicitly asks to review advanced linear algebra.
          - **`[AIMA-08]` \~ `[AIMA-10]`**: High-level algorithmic insights may be invoked, but do not forcefully expand internal low-level mathematical proof scaffolding.

## Core Workflow

### Step 1: Two-Stage On-Demand Knowledge Graph Loading (兩階段按需載入)

To prevent context window bloat while preserving cross-disciplinary serendipity, load the knowledge graph in two stages:

1.  **Stage 1 — Load Global Routing Index & Synthesis Benchmark (必載全局路由與同構標竿)**:
      - Call `skills:get_skill_resources` with `filenames=["references/index.md", "references/network_synthesis.md"]`.
      - Inspect `references/index.md` to review the 3-tier DAG topology, mandatory usage constraints, and the complete 195-node compact directory (`[Node-ID]` + titles across all 13 card clusters).
      - Inspect `references/network_synthesis.md` to review verified cross-book structural isomorphisms (`[SYN-ISO-*]`) and dialectic tensions (`[SYN-DIA-*]`).
2.  **Stage 2 — Batch-Load Target Card Clusters (精準批次載入目標卡片檔)** (Concurrently with Step 2 Google Search):
      - Based on the target work's subject, foundational lineage, and relevant cross-disciplinary hooks spotted in `index.md`, select **3 to 5 most relevant card files** from `references/cards/`:
          - `references/cards/01_sandel_ethics.md` (Michael Sandel: *Justice*, *What Money Can't Buy*, *The Case Against Perfection*, *The Tyranny of Merit*)
          - `references/cards/02_harari_history_nexus.md` (Yuval Noah Harari: *Sapiens*, *Homo Deus*, *21 Lessons*, *Nexus*)
          - `references/cards/03_haidt_anxious_generation.md` (Jonathan Haidt: *The Anxious Generation*)
          - `references/cards/04_adler_how_to_read.md` (Mortimer Adler: *How to Read a Book* & AI-Era Syntopical Reading)
          - `references/cards/05_munger_mental_models.md` (Charlie Munger: *Poor Charlie's Almanack* & 25 Psychological Tendencies)
          - `references/cards/06_rowling_harry_potter.md` (J.K. Rowling: *Harry Potter* Series — Literary Ethics & Power Pathology)
          - `references/cards/07a_epp_discrete_math.md` (Susanna Epp: *Discrete Mathematics* — Formal Logic & Proofs)
          - `references/cards/07b_friedberg_linear_algebra.md` (Friedberg: *Linear Algebra* — Dimensionality & Isomorphism)
          - `references/cards/08_aima_rational_agents.md` (Russell & Norvig: *AIMA* — Rational Agents & Heuristic Search)
          - `references/cards/09_manson_subtle_art.md` (Mark Manson: *The Subtle Art...* — Existentialism & Stoic Reduction)
          - `references/cards/10_cpp_abstraction.md` (Meyers/Josuttis/Vandevoorde: Modern C++ Formal Abstractions)
          - `references/cards/11_ikuhara_penguindrum.md` (Kunihiko Ikuhara: *Mawaru Penguindrum* — Narrative Applied Model of Sandel & Harari)
          - `references/cards/12_chazelle_whiplash_lalaland.md` (Damien Chazelle: *Whiplash* & *La La Land* — Narrative Applied Model of Sandel's Narrative Self, Artistic *Telos* & Munger's Opportunity Cost)
      - Call `skills:get_skill_resources` in a single batched call to fetch those 3–5 card files before composing the synthesis.

### Step 2: Gather External Context on the Target Book or Work

Unless the user provides full text or explicitly requests no web lookups, use Google Search (batched concurrently with Stage 2 card loading) to obtain:

  - Central thesis, structural outline, and key terms (Terms) or symbolic motifs defined by the author/creator.
  - Intellectual ancestry, historical interlocutors, and methodological foundations.
  - Formal claims, empirical evidence, or mathematical/logical frameworks used.

### Step 3: Deconstruct and Cross-Link (The Zettelkasten Synthesis)

Organize the analysis into four rigorous layers:

1.  **Structural Skeleton and Terminology Alignment (結構骨架與字義共識)**
    
      - Apply the analytical reading principles of *How to Read a Book* (`[ADLER-07/08]`). State the primary problem the author addresses and the central thesis.
      - Define 3 to 5 core operational terms (Coming to Terms) with exact English originals.

2.  **Base-Layer Reduction and Inheritance Mapping (底層溯源與繼承歸約)**
    
      - If the new book or narrative work deals with applied fields or symbolic allegories (e.g., bioethics, market expansion, platform design, self-help, literary/anime/film symbolism), trace its claims down to their philosophical, psychological, or computational base layer (e.g., tracing market boundaries or artistic obsession down to Sandel's teleology and constitutive narrative self in *Justice*, or Rawlsian moral arbitrariness).
      - Point out upstream theoretical or literary lineages where applicable (e.g., Sandel's deeper critique of the unencumbered self in *Liberalism and the Limits of Justice*, Stoic/Existentialist roots behind popular psychology, Miyazawa/Murakami behind *Mawaru Penguindrum*, or MacIntyre's narrative self behind *La La Land*).

3.  **Zettelkasten Network Synthesis (卡片盒脈絡連結)**
    
      - Select the 3 to 6 sharpest atomic nodes from the loaded `references/cards/*.md` files and classify links:
          - **Resonance and Isomorphism (共鳴與結構同構):** Where the same generative mechanism operates across works. Prioritize genuine explanatory gain over distant forced metaphors.
          - **Dialectic Tension and Collision (辯證張力與衝突):** Where the work's premises directly clash with established nodes (e.g., utilitarian optimization vs. Sandel's value incommensurability; unencumbered self-instrumentalization vs. constitutive narrative self; first-person agency vs. third-person moral arbitrariness).
          - **Cognitive Extension and Scaffolding (認知鷹架延伸):** How the work fills an open question or builds upon user foundations.

4.  **Critical Audit and Candidate Atomic Nodes (邊界審查與候選原子節點)**
    
      - Audit the work's arguments using formal logic, incentive/bias analysis (`05_munger_mental_models.md`), or ethical/existential boundaries.
      - Extract 3 to 5 crisp, reusable candidate atomic nodes using **De-Plotified API Titles** and **C-M-I (Context - Mechanism - Instantiation)** structure for potential inclusion in `references/cards/`.

## Updating the Knowledge Base (局部模組化更新工作流)

When adding a new book/work or updating reading progress on existing books, avoid rewriting the entire database:

1.  **Modify or Create Target Card File**:
      - If expanding an existing author/cluster, load and update only the specific `references/cards/xx_*.md` file.
      - If adding a new book or work cluster, create a new file `references/cards/<next_number>_<author>_<topic>.md` with header metadata (`結構定位`, `底層繼承映射`), **De-Plotified API Titles + C-M-I body structure**, and a `## 跨盒連結指標 (Cross-Cluster Hooks)` footer.
          - Also, update SKILL.md to include the new card file in various places that mention concrete books/works (e.g. `Step 1 Stage 2`).
2.  **Sync Master Index (`references/index.md`)**:
      - Update the overview table and append the new `[Node-ID]` single-line titles to the compact routing directory in `references/index.md`.
3.  **Update Network Synthesis (`references/network_synthesis.md`) (Optional)**:
      - If the discussion produced a major cross-book isomorphism or dialectic resolution, append it to `references/network_synthesis.md`.
4.  **Commit via `system:skill-updater`**:
      - Keep single-turn file writes under \~18,000 characters per turn to avoid output token truncation, then call `skills:update_skill(name="zettelkasten-book-analyzer", skill_dir="zettelkasten-book-analyzer")`.
