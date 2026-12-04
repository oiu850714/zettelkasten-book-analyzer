---
id: EPP-02
title: "量詞邏輯、De Morgan 否定律與多重限定詞順序 (Quantifiers, De Morgan's Laws & Nested Quantifier Order)"
aliases:
  - "[EPP-02]"
  - "量詞邏輯、De Morgan 否定律與多重限定詞順序"
  - "Quantifiers, De Morgan's Laws & Nested Quantifier Order"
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

# EPP-02 量詞邏輯、De Morgan 否定律與多重限定詞順序 (Quantifiers, De Morgan's Laws & Nested Quantifier Order)

- 對全稱命題 $\forall x \in D, P(x)$ 的否定，嚴格等價於存在命題 $\exists x \in D, \neg P(x)$；對存在命題 $\exists x \in D, P(x)$ 的否定，則等價於 $\forall x \in D, \neg P(x)$。這確立了卡爾·波普爾（Karl Popper）科學否證論（Falsificationism）的邏輯基底：千萬個正面案例無法直接證明全稱命題為真，但**只要構造出單一一個反例 (Counterexample)，就能百分之百推翻一個全稱宣稱**。
- **多重限定詞的不可交換性**：當全稱量詞與存在量詞交錯出現時，順序絕對不可任意對調——$\forall x \exists y, P(x,y)$（對每一個 $x$，都各自存在一個對應的 $y$）與 $\exists y \forall x, P(x,y)$（存在同一個萬能的 $y$，對所有的 $x$ 都同時成立）在邏輯強度上天差地遠（後者蘊涵前者，反之不成立）。
