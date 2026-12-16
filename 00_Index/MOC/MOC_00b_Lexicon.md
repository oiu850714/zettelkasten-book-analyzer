---
id: MOC_00b_Lexicon
title: "跨文化核心詞彙空缺與語感原語庫 (Cross-Cultural Lexical Gaps & Semantic Primitives) — MOC"
cluster: 00b_Lexicon
layer: upstream
node_count: 55
tags:
  - moc
  - lexicon
  - upstream
  - cross-cultural
---

> 返回全局路由索引：[[Index]] ｜ 上游基礎公理庫：[[MOC_00_Concepts]] ｜ 跨書同構總覽：[[SYN_Index]]

# 00B. 跨文化核心詞彙空缺與語感原語庫 (Cross-Cultural Lexical Gaps & Semantic Primitives)

## 一、結構定位與核心術語白話定義

* **本叢集收錄對象**：涵蓋兩類具備高度思想、制度或生活份量的核心原詞（以歐美英文語境為主，未來可彈性擴充至其他語言）：(1) 中文找不到單一對應詞的**文化性詞彙空缺**（如 `hubris`、`agency`、`acedia`、`ressentiment`）；(2) 中文雖有對應詞，但因高度抽象且長期在母語日常使用中被系統 1 慣性聯想綁死而產生**語義磨損（Semantic Bleaching）**的深層概念（如 `dignity`、`constitute`、`irony`、`sublime`）。
* **與 [[MOC_00_Concepts]] 的分工**：兩者同屬知識圖譜最上游（`layer: upstream`），均供各書系原子卡透過 `extends` 直接依賴。`00_Concepts` 專收跨學科哲學公理、認識論光譜與建模方法論；`00b_Lexicon` 專收「單一跨文化關鍵原詞」的語義座標與翻譯盲區。
* **五個必備語言學白話定義（防遺忘自足說明）**：
  1. **詞彙化（Lexicalization）**：某個文化因為反覆需要拿同一個複雜現象來思考、辯論或寫作，於是把它「壓縮成一個單一高頻詞」。沒被詞彙化不代表另一個文化「不懂」，只是它沒被當成獨立的思維元件來反覆組裝。
  2. **文化性詞彙空缺（Cultural Lacuna / Lexical Gap）**：某個概念在人類的認知與語句層級上完全能用「一整句話」描述清楚，但因為宗教、哲學或社會座標不同（例如中文偏關係與人倫本位，西方偏個體與抽象法則本位），在目標語言裡沒有單一詞彙能直接對應；硬翻成鄰近詞時，原意往往會被扭曲或稀釋。
  3. **可編碼性（Codability）**：衡量一個概念能被多簡短、多高共識地「叫出來」的程度。可編碼性高（單一精準詞彙）的概念在工作記憶裡佔的頻寬極低，能直接當作高層論證的積木（例如西方哲學與文學能直接拿 `hubris` 當因果起點，不必每次從頭解釋半頁）；收進本庫的目的，就是替大腦直接安裝這些外來索引標籤。
  4. **文化厚概念（Thick Concepts，參見 [[CONCEPT-04]]）**：本身同時把「客觀現象描述」與「文化價值評價」不可拆解地綁在一起的詞彙（例如 `hubris`、`integrity`、`entitlement`），也是跨語言翻譯最容易失真與滑向說教的重災區。
  5. **語義磨損／慣性麻痺（Semantic Bleaching / Habituation）**：母語裡高度抽象的詞（如尊嚴、構成、責任）因為從小反覆在日常瑣事中使用，其深層重量逐漸被磨平，且因認知輕鬆度過高（參見 [[KAHNEMAN-04]]）直接觸發系統 1 滑過；刻意借道微陌生的外語原詞，等於人為製造適度的「認知阻力（Cognitive Friction）」，強迫大腦切回系統 2 重新看清概念的抽象骨架。

## 二、圖譜架構紀律：資料層與視圖層解耦（為何重組 MOC 絕不斷鏈）

本叢集嚴格分離「**資料層（卡片檔案與不可變 ID）**」與「**視圖層（MOC 分組目錄）**」，同時貫徹不可變父卡與盧曼式分支原則：

