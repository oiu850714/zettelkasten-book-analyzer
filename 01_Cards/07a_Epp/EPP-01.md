---
id: EPP-01
title: "命題邏輯、充分/必要條件與逆否等價 (Propositional Logic, Sufficiency/Necessity & Contrapositive Equivalence)"
aliases:
  - "[EPP-01]"
  - "命題邏輯、充分/必要條件與逆否等價"
  - "Propositional Logic, Sufficiency/Necessity & Contrapositive Equivalence"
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

# EPP-01 命題邏輯、充分/必要條件與逆否等價 (Propositional Logic, Sufficiency/Necessity & Contrapositive Equivalence)

- 對於條件命題 $P \to Q$（若 $P$ 則 $Q$），$P$ 是 $Q$ 的**充分條件 (Sufficient Condition)**，$Q$ 是 $P$ 的**必要條件 (Necessary Condition)**；該命題為假的唯一情況是「前提 $P$ 為真，但結論 $Q$ 為假（$T \to F \equiv F$）」，若前提 $P$ 為假，則命題恆為真（Vacuously True）。
- **邏輯等價核心定理**：原命題 $P \to Q$ 與其**逆否命題 (Contrapositive, $\neg Q \to \neg P$)** 在真值表上絕對等價；但與其**逆命題 (Converse, $Q \to P$)** 及**否命題 (Inverse, $\neg P \to \neg Q$)** 絕不等價。這是審視一切哲學與科學論證時，揪出「肯定後件謬誤 (Converse Error: $P \to Q, Q \therefore P$)」與「否定前件謬誤 (Inverse Error: $P \to Q, \neg P \therefore \neg Q$)」的邏輯解剖刀。
