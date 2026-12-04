---
id: AIMA-04
title: "任務環境的七大獨立正交維度 (Chapter 2.3: The 7 Orthogonal Dimensions of Task Environments)"
aliases:
  - "[AIMA-04]"
  - "任務環境的七大獨立正交維度"
  - "Chapter 2.3: The 7 Orthogonal Dimensions of Task Environments"
cluster: 08_AIMA
moc: "[[MOC_08_AIMA]]"
source: "Russell & Norvig《AIMA》"
layer: base
usage_policy: active
tags:
  - ai
  - computer-science
  - rational-agents
  - aima
related:
  - "[[HAIDT-08]]"
---

# AIMA-04 任務環境的七大獨立正交維度 (Chapter 2.3: The 7 Orthogonal Dimensions of Task Environments)

- 任何一個問題的真實難度與所需的代理人架構，完全由其「任務環境 (Task Environment)」在以下七個正交座標軸上的位置所決定（這也是分析任何人類社會制度、商業競爭或人生決策環境的絕佳分類學）：
  1. **完全可觀測 vs. 部分可觀測 (Fully Observable vs. Partially Observable)**：感測器在每個時間點能否直接看穿環境的完整真實狀態？（西洋棋是完全可觀測；德州撲克、自動駕駛與真實商業競爭則是充滿戰爭迷霧與隱藏資訊的部分可觀測）。
  2. **單一代理人 vs. 多代理人 (Single-Agent vs. Multi-Agent)**：環境中是否有其他也在追求自身目標的主體？若雙方的效用函數相反，則構成**競爭性零和賽局 (Competitive Game)**；若一致或部分重疊，則構成**合作與協調賽局 (Cooperative / Coordination Problem，直接連結 [[HAIDT-08]] 的集體行動困境)**。
  3. **確定性 vs. 隨機性 (Deterministic vs. Stochastic / Nondeterministic)**：環境的下一個狀態是否完全由「當前狀態 ＋ 代理人採取的行動」唯一決定？若環境帶有不可控機率分佈（如擲骰子、金融市場波動、交通突發狀況），則為隨機性環境（註：即便底層物理定律是確定性的，只要環境複雜到代理人無法追蹤所有變數，在代理人的主觀視角下就必須當作隨機性或部分可觀測來處理）。
  4. **片段式 vs. 序列式 (Episodic vs. Sequential)**：**片段式環境**中，每一次決策都是完全獨立的單發任務（如產線瑕疵影像分類，上一張照片判錯不會影響下一張照片是什麼）；**序列式環境**中，當下的每一個短期行動都會改變未來的狀態軌跡與長期可行選項（如下棋、職涯規劃、健身訓練、軟體架構設計）。
  5. **靜態 vs. 動態 (Static vs. Dynamic)**：當代理人停下來「正在花時間思考（Deliberating）」時，外部環境會不會自己在那裡持續變化？（填字遊戲是靜態的，你可以想一個小時；開車與街機音遊 DDR 則是高度動態的——如果你花 5 秒鐘思考下一步怎麼踩，環境早就已經判定你 Miss 撞車了！若環境本身不變，但代理人的績效分數會隨思考時間流逝而扣分，則稱為**半動態 Semidynamic**）。
  6. **離散 vs. 連續 (Discrete vs. Continuous)**：狀態空間、時間流逝、感知與行動是有限可數的離散格點（如棋盤格），還是平滑無窮的連續實數空間（如機械手臂的旋轉角度與力矩）？
  7. **已知 vs. 未知 (Known vs. Unknown)**：請注意，這**不是**環境本身的客觀屬性，而是**「代理人對環境物理定律（狀態轉移機率與回報規則）的主觀知識狀態」**！有可能環境是完全可觀測的，但卻是**未知的（Unknown）**——例如給你玩一款全新的電玩遊戲，整個螢幕畫面你都看得一清二楚（Fully Observable），但在你親自去按按看手把上的 A、B 鍵之前，你根本不知道按哪個鍵是跳、哪個鍵會扣血（此時代理人唯一的辦法就是透過試錯學習 Exploration）。
