---
id: MOC_08_AIMA
title: "Russell & Norvig《AIMA》 — MOC"
cluster: 08_AIMA
layer: base
node_count: 10
tags:
  - moc
  - ai
  - computer-science
  - rational-agents
  - aima
---

> 返回全局路由索引：[[Index]] ｜ 跨書同構總覽：[[SYN_Index]]

# 08. 《Artificial Intelligence: A Modern Approach》(Russell & Norvig, AIMA) — [Foundational Base Layer | 智慧體與搜尋框架基石]

* **結構定位**：智慧體（Rational Agents）、環境屬性分類、狀態空間抽象與啟發式搜尋的**計算與決策基石書**。
* **個人脈絡與深度限制（Mandatory Constraints）**：
  - 精讀前 3 章（Ch.1 Introduction、Ch.2 Intelligent Agents、Ch.3 Solving Problems by Searching）。
  - **[[AIMA-08]]、[[AIMA-09]]、[[AIMA-10]]** 節點的高層概念（如 $f(n)=g(n)+h(n)$ 前瞻與回顧雙重視角、問題鬆弛超圖、偏序格支配、記憶體受限剪枝 `SMA*`、元層級狀態空間）可正常調用；但**其內部細部數學證明為 AI 補齊之鷹架，使用者已淡忘，合成時請聚焦於高階演算法結構洞見，勿強行展開底層形式證明細節**。
* **跨盒底層關聯**：[[MOC_07a_Epp]] ([[EPP-04]] / [[EPP-07]] / [[EPP-09]] 反證法、迴圈不變量與偏序格)、[[MOC_09_Manson]] ([[MANSON-01]] / [[MANSON-02]] 有限存在頻寬剪枝與控制論阻尼，詳見 [[SYN_Index]] [[SYN-ISO-01]])、[[MOC_03_Haidt]] ([[HAIDT-08]] 多代理人賽局納許均衡)、[[MOC_02_Harari]] ([[HARARI-N08]] / [[HARARI-N09]] AI 作為自主代理人與獎勵函數異化)。

---

## 原子節點目錄 (Atomic Cards)
- [[AIMA-01]] AI 的四象限分野與「理性代理人 (Rational Agent)」典範確立 (Chapter 1: The Four Approaches to AI & The Rational Agent Paradigm)
- [[AIMA-02]] 代理人的數學定義、PEAS 框架與理性 vs. 全知的嚴格區分 (Chapter 2: Mathematical Agent Definition, PEAS & Rationality vs. Omniscience)
- [[AIMA-03]] 【跨領域關鍵橋樑】AI 與控制理論、控制論及動力系統的深層結構同構 (Isomorphism with Control Theory, Cybernetics & Dynamical Systems)
- [[AIMA-04]] 任務環境的七大獨立正交維度 (Chapter 2.3: The 7 Orthogonal Dimensions of Task Environments)
- [[AIMA-05]] 代理人內部心智架構的五層演化階層與三種狀態表徵粒度 (Chapter 2.4: Hierarchy of Agent Architectures & 3 Levels of State Representation)
- [[AIMA-06]] 問題求解的形式化與「組合爆炸 / NP 難題」作為智慧的本質挑戰 (Chapter 3.1–3.3: Formalizing Search Problems, Abstraction & Combinatorial Explosion)
- [[AIMA-07]] 盲目搜尋的時空極限與迭代加深搜尋的工程智慧 (Chapter 3.4: Uninformed Search Trade-offs, Memory Bottleneck & Iterative Deepening Search)
- [[AIMA-08]] $A^*$ 搜尋：被誤認為上古演算法、實則統攝全局的普適序列決策框架 (Chapter 3.5: $A^*$ Search, Admissibility, Consistency & Optimal Efficiency) *(勿展開細部證明)*
- [[AIMA-09]] 啟發式函數的生成機制：問題鬆弛、偏序支配格與有效分支因子 (Chapter 3.6: Generating Admissible Heuristics via Problem Relaxation, Dominance Poset & Effective Branching Factor) *(勿展開細部證明)*
- [[AIMA-10]] 組合爆炸、記憶體瓶頸與元層級狀態空間 (Chapter 3.5.3–3.6: Memory-Bounded Heuristic Search `IDA*`/`RBFS`/`SMA*` & Meta-Level State Space) *(勿展開細部證明)*

## 跨盒連結指標 (Cross-Cluster Hooks)
* **與 Manson 有限頻寬及 C++ 狀態封裝的結構同構**：[[AIMA-06]] / [[AIMA-10]] 的記憶體受限剪枝（`SMA*` 遺忘無望分支並將注意力集中於核心路徑）與 [[MOC_09_Manson]] **[[MANSON-01]] 有限存在頻寬剪枝** 完全同構（詳見 [[SYN_Index]] [[SYN-ISO-01]]）；[[AIMA-03]] 的控制論閉迴路負回饋則支撐 **[[MANSON-02]] 逆向法則的後設情緒正回饋發散分析**。
* **與哈拉瑞 AI 代理人及蒙格激勵偏誤的連動**：[[AIMA-02]] 的績效度量設計鐵律（Specification Gaming）與 [[AIMA-01]] 的理性代理人定義，直接作為 [[MOC_02_Harari]] **[[HARARI-N08]] / [[HARARI-N09]] AI 作為自主代理人與獎勵函數異化** 的計算理論地基。
