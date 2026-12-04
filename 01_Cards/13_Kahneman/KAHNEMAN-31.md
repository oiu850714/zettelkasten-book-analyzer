---
id: KAHNEMAN-31
title: "合取謬誤源自大腦將「故事合理性」誤當成「發生機率」：因果充分條件越具體順暢，系統 1 就越容易忘記驗證前提本身根本還沒發生 (The Conjunction Fallacy Confuses Narrative Plausibility with Probability: Richer Sufficient Conditions Make Conclusions Feel Compelling While Masking How Unlikely the Premises Themselves Are)"
aliases:
  - "[KAHNEMAN-31]"
  - "合取謬誤源自大腦將「故事合理性」誤當成「發生機率」：因果充分條件越具體順暢，系統 1 就越容易忘記驗證前提本身根本還沒發生"
  - "The Conjunction Fallacy Confuses Narrative Plausibility with Probability: Richer Sufficient Conditions Make Conclusions Feel Compelling While Masking How Unlikely the Premises Themselves Are"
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
extends:
  - "[[EPP-01]]"
  - "[[KAHNEMAN-15]]"
  - "[[KAHNEMAN-30]]"
---

# KAHNEMAN-31 合取謬誤源自大腦將「故事合理性」誤當成「發生機率」：因果充分條件越具體順暢，系統 1 就越容易忘記驗證前提本身根本還沒發生 (The Conjunction Fallacy Confuses Narrative Plausibility with Probability: Richer Sufficient Conditions Make Conclusions Feel Compelling While Masking How Unlikely the Premises Themselves Are)

* **來源定位**：Ch. 15
* **類型標籤**：`[機制]`
* **依賴脈絡 (Inputs)**：[[EPP-01]]（肯定前件律與充分條件：要推出結論為真，必須同時滿足「若前提成立則結論成立」以及「前提本身為真」）、[[KAHNEMAN-15]]（單獨評估 vs. 並列評估）、[[KAHNEMAN-30]]（代表性捷思）
* **情境與核心問題 (Context)**：為什麼絕大多數人（甚至統計研究生）在同時並排看到兩個選項時，依然判定「琳達是銀行出納員，而且活躍於女權運動」比單純「琳達是銀行出納員」更可能發生？這只是文字誤解嗎？為什麼分析師編出越具體的市場崩盤連續劇，聽眾反而越深信不疑？
* **底層機制還原 (Mechanism)**：
  1. **合取謬誤（Conjunction Fallacy）的本質**：邏輯上，同時滿足兩項條件的集合，必然被完全包含在只滿足其中單一條件的集合裡面，其發生機率絕不可能高於單一條件。
  2. **無文字的「紅綠骰子實驗」證明這不只是文字誤解**：實驗準備一顆「四面綠、兩面紅」的不均勻六面骰子，擲二十次，讓受試者下注賭哪一段**固定順序的連續序列**最可能出現——選項一是五碼「紅綠紅紅紅」，選項二是六碼「綠紅綠紅紅紅」。眼尖一看便知，選項二的後五碼完完整整包著選項一，只要二十次裡出現了選項二，就百分之百同時出現了選項一，選項二絕不可能更常發生。結果依然有高達三分之二的受試者押錯選項二！深層原因是系統 1 偷偷把題目替換成了「不計順序、只看這串字裡紅綠總比例像不像四綠兩紅的骰子」（若真的改問「不計順序、單純比骰五次出一綠四紅 vs. 骰六次出兩綠四紅」，因六次擺法組合自由度大幅拉高，選項二確實反而會變兩倍可能；系統 1 沒察覺「固定連續順序」這道鎖已將勝負徹底翻轉）。
  3. **「合理性（Plausibility）」偷渡成「機率（Probability）」的邏輯拆解**：當分析師只說「明年這家公司股價會跌」，聽起來沒頭沒尾；一旦他加上一整串細節（「如果聯準會轉鷹，而且晶片良率卡關，而且大客戶翻臉，股價一定暴跌」），大腦檢查「若前提成立，則結論發生」這條因果橋樑時，覺得充分條件無比穩固、順暢合理，於是直接給了高分——卻**徹底忘記回頭檢驗「那幾個前提本身同時發生的機率到底有多微乎其微」**！每多加一個具體條件，故事變精彩了，現實成真的機率卻又往下狠狠打了一折。
  4. **為何琳達問題連「並列對照」都擋不住，卻敗給「自然頻率」？**：把「出納員」和「女權出納員」並排擺在眼前時，受試者依然盯著「單一個琳達的抽象機率」，系統 1 的刻板印象強大到直接壓死系統 2 的集合邏輯。但只要把問法改成**自然頻率（Natural Frequencies）**——改問「一百位符合上述背景描述的女性裡，請問有幾位是銀行出納員？有幾位既是銀行出納員又活躍於女權運動？」——大腦立刻被迫在心裡把一百個人具象化分成大集合與小集合數人頭，集合包含關係瞬間肉眼可見，答錯率立刻雪崩式暴跌。
* **具象化與實例 (Instantiation & Implications)**：
  - **現實中的恐懼保險溢價與投資小作文**：行為經濟學實測發現，旅客願意替「只理賠恐怖攻擊身亡」的航空險，支付比「任何原因身亡皆理賠（明明已包含恐攻！）」更高的保費。聽見任何細節拉滿的危機預言或募資劇本時，最精準的反殺句是：**「你講的『若前提成立則結論發生』這條邏輯很合理，但你完全沒證明前提本身會發生！」**優先把預算花在涵蓋面廣的通用防線（如現金緩衝、通用止損），而非針對單一戲劇劇本的昂貴避險。
