---
id: AIMA-07
title: "盲目搜尋的時空極限與迭代加深搜尋的工程智慧 (Chapter 3.4: Uninformed Search Trade-offs, Memory Bottleneck & Iterative Deepening Search)"
aliases:
  - "[AIMA-07]"
  - "盲目搜尋的時空極限與迭代加深搜尋的工程智慧"
  - "Chapter 3.4: Uninformed Search Trade-offs, Memory Bottleneck & Iterative Deepening Search"
cluster: 08_AIMA
moc: "[[MOC_08_AIMA]]"
source: "Russell & Norvig《AIMA》"
layer: base
usage_policy: active
tags:
  - ai
  - computer-science
  - rational-agents
  - aima
---

# AIMA-07 盲目搜尋的時空極限與迭代加深搜尋的工程智慧 (Chapter 3.4: Uninformed Search Trade-offs, Memory Bottleneck & Iterative Deepening Search)

- 在沒有任何領域啟發知識（只知道規則與如何判斷是否到達終點）的情況下，評估任何搜尋策略皆依循四大嚴格指標：(1) **完備性 (Completeness：若有解，是否保證一定找得到？)**；(2) **最優性 (Optimality：是否保證找到路徑成本最低的解？)**；(3) **時間複雜度 (Time Complexity)**；(4) **空間／記憶體複雜度 (Space Complexity)**。
- **廣度優先 (BFS) 與一致成本搜尋 (UCS / Dijkstra) 的致命死穴不在時間，而在「記憶體爆炸」**：BFS（當每步成本相等時最優）與 UCS（按累積路徑成本 $g(n)$ 由小到大擴展，對任意正數步進成本 $c \ge \epsilon > 0$ 皆完備且最優）都必須把整個搜尋邊界與已探索節點保存在記憶體中，空間複雜度高達 **$O(b^d)$**。在現代硬體與人腦中，**記憶體耗盡（Out of Memory）永遠比時間耗盡先一步殺死搜尋過程**！
- **深度優先搜尋 (DFS) 的優勢與缺陷**：DFS 只保存當前單一探索路徑及其兄弟節點，空間複雜度是極為驚人的線性級別 **$O(bm)$**（$m$ 為最大深度）！但 DFS 既不具備最優性，且若遇上無窮深度分支就會永遠卡死（不完備）。
- **迭代加深深度優先搜尋 (Iterative Deepening Search, IDS)**——看似浪費、實則最優的工程結晶：結合 BFS 的「完備性與最優性」與 DFS 的「$O(bd)$ 極致省記憶體優勢」，方法很簡單：先做深度限制 $L=0$ 的 DFS，找不到就全部丟掉重頭做 $L=1$ 的 DFS，再重頭做 $L=2, 3, \dots, d$ 的 DFS！
- **反直覺的數學證明**：初學者常質疑：「每次都把前面算過的淺層節點全部重算一遍，不會超級浪費時間嗎？」**完全不會！** 因為在一棵分支因子為 $b$ 的指數成長樹中，**絕大多數的節點全部集中在最底層（第 $d$ 層有 $b^d$ 個節點）**！把前面所有層被重複生成的次數加總起來：
  $$N(\text{IDS}) = (d)b^1 + (d-1)b^2 + \dots + (1)b^d = O(b^d)$$
  當 $b=10, d=5$ 時，正常的 BFS 要生成 $111,110$ 個節點，而重算了五遍的 IDS 也只生成了 $123,450$ 個節點——**只多花了約 $11\%$ 的額外時間成本，卻將記憶體需求從指數級的 $O(b^d)$ 瞬間壓縮到線性級的 $O(bd)$！** 這是無資訊搜尋在面對巨大未知空間時的首選王牌策略。
