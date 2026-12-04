---
id: FRIEDBERG-02
title: "線性獨立、生成空間、基底與維度不變量 (Linear Independence, Span, Ordered Basis & Dimension)"
aliases:
  - "[FRIEDBERG-02]"
  - "線性獨立、生成空間、基底與維度不變量"
  - "Linear Independence, Span, Ordered Basis & Dimension"
cluster: 07b_Friedberg
moc: "[[MOC_07b_Friedberg]]"
source: "Friedberg et al.《Linear Algebra》"
section: "第一部分：核心自由調用節點 (`[FRIEDBERG-01]` ~ `[FRIEDBERG-06]`)"
layer: base
usage_policy: active
tags:
  - mathematics
  - linear-algebra
  - friedberg
---

# FRIEDBERG-02 線性獨立、生成空間、基底與維度不變量 (Linear Independence, Span, Ordered Basis & Dimension)

- **生成集 (Spanning Set, $\text{span}(S) = V$)**：代表系統的**「表達完備性 (Expressive Completeness)」**——空間中任何一個狀態都能由集合 $S$ 的有限線性組合表示出來（沒有死角）。
- **線性獨立 (Linear Independence, $\sum c_i v_i = \mathbf{0} \implies \forall i, c_i = 0$)**：代表系統的**「零冗餘性 / 正交獨立性 (Zero Redundancy)」**——集合中沒有任何一個元素可以被其他元素線性合成取代（因此若一個元素是零，或兩個元素成比例，必線性相依）。
- **基底 (Basis = Minimal Spanning Set = Maximal Linearly Independent Set)**：同時達成「表達完備（Span）」與「完全無冗餘（Linearly Independent）」的臨界完美集合！一旦給定一組**有序基底 (Ordered Basis $\beta = \{v_1, \dots, v_n\}$)**，空間中每個抽象向量 $v \in V$ 就擁有**唯一**的座標表徵 $[v]_\beta \in F^n$。
- **替換定理 (Replacement Theorem / Steinitz Exchange Lemma)**：若 $V$ 由 $n$ 個元素的集合 $G$ 生成，且 $L$ 是 $V$ 中含有 $m$ 個線性獨立向量的子集，則必有 $m \le n$，且可從 $G$ 中挑出 $n-m$ 個向量併入 $L$ 來生成整個 $V$。由此嚴格導出：**同一個有限維向量空間的所有基底，其元素個數必然絕對相等**——這個不隨基底選擇而改變的結構常數，即為空間的**維度 (Dimension, $\dim(V) = n$)**。
