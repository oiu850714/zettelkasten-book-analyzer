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

1. **Original Terminology Alignment (原文精確對照)**:
   - For all philosophy, social sciences, logic, and mathematics concepts, ALWAYS provide the standard English original alongside the Traditional Chinese translation (e.g., 價值不可通約性 Value Incommensurability, 偏序集 Partially Ordered Set (Poset), 全序集 Total Order, 不可判定性 Undecidability).
   - Use standard Taiwanese / academic terminology; strictly avoid localized Mainland translations that create confusion.
2. **Pure English for C++ and Modern Standards**:
   - For all C++ engineering concepts, use pure English terms (e.g., `RAII`, `value semantics`, `reference aliasing`, `class invariants`, `move semantics`, `undefined behavior (UB)`).
   - Use Modern C++ conventions (e.g., `noexcept` instead of legacy `nothrow`, concepts, smart pointers). Never translate C++ technical keywords into Chinese.
3. **Rigorous and Conservative Cross-Domain Isomorphisms (結構同構的高標準審查)**:
   - When drawing an analogy or structural isomorphism between distant domains (such as pure mathematics, CS, or C++ and ethics, law, or sociology), DO NOT use technical jargon as superficial poetry.
   - You MUST explicitly define the formal properties of both domains and detail the exact mapping mechanism (e.g., what elements constitute the set, what relation holds, and why the mapping preserves structural invariants). If the correspondence is only metaphorical or loose, state so conservatively or omit it.

## Core Workflow

### Step 1: Load the Atomic Knowledge Graph

Load `references/knowledge_nodes.md` via `skills:get_skill_resources` to inspect the user's current catalog, reading statuses, base/derived book hierarchy, and atomic concept nodes.

### Step 2: Gather External Context on the Target Book

Unless the user provides full text or explicitly requests no web lookups, use Google Search to obtain:
- Central thesis, structural outline, and key terms (Terms) defined by the author.
- Intellectual ancestry, historical interlocutors, and methodological foundations.
- Formal claims, empirical evidence, or mathematical/logical frameworks used.

### Step 3: Deconstruct and Cross-Link (The Zettelkasten Synthesis)

Organize the analysis into four rigorous layers:

1. **Structural Skeleton and Terminology Alignment (結構骨架與字義共識)**
   - Apply the analytical reading principles of *How to Read a Book*. State the primary problem the author addresses and the central thesis.
   - Define 3 to 5 core operational terms (Coming to Terms) with exact English originals.

2. **Base-Layer Reduction and Inheritance Mapping (底層溯源與繼承歸約)**
   - If the new book deals with applied fields (e.g., bioethics, market expansion, platform design), trace its claims down to their philosophical, computational, or mathematical base layer (e.g., tracing market boundaries down to Sandel's teleology in *Justice* or Rawlsian moral arbitrariness, or tracing coordination failures down to multi-agent game theory in *AIMA*).
   - Point out upstream theoretical lineages where applicable (e.g., Sandel's deeper critique of the unencumbered self in *Liberalism and the Limits of Justice*).

3. **Zettelkasten Network Synthesis (卡片盒脈絡連結)**
   Select the 3 to 6 sharpest atomic nodes from `references/knowledge_nodes.md` and classify links:
   - **Resonance and Isomorphism (共鳴與結構同構):** Where the same generative mechanism operates across disciplines. Must explicitly prove the correspondence of properties.
   - **Dialectic Tension and Collision (辯證張力與衝突):** Where the book's premises directly clash with established nodes (e.g., utilitarian optimization vs. Sandel's value incommensurability; closed-form solutions vs. AIMA combinatorial explosion).
   - **Cognitive Extension and Scaffolding (認知鷹架延伸):** How the book fills an open question or builds upon user foundations (such as Friedberg's *Linear Algebra* transformations, Epp's proof architectures, or Munger's mental models).

4. **Critical Audit and Candidate Atomic Nodes (邊界審查與候選原子節點)**
   - Audit the book's arguments using formal proof logic (Epp), incentive/bias analysis (Munger), and computational intractability (AIMA).
   - Extract 3 to 5 crisp, reusable candidate atomic nodes with defined connection hooks for potential inclusion in `references/knowledge_nodes.md`.

## Updating the Knowledge Base

When adding or updating reading progress:
1. Update `references/knowledge_nodes.md` maintaining the separation between Foundational Base Books, Derived/Applied Books, and Upstream/Future Pointers.
2. Commit changes using `system:skill-updater`.