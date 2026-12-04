---
id: AIMA-02
title: "代理人的數學定義、PEAS 框架與理性 vs. 全知的嚴格區分 (Chapter 2: Mathematical Agent Definition, PEAS & Rationality vs. Omniscience)"
aliases:
  - "[AIMA-02]"
  - "代理人的數學定義、PEAS 框架與理性 vs. 全知的嚴格區分"
  - "Chapter 2: Mathematical Agent Definition, PEAS & Rationality vs. Omniscience"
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
contrasts_with:
  - "[[SYN-DIA-02]]"
related:
  - "[[MUNGER-P01]]"
  - "[[HARARI-N09]]"
---

# AIMA-02 代理人的數學定義、PEAS 框架與理性 vs. 全知的嚴格區分 (Chapter 2: Mathematical Agent Definition, PEAS & Rationality vs. Omniscience)

- **形式化定義**：代理人透過感測器（Sensors）接收環境的感知序列（Percept Sequence $P^*$），並透過致動器（Actuators）對環境採取行動。在數學上，一個代理人的外顯行為完全由一個抽象的**代理人函數 (Agent Function $f: \mathcal{P}^* \to \mathcal{A}$)** 所定義（將每一個可能的歷史感知序列映射到一個行動）；而在電腦內部實現該數學函數的具體程式碼與資料結構，則稱為**代理人程式 (Agent Program)**。
- **PEAS 任務規格框架**：設計任何智慧系統前，必須先明確定義四要素：**Performance Measure（績效度量）**、**Environment（環境）**、**Actuators（致動器）**、**Sensors（感測器）**。
- **績效度量設計鐵律（對齊問題 Alignment Problem 的起點）**：績效度量必須根據**「我們希望環境變成什麼狀態（Desired Environment States）」**來設計，而絕不能根據「我們以為代理人應該表現出什麼行為」來設計（例如：若獎勵掃地機器人「吸進去的垃圾量」，理性的機器人就會不斷把吸進去的垃圾倒出來再吸進去以洗高分——完美呼應 [[MUNGER-P01]] 激勵偏誤與 [[HARARI-N09]] 社群演算法最大化停留時間卻引發社會極化！）。
- **理性 (Rationality) $\neq$ 全知 (Omniscience) / 完美 (Perfection)**：**全知**是指預先知道行動的「實際結果（Actual Outcome）」，這在現實中是不可能的；**理性**則是根據當下已接收到的感知序列、內建先驗知識與可行行動，選擇能使**「期望績效 (Expected Performance)」**最大化的行動。因此：(1) 如果一個人過馬路前已經左右看確認沒車，過到一半卻被天上掉下來的飛機零件砸中，他的決定依然是「100% 理性」的（不可用事後諸葛的結果來否定事前決策的理性）；(2) 真正的理性必然包含**「資訊收集 / 探索 (Information Gathering / Exploration，即在過馬路前先轉頭看)」**與**「從經驗中自主學習 (Autonomy & Learning)」**，若一個代理人完全依賴工程師寫死的先驗知識而不根據新感知調整行為，它就缺乏自主性（Autonomy）。
