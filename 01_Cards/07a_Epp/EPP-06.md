---
id: EPP-06
title: "數學歸納法、強歸納法與良序原則的邏輯三合一 (Mathematical Induction, Strong Induction & Well-Ordering Principle)"
aliases:
  - "[EPP-06]"
  - "數學歸納法、強歸納法與良序原則的邏輯三合一"
  - "Mathematical Induction, Strong Induction & Well-Ordering Principle"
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

# EPP-06 數學歸納法、強歸納法與良序原則的邏輯三合一 (Mathematical Induction, Strong Induction & Well-Ordering Principle)

- 跨越「有限步驗證」與「可數無窮 ($\aleph_0$) 全稱保證」的唯一橋樑。**標準歸納法**包含兩步：(1) **基礎步 (Basis Step)**：驗證初始狀態 $P(a)$ 為真；(2) **歸納步 (Inductive Step)**：證明對於任意整數 $k \ge a$，若歸納假設 (Inductive Hypothesis) $P(k)$ 為真，則必能推導出 $P(k+1)$ 為真。
- **強數學歸納法 (Strong Induction)**：在歸納步中，假設從基態 $P(a)$ 到 $P(k)$ 的**所有前驅狀態**皆為真，藉此推導 $P(k+1)$ 為真（適用於遞迴依賴前多項、或樹狀結構拆解如算術基本定理證明）。
- **等價性定理**：標準數學歸納法、強數學歸納法與**「整數良序原則 (Well-Ordering Principle for Integers：任何非空的、有下界的整數子集必然包含一個最小元素 Least Element)」**三者在公理邏輯上完全等價。
