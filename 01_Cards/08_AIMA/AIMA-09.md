---
id: AIMA-09
title: "啟發式函數的生成機制：問題鬆弛、偏序支配格與有效分支因子 (Chapter 3.6: Generating Admissible Heuristics via Problem Relaxation, Dominance Poset & Effective Branching Factor)"
aliases:
  - "[AIMA-09]"
  - "啟發式函數的生成機制：問題鬆弛、偏序支配格與有效分支因子"
  - "Chapter 3.6: Generating Admissible Heuristics via Problem Relaxation, Dominance Poset & Effective Branching Factor"
cluster: 08_AIMA
moc: "[[MOC_08_AIMA]]"
source: "Russell & Norvig《AIMA》"
layer: base
usage_policy: high_level_only
tags:
  - ai
  - computer-science
  - rational-agents
  - aima
related:
  - "[[EPP-09]]"
  - "[[EPP-08]]"
---

# AIMA-09 啟發式函數的生成機制：問題鬆弛、偏序支配格與有效分支因子 (Chapter 3.6: Generating Admissible Heuristics via Problem Relaxation, Dominance Poset & Effective Branching Factor)

- **啟發式比較與支配關係（連結 [[EPP-09]] 偏序集與格 Lattice）**：設 $h_1, h_2$ 皆為可採納的啟發式函數（即 $h_1(n) \le h^*(n)$ 且 $h_2(n) \le h^*(n)$）。若對所有節點 $n$ 皆有 **$h_2(n) \ge h_1(n)$**，則稱 **$h_2$ 支配 (Dominates) $h_1$**。因為 $h_2(n)$ 更接近真實成本 $h^*(n)$，使得 $f_2(n) = g(n) + h_2(n) \ge f_1(n)$，能讓更多節點提早突破 $C^*$ 門檻而被剪枝，因此**使用 $h_2$ 的 $A^*$ 擴展的節點數必然少於或等於使用 $h_1$ 的 $A^*$**！衡量啟發式威力的工程指標是**有效分支因子 (Effective Branching Factor $b^*$)**：若 $A^*$ 在深度 $d$ 找到解共擴展了 $N$ 個節點，滿足 $N+1 = 1 + b^* + (b^*)^2 + \dots + (b^*)^d$，越優秀的啟發式能讓 $b^*$ 越逼近完美的 $1$。
- **如果兩個啟發式 $h_a, h_b$ 互不支配（不可比較 Incomparable，[[EPP-09]]）怎麼辦？** 我們不需要二選一，直接定義複合啟發式：
  $$h(n) = \max(h_1(n), h_2(n), \dots, h_m(n))$$
  可以嚴格證明：只要每個 $h_i$ 都是可採納且一致的，取最大值後的 $h(n)$ **依然100% 保持可採納與一致性，且同時支配所有的 $h_i$**！
- **那麼，人類與電腦到底是從哪裡「無中生有」發明出保證可採納且一致的啟發式函數 $h(n)$ 的？答案是：「問題鬆弛法 (Problem Relaxation — 拿掉規則限制)」！**
  - 一個問題的規則通常由形式邏輯條件定義（例如八數位拼圖 8-Puzzle 的移動規則：「方塊 A 可以從格子 X 移到格子 Y，若且唯若 (1) X 與 Y 相鄰，且 (2) 格子 Y 目前是空的」）。
  - 當我們故意**刪掉其中一條或幾條限制條件**，就得到了一個**鬆弛問題 (Relaxed Problem)**：
    - 若刪掉條件 (1) 與 (2)（方塊可以直接飛到目標位置）：得到 $h_1 =$ **錯位方塊數 (Misplaced Tiles)**；
    - 若只刪掉條件 (2)（方塊可以疊在其他方塊上面走相鄰格）：得到 $h_2 =$ **曼哈頓距離總和 (Manhattan Distance)**，且顯然 $h_2 \ge h_1$。
  - **為何鬆弛問題的真實最佳解，必然是原問題的「可採納且一致」的啟發式下界？** 從圖論（[[EPP-08]] / [[EPP-09]]）來看，拿掉限制條件意味著在原問題的狀態空間圖上**「只增加新的捷徑邊 (Adding Edges)，而不刪除任何原有的邊」**（即鬆弛問題的狀態圖是原問題狀態圖的**超圖 Supergraph**）。既然原問題中每一條合法的路徑在鬆弛圖裡也都合法，而且鬆弛圖還多了額外的穿牆捷徑，那麼在更大集合中取最小值的鬆弛最佳成本，在數學上就必然小於等於原問題的真實最佳成本（$h_{\text{relaxed}}(n) \le h^*(n)$），且天然滿足三角不等式！這也是現代 AI 自動規劃（Automated Planning）、分支定界法（Branch and Bound，將整數規劃 Integer Programming 鬆弛為連續線性規劃 Linear Programming 求下界）與資料庫查詢最佳化的統一數學引擎。
