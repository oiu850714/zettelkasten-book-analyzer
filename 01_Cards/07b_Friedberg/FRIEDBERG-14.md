---
id: FRIEDBERG-14
title: "奇異值分解 (SVD)、偽逆矩陣與二次型極值 (Singular Value Decomposition, Moore-Penrose Pseudoinverse & Quadratic Forms)"
aliases:
  - "[FRIEDBERG-14]"
  - "奇異值分解 (SVD)、偽逆矩陣與二次型極值"
  - "Singular Value Decomposition, Moore-Penrose Pseudoinverse & Quadratic Forms"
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
  - "[[FRIEDBERG-13]]"
---

# FRIEDBERG-14 奇異值分解 (SVD)、偽逆矩陣與二次型極值 (Singular Value Decomposition, Moore-Penrose Pseudoinverse & Quadratic Forms)

- **為什麼需要 SVD？** 譜定理（[[FRIEDBERG-13]]）雖然完美，但它只能用在「同一個空間到自己的方陣算子 ($T: V \to V$)」且必須滿足「正規/自伴 ($TT^*=T^*T$)」。如果今天面對的是一個從 $n$ 維映射到 $m$ 維的**任意長方形線性變換 $T: V \to W$（任意 $m \times n$ 矩陣 $A$，既非方陣也不對稱）**，我們還能將它正交解耦嗎？
- **奇異值分解定理 (Singular Value Decomposition, SVD — Section 6.7)**：雖然 $T$ 本身不是自伴算子，但**複合算子 $T^*T: V \to V$ 永遠是一個半正定的自伴算子（Positive Semidefinite Self-Adjoint Operator：$\langle T^*T(x), x \rangle = \|T(x)\|^2 \ge 0$）**！因此我們可以對 $T^*T$ 套用譜定理，找出其特徵值 $\lambda_i \ge 0$，並定義其正平方根 $\sigma_i = \sqrt{\lambda_i} > 0$ 為 $T$ 的**奇異值 (Singular Values)**。由此嚴格證出：對於**宇宙中任何一個線性變換 $T: V \to W$（任意矩陣 $A = U\Sigma V^*$）**，都必定存在定義域 $V$ 的一組標準正交基底 $\{v_1, \dots, v_n\}$ 與目標空間 $W$ 的一組標準正交基底 $\{u_1, \dots, u_m\}$，使得 $T$ 的作用完全退化為一對一的垂直軸拉伸：
  $$T(v_i) = \sigma_i u_i \quad (1 \le i \le r = \text{rank}(T)), \qquad T(v_i) = \mathbf{0} \quad (i > r)$$
- **幾何與應用統攝**：SVD 證明了**「任何線性變換，在幾何上都只不過是：先在輸入空間做一次剛體旋轉 ($V^*$)，接著沿著座標軸做獨立縮放與維度增減 ($\Sigma$)，最後在輸出空間再做一次剛體旋轉 ($U$)」**！這直接導出了：(1) **低秩矩陣壓縮 (Eckart-Young Theorem / PCA 主成分分析)**：只保留前 $k$ 個最大奇異值 $\sum_{i=1}^k \sigma_i u_i v_i^*$，即可用最少參數抓住系統絕大部分的能量/變異數；(2) **摩爾—彭若斯偽逆矩陣 (Moore-Penrose Pseudoinverse $A^\dagger = V\Sigma^\dagger U^*$)**：即使矩陣不可逆（無解或無窮多解），$x = A^\dagger b$ 也能一步給出「誤差最小（最小平方解）且自身長度最短（Minimum-Norm）」的唯一最佳廣義解；(3) **二次型主軸定理 (Quadratic Forms $x^TAx$ & Principal Axis Theorem — Section 6.8)**：透過自伴算子正交對角化消去所有交叉項 $x_i x_j$，直接判別高維曲面的正定性（局部極小值 Convex Optimization Hessian 判準）與橢球/雙曲面幾何形狀。
