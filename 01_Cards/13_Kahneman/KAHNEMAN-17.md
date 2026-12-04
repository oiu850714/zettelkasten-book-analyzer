---
id: KAHNEMAN-17
title: "貝氏更新是合法反轉條件機率方向的引擎：想從線索反推猜測有多真，必須結合「基準率」與「猜測真假兩邊的線索留存比例」 (Bayesian Updating Legally Reverses Conditional Direction by Combining Base Rates with Diagnosticity Across True and Alternative Cases)"
aliases:
  - "[KAHNEMAN-17]"
  - "貝氏更新是合法反轉條件機率方向的引擎：想從線索反推猜測有多真，必須結合「基準率」與「猜測真假兩邊的線索留存比例」"
  - "Bayesian Updating Legally Reverses Conditional Direction by Combining Base Rates with Diagnosticity Across True and Alternative Cases"
cluster: 13_Kahneman
moc: "[[MOC_13_Kahneman]]"
source: "Daniel Kahneman《快思慢想》"
section: "13.4 第一層：Part II 基礎核心原語（`[KAHNEMAN-11]` ~ `[KAHNEMAN-22]`）"
layer: base
usage_policy: active
tags:
  - cognitive-psychology
  - decision-making
  - kahneman
  - type/core
extends:
  - "[[KAHNEMAN-07]]"
  - "[[KAHNEMAN-16]]"
---

# KAHNEMAN-17 貝氏更新是合法反轉條件機率方向的引擎：想從線索反推猜測有多真，必須結合「基準率」與「猜測真假兩邊的線索留存比例」 (Bayesian Updating Legally Reverses Conditional Direction by Combining Base Rates with Diagnosticity Across True and Alternative Cases)

* **來源定位**：Ch. 14 / 16 基礎核心
* **類型標籤**：`[核心]`
* **依賴脈絡 (Inputs)**：[[KAHNEMAN-07]]（正向檢驗策略只檢查支持線索、忽略反例）、[[KAHNEMAN-16]]（條件機率方向不可直接互換）
* **情境與核心問題 (Context)**：現實中我們手握的是「眼前線索」（快篩兩條線、書呆子性格、目擊證詞），真正想求的是「猜測有多真」（有沒有病、念哪一系、是否藍車）。既然不能直接把方向對調，該如何不靠背誦公式，合法完成這次方向反轉？
* **底層機制還原 (Mechanism)**：
  1. **貝氏更新必備的兩個零件（先精確定義）**：
     - **基準率（Base Rate）**：在看到眼前這條新線索**之前**，目標猜測與其他所有可能（對立情況）在整體母體裡原本各自佔有多少比例（決定文氏圖裡兩個圈原本有多大）。
     - **證據診斷力（Diagnosticity）**：在「由猜測反看線索」的方向上，衡量這條線索區分真假的威力——精確來說，就是比較「目標猜測成立時，出現這條線索的比例」與「目標猜測不成立（所有其他可能）時，同樣會誤出現這條線索的比例」兩者之間的倍數差。
  2. **不靠公式的直覺操作（「自然頻率分組篩選」）**：
     - 第一步，把抽象百分比換成具體的一千個人，按**基準率**先分成兩群（「猜測為真」族群 vs. 「猜測為假」族群）。
     - 第二步，把新線索當成一張**過濾篩網**同時篩過兩群人，分別依照兩群出現該線索的比例留下通過的人，剔除不符合的人。
     - 第三步，直接比較過篩後兩群各自剩下的人數。就算「猜測為真」那群通過篩網的比例遠高於另一群（例如目擊證人看到真藍車有八成喊藍、看到真綠車只有兩成誤喊藍），只要「猜測為假」那群原本的基準率人口極為龐大（滿街八成五都是綠車），篩完後「假猜測卻誤出現線索的人數」依然會壓過「真猜測且出現線索的人數」。
     - **極端邊界**：若猜測為真與為假兩邊通過篩網的比例相同（例如喜歡你的店員會笑，只是有禮貌的店員也一樣會笑），該線索診斷力趨近於零，完全不應改變判斷；反之，唯有當「猜測為假」那群被篩網剔除到一個人都不剩（絕不會誤出現的獨家鐵證），才能一槍斃命確認為真。
* **實戰意涵 (Implications)**：拿到任何線索想推論結論時，強迫執行兩步檢核：① 先把基準率換算成「一千人裡兩群原本各有幾人」；② 刻意反問：**「就算我的猜測其實是錯的，會出現這條一模一樣線索的人有多少？」**
