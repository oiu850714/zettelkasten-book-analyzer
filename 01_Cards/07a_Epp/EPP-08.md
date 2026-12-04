---
id: EPP-08
title: "二元關係：等價關係、等價類與集合分割 (Equivalence Relations, Equivalence Classes & Partitions)"
aliases:
  - "[EPP-08]"
  - "二元關係：等價關係、等價類與集合分割"
  - "Equivalence Relations, Equivalence Classes & Partitions"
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

# EPP-08 二元關係：等價關係、等價類與集合分割 (Equivalence Relations, Equivalence Classes & Partitions)

- 定義在集合 $A$ 上的二元關係 $R \subseteq A \times A$，若同時滿足三大性質：(1) **自反性 (Reflexivity: $\forall x, xRx$)**；(2) **對稱性 (Symmetry: $\forall x,y, xRy \to yRx$)**；(3) **傳遞性 (Transitivity: $\forall x,y,z, (xRy \land yRz) \to xRz$)**，則稱為**等價關係 (Equivalence Relation)**。
- **基本定理**：任何等價關係都會將原集合 $A$ 唯一且無縫地切割為一組互不相交（Mutually Disjoint）且聯集為 $A$ 的非空子集——稱為**等價類 (Equivalence Classes $[a]$)**，構成 $A$ 的一個**分割 (Partition)**。這是數學與人類思維進行「抽象化 (Abstraction / Quotient Set $A/R$)」的本質：當我們定義一個等價關係（例如模 $n$ 同餘、向量空間同構、或官僚分類學），我們就是選擇「忽略等價類內部的個體差異，將整個等價類壓縮視為單一抽象實體」。
