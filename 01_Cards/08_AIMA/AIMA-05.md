---
id: AIMA-05
title: "代理人內部心智架構的五層演化階層與三種狀態表徵粒度 (Chapter 2.4: Hierarchy of Agent Architectures & 3 Levels of State Representation)"
aliases:
  - "[AIMA-05]"
  - "代理人內部心智架構的五層演化階層與三種狀態表徵粒度"
  - "Chapter 2.4: Hierarchy of Agent Architectures & 3 Levels of State Representation"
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

# AIMA-05 代理人內部心智架構的五層演化階層與三種狀態表徵粒度 (Chapter 2.4: Hierarchy of Agent Architectures & 3 Levels of State Representation)

- **從低階反射到高階理性的五層心智架構**：
  1. **簡單反射代理人 (Simple Reflex Agents)**：沒有內部記憶，純靠「Condition-Action Rules（若感知到前車煞車燈亮 $\to$ 踩煞車）」反應。在部分可觀測環境中極易陷入無窮迴圈死胡同。
  2. **基於模型的反射代理人 (Model-Based Reflex Agents)**：為了應對部分可觀測環境，大腦內部開始維護一個**「內部狀態 (Internal State)」**，並具備兩套關鍵知識模型：**轉移模型 (Transition Model：世界本身如何隨時間演變，以及我的行動會對世界造成什麼改變)** 與 **感測器模型 (Sensor Model：世界的真實狀態會如何反映在我的感官訊號上)**。
  3. **基於目標的代理人 (Goal-Based Agents)**：光知道「現在世界長怎樣」還不夠，還必須引入明確的**「目標資訊 (Goal Information)」**，結合轉移模型去進行前瞻性的**「搜尋 (Search) 與規劃 (Planning)」**（思考：如果我現在做 A，未來能不能抵達目標狀態？）。這雖然比反射慢，但具備極高的彈性——只要更換目標設定，行為就會立刻隨之重組。
  4. **基於效用的代理人 (Utility-Based Agents)**：在真實世界中，「達成目標與否」往往不是非黑即白的二元問題（能到台北的路有好幾條，有的快但危險、有的慢但便宜），或者存在**多個彼此衝突的目標（安全 vs. 速度）**，且結果具有機率不確定性。因此必須引入一個將狀態映射為實數快樂程度的**效用函數 (Utility Function)**，讓代理人在不確定性下選擇能使**「期望效用 (Expected Utility)」**最大化的行動。
  5. **學習型代理人 (Learning Agents)**：可掛載於上述任何架構之上，由四個元件構成：負責執行的**執行元件 (Performance Element)**、根據外部績效標準給予獎懲評估的**評論元件 (Critic)**、負責修改內部模型以提升表現的**學習元件 (Learning Element)**，以及專門負責打破慣性、主動去嘗試未知新體驗的**問題產生器 (Problem Generator / Exploration)**。
- **三種狀態表徵的結構粒度（圖 2.16，決定全書後續章節的推論能力階層）**：
  1. **原子表徵 (Atomic Representation)**：每個狀態只是一個不可分割、沒有內部結構的黑盒子標籤（如城市名稱 `State_A`, `State_B`），演算法只知道「現在在 A 或 B」，不知道 A 裡面有什麼屬性（第 3～4 章搜尋演算法皆在此層運作）。
  2. **因子化表徵 (Factored Representation)**：將每個狀態拆解為一組固定維度的**屬性／變數向量 (Vector of Attribute-Value Pairs)**，例如 `[油量=半滿, GPS座標=(25.0, 121.5), 過路費=$50]`。兩個狀態現在可以「共享部分屬性」（支撐約束滿足問題 CSP、命題邏輯與機器學習特徵向量）。
  3. **結構化表徵 (Structured Representation)**：最高階的表徵，狀態內部不僅有各種物件（Objects），更有物件之間複雜多變的**結構關係與分支 (Relations)**（如一階邏輯、知識圖譜、自然語言解析樹：「一輛大卡車正橫停在我的車道前方，且一隻貓正從卡車底下跑出來」）。
