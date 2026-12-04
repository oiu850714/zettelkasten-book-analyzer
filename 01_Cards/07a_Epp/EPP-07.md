---
id: EPP-07
title: "迴圈不變量定理與演算法形式驗證 (Loop Invariant Theorem & Formal Verification)"
aliases:
  - "[EPP-07]"
  - "迴圈不變量定理與演算法形式驗證"
  - "Loop Invariant Theorem & Formal Verification"
cluster: 07a_Epp
moc: "[[MOC_07a_Epp]]"
source: "Susanna S. Epp《Discrete Mathematics》"
layer: base
usage_policy: active
tags:
  - mathematics
  - discrete-math
  - formal-logic
  - epp
---

# EPP-07 迴圈不變量定理與演算法形式驗證 (Loop Invariant Theorem & Formal Verification)

- 數學歸納法在計算機科學與軟體工程中的直接化身（亦為形式驗證工具如 Lean 4 / Hoare Logic 的核心）。為了在數學上證明一個包含 `while (G)` 迴圈的演算法正確性，需定義一個謂詞 **迴圈不變量 (Loop Invariant) $I(n)$** 並證明四件事：
  1. **Basis Property (Pre-condition $\to I(0)$)**：進入迴圈第一次迭代前，$I(0)$ 為真。
  2. **Inductive Property (Maintenance)**：若在第 $k$ 次迭代開始前守衛條件 $G$ 與不變量 $I(k)$ 皆為真，則執行一次迴圈本體後，$I(k+1)$ 依然保持為真。
  3. **Eventual Falsity of Guard (Termination)**：透過定義一個嚴格遞減的非負整數度量（利用良序原則 Well-Ordering Principle），證明有限次迭代後守衛條件 $G$ 必然變為假而終止迴圈。
  4. **Correctness of Post-Condition**：當迴圈終止時，$\neg G \land I(N)$ 在邏輯上直接蘊涵演算法的目標後置條件（Post-Condition）。
