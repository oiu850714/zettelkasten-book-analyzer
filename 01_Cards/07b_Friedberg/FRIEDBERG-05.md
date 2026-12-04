---
id: FRIEDBERG-05
title: "向量空間的結構同構 (Isomorphism of Vector Spaces, $V \\cong W$)"
aliases:
  - "[FRIEDBERG-05]"
  - "向量空間的結構同構"
  - "Isomorphism of Vector Spaces, $V \\cong W$"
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

# FRIEDBERG-05 向量空間的結構同構 (Isomorphism of Vector Spaces, $V \cong W$)

- 若兩個向量空間 $V$ 與 $W$ 之間存在一個**可逆的線性變換（即同時為單射與滿射的線性雙射 Bijective Linear Transformation $T: V \to W$）**，則稱 $V$ 與 $W$ **同構 (Isomorphic, 記為 $V \cong W$)**。
- **基本定理**：定義在同一個體 $F$ 上的兩個有限維向量空間 $V$ 與 $W$ 同構（$V \cong W$）的充要條件是它們的**維度相等（$\dim(V) = \dim(W)$）**！因此，任何一個 $n$ 維抽象向量空間 $V$（無論裡面的元素長得像多項式、矩陣還是函數），透過座標映射 $\phi_\beta: V \to F^n$ ($v \mapsto [v]_\beta$)，都與標準座標空間 $F^n$ 完美同構；同樣地，從 $V$ 到 $W$ 的所有線性變換構成的空間 $\mathcal{L}(V, W)$，透過固定有序基底 $\beta, \gamma$，也與 $m \times n$ 矩陣空間 $M_{m \times n}(F)$ 完美同構（且複合函數 $\leftrightarrow$ 矩陣乘法：$[UT]_\beta^\gamma = [U]_\alpha^\gamma [T]_\beta^\alpha$）。
- **哲學與方法論意義**：這正是「同構 (Isomorphism)」這個詞在數學上的嚴格定義——兩個表面材質完全不同的系統，因為底層的生成維度與運算關係一一對應，我們可以把左邊抽象難解的問題，無損翻譯到右邊熟悉的座標矩陣空間去計算，算完再翻譯回來。
