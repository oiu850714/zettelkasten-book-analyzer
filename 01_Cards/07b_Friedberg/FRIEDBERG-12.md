---
id: FRIEDBERG-12
title: "酉算子與正交算子：剛體保距對稱變換 (Unitary & Orthogonal Operators: Rigid Isometries $T^*T = I$)"
aliases:
  - "[FRIEDBERG-12]"
  - "酉算子與正交算子：剛體保距對稱變換"
  - "Unitary & Orthogonal Operators: Rigid Isometries $T^*T = I$"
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
---

# FRIEDBERG-12 酉算子與正交算子：剛體保距對稱變換 (Unitary & Orthogonal Operators: Rigid Isometries $T^*T = I$)

- 如果自伴算子（$T = T^*$）對應複數中的「實數」，那麼滿足 **$\|T(x)\| = \|x\|$（保持所有向量長度與內積夾角絕對不變，$\langle T(x), T(y) \rangle = \langle x, y \rangle$）** 的算子，就對應複數平面上絕對值為 1 的「單位圓相位因子 $e^{i\theta}$（$\bar{z}z = 1$）」。
- 在實數空間稱為**正交算子 (Orthogonal Operator, $Q^TQ = I$)**，在複數空間稱為**酉算子 (Unitary Operator, $U^*U = UU^* = I \iff T^* = T^{-1}$)**。它們代表物理空間中的**剛體旋轉 (Rotation) 與鏡射 (Reflection)**——將一組標準正交基底無失真地映射到另一組標準正交基底，所有的特徵值絕對值皆為 1（$|\lambda| = 1$），且是量子計算（Quantum Logic Gates 皆為酉矩陣）與三維電腦圖學剛體運動的數學基石。
