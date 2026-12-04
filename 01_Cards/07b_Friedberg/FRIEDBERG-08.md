---
id: FRIEDBERG-08
title: "內積空間、標準正交基底與正交投影最佳近似 (Inner Product Spaces, Gram-Schmidt, Orthogonal Complement & Best Approximation)"
aliases:
  - "[FRIEDBERG-08]"
  - "內積空間、標準正交基底與正交投影最佳近似"
  - "Inner Product Spaces, Gram-Schmidt, Orthogonal Complement & Best Approximation"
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

# FRIEDBERG-08 內積空間、標準正交基底與正交投影最佳近似 (Inner Product Spaces, Gram-Schmidt, Orthogonal Complement & Best Approximation)

- 純粹的向量空間（第 1～5 章）只有「方向與線性組合」，沒有「長度（Length/Norm）」與「角度（Angle/Orthogonality）」的概念。當我們在空間上額外引入滿足共軛對稱、第一分量線性與正定性（$\langle x, x \rangle > 0$ for $x \neq \mathbf{0}$）的**內積函數 (Inner Product $\langle x, y \rangle$)**，代數空間就瞬間獲得了完整的歐幾里得幾何結構（誘導出範數 $\|x\| = \sqrt{\langle x, x \rangle}$ 與**柯西—施瓦茨不等式 Cauchy-Schwarz Inequality $|\langle x, y \rangle| \le \|x\|\|y\|$**）。
- **格拉姆—施密特正交化 (Gram-Schmidt Process)**：任何一組歪斜的線性獨立向量，都能透過逐步減去在既有方向上的投影分量，被系統性地鍛造為兩兩垂直且長度為 1 的**標準正交基底 (Orthonormal Basis $\beta = \{v_1, \dots, v_n\}, \langle v_i, v_j \rangle = \delta_{ij}$)**；在標準正交基底下，求座標係數不需要解聯立方程組，直接做內積即可（**傅立葉係數展開 $x = \sum_{i=1}^n \langle x, v_i \rangle v_i$**，從有限維向量一路統一到無限維傅立葉級數！）。
- **正交補空間與最佳近似定理 (Orthogonal Complement $V = W \oplus W^\perp$ & Best Approximation Theorem)**：若 $W$ 是內積空間 $V$ 的有限維子空間，當一個目標向量 $y \in V$ 落在子空間 $W$ 之外（代表現實數據帶有雜訊、或聯立方程組 $Ax=b$ 矛盾無解 Overdetermined System）時，$W$ 中距離 $y$ 誤差最小（使 $\|y - w\|$ 極小化）的唯一最佳近似解，正是 $y$ 在 $W$ 上的**正交投影 (Orthogonal Projection $w = \text{proj}_W(y)$，滿足殘差向量 $y - w \in W^\perp$ 與子空間 $W$ 完全垂直)**！這一個幾何定理，直接統一了統計學的**最小平方法線性迴歸 (Least Squares Regression: $A^TA\hat{x} = A^Tb$)**、訊號處理的濾波降噪，以及函數空間的傅立葉最佳逼近。
