---
id: FRIEDBERG-03
title: "線性變換、零空間（核）與值域 (Linear Transformations, Null Space / Kernel & Range / Image)"
aliases:
  - "[FRIEDBERG-03]"
  - "線性變換、零空間（核）與值域"
  - "Linear Transformations, Null Space / Kernel & Range / Image"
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

# FRIEDBERG-03 線性變換、零空間（核）與值域 (Linear Transformations, Null Space / Kernel & Range / Image)

- 向量空間之間的映射 $T: V \to W$，若能完美保持線性結構（$T(cx + y) = cT(x) + T(y)$，即「先組合再映射」等於「先映射再組合」，物理學中的**疊加原理 Superposition Principle**），則稱為**線性變換 (Linear Transformation)**。
- **零空間 / 核 (Null Space / Kernel, $N(T) = \{x \in V \mid T(x) = \mathbf{0}_W\}$)**：所有在經過變換 $T$ 後「被徹底抹除、壓扁成零向量」的輸入向量集合（它是 $V$ 的子空間）。**關鍵定理**：線性變換 $T$ 是**單射 (One-to-One / 無資訊碰撞失真)** 的充要條件是**「零空間只有零向量 ($N(T) = \{\mathbf{0}\}$)」**！（因為 $T(x) = T(y) \iff T(x-y) = \mathbf{0} \iff x-y \in N(T)$）。
- **值域 / 像 (Range / Image, $R(T) = \{T(x) \mid x \in V\}$)**：$T$ 在目標空間 $W$ 中真正能夠觸及、展開的所有輸出狀態集合（它是 $W$ 的子空間，且若 $\beta$ 生成 $V$，則 $T(\beta)$ 必生成 $R(T)$）。
