---
id: FRIEDBERG-01
title: "向量空間公理化與子空間封閉性 (Axiomatic Vector Spaces over a Field $F$ & Subspaces)"
aliases:
  - "[FRIEDBERG-01]"
  - "向量空間公理化與子空間封閉性"
  - "Axiomatic Vector Spaces over a Field $F$ & Subspaces"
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

# FRIEDBERG-01 向量空間公理化與子空間封閉性 (Axiomatic Vector Spaces over a Field $F$ & Subspaces)

- 徹底擺脫國中高中「向量就是帶箭頭的幾何線段或 $\mathbb{R}^n$ 座標數組」的狹隘直覺。任何集合 $V$，只要定義在一個體（Field $F$，如實數 $\mathbb{R}$、複數 $\mathbb{C}$ 或有限體 $\mathbb{Z}_p$）上，配備滿足 8 條公理的「向量加法」與「純量乘法」，就是一個**向量空間 (Vector Space)**——因此，$n$ 次以下多項式空間 $P_n(F)$、區間上的連續函數空間 $C([a,b])$、微積分中的可微函數空間、齊次線性微分方程的解空間、甚至無窮序列空間，在代數結構上全都是「向量」！
- **子空間 (Subspace $W \subseteq V$)**：不需重驗 8 條公理，只需滿足三條充要條件：(1) 包含零向量 $\mathbf{0} \in W$；(2) 對向量加法封閉；(3) 對純量乘法封閉（合稱**線性組合封閉性 Closure under Linear Combinations**）。此外，當空間可拆解為兩個子空間的**直和 (Direct Sum, $V = W_1 \oplus W_2$，即 $V = W_1 + W_2$ 且 $W_1 \cap W_2 = \{\mathbf{0}\}$)** 時，空間中的任何元素都能被唯一地分解為兩個完全正交/獨立的子系統分量之和。
