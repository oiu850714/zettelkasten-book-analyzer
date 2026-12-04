---
id: EPP-09
title: "偏序關係 (Poset) vs. 全序關係 (Total Order)"
aliases:
  - "[EPP-09]"
  - "偏序關係 (Poset) vs. 全序關係"
  - "Total Order"
cluster: 07a_Epp
moc: "[[MOC_07a_Epp]]"
source: "Susanna S. Epp《Discrete Mathematics》"
layer: base
usage_policy: active
tags:
  - mathematics
  - discrete-math
  - formal-logic
  - epp
isomorphic_to:
  - "[[SYN-ISO-03]]"
---

# EPP-09 偏序關係 (Poset) vs. 全序關係 (Total Order)

- 若集合 $A$ 上的關係 $\preceq$ 滿足：(1) **自反性 (Reflexivity: $a \preceq a$)**；(2) **反對稱性 (Antisymmetry: 若 $a \preceq b$ 且 $b \preceq a$，則必有 $a = b$——禁止雙向循環)**；(3) **傳遞性 (Transitivity: 若 $a \preceq b$ 且 $b \preceq c$，則 $a \preceq c$)**，則 $(A, \preceq)$ 構成一個**偏序集 (Partially Ordered Set, Poset)**（如集合包含關係 $(\mathcal{P}(S), \subseteq)$、整數整除關係 $(\mathbb{Z}^+, \mid)$、專案任務依賴圖 DAG）。
- **偏序與全序的決定性差異**：在偏序集中，允許存在兩個元素 $a, b$ 既不滿足 $a \preceq b$ 也不滿足 $b \preceq a$，稱為**不可比較元素 (Incomparable Elements)**。若額外強加第 (4) 條公理**「全可比性 (Comparability / Totality: $\forall a,b \in A, a \preceq b \lor b \preceq a$)」**，偏序集才會退化為一條一維直線的**全序集 (Total Order / Linear Order)**。當我們要把一個無環偏序集排成單一執行序列時，稱為**拓撲排序 (Topological Sorting)**，但這是一種人為打破對稱性的降維投影。
