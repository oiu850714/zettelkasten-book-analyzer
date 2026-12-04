---
id: EPP-03
title: "嚴密證明的展開步驟：通用實例化與直接證明 (Universal Instantiation, Method of Direct Proof & Generic Particular)"
aliases:
  - "[EPP-03]"
  - "嚴密證明的展開步驟：通用實例化與直接證明"
  - "Universal Instantiation, Method of Direct Proof & Generic Particular"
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
related:
  - "[[ADLER-08]]"
---

# EPP-03 嚴密證明的展開步驟：通用實例化與直接證明 (Universal Instantiation, Method of Direct Proof & Generic Particular)

- 證明全稱條件命題 $\forall x \in D, P(x) \to Q(x)$ 的標準形式化步驟：
  1. **選取通用特殊元素 (Selecting a Generic Particular)**：「設 $x$ 為定義域 $D$ 中任意但固定的一個元素（Suppose $x$ is a particular but arbitrarily chosen element of $D$）」，並假設前提 $P(x)$ 成立。
  2. **定義展開與演繹推導 (Unpacking Definitions & Deductive Chain)**：嚴格將前提中的專有名詞（如偶數、有理數、可微、線性獨立）替換為其精確的代數或集合定義（呼應 [[ADLER-08]] Coming to Terms），一步步透過 Modus Ponens 與等式代換推導出 $Q(x)$ 的定義形式。
  3. **全稱推廣 (Universal Generalization)**：由於對 $x$ 除了屬於 $D$ 且滿足 $P(x)$ 外沒有做任何額外特殊假設，故結論對所有 $x \in D$ 皆成立。
