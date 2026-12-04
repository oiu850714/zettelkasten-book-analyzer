---
id: AIMA-08
title: "$A^*$ 搜尋：被誤認為上古演算法、實則統攝全局的普適序列決策框架 (Chapter 3.5: $A^*$ Search, Admissibility, Consistency & Optimal Efficiency)"
aliases:
  - "[AIMA-08]"
  - "$A^*$ 搜尋：被誤認為上古演算法、實則統攝全局的普適序列決策框架"
  - "Chapter 3.5: $A^*$ Search, Admissibility, Consistency & Optimal Efficiency"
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
isomorphic_to:
  - "[[SYN-ISO-01]]"
related:
  - "[[EPP-06]]"
  - "[[EPP-04]]"
  - "[[EPP-07]]"
---

# AIMA-08 $A^*$ 搜尋：被誤認為上古演算法、實則統攝全局的普適序列決策框架 (Chapter 3.5: $A^*$ Search, Admissibility, Consistency & Optimal Efficiency)

- **核心評估函數**：為什麼 $A^*$（Hart, Nilsson, & Raphael, 1968）不是一個過時的玩具，而是所有理性決策的數學原型？因為它的評估函數完美結合了**「回顧過去的歷史真實代價」**與**「前瞻未來的預估啟發直覺」**：
  $$f(n) = g(n) + h(n)$$
  其中 $g(n)$ 是從起點走到當前節點 $n$ **已經確切付出的累積路徑成本（Past Cost）**，$h(n)$ 則是從節點 $n$ 走到最近目標狀態的**最小預估剩餘成本（Estimated Future Cost，即啟發式函數 Heuristic Function）**，因此 $f(n)$ 代表「強行經過節點 $n$ 的最佳解之預估總成本」。
- **兩大嚴密數學性質（決定樹搜尋與圖搜尋的最優性）**：
  1. **可採納性 (Admissibility — 樂觀不誇大原則)**：對所有節點 $n$，啟發式預估絕不高估真實的最小剩餘成本 $h^*(n)$，即 **$0 \le h(n) \le h^*(n)$**（例如在地理導航中，「兩點間的直線歐幾里得距離」永遠小於等於實際彎曲道路的行駛距離，因為直線距離是物理上的絕對下界）。**定理**：在**樹搜尋 ($A^*$ Tree Search)** 中，只要 $h(n)$ 是可採納的（Admissible），$A^*$ 就保證找到最優解！
  2. **一致性 / 單調性 (Consistency / Monotonicity — 三角不等式原則)**：對於每一個節點 $n$ 與經由行動 $a$ 產生的後繼節點 $n'$，預估剩餘成本的下降幅度絕不可能超過這一步實際付出的代價，即滿足**三角不等式 (Triangle Inequality)**：
     $$h(n) \le c(n, a, n') + h(n')$$
     移項後立刻得到：**沿著任何路徑往下走，總評估值 $f(n') = g(n') + h(n') = g(n) + c(n,a,n') + h(n') \ge g(n) + h(n) = f(n)$ 必然是「非遞減的 (Monotonically Non-decreasing)」！**（且利用數學歸納法 [[EPP-06]] 可輕鬆證明：任何滿足一致性的啟發式函數，必然自動滿足可採納性；反之不一定成立）。
- **$A^*$ 圖搜尋最優性的等高線構造證明（連結 [[EPP-04]] 反證法與 [[EPP-07]] 不變量）**：
  由於 $h(n)$ 一致使得 $f(n)$ 沿路徑單調非遞減，我們可以在整個狀態空間中畫出 **$f$-成本等高線 (Contours of $f$-cost)**。$A^*$ 圖搜尋會嚴格按照等高線由內向外擴張，因此：**每當 $A^*$ 從邊界（Frontier）中挑出一個節點 $n$ 進行擴展時，它必然已經找到了通往節點 $n$ 的最優路徑（絕不會發生日後才從別條路找到更便宜走法而需要回頭翻案的情況）！** 當第一個目標節點 $G$ 被挑出來擴展時（因 $h(G)=0$，故 $f(G)=g(G)=C^*$，其中 $C^*$ 為真實最優解成本），若假設存在另一個更好的解，其路徑上的節點 $f$ 值必然小於 $C^*$，根據優先佇列規則早就應該先被擴展了，導出矛盾（[[EPP-04]]）！
- **最優效率定理 (Optimal Efficiency of $A^*$) 與一個殘酷的雙刃劍事實**：
  - $A^*$ 必定會擴展所有滿足 $f(n) < C^*$ 的節點（稱為 Surely Expanded Nodes），且絕不會擴展任何滿足 $f(n) > C^*$ 的無望節點（直接剪枝 Pruned！）。
  - **定理**：在所有使用相同啟發式資訊 $h(n)$ 且保證能夠找到最優解的演算法中，**沒有任何一個演算法能夠比 $A^*$ 擴展更少數量的 $f(n) < C^*$ 節點**！因為如果不去點開某個 $f(n) < C^*$ 的節點看一眼，任何演算法都無法排除「那個節點後面剛好藏著一條直達終點的超級捷徑（真實成本真的只有 $f(n) < C^*$）」的可能性。換言之，為了換取「100% 保證最優解（不會錯過任何潛在捷徑）」，任何理性演算法都必須為此付出檢視所有 $f(n) < C^*$ 節點的最低探索稅。
