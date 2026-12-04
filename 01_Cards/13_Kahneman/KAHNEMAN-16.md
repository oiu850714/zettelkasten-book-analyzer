---
id: KAHNEMAN-16
title: "條件機率不具方向對稱性：把「猜測成立時出現線索的機率」誤當成「出現線索時猜測成立的機率」，即離散邏輯逆命題謬誤的機率版 (Conditional Probability Is Directionally Asymmetric: Confusing the Inverse Turns Probabilistic Evidence into the Converse Error)"
aliases:
  - "[KAHNEMAN-16]"
  - "條件機率不具方向對稱性：把「猜測成立時出現線索的機率」誤當成「出現線索時猜測成立的機率」，即離散邏輯逆命題謬誤的機率版"
  - "Conditional Probability Is Directionally Asymmetric: Confusing the Inverse Turns Probabilistic Evidence into the Converse Error"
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
  - cross-domain
extends:
  - "[[EPP-01]]"
---

# KAHNEMAN-16 條件機率不具方向對稱性：把「猜測成立時出現線索的機率」誤當成「出現線索時猜測成立的機率」，即離散邏輯逆命題謬誤的機率版 (Conditional Probability Is Directionally Asymmetric: Confusing the Inverse Turns Probabilistic Evidence into the Converse Error)

* **來源定位**：Ch. 14 / 16 跨領域基礎核心
* **類型標籤**：`[核心]` `[跨領域延伸]`
* **依賴脈絡 (Inputs)**：[[EPP-01]]（離散邏輯中的逆命題謬誤：若「猜測成立」能推出「線索出現」，並不能反推「線索出現」就代表「猜測成立」）
* **情境與核心問題 (Context)**：為什麼我們常以為「確診者有九成會快篩兩條線」，就等於「快篩兩條線的人有九成真的確診」？為什麼「喜歡我的人大多會對我笑」，不能直接反推「對我笑的人大多喜歡我」？
* **底層機制還原 (Mechanism)**：
  1. **條件機率的直接白話定義（「縮小宇宙」）**：所謂「已知條件甲成立時，事件乙發生的機率」，意思是把整個宇宙裡「不符合條件甲」的部分全部剪掉丟棄，只留下條件甲當作新的全體，再看裡面同時也符合事件乙的重疊區域佔了幾分之幾。
  2. **為何交換條件方向會讓機率劇烈跳動（條件機率反轉謬誤 Confusion of the Inverse）**：
     - 在文氏圖上，「已知喜歡你時，對你笑的機率」與「已知對你笑時，喜歡你的機率」，兩者的分子是**完全同一塊重疊區域（既喜歡你又對你笑的人）**，唯一的差別只在**分母換了不同的圈圈**。
     - 舉具體人數為例：全場一百名店員中，真的喜歡你的人是小圈（只有十人），對你微笑的人是大圈（高達五十人，因多數人出於職業禮貌都會笑），兩者重疊區有九人。站在小圈看，十位喜歡你的人裡有九位會笑（高達九成）；但換到大圈看，五十位對你笑的人裡只有九位真的喜歡你（暴跌成不到兩成）。
     - **核心結論**：只要兩個圈圈原本的大小懸殊，把方向直接對調（把「由猜測看線索」誤當成「由線索推猜測」）就會產生毀滅性誤判。這正是 [[EPP-01]] 逆命題謬誤從是非題升級成機率版的現身。
* **具象化與實例 (Instantiation & Implications)**：
  - **跨領域高頻翻車現場**：除了醫療罕見疾病快篩假陽性與計程車辨識案外，在法庭上常出現「檢察官謬誤（Prosecutor's Fallacy）」（把「清白者碰巧吻合這項證據的機率極低」，偷換成「吻合這項證據者清白的機率極低」）；在現代科學界則表現為「統計顯著 $p$ 值誤讀」（把「假設藥物無效時出現這組數據的機率」，誤讀成「看到這組數據時藥物無效的機率」）。
  - **手繪防呆提醒**：畫文氏圖檢查條件機率時，切忌把兩個圓畫得一樣大；必須刻意按真實母體比例畫成一大一小（或改用長方形切面積），才能一眼看見分母切換造成的比例暴跌。
