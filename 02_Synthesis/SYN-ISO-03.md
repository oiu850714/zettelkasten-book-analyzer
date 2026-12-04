---
id: SYN-ISO-03
title: "多執行緒 `Happens-Before` 偏序關係 $\\cong$ 分散式資訊網路的共識成本"
aliases:
  - "[SYN-ISO-03]"
synthesis_type: isomorphism
moc: "[[SYN_Index]]"
tags:
  - synthesis
  - synthesis/isomorphism
isomorphic_to:
  - "[[CPP-09]]"
  - "[[EPP-09]]"
  - "[[HARARI-S02]]"
  - "[[HARARI-N02]]"
  - "[[HARARI-N04]]"
  - "[[HARARI-N06]]"
---

# SYN-ISO-03 多執行緒 `Happens-Before` 偏序關係 $\cong$ 分散式資訊網路的共識成本

* **涉及節點與卡片檔**：
  - [[MOC_10_Cpp]]：[[CPP-09]]
  - [[MOC_07a_Epp]]：[[EPP-09]]
  - [[MOC_02_Harari]]：[[HARARI-S02]], [[HARARI-N02]], [[HARARI-N04]], [[HARARI-N06]]
* **形式結構定義與映射機制**：
  1. 在 C++ 記憶體模型（[[CPP-09]]）中，多個 CPU 核心各自擁有本地快取（Local Cache / Store Buffer），沒有一個零延遲的「上帝全局時鐘」。若要讓所有執行緒對所有變數達成絕對一致的全序觀測（`memory_order_seq_cst`），硬體必須頻繁插入 Memory Barrier 並鎖定匯流排，付出高昂的吞吐量代價；因此在實務上，系統多半只維護局部的 `Acquire-Release` 偏序同步（[[EPP-09]] Poset）。
  2. 在哈拉瑞的歷史資訊網路理論（[[HARARI-S02]], [[HARARI-N02]]）中，人類社會同樣是一個沒有全局共享記憶體的**超大規模分散式多代理人系統**。要讓數百萬個獨立大腦對「法律、貨幣價值或歷史事實」達成跨節點同步（Synchronization / Intersubjective Consensus），必須消耗極為龐大的制度通訊與官僚驗證成本（[[HARARI-N04]], [[HARARI-N06]]）。這解釋了為何大規模社會網路總是傾向採用「粗略但低通訊成本的神話與分類抽屜（Relaxed Memory Consistency）」，而非「高成本的精確真相同步」。
