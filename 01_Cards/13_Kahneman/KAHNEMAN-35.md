---
id: KAHNEMAN-35
title: "迴歸型古德哈特：就算無人作弊且篩選指標完全有效，極端挑選最頂尖者仍必然挑中最大正向雜訊而註定後續失望 (Regressional Goodhart: Even Without Gaming and With a Valid Metric, Selecting the Extreme Top Tail Inevitably Picks the Largest Measurement Noise and Guarantees Subsequent Disappointment)"
aliases:
  - "[KAHNEMAN-35]"
  - "迴歸型古德哈特：就算無人作弊且篩選指標完全有效，極端挑選最頂尖者仍必然挑中最大正向雜訊而註定後續失望"
  - "Regressional Goodhart: Even Without Gaming and With a Valid Metric, Selecting the Extreme Top Tail Inevitably Picks the Largest Measurement Noise and Guarantees Subsequent Disappointment"
cluster: 13_Kahneman
moc: "[[MOC_13_Kahneman]]"
source: "Daniel Kahneman《快思慢想》"
section: "13.5 第二層：具體偏誤與現象機制（`[KAHNEMAN-23]` ~ `[KAHNEMAN-36]`）"
layer: base
usage_policy: active
tags:
  - cognitive-psychology
  - decision-making
  - kahneman
  - type/mechanism
  - cross-domain
extends:
  - "[[KAHNEMAN-09]]"
  - "[[KAHNEMAN-34]]"
  - "[[MUNGER-P01]]"
  - "[[SANDEL-T10]]"
isomorphic_to:
  - "[[SYN-ISO-05]]"
---

# KAHNEMAN-35 迴歸型古德哈特：就算無人作弊且篩選指標完全有效，極端挑選最頂尖者仍必然挑中最大正向雜訊而註定後續失望 (Regressional Goodhart: Even Without Gaming and With a Valid Metric, Selecting the Extreme Top Tail Inevitably Picks the Largest Measurement Noise and Guarantees Subsequent Disappointment)

* **來源定位**：Ch. 17 跨對話延伸核心（AI 對齊理論之古德哈特分類）
* **類型標籤**：`[機制]` `[跨領域延伸]`
* **依賴脈絡 (Inputs)**：[[KAHNEMAN-09]]（經典古德哈特定律）、[[KAHNEMAN-34]]（均值回歸）、[[MUNGER-P01]]（激勵偏見）、[[SANDEL-T10]]（優績篩選機器）
* **情境與核心問題 (Context)**：我們原本以為「古德哈特定律（指標變成目標就失效）」主要是因為大家為了考績故意刷分、作弊、鑽漏洞。如果今天全世界都是聖人、沒有任何人作弊，而且我們設計出來的面試或考核指標非常優秀（只是做不到百分之百完美），全力挑出分數最高的前百分之一，結果還是會失準嗎？
* **底層機制還原 (Mechanism)**：數學家與 AI 對齊學者史考特・加拉布蘭特（Scott Garrabrant）將古德哈特定律精確細分，其中與均值回歸直接扣合的，正是**「迴歸型古德哈特（Regressional Goodhart）」**，它與傳統認知的「對抗式古德哈特」截然不同：
  1. **對抗式古德哈特（Adversarial Goodhart）**：人為或演算法針對替代指標主動刷分、作弊、鑽漏洞，蓄意把指標玩壞（例如為了衝手術低死亡率而拒收重症、刷 SAT 題庫掏空教育本質）。
  2. **迴歸型古德哈特（Regressional Goodhart）**：**零惡意、零作弊下的純統計極限**。只要評量指標（如徵才面試評分、基金歷史績效、AI 獎勵模型分數）與真實目標（如入職後長期工作表現、未來投資回報、人類真實價值）並非百分百完美鎖死，任何評分裡就同時包含「真實實力」與「測量誤差／當下運氣」。當你極端挑選出評分最高的前百分之一時，你在挑出高實力的同時，也無可避免地同時挑出了**「正向運氣與測量雜訊最大」**的那群人。等到進入真實環境運作、原本那層面試對眼或測試運氣歸零後，這批最優秀候選人的真實表現平均必然低於當初的夢幻期待。
* **實戰意涵 (Implications)**：公司主管常抱怨「我們花大錢設計了超棒的徵才流程，為什麼面試拿最高分的超級明星進來後常常不如預期？」，這未必是招募流程壞了或候選人演戲造假，而是「很好但不完美」的篩選程序在極端取樣下無可避免的迴歸型古德哈特。解方不是無限追逐完美面試官，而是預先調降對最頂尖錄取者的過高期待，並把資源留給入職後的試用驗證與培育。
