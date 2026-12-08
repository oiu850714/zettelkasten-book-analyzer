---
id: KAHNEMAN-54
title: "簡單等權重公式擊敗專家直覺的雙重原因：消滅人類的「前後不一致雜訊」，並避開複雜統計加權對歷史樣本的過度擬合 (Why Simple Equal-Weight Formulas Beat Expert Intuition: Eliminating Human Inconsistency Noise and Avoiding Overfitting to Historical Sample Noise)"
aliases:
  - "[KAHNEMAN-54]"
  - "簡單等權重公式擊敗專家直覺的雙重原因"
  - "Why Simple Equal-Weight Formulas Beat Expert Intuition"
cluster: 13_Kahneman
moc: "[[MOC_13_Kahneman]]"
source: "Daniel Kahneman《快思慢想》"
section: "Part III：過度自信 — Ch. 21 直覺對公式 (Intuitions vs. Formulas)"
layer: base
usage_policy: active
tags:
  - cognitive-psychology
  - decision-making
  - kahneman
  - type/core
extends:
  - "[[KAHNEMAN-07]]"
  - "[[KAHNEMAN-08]]"
  - "[[KAHNEMAN-50]]"
  - "[[KAHNEMAN-53]]"
  - "[[HARARI-N06]]"
---

# KAHNEMAN-54 簡單等權重公式擊敗專家直覺的雙重原因：消滅人類的「前後不一致雜訊」，並避開複雜統計加權對歷史樣本的過度擬合 (Why Simple Equal-Weight Formulas Beat Expert Intuition: Eliminating Human Inconsistency Noise and Avoiding Overfitting to Historical Sample Noise)

* **來源定位**：Ch. 21 核心原語
* **類型標籤**：`[核心]`
* **依賴脈絡 (Inputs)**：[[KAHNEMAN-07]]（眼見即全貌與月暈效應）、[[KAHNEMAN-08]]（搞丟加法器的殘障功利主義）、[[KAHNEMAN-50]]（有效性的錯覺）、[[KAHNEMAN-53]]（混沌可預測地平線與非平穩典範轉移）、[[HARARI-N06]]（制度自我修正機制）
* **情境與核心問題 (Context)**：在醫療診斷、信貸審核、人才篩選與氣候定價等領域，為什麼僅包含四到六個指標的「簡單等權重加總公式」，預測表現竟長期勝過受過多年訓練的人類專家，甚至常與複雜的多元迴歸模型打平或更勝一籌？它的失效邊界又在哪裡？
* **底層機制還原 (Mechanism)**：
  1. **人類專家為何連「等權重加總」都做不好？**：系統 1 既缺乏精準的多維加法器（易被單一鮮明特質的月暈效應綁架，[[KAHNEMAN-08]]），又總想在腦中替個案「聰明地動態調權重」而弄巧成拙；更致命的是人類受當下心情、疲勞與前一個案對比影響，面對完全相同的資訊也會打出前後矛盾的分數，產生龐大的**雜訊（Noise）**。固定公式就像不受情緒干擾的純函數，直接把這層雜訊歸零。
  2. **等權重為何常贏過複雜的多元迴歸？**：多元迴歸試圖從歷史數據裡算出每個變數最精細的權重，但當樣本有限且充滿雜訊時，精細權重極易**過度擬合（Overfitting）**歷史樣本裡的隨機運氣，導致預測新個案時反而失準；將有效指標標準化後採**等權重加總**，因拒絕過度微調而具備極強的跨樣本穩健性。
  3. **簡單公式的三大失效邊界**：① **斷腿法則（Broken-Leg Rule）**（出現公式未收錄、卻一擊定生死的罕見決定性事件）；② **超出混沌系統的可預測地平線**（[[KAHNEMAN-53]]）；③ **非平穩環境的典範轉移**（底層遊戲規則劇變使歷史指標過期）。
* **具象化與實例 / 實戰意涵 (Instantiation & Implications)**：在平穩、重複且充滿雜訊的多維度評估中，即便沒有龐大歷史數據跑統計模型，只要挑出少數具基本效度的獨立指標採等權重加總，就能大幅壓低人類判斷的雜訊，並將公式結果輔以定期的自我修正機制（[[HARARI-N06]]）來防範典範轉移。
