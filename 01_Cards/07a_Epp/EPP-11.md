---
id: EPP-11
title: "羅素悖論與樸素集合論的崩潰 (Russell's Paradox & Crisis of Foundations)"
aliases:
  - "[EPP-11]"
  - "羅素悖論與樸素集合論的崩潰"
  - "Russell's Paradox & Crisis of Foundations"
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
---

# EPP-11 羅素悖論與樸素集合論的崩潰 (Russell's Paradox & Crisis of Foundations)

- 19 世紀末弗雷格（Frege）試圖將全部數學建立在「樸素集合論」的無限制概括公理（Unrestricted Comprehension Axiom：任何一個邏輯性質 $P(x)$ 都能定義一個集合 $\{x \mid P(x)\}$）之上。
- 1901 年羅素構造了一個致命的自指集合：**「令 $S$ 為所有不包含自己作為元素的集合所構成的集合」，即 $S = \{x \mid x \notin x\}$**。現在追問一個完全合法的二元問題：**「$S$ 是否屬於 $S$（$S \in S$）？」**
  - 若假設 $S \in S$ 為真，根據 $S$ 的定義，其元素必須滿足不屬於自己，故導出 $S \notin S$（矛盾！）；
  - 若假設 $S \notin S$ 為真，則 $S$ 恰好看起來符合成為 $S$ 元素的資格，故導出 $S \in S$（矛盾！）。
- 即 $S \in S \iff S \notin S$。這個與「說謊者悖論（這句話是假的）」同構的**自我指涉反律 (Self-Referential Antinomy)** 直接震碎了數學地基，迫使羅素提出**型別論 (Theory of Types)**，並促成現代**策梅洛—弗蘭克爾公理化集合論 (ZFC)**（改為先有既有集合 $A$，才能從中篩選子集 $\{x \in A \mid P(x)\}$，嚴格禁止自我吞噬的萬有集合）。
