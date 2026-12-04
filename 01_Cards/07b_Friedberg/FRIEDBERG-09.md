---
id: FRIEDBERG-09
title: "對偶空間與里斯表示定理 (Dual Spaces $V^*$ & The Riesz Representation Theorem)"
aliases:
  - "[FRIEDBERG-09]"
  - "對偶空間與里斯表示定理"
  - "Dual Spaces $V^*$ & The Riesz Representation Theorem"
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

# FRIEDBERG-09 對偶空間與里斯表示定理 (Dual Spaces $V^*$ & The Riesz Representation Theorem)

- **對偶空間 (Dual Space $V^* = \mathcal{L}(V, F)$)**：由定義在 $V$ 上的所有**線性泛函 (Linear Functionals $f: V \to F$，即將向量映射為單一純量的測量尺規)** 所構成的向量空間。若 $\dim(V) = n$，透過構造對偶基底 $\beta^* = \{f_1, \dots, f_n\}$ 滿足 $f_i(v_j) = \delta_{ij}$，可證 $\dim(V^*) = \dim(V)$，且有限維空間與其**雙對偶空間 (Double Dual $V^{**}$)** 存在一個不依賴任何基底選擇的**自然同構 (Natural/Canonical Isomorphism $x \mapsto \hat{x}$，其中 $\hat{x}(f) = f(x)$，即把「用尺 $f$ 量向量 $x$」翻轉為「用向量 $x$ 去評估尺 $f$」)**。
- **里斯表示定理 (Riesz Representation Theorem — 第 6.4 節核心橋樑)**：在有限維內積空間 $V$（以及泛函分析中的無限維希爾伯特空間 Hilbert Space）中，對偶空間 $V^*$ 裡的**每一個抽象線性測量泛函 $g: V \to F$，都唯一地對應於原空間 $V$ 內部的一個具體向量 $y \in V$**，使得對所有 $x \in V$，測量值就等於與 $y$ 做內積：
  $$g(x) = \langle x, y \rangle$$
- **深層意義**：這就是物理學中狄拉克符號（Dirac Bra-Ket Notation：Ket $|x\rangle \in V$ 與 Bra $\langle y| \in V^*$）的嚴格數學地基，也是現代機器學習中核方法（Kernel Methods）與後面伴隨算子存在性的唯一根基。
