---
id: FRIEDBERG-10
title: "伴隨算子與基本子空間正交對偶定律 (The Adjoint Operator $T^*$ & Fundamental Subspace Duality)"
aliases:
  - "[FRIEDBERG-10]"
  - "伴隨算子與基本子空間正交對偶定律"
  - "The Adjoint Operator $T^*$ & Fundamental Subspace Duality"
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
  - "[[FRIEDBERG-09]]"
---

# FRIEDBERG-10 伴隨算子與基本子空間正交對偶定律 (The Adjoint Operator $T^*$ & Fundamental Subspace Duality)

- 利用里斯表示定理（[[FRIEDBERG-09]]），對於有限維內積空間上的任意線性算子 $T: V \to V$，必然存在**唯一**的一個算子 $T^*: V \to V$，使得對所有 $x, y \in V$ 都滿足內積左右移項恆等式：
  $$\langle T(x), y \rangle = \langle x, T^*(y) \rangle$$
  這個 $T^*$ 就稱為 $T$ 的**伴隨算子 (Adjoint Operator)**。在任意一組**標準正交基底 (Orthonormal Basis)** 下，$T^*$ 的表示矩陣恰好就是原矩陣 $A = [T]_\beta$ 的**共軛轉置矩陣 (Conjugate Transpose / Hermitian Adjoint $A^* = \overline{A}^T$，實數下即轉置 $A^T$)**（注意：若基底不是標準正交基底，$[T^*]_\beta$ 絕不等於 $[T]_\beta^*$！這正是 Friedberg 強調先用無座標內積定義 $T^*$、再推導矩陣表示的威力）。
- **四大基本子空間的正交對偶關係 (Orthogonality of Fundamental Subspaces)**：伴隨算子直接揭示了線性方程組與算子結構最優美的幾何對稱性——
  $$R(T)^\perp = N(T^*) \quad \text{且} \quad N(T)^\perp = R(T^*)$$
  （即：原算子值域的正交補空間，恰好就是伴隨算子的零空間！這直接給出了非齊次方程 $T(x) = b$ 有解的充要條件——**弗雷德霍姆擇一定理 Fredholm Alternative**：$b \in R(T) \iff b$ 與 $N(T^*)$ 中的所有向量正交）。
