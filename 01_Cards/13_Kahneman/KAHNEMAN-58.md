---
id: KAHNEMAN-58
title: "環境缺乏穩定規律（或存在誤導／截斷式回饋）即為「直覺不可靠」的充分證偽條件，且任何專業皆為多項「子技能」的集合而非單一能力 (Lack of Environmental Regularity or Presence of Wicked/Censored Feedback Sufficiently Falsifies Intuitive Reliability, and Expertise Is Always a Collection of Uneven Sub-Skills Rather Than a Monolithic Trait)"
aliases:
  - "[KAHNEMAN-58]"
  - "環境規律性證偽判準與子技能集合"
  - "Environmental Regularity Falsification Criterion & Sub-Skill Collection"
cluster: 13_Kahneman
moc: "[[MOC_13_Kahneman]]"
source: "Daniel Kahneman《快思慢想》"
section: "Part III：過度自信 — Ch. 22 專家的直覺：什麼時候能相信直覺？"
layer: base
usage_policy: active
tags:
  - cognitive-psychology
  - decision-making
  - kahneman
  - type/core
extends:
  - "[[KAHNEMAN-06]]"
  - "[[KAHNEMAN-50]]"
  - "[[KAHNEMAN-53]]"
  - "[[EPP-01]]"
  - "[[AIMA-04]]"
---

# KAHNEMAN-58 環境缺乏穩定規律（或存在誤導／截斷式回饋）即為「直覺不可靠」的充分證偽條件，且任何專業皆為多項「子技能」的集合而非單一能力 (Lack of Environmental Regularity or Presence of Wicked/Censored Feedback Sufficiently Falsifies Intuitive Reliability, and Expertise Is Always a Collection of Uneven Sub-Skills Rather Than a Monolithic Trait)

* **來源定位**：Ch. 22 專家的直覺：什麼時候能相信直覺？
* **類型標籤**：`[核心]`
* **依賴脈絡 (Inputs)**：[[KAHNEMAN-06]]（專家技能 vs. 捷思雙來源）、[[KAHNEMAN-50]]（有效性錯覺）、[[KAHNEMAN-53]]（混沌可預測地平線與環境非平穩性）、[[EPP-01]]（充分條件與逆否等價）、[[AIMA-04]]（任務環境正交維度）
* **情境與核心問題 (Context)**：Daniel Kahneman 與 Gary Klein 透過長達數年的對立合作，試圖回答「我們究竟什麼時候該相信專家直覺、什麼時候該直接否決？」，並打破把某個職業整體貼上「可靠」或「不可靠」標籤的粗糙二分法。
* **底層機制 (Mechanism)**：
  1. **以環境結構作為「不可靠」的充分證偽剃刀**：專家直覺在計算結構上等同於透過海量經驗壓縮出來的啟發式函數（Heuristic Function），其成敗不取決於專家的頭銜或主觀自信，而取決於任務環境的結構特性（對應 [[AIMA-04]] 的可觀察性、決定性、平穩性與回饋延遲）。兩位學者達成的核心共識呈現乾淨的充分證偽結構（[[EPP-01]]）：**只要環境缺乏足夠穩定的規律，或缺乏清晰、及時、可歸因的回饋，直覺就必然不值得信賴**——在此環境下，大腦一樣在辨識模式，卻只是對隨機雜訊過度擬合並悄悄啟動問題替換。
  2. **三種摧毀直覺校準的不良環境**：除了「高隨機雜訊／對抗性套利消滅規律（如短期選股）」與「物理長延遲回饋（如港口引水人操縱十萬噸巨輪時，轉舵到船頭擺動需數十秒至數分鐘，疊加慣性與水文干擾，使經驗習得極為困難）」之外，心理學家 Robin Hogarth 更指出最陰險的**惡意／誤導性回饋（Wicked Environments）**與**截斷式回饋（Censored Feedback）**——例如服務生預期某桌不給小費而態度冷淡、果真沒拿到小費的「自我實現驗證」，或面試官、放貸專員與門診醫師永遠看不到「被刷掉／未回診者」的反事實結果。在這類環境裡，年資累積不會帶來專業，只會把偏誤磨得更頑固。
  3. **任何專業皆為「子技能（Sub-skills）」的異質集合**：西洋棋之所以是罕見特例（頂尖棋手透過數萬個棋型語塊幾乎「見過一切」），是因為其規則完全封閉、零雜訊且任務單一；但絕大多數現實職業都是由多項回饋品質截然不同的子技能拼裝而成。例如心理治療師在「診間即時察覺個案微表情與語氣防禦」這類秒級回饋子任務上直覺極準，但跨到「預測個案長期預後與最佳治療取向」這類慢回饋高雜訊子任務時，直覺就會輸給簡單統計公式。
* **具象化與實例 / 實戰意涵 (Instantiation & Implications)**：評估任何專業判斷或自身手感（如同對照「一秒見分曉、物理恆定的學投籃」與「等三年且受天氣蟲害干擾的猜神秘種子」），第一步永遠不是看專家有多篤定，而是審計眼前這個**具體子任務**的環境規律與回饋結構；最隱蔽的錯誤往往不是無知，而是把高規律子任務練出來的直覺自信，無意識跨界套用到低規律子任務上。
