---
id: KAHNEMAN-43
title: "籃球「手感火熱」並非純屬錯覺：1985 年經典否定論文藏有「有限序列選樣偏誤」，校正量尺後證實真實手感確實存在 (The Basketball \"Hot Hand\" Was Not Pure Illusion: A Finite-Sequence Selection Bias Distorted the 1985 Study, and Correcting the Yardstick Confirms a Real Effect)"
aliases:
  - "[KAHNEMAN-43]"
  - "籃球「手感火熱」並非純屬錯覺：1985 年經典否定論文藏有「有限序列選樣偏誤」，校正量尺後證實真實手感確實存在"
  - "The Basketball \"Hot Hand\" Was Not Pure Illusion: A Finite-Sequence Selection Bias Distorted the 1985 Study, and Correcting the Yardstick Confirms a Real Effect"
cluster: 13_Kahneman
moc: "[[MOC_13_Kahneman]]"
source: "Daniel Kahneman《快思慢想》"
section: "13.7 第四層：實證校準與文獻勘誤（`[KAHNEMAN-43]` ~ `[KAHNEMAN-45]`）"
layer: base
usage_policy: active
tags:
  - cognitive-psychology
  - decision-making
  - kahneman
  - type/empirical
extends:
  - "[[KAHNEMAN-11]]"
  - "[[KAHNEMAN-23]]"
---

# KAHNEMAN-43 籃球「手感火熱」並非純屬錯覺：1985 年經典否定論文藏有「有限序列選樣偏誤」，校正量尺後證實真實手感確實存在 (The Basketball "Hot Hand" Was Not Pure Illusion: A Finite-Sequence Selection Bias Distorted the 1985 Study, and Correcting the Yardstick Confirms a Real Effect)

* **來源定位**：Ch. 10 實證文獻勘誤（2018 經濟學頂級期刊翻案，康納曼本人已公開承認並修正）
* **類型標籤**：`[實證]`
* **依賴脈絡 (Inputs)**：[[KAHNEMAN-11]]（測量方法製造的結構性假象）、[[KAHNEMAN-23]]（小數法則迷信）
* **情境與核心問題 (Context)**：第 10 章將 1985 年的籃球「手感火熱（Hot Hand）」研究當成代表案例，斷言球員連續進球後下一球命中率並未提高、所謂「手感火熱」純粹是觀眾看隨機序列產生的小數法則錯覺。為什麼這項流傳三十多年的行為經濟學經典結論，會在 2018 年遭遇戲劇性的大翻案？
* **底層機制還原 (Mechanism)**：
  1. **有限序列條件選樣偏誤（Streak Selection Bias）的精確定義**：在長度有限的隨機投擲序列中，如果你採取「先算出每一場序列內，『每次成功後、緊接著下一球也成功』的比例，再把各場比例平均起來」的算法，這把測量尺本身就會自帶向下的系統性偏差——就算拿完全獨立、毫無手感的公平硬幣去量，量出來的平均值也會顯著低於五成。
  2. **不用公式看懂「壞掉的體重計」（以連續擲三枚公平硬幣為例）**：
     - 把「連擲三枚公平硬幣」的所有八種等可能結果全部攤開來看。如果把全部宇宙裡出現的「正面之後的下一擲」直接合併在一起數總顆數，後面接著出正面與反面各有四次，比例正好是五成，硬幣百分之百公平。
     - 但若照 1985 年論文的做法「先算每一場各自的比例，再把有出現正面的場次平均起來」，偏差就出現了：連續三正的場次裡明明有兩次「正接正」，算成單場比例後卻只拿到一票滿分；反觀只出現一次正面就接反面的倒楣場次（例如「正反正」、「正反反」、「反正反」），每一場明明只有一次「正接反」，卻各自都拿到了一整票零分。
     - 結果這套算法天生會給「正面很少、充滿反面的倒楣序列」過高權重，導致完全公平的硬幣量出來竟然只剩大約四成二——這把尺就像一台**還沒站上去就已經顯示負八公斤的壞掉體重計**。
  3. **重新歸零後的翻案真相**：當年真實籃球員站上這把少算了約八個百分點的壞尺，量出來的數字竟然高達五成；原作者沒發現尺壞了，以為「量出五成等於跟公平硬幣沒兩樣」。2018 年兩位經濟學家（Miller 與 Sanjurjo）幫尺重新歸零後重跑同一批原始數據，證實球員連續進球後的下一球命中率確實顯著高於基準，真實的手感火熱確實存在（只是幅度比球迷直覺以為的更溫和）。
* **實戰意涵 (Implications)**：這場翻案本身就是 [[KAHNEMAN-11]]（結構性假象）最高級的教材——連頂尖統計專家都會在不知不覺中被「有偏誤的計算流程」騙倒。引用《快思慢想》第 10 章時，應保留小數法則核心原理，但切忌再拿「籃球手感火熱純屬錯覺」當作鐵證。