1. **資料層（不可變主鍵，平鋪儲存）**：
   - 所有卡片一律平鋪在單一資料夾 `01_Cards/00b_Lexicon/` 內，檔名與主鍵僅為 `LEX-01.md`、`LEX-02.md`……**檔名與 ID 裡絕不硬編碼 MOC 分區編號，且個別卡片省略 `section` 欄位與重複的父卡規則宣告（DRY 原則）**——純數字 ID（`LEX-NN`）本身即代表不可變基底父卡，帶字母後綴（`LEX-NNa`）即代表盧曼延伸分支卡，分區歸屬的單一真相來源（SSOT）僅存在於本 MOC。
   - 全庫其他書系卡片（如 Sandel、Kahneman、Haidt）連過來時，寫的永遠是 `[[LEX-NN]]`，不依賴它目前排在 MOC 哪一區。
2. **視圖層（MOC 分組標題只是索引清單，隨時可重排擴充）**：
   - 下方的 `0B.1`～`0B.5` 只是本頁的閱讀視圖（類似資料庫 View 或歌單），而非實體資料夾。
   - **情境 A｜重新歸類或從湧現區獨立出新分類（動 View 不動 Data）**：當未來在 `0B.5 湧現區` 累積出足夠多同質卡片（例如關於非人智能的概念）而想新增一個正式分類（例如把新分類定為 `0B.5`，湧現區順延成 `0B.6`）時，只需在本 MOC 裡把對應的 `- [[LEX-NN]] ...` 剪下貼到新標題底下。卡片檔案本身與 ID 紋絲不動，**全庫所有指向 `[[LEX-NN]]` 的雙向連結 100% 不會斷裂**。
   - **情境 B｜同一原詞在未來長出全新維度的體會（不可變父卡＋盧曼式分支）**：每張基底父卡 `LEX-NN` 鎖定原義座標、中西詞彙化落差與中文誤譯盲區，入庫後視為不可變父卡，不反覆改寫正文導致膨脹。未來若隨人生閱歷、新書閱讀、Podcast 或 AI 時代新處境，對某詞長出獨立的新層次體會（例如人類的 `Agency` 演變出「人機混合能動性」），則**不動父卡**，另開分支卡 `LEX-NNa`、`LEX-NNb`，以 `extends: ["[[LEX-NN]]"]` 串接父卡，並可自由將該分支卡掛在新的 MOC 分區下。
3. **標題格式規範**：一律將**英文原詞置前**，後接一句話介面簽章與對比詞，讓大腦先觸發英文原詞的獨立節點，而非先被中文近似詞綁架（例：`LEX-01 Agency — 作為因果起點的主體行動力，而非單純「主動」或「自由」(Agency as Causal Origin vs. Mere Initiative or Freedom)`）。

## 三、Meta 文化背面巡檢表（防範 [[YIYI-01]]「看不到自己的背面」）

為避免掉入「全用歐美座標（看不見中文怎麼切）」或「全用中華座標（把異文化詞硬塞回人倫抽屜，參見 [[HARARI-N04]]）」的雙重盲區，本庫採 [[ADLER-11]] 的中立主題詞彙表思路，並附以下五條文化人類學掃描軸，作為反推自身母語預設的「背面雷達」：

1. **本體最小單位（我是誰？）**：原子化個體（西方）vs. 關係網絡中的角色節點（中華）。
2. **控制與命運觀（人跟不可控世界的關係）**：征服、掌控與追究因果（西方現代）vs. 順應、調和與義命分立（中華）。
3. **規範驅動機制（靠什麼約束行為？）**：罪感與內在良知／契約法治（西方）vs. 恥感、面子與人倫禮法（中華）。
4. **矛盾與衝突觀（遇到張力怎麼處理？）**：二元對撞、把衝突推到極致求突破（西方）vs. 中庸調和、語境彈性與留白（中華）。
5. **交換與計價邊界（什麼能明碼標價？）**：線性時間、契約對等與市場計價（西方現代）vs. 循環時間、人情債與不可明碼標價的「情分」（中華）。

> **實戰提醒（對照鏡像法）**：看西方書、電影或聽 Podcast 時，凡出現「這角色幹嘛這麼固執／把場面搞這麼僵／作者好冷血」的違和感，先別急著歸類對方怪異——反推「我剛剛預設了什麼公理才覺得怪？」，那個摩擦點通常就是母語文化的背面。

## 四、對「四條人類中立軸」的後設邊界警示：AI 與異質智能的打穿與融合

