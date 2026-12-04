---
id: EPP-10
title: "函數映射、鴿籠原理與無限的階層：康托爾對角線論證 (Mappings, Pigeonhole Principle, Cardinality & Cantor's Diagonalization)"
aliases:
  - "[EPP-10]"
  - "函數映射、鴿籠原理與無限的階層：康托爾對角線論證"
  - "Mappings, Pigeonhole Principle, Cardinality & Cantor's Diagonalization"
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

# EPP-10 函數映射、鴿籠原理與無限的階層：康托爾對角線論證 (Mappings, Pigeonhole Principle, Cardinality & Cantor's Diagonalization)

- **函數結構性質**：**單射 (Injective / One-to-One: $f(x_1)=f(x_2) \to x_1=x_2$，無資訊碰撞與壓縮)**；**滿射 (Surjective / Onto: $\forall y \in Y \exists x \in X, f(x)=y$，完全覆蓋目標空間)**；**雙射 (Bijective = Injective + Surjective，存在唯一反函數 $f^{-1}$，兩集合元素一一對應)**。
- **基數與無限階層 (Cardinality & Transfinite Numbers)**：兩個集合（無論有限或無限）具有相同基數（大小相等）的充要條件是它們之間存在一個雙射。整數集 $\mathbb{Z}$ 與有理數集 $\mathbb{Q}$ 雖然看似比正整數 $\mathbb{Z}^+$ 多得多，但都能透過雙射排成一列，故皆為**可數無限 (Countably Infinite, 基數為 $\aleph_0$)**。
- **康托爾對角線論證 (Cantor's Diagonalization Argument)**：利用反證法證明 $(0,1)$ 區間的實數集 $\mathbb{R}$（或自然數的冪集 $\mathcal{P}(\mathbb{N})$）是**不可數無限 (Uncountable)**——假設存在一個可數清單列出了所有實數 $r_1, r_2, r_3, \dots$，我們只需構造一個新實數 $d$，使其小數點後第 $n$ 位數字 $d_{nn}$ 刻意設定為與第 $n$ 個實數 $r_n$ 的第 $n$ 位數字不同（$d_{nn} \neq r_{nn}$）。如此構造出的 $d$ 在第 $n$ 位上必然與清單中的每一個 $r_n$ 都不同，故 $d$ 不在清單中，導出矛盾！康托爾定理更進一步證明：對於任何集合 $A$，其冪集的基數嚴格大於原集合（$|\mathcal{P}(A)| > |A|$），因此「無限之上還有無窮多個更大階層的無限（$\aleph_0 < 2^{\aleph_0} < 2^{2^{\aleph_0}} \dots$）」。
