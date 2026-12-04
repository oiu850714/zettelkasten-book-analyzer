---
id: MOC_07a_Epp
title: "Susanna S. Epp《Discrete Mathematics》 — MOC"
cluster: 07a_Epp
layer: base
node_count: 12
tags:
  - moc
  - mathematics
  - discrete-math
  - formal-logic
  - epp
---

> 返回全局路由索引：[[Index]] ｜ 跨書同構總覽：[[SYN_Index]]

# 07A. 《Discrete Mathematics with Applications》(Susanna S. Epp) — [Foundational Base Layer | 形式邏輯與證明基石]

* **結構定位**：形式邏輯、嚴密演繹證明步驟、數學歸納法、集合論結構、自指悖論與不可判定性的**底層數學基石書**。
* **個人脈絡**：五年前逐頁讀完、親手寫完所有習題，並替作者找出超過 100 個勘誤。刪減數論與離散機率之繁瑣計算細節，聚焦於內化為 CS 與哲學思考骨幹的形式推論與系統邊界。
* **上游與未來延伸指標 (Future Pointer)**：Douglas Hofstadter《Gödel, Escher, Bach: An Eternal Golden Braid》(GEB) 與高階數理邏輯（深入探索形式系統的語法 vs. 語義、怪圈 Strange Loops、哥德爾配數與不完備定理）。
* **跨盒底層關聯**：作為全卡片盒的形式審計引擎，直接支撐 [[MOC_01_Sandel]] ([[EPP-09]] 偏序集不可比較元素對應價值不可通約性)、[[MOC_02_Harari]] ([[EPP-08]] 等價類商集對應官僚分類抽屜)、[[MOC_08_AIMA]] ([[EPP-04]] / [[EPP-07]] / [[EPP-09]] 支撐 $A^*$ 證明與啟發式偏序格)、[[MOC_10_Cpp]] ([[EPP-01]] / [[EPP-09]] 支撐 `UB` 爆炸原理與 `Happens-Before` 偏序集)。

---

## 原子節點目錄 (Atomic Cards)
- [[EPP-01]] 命題邏輯、充分/必要條件與逆否等價 (Propositional Logic, Sufficiency/Necessity & Contrapositive Equivalence)
- [[EPP-02]] 量詞邏輯、De Morgan 否定律與多重限定詞順序 (Quantifiers, De Morgan's Laws & Nested Quantifier Order)
- [[EPP-03]] 嚴密證明的展開步驟：通用實例化與直接證明 (Universal Instantiation, Method of Direct Proof & Generic Particular)
- [[EPP-04]] 間接證明與分情況窮盡法 (Proof by Contradiction / Reductio ad Absurdum, Contraposition & Division into Cases)
- [[EPP-05]] 存在性證明：構造性 vs. 非構造性證明 (Constructive vs. Non-Constructive Existence Proofs)
- [[EPP-06]] 數學歸納法、強歸納法與良序原則的邏輯三合一 (Mathematical Induction, Strong Induction & Well-Ordering Principle)
- [[EPP-07]] 迴圈不變量定理與演算法形式驗證 (Loop Invariant Theorem & Formal Verification)
- [[EPP-08]] 二元關係：等價關係、等價類與集合分割 (Equivalence Relations, Equivalence Classes & Partitions)
- [[EPP-09]] 偏序關係 (Poset) vs. 全序關係 (Total Order)
- [[EPP-10]] 函數映射、鴿籠原理與無限的階層：康托爾對角線論證 (Mappings, Pigeonhole Principle, Cardinality & Cantor's Diagonalization)
- [[EPP-11]] 羅素悖論與樸素集合論的崩潰 (Russell's Paradox & Crisis of Foundations)
- [[EPP-12]] 停機問題、不可判定性與形式系統的絕對極限 (The Halting Problem, Undecidability & Gödelian Limits)

## 跨盒連結指標 (Cross-Cluster Hooks)
* **偏序集 ([[EPP-09]]) 的跨學科同構樞紐**：
  1. 在政治哲學中，對應 [[MOC_01_Sandel]] **[[SANDEL-J01]] / [[SANDEL-M02]] 價值不可通約性 (Value Incommensurability)**（多元道德價值構成偏序集，功利主義強行壓為全序集）。
  2. 在系統工程與歷史網路中，對應 [[MOC_10_Cpp]] **[[CPP-09]] `Happens-Before` 記憶體偏序關係** 與 [[MOC_02_Harari]] **分散式共識成本**（詳見 [[SYN_Index]] [[SYN-ISO-03]]）。
  3. 在演算法搜尋中，對應 [[MOC_08_AIMA]] **[[AIMA-09]] 啟發式函數支配性偏序格 (Dominance Poset Lattice)**。
* **等價類商集 ([[EPP-08]]) 與官僚抽屜 / 問題鬆弛**：將個體差異壓縮為等價類 $A/R$，在社會學上對應 [[MOC_02_Harari]] **[[HARARI-N04]] 官僚抽屜邏輯 (Pigeonholing)**，在 AI 規劃上對應 [[MOC_08_AIMA]] **[[AIMA-06]] 狀態空間抽象化**。