下方 `0B.1`～`0B.4` 四條中立軸雖跳脫了中華 vs. 歐美的單一文化視角，但**本質上依然預設了「觀察者是有肉身、會死亡、經由生物演化而成的人類」**。面對 [[HARARI-N08]] 所指的非有機自主代理人（AI / Alien Intelligence），這套人類座標系本身正被衝擊、打穿甚至重新融合：

* **第三軸（系統／工具）撞穿第一軸（自我／能動性）**：原本工具與系統是無意志的死物，但當 AI 能自主探索人類從未想過的抽象結構（例如獨立構造全新數學概念與證明路徑），非人系統開始呈現某種「非人類尺度的準能動性與知識探索」，迫使人類重新定義什麼是主體、原創與能動性。
* **第三軸（系統）撞穿第二軸（他人／社群）**：原本「他人與社群」預設是同具脆弱性與有限性的同類，但 AI 創造出能高度擬人對話、提供情感與智力協作、卻沒有肉身與死亡恐懼的非人互動對象。
* **第三軸（系統）撞穿第四軸（自然／命運／未知）**：原本「超出人類理解尺度的未知力量」屬於神明、自然或命運，現在卻變成由人類親手造出、但推理過程對人類呈現黑箱不透明的異質智能。

**現行工程處置原則**：在哲學與現實都尚未定型前，不預先硬造看似完美的「後人類終極分類」（避免過度設計 Premature Abstraction）。凡涉及 AI 時代湧現、跨軸融合或衝擊既有四軸的新概念，一律先收錄至 **`0B.5 湧現與待歸類觀察區`**，待累積出清晰形狀後再依第二節「情境 A」重構 MOC 視圖，或依「情境 B」開立盧曼分支卡。

## 五、原子節點目錄（依中立人類處境軸分群）

### 0B.1 人 vs. 自我（Self, Agency & Inner Boundaries）
*探討「我」如何被定義：作為自主起點、構成性連帶、內在完整或被執念佔有的容器。*
- *(交叉引用首號樣板，實體保留於 [[MOC_00_Concepts]])* [[CONCEPT-01]] `[核心]` 橫向人際比較的「傲慢 (arrogance)」vs. 縱向越界失明的「僭妄 (hubris)」：詞源座標、內建反噬與中文翻譯盲區
- [[LEX-01]] `[核心]` Agency — 作為因果起點的主體行動力，而非單純「主動」或「自由」 (Agency as Causal Origin vs. Mere Initiative or Freedom)
- [[LEX-02]] `[核心]` Integrity — 不依賴旁人眼光的結構性完整與內外一致，而非「誠信」或「人際信用」 (Integrity as Structural Wholeness vs. Interpersonal Honesty)
- [[LEX-03]] `[核心]` Dignity — 與地位、成敗及他人面子完全脫鉤的內在固有尊嚴 (Inherent Dignity Decoupled from Social Status and Face)
- [[LEX-04]] `[核心]` Possess — 法律排他支配與「被內在力量反過來接管」的一體兩面 (Possess: Total Ownership vs. Being Taken Over from Within)
  - [[LEX-04a]] `[機制]` Possessive — 「佔有欲」如何把人或作品降格為私人財產，並反噬成對失控的焦慮 (Possessive: Treating People or Creations as Private Property and the Backlash of Control Anxiety)
- [[LEX-05]] `[核心]` Constitute — 抽掉便不再是其所是的「本質構成」，而非零件拼裝或外在因果 (Constitute: Essential Identity-Making vs. Mechanical Assembly or External Causation)
- [[LEX-06]] `[核心]` Attachment — 健康的深層依附與病態的抓著不放，共用同一套心理黏著機制 (Attachment: How Healthy Bonding and Painful Clinging Share the Same Glue)
- [[LEX-07]] `[核心]` Acedia — 對存在意義與生命張力的深度精神麻木，而非單純偷懶 (Acedia: Spiritual Numbness Toward Meaning vs. Mere Physical Laziness)
- [[LEX-17]] `[核心]` Humility — 清醒看見自身有限性與運氣成分的「謙卑」，而非社交客氣或自我貶低 (Humility: Knowing Your True Limits and the Role of Luck vs. Acting Small or Polite)
- [[LEX-27]] `[核心]` Indebted / Indebtedness — 看見自己承接自他人與機運的「受恩與虧欠意識」 (Indebtedness: Knowing What You Have Is Partly Owed to Others and Good Fortune)
- [[LEX-28]] `[核心]` Self-made / Self-made Myth — 誇大個人獨立造就、抹除運氣與公共支撐的「白手起家神話」 (Self-made Myth: Believing You Built Your Success Entirely Alone, Owing Nothing to Others)
- [[LEX-29]] `[核心]` Autonomy vs. Heteronomy — 靠理性自我立法的「自律」vs. 受外力與慾望擺布的「他律」 (Autonomy vs. Heteronomy: Acting from Your Own Reasoned Law vs. Being Pushed by Desires or Pressure)
- [[LEX-30]] `[核心]` Categorical vs. Hypothetical — 不講條件的「定言原則」vs. 交換手段的「假言規則」 (Categorical vs. Hypothetical: Unconditional Duties vs. Conditional Rules for a Wanted Result)
- [[LEX-33]] `[核心]` Unencumbered vs. Encumbered — 想像中抽離一切羈絆的「無負荷自我」vs. 承載關係與歷史的「構成性自我」 (Unencumbered vs. Encumbered Self: A Fantasy Self Free of Unchosen Ties vs. a Real Person Shaped by History)
- [[LEX-52]] `[核心]` Mastery / Drive to Mastery — 企圖把自然、生命與不確定性徹底納入掌控的「主宰欲」 (Drive to Mastery: The Relentless Urge to Control, Engineer, and Perfect Every Part of Life)

