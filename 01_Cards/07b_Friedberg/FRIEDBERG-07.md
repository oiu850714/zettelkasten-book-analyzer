---
id: FRIEDBERG-07
title: "特徵值、特徵向量與對角化解耦 (Eigenvalues, Eigenvectors, Invariant Subspaces & Diagonalization)"
aliases:
  - "[FRIEDBERG-07]"
  - "特徵值、特徵向量與對角化解耦"
  - "Eigenvalues, Eigenvectors, Invariant Subspaces & Diagonalization"
cluster: 07b_Friedberg
moc: "[[MOC_07b_Friedberg]]"
source: "Friedberg et al.《Linear Algebra》"
section: "第二部分：輕量引用與禁用節點存檔 (`[FRIEDBERG-07]` ~ `[FRIEDBERG-14]`)"
layer: base
usage_policy: light_only
tags:
  - mathematics
  - linear-algebra
  - friedberg
---

# FRIEDBERG-07 特徵值、特徵向量與對角化解耦 (Eigenvalues, Eigenvectors, Invariant Subspaces & Diagonalization)

- 面對一個高維度、各變數彼此高度耦合糾纏的複雜線性系統 $T: V \to V$，我們能否找到一組特殊的基底 $\beta = \{v_1, \dots, v_n\}$，使得算子 $T$ 在這組基底下的作用退化為最簡單的「各維度獨立純量縮放（$T(v_i) = \lambda_i v_i$，互不干擾）」？這組特殊方向就是**特徵向量 (Eigenvectors / 系統的自然共振模態 Normal Modes)**，對應的縮放倍率 $\lambda_i$ 就是**特徵值 (Eigenvalues)**，滿足 $\det(A - \lambda I) = 0$。
- **可對角化判準 (Diagonalizability Criterion)**：算子 $T$ 可對角化（即存在特徵向量構成的基底，使表示矩陣化為對角矩陣 $D = Q^{-1}AQ$）的充要條件是：(1) 特徵多項式在體 $F$ 上完全分解為一次因式乘積；且 (2) 每個相異特徵值 $\lambda_i$ 的**幾何重數 (Geometric Multiplicity, 特徵空間 $\dim(E_{\lambda_i}) = \text{nullity}(T - \lambda_i I)$)** 嚴格等於其**代數重數 (Algebraic Multiplicity, 特徵多項式中 $(\lambda_i - t)$ 的次方數 $m_i$)**，此時全空間分解為特徵子空間的直和 $V = E_{\lambda_1} \oplus E_{\lambda_2} \oplus \dots \oplus E_{\lambda_k}$。
- **解耦威力**：一旦完成對角化（或對不可對角化矩陣退而求其次化為 **Jordan Canonical Form 約旦標準型**），計算矩陣的 $k$ 次方 $A^k = Q D^k Q^{-1}$ 或求解常微分方程組 $\mathbf{x}'(t) = A\mathbf{x}(t)$ 瞬間從 $n$ 個變數糾纏的網狀難題，解耦（Decouple）為 $n$ 個完全獨立的一元指數成長/衰減方程式（並由凱萊—漢密爾頓定理 Cayley-Hamilton Theorem 保證任何算子必滿足自身的特徵方程 $f(T) = T_0$）。
