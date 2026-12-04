---
id: FRIEDBERG-11
title: "正規算子與自伴算子 (Normal Operators $TT^*=T^*T$ & Self-Adjoint / Hermitian Operators $T=T^*$)"
aliases:
  - "[FRIEDBERG-11]"
  - "正規算子與自伴算子"
  - "Normal Operators $TT^*=T^*T$ & Self-Adjoint / Hermitian Operators $T=T^*$"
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
  - "[[FRIEDBERG-07]]"
---

# FRIEDBERG-11 正規算子與自伴算子 (Normal Operators $TT^*=T^*T$ & Self-Adjoint / Hermitian Operators $T=T^*$)

- 在一般向量空間中，判斷一個算子能否對角化（[[FRIEDBERG-07]]）非常麻煩；但在內積空間中，我們要求更高階的完美結構：**什麼樣的算子 $T: V \to V$，能夠擁有一組由特徵向量所構成的「標準正交基底 (Orthonormal Basis of Eigenvectors)」？**（即不僅能解耦，而且解耦後的各個特徵方向彼此完全垂直正交！）
- **舒爾定理 (Schur's Theorem)**：任何特徵多項式可完全分解的算子 $T$，都必存在一組標準正交基底，使其矩陣化為**上三角矩陣 (Upper Triangular Matrix)**（即 $A = UTU^*$）。
- **正規算子 (Normal Operators: $TT^* = T^*T$)**：當我們把舒爾定理的上三角矩陣套入「與自己的伴隨算子可交換（$TT^* = T^*T$）」的條件時，非對角線元素被迫全數歸零！由此導出**複數內積空間的終極定理**：在複數內積空間 $V$ 上，算子 $T$ 擁有特徵向量標準正交基底的充要條件是 **$T$ 為正規算子（$TT^* = T^*T$）**（此時屬於不同特徵值的特徵向量自動彼此正交，且 $\ker(T-\lambda I) = \ker(T^* - \bar{\lambda}I)$）。
- **自伴算子 (Self-Adjoint / Hermitian Operators: $T = T^*$，實數下即對稱矩陣 Symmetric Matrix $A = A^T$)**：正規算子中最核心的子類（在代數角色上對應複數中的「實數 $\bar{z} = z$」）。自伴算子具有兩大奇蹟性質：(1) 它的**所有特徵值必然百分之百是實數 ($\lambda \in \mathbb{R}$)**（因此量子力學中所有可觀測物理量 Observable 如能量、動量都必須由自伴算子表示）；(2) **實數內積空間定理**：在實數內積空間上，算子 $T$ 擁有特徵向量標準正交基底的充要條件是 **$T$ 為自伴算子（$T = T^*$，實對稱矩陣必可正交對角化 $A = QDQ^T$）**。