### 0B.2 人 vs. 他人與社群（Others, Community & Moral Claims）
*探討個體與社群之間的邊界、歸責、應得感、權力反噬與展演互動。*
- [[LEX-08]] `[核心]` Accountability — 清楚邊界、公開對帳與承擔結果的可歸責性，而非模糊的人情「負責」 (Accountability: Clear Boundaries and Answering for Results vs. Vague Duty)
- [[LEX-09]] `[核心]` Entitlement — 從制度上的「法定領取資格」，延伸到「理所當然覺得世界欠我」的心態 (Entitlement: Legal Right vs. Believing the World Owes You Special Treatment)
- [[LEX-10]] `[核心]` Resentment vs. Ressentiment — 日常「積怨不甘」與哲學「弱者靠反轉善惡標準報復強者」的雙層對照 (Resentment vs. Ressentiment: Everyday Bitterness vs. Moral Revenge That Flips Good and Evil)
- [[LEX-18]] `[核心]` Ethos — 一個群體、組織或時代骨子裡真正信奉並主導日常選擇的「底層精神氣質」 (Ethos: The Deep Shared Spirit and Unwritten Values Guiding a Group or Era)
- [[LEX-20]] `[核心]` Solidarity — 基於命運共同體與互負責任的「團結與休戚與共」 (Solidarity: Standing Together Because We Share a Common Fate, Not Out of Pity)
- [[LEX-21]] `[核心]` Common Good — 養護人與人之間關係品質的「共同善」 (Common Good: Caring for the Shared Bonds and Civic Life That No One Can Own Alone)
- [[LEX-22]] `[核心]` Civic / Civic Virtue — 作為共同體成員參與並維護公共生活的「公民身份與公民德行」 (Civic & Civic Virtue: Stepping Out of the Consumer Role to Care for Shared Public Life)
- [[LEX-24]] `[核心]` Desert / Moral Desert — 在道德上真正配得獎懲的「道德應得」 (Moral Desert: What a Person Truly Deserves Morally Beyond Legal Rules)
- [[LEX-26]] `[核心]` Deliberation / Deliberate — 公民之間透過理性對話與傾聽來共同權衡的「深思熟慮與公共審議」 (Deliberation: Weighing Reasons Together Openly, Willing to Change Minds)
- [[LEX-32]] `[核心]` Honorific — 透過分配資源或頭銜來公開表態「社會崇尚什麼價值」的榮譽性質 (Honorific: Giving a Role or Award That Also Declares What a Community Values)
- [[LEX-35]] `[核心]` Reciprocity — 基於平等尊重與相稱回饋的「互惠」 (Reciprocity: Fair Exchange of Help and Respect Between People on Equal Footing)
- [[LEX-43]] `[核心]` Expressive — 不只看實際效果、更用來公開傳遞社會態度的「表現性的／表態功能」 (Expressive: Declaring a Moral Attitude or Public Judgment, Not Just Aiming for a Practical Result)
- [[LEX-45]] `[核心]` Humiliation — 公開無視並踐踏固有尊嚴、把人當成次等品對待的「屈辱與受辱感」 (Humiliation: The Painful Feeling of Having Your Inherent Dignity Trampled on and Being Treated as Inferior)
- [[LEX-48]] `[核心]` Condescension / Condescending — 表面客氣、骨子裡居高臨下施捨耐心的「屈尊俯就」 (Condescension: Talking Down to Someone with a Polite Smile, as If You Are Much Smarter or Better)
- [[LEX-50]] `[核心]` Valorize — 替某種特質或工作「抬高道德身價、賦予崇高光環」的價值拔高 (Valorize: To Praise and Elevate a Skill, Job, or Way of Life So Society Treats It as Deeply Admirable)
- [[LEX-51]] `[核心]` Esteem / Social Esteem & Recognition — 渴望被平等他人看見貢獻與價值的「社會敬重與承認」 (Social Esteem & Recognition: Being Genuinely Respected by Your Community for Who You Are and What You Contribute)

