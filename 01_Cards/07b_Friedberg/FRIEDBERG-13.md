---
id: FRIEDBERG-13
title: "譜定理與算子正交投影拆解 (The Spectral Theorem: $T = \\sum \\lambda_i T_i$)"
aliases:
  - "[FRIEDBERG-13]"
  - "譜定理與算子正交投影拆解"
  - "The Spectral Theorem: $T = \\sum \\lambda_i T_i$"
cluster: 07b_Friedberg
moc: "[[MOC_07b_Friedberg]]"
source: "Friedberg et al.《Linear Algebra》"
section: "第二部分：輕量引用與禁用節點存檔 (`[FRIEDBERG-07]` ~ `[FRIEDBERG-14]`)"
layer: base
usage_policy: forbidden
tags:
  - mathematics
  - linear-algebra
  - friedberg
related:
  - "[[FRIEDBERG-08]]"
---

# FRIEDBERG-13 譜定理與算子正交投影拆解 (The Spectral Theorem: $T = \sum \lambda_i T_i$)

- 線性代數第 6 章的最高峰（Friedberg Section 6.6）：將可對角化、伴隨算子、正規/自伴算子與正交投影（[[FRIEDBERG-08]]）完美熔鑄為一體的**譜定理 (The Spectral Theorem)**。
- **定理內容**：設 $T$ 為複數內積空間上的正規算子（或實數內積空間上的自伴算子），$\lambda_1, \dots, \lambda_k$ 為其相異特徵值，$W_i = E_{\lambda_i}$ 為對應的特徵子空間，$T_i$ 為向子空間 $W_i$ 的**正交投影算子 (Orthogonal Projection onto $W_i$)**，則：
  1. **空間正交直和拆解**：$V = W_1 \oplus W_2 \oplus \dots \oplus W_k$（各特徵空間彼此正交）；
  2. **恆等算子解析 (Resolution of the Identity)**：$I = T_1 + T_2 + \dots + T_k$，且不同投影算子彼此正交湮滅（若 $i \neq j$ 則 $T_i T_j = T_0$，且 $T_i^2 = T_i = T_i^*$）；
  3. **譜分解公式 (Spectral Decomposition)**：
     $$T = \lambda_1 T_1 + \lambda_2 T_2 + \dots + \lambda_k T_k$$
- **深層威力**：這告訴我們，任何一個高度複雜的正規/自伴算子 $T$，其本質不過是**「先把輸入向量正交投影到各個彼此垂直的純粹特徵子空間 $W_i$ 上（$T_i$），再各自乘上該頻道的特徵值權重 $\lambda_i$ 後加總」**！甚至對於任意多項式或解析函數 $g$，可以直接得出 $g(T) = \sum_{i=1}^k g(\lambda_i) T_i$（例如直接算 $\sqrt{T}$ 或 $e^{itT}$）。
