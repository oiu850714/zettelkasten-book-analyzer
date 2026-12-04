---
id: MOC_02_Harari
title: "Yuval Noah Harari 歷史與資訊網路系列 — MOC"
cluster: 02_Harari
layer: base
node_count: 27
tags:
  - moc
  - history
  - information-networks
  - harari
---

> 返回全局路由索引：[[Index]] ｜ 跨書同構總覽：[[SYN_Index]]

# 02. Yuval Noah Harari (哈拉瑞) 歷史與資訊網路體系

* **體系拓撲定位**：
  - **【底層基石母書】**《人類大歷史》(Sapiens: A Brief History of Humankind)
  - **【衍生演進與未來預測】**《人類大命運》(Homo Deus)、《21世紀的21堂課》(21 Lessons for the 21st Century)
  - **【資訊網路總論專書】**《連結：從石器時代到 AI 紀元》(Nexus: A Brief History of Information Networks from the Stone Age to AI)
* **跨盒底層關聯**：[[MOC_07a_Epp]] ([[EPP-08]] 等價類與官僚抽屜抽象、[[EPP-09]] 偏序集)、[[MOC_08_AIMA]] ([[AIMA-02]] 績效度量作弊與自主代理人定義)、[[MOC_10_Cpp]] ([[CPP-09]] 多執行緒 `Happens-Before` 偏序同步成本)、[[SYN_Index]] ([[SYN-ISO-03]])。

---

## 原子節點目錄 (Atomic Cards)

### 2.1 底層基石書：《人類大歷史》(Sapiens)
- [[HARARI-S01]] 認知革命與虛構語言的誕生 (The Cognitive Revolution & Fictive Language)
- [[HARARI-S02]] 三重現實架構：客觀、主觀與互為主體現實 (Objective, Subjective, and Intersubjective Reality)
- [[HARARI-S03]] 農業革命：歷史上最大的演化騙局 (The Agricultural Revolution as History's Biggest Fraud)
- [[HARARI-S04]] 奢侈品陷阱與棘輪效應 (The Luxury Trap & Ratchet Effect)
- [[HARARI-S05]] 文字的起源：大腦外部的官僚記帳系統 (Writing as an External Bureaucratic Data-Processing System)
- [[HARARI-S06]] 人類歷史的三大普世統合引擎 I：金錢 (Money as the Universal Medium of Trust)
- [[HARARI-S07]] 人類歷史的三大普世統合引擎 II：帝國主義的雙面性 (Imperial Visions: Conquest and Cultural Synthesis)
- [[HARARI-S08]] 人類歷史的三大普世統合引擎 III：普世宗教與現代意識形態 (Universal Religions & Humanist Ideologies)
- [[HARARI-S09]] 科學革命的真正奇點：「承認無知 (Ignoramus)」
- [[HARARI-S10]] 科學、帝國與資本主義的正回饋飛輪與「信貸 (Credit)」

### 2.2 衍生演進書 A：《人類大命運》(Homo Deus) 與《21世紀的21堂課》(21 Lessons)
- [[HARARI-H01]] 人文主義的三大教派分裂 (Three Sects of Humanism)
- [[HARARI-H02]] 生物學教條對自由主義的釜底抽薪：有機體即演算法 (Organisms are Algorithms & The Myth of Free Will)
- [[HARARI-H03]] 意識 (Consciousness) 與智慧 (Intelligence) 的大脫鉤 (The Great Decoupling)
- [[HARARI-H04]] 可被駭入的人類 (Hackable Humans)
- [[HARARI-H05]] 數據主義 (Dataism)
- [[HARARI-H06]] 無用階級的崛起 (Rise of the Useless Class)

### 2.3 資訊網路總論：《連結：從石器時代到 AI 紀元》(Nexus: A Brief History of Information Networks)
* **底層繼承映射**：將 [[HARARI-S02]]（互為主體故事）與 [[HARARI-S05]]（官僚文字記帳）全面升級為一套橫跨歷史政治學與 AI 安全對齊的「資訊網路理論」。
- [[HARARI-N01]] 破除「天真資訊觀 (The Naive View of Information)」
- [[HARARI-N02]] 資訊的本質是「連結 (Nexus)」，且「秩序 (Order)」與「真相 (Truth)」存在結構性張力
- [[HARARI-N03]] 故事對決故事 (Story-to-Story Networks)
- [[HARARI-N04]] 文件、清單與官僚體制的「抽屜邏輯」(Documents, Lists, Bureaucracy & Pigeonholing)
- [[HARARI-N05]] 「永不犯錯之神聖經典」的死胡同與體制劫持 (The Trap of Infallible Texts & Institutional Capture)
- [[HARARI-N06]] 強大的「自我修正機制 (Strong Self-Correcting Mechanisms)」
- [[HARARI-N07]] 民主 vs. 極權的資訊拓撲結構與科技門檻 (Democratic Distributed Networks vs. Totalitarian Centralized Networks)
- [[HARARI-N08]] AI 的本質定義：非有機自主代理人，而非工具 (AI as an Autonomous Agent, Not a Tool)
- [[HARARI-N09]] AI 對民主制度的四大結構性衝擊 (AI Challenges to Democracy)
- [[HARARI-N10]] AI 對極權獨裁者的致命威脅 (AI Challenges to Totalitarian Regimes: The Dictator's Dilemma)
- [[HARARI-N11]] 矽幕降臨與電腦間現實 (The Silicon Curtain & Inter-Computer Reality)

## 跨盒連結指標 (Cross-Cluster Hooks)
* **與 C++ 記憶體模型及離散數學的同構**：[[HARARI-S02]]（互為主體現實）與 [[HARARI-N02]] / [[HARARI-N06]]（分散式資訊網路的真相同步代價）在系統結構上與 [[MOC_10_Cpp]] 的 **[[CPP-09]] 多執行緒 `Happens-Before` 偏序同步成本** 同構（詳見 [[SYN_Index]] [[SYN-ISO-03]]）；[[HARARI-N04]] 的官僚抽屜邏輯則對應 [[MOC_07a_Epp]] 的 **[[EPP-08]] 等價類分割商集抽象** 與 [[MOC_07b_Friedberg]] 的 **[[FRIEDBERG-04]] Rank-Nullity 降維失真**。
* **與 AIMA 代理人及蒙格激勵偏誤的連動**：[[HARARI-N08]] / [[HARARI-N09]]（AI 作為自主代理人及最大化停留時間引發極化）直接實例化 [[MOC_08_AIMA]] 的 **[[AIMA-02]] 績效度量設計鐵律（Specification Gaming）** 與 [[MOC_05_Munger]] 的 **[[MUNGER-P01]] 激勵偏誤**。