### 0B.3 人 vs. 系統、工具與市場（Systems, Institutions & Markets）
*探討人造制度、規則、量化指標、金錢與演算法如何反過來塑造或異化人類。*
- [[LEX-11]] `[核心]` Alienation — 人造系統反過來支配創造者的結構斷裂，以及「適度封裝」與「徹底失感」的邊界 (Alienation: When Human-Made Systems Turn Against Their Creators and Disconnect Us from Reality)
- [[LEX-19]] `[核心]` Ideology — 規範資源與權力分配、落地為制度並替「理想與現實裂縫」進行正當化掩護的系統化觀念劇本 (Ideology: A System of Beliefs That Shapes Power, Runs Institutions, and Justifies the Gap Between Ideal and Reality)
- [[LEX-25]] `[核心]` Arbitrary / Moral Arbitrariness — 在道德上毫無正當理由的「武斷與道德任意性」 (Moral Arbitrariness: Factors Based on Chance or Whim with No Fair Moral Reason)
- [[LEX-34]] `[核心]` Coercion / Duress — 表面同意底下的「脅迫與結構性逼迫」 (Coercion & Duress: Pressuring Someone into a Choice So Their 'Yes' Is Not Truly Free)
- [[LEX-36]] `[核心]` Paternalism — 以「為你好」之名替成年人做決定的「家長主義」 (Paternalism: Limiting People's Freedom 'for Their Own Good,' Like a Parent Deciding for a Child)
- [[LEX-37]] `[核心]` Commensurable / Incommensurable — 能否換算成同一把尺來量度的「可通約性 vs. 不可通約性」 (Commensurable vs. Incommensurable: Whether Different Values Can Be Measured on One Single Scale)
- [[LEX-38]] `[核心]` Corruption / Corrupt — 塞入錯誤評價尺度導致事物本質變質的「腐蝕與變質」 (Corruption: Changing and Spoiling the True Meaning of Something by Judging It with the Wrong Measure)
- [[LEX-39]] `[核心]` Commodification / Commodify — 把原本不該交易的事物拉進市場定價的「商品化」 (Commodification: Turning Things Never Meant to Be Bought and Sold into Market Items)
- [[LEX-40]] `[核心]` Degradation / Degrade / Demean — 把高階價值或人往低處踩、損害固有尊嚴的「貶損與降格」 (Degradation: Treating a Person or a Noble Value as Less Worthy Than It Really Is)
- [[LEX-41]] `[核心]` Crowd out — 外在金錢或規則誘因反過來把內在善意趕走的「排擠效應」 (Crowd out: When Money or Material Rewards Push Away People's Inner Goodwill and Sense of Duty)
- [[LEX-42]] `[核心]` Triumphalism / Market Triumphalism — 認為贏了就代表絕對真理、市場無所不能的「凱旋主義與市場勝利論」 (Triumphalism: The Proud Belief That One System Has Won History and Can Solve Everything)
- [[LEX-44]] `[核心]` Merit / Meritocracy — 以才能與努力分配地位、卻容易演變成贏家暴政的「才德與才德至上制」 (Meritocracy: A System Rewarding Talent and Effort That Can Breed Arrogance in Winners and Shame in Losers)
- [[LEX-46]] `[核心]` Technocracy / Technocratic — 把政治與價值問題通通偽裝成「專家算術題」的技術官僚治國 (Technocracy: Rule by Experts Who Treat Big Moral and Political Choices as Neutral Technical Problems)
- [[LEX-47]] `[核心]` Credentialism — 把「學歷與證照」當成篩選人格與社會地位門票的文憑主義 (Credentialism: Judging People's Worth and Fitness for Respect Mainly by Their Degrees and Certificates)

### 0B.4 人 vs. 自然、時間與命運（Nature, Time, Tragedy & Fate）
*探討面對不可控、有限性、受苦、死亡與超出人類尺度的力量時，不同文化的安頓與美學張力。*
- [[LEX-12]] `[核心]` Sublime — 面對遠超人類尺度的宏大與危險時，同時感到「戰慄恐懼」與「靈魂震撼」的崇高感 (Sublime: Awe Mixed with Fear Before Something Far Larger Than Human Scale)
- [[LEX-13]] `[核心]` Catharsis — 在藝術的安全距離內直面最痛的張力後，心裡堵住的情緒自然被沖通的悲劇洗滌感 (Catharsis: The Quiet Emotional Release That Comes as a Byproduct of Facing Deep Pain Safely Through Art)
- [[LEX-14]] `[核心]` Pathos — 面對不可抗拒命運時的「受苦質地與悲愴重量」，而非廉價賣慘 (Pathos: The Deep Weight of Human Suffering and Vulnerability Before Fate)
- [[LEX-15]] `[核心]` Irony — 命運、預期與現實之間的「結構性錯位悖論」，而非單純「嘲諷挖苦」 (Irony: A Sharp Twist Between Expectation, Effort, and Reality vs. Mere Sarcasm)
- [[LEX-16]] `[核心]` Resignation — 看清現實無力改變、放棄掙扎後的「灰暗平靜認命」，而非「辭職」或豁達「看開」 (Resignation: Quiet, Joyless Acceptance After Giving Up the Fight vs. Peaceful Letting Go)
- [[LEX-23]] `[核心]` Contingency / Contingent — 非必然、取決於機運與條件的「偶然性與非必然性」 (Contingency: The Fact That Things Could Have Turned Out Very Differently by Chance)
- [[LEX-31]] `[核心]` Telos / Teleological — 追問事物「本質上是為了什麼而存在」的目的論 (Telos: The Essential Purpose That Defines What a Thing or Practice Is Really For)
- [[LEX-49]] `[核心]` Providential / Providentialism — 把人間成敗當成「老天或市場替善惡打分數」的宿命賞罰觀 (Providentialism: The Belief That Good Fortune Is a Cosmic Reward for Virtue and Misfortune Is Deserved)
- [[LEX-53]] `[核心]` Giftedness / Sense of Giftedness — 體認生命與天賦「不是自己掙來的禮物」的恩賜意識 (Sense of Giftedness: Seeing Our Talents and Lives as Gifts We Received Freely, Not Products We Engineered)
- [[LEX-54]] `[核心]` Unbidden / Openness to the Unbidden — 對「不請自來的意外與生命驚喜」保持敞開 (Openness to the Unbidden: Staying Welcoming to What Arrives Unexpectedly Without Trying to Pre-Order It)

### 0B.5 湧現與待歸類觀察區（Emergent, Cross-Axis & Post-Human / AI Frontier）
*保留給目前無法乾淨歸入上述四軸、跨軸融合、當代生活新詞，以及 AI／異質智能時代正在衝擊既有分類邊界的概念；待累積足夠節點後於盤點重構時昇華為獨立分區。*
- *(待收錄)*

## 六、日常使用與動態擴充方案（Podcast／文章逐字稿掃描）

本詞庫不只在讀完一整本書時更新，更適合作為日常聽英文 Podcast、讀深度長文或看訪談時的「**實戰語感雷達**」。將逐字稿或原文貼給 AI 時，依以下三步驟運作：

1. **舊詞實戰標記（語境複習）**：掃描逐字稿裡出現的既有 `LEX-` 詞彙，指出講者在真實口語或論辯裡怎麼使用這些字（扮演什麼語氣齒輪、針對哪種對象），透過真實輸入自然強化語感，無須死背單字表。
2. **盧曼分支延伸（舊詞長出新維度）**：若講者把既有詞彙推向新領域或切出新視角（例如把政治哲學詞彙延伸到 AI、軟體工程或當代職場心理），不動父卡，另開 `LEX-XXa` 分支卡以 `extends` 串接。
3. **新詞候選捕獲（增量擴充）**：篩出逐字稿裡反覆撐起論點的全新深刻概念，先以「一句話摘要＋出現情境」列成簡短候選清單，由使用者篩選後再決定升級成正式卡片。
