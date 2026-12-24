---
id: Index
title: "Personal Knowledge Graph: Master Index & Routing Table"
tags:
  - index
  - moc
---

# Personal Knowledge Graph: Master Index & Routing Table (卡片盒全局路由索引)

本檔案為 `zettelkasten-book-analyzer` 的**第一階段必載路由中心 (Stage-1 Routing Index)**。
全知識庫採用有型別關聯知識圖譜（Typed Knowledge Graph）組織，將「全局路由索引 (`00_Index/Index.md`)」、「書系 MOC (`00_Index/MOC/MOC_*.md`)」、「跨書同構與辯證卡 (`02_Synthesis/SYN_*.md`)」與「單一原子卡片 (`01_Cards/<Cluster>/<NODE-ID>.md`)」分離儲存。

## 一、 知識層級定位與全局書系總覽

1. **底層基石書 (Foundational Base Layer)**：提供跨領域公理、形式邏輯、數學結構、理性決策或元方法論的著作。
2. **衍生與領域應用書／作品 (Derived / Applied Layer & Narrative Works)**：承接底層基石書的推論框架，在特定現象（如市場邊界、基因工程、資訊網路、青少年心理、通俗哲學）或敘事作品（文學、動畫／電影）進行實例化與極端邊界壓力測試。
3. **上游源頭與待讀延伸指標 (Upstream & Future Pointers)**：標記更深層的理論源頭或未來計畫推進的進階領域。

| 編號 | 書系 MOC 與卡片目錄 | 書籍／作品叢集名稱 | 層級定位 | 核心跨域角色 |
| :--- | :--- | :--- | :--- | :--- |
| **00** | [[MOC_00_Concepts]] (`01_Cards/00_Concepts/`) | **跨書共用上游基礎原語庫 (Upstream Concepts & Primitives)** | 上游基礎原語層 (`upstream`) | 無單一書系歸屬之古希臘／哲學原語、關鍵詞詞源辨析與跨學科公理（如 `arrogance` vs. `hubris`） |
| **00B** | [[MOC_00b_Lexicon]] (`01_Cards/00b_Lexicon/`) | **跨文化核心詞彙空缺與語感原語庫 (Cross-Cultural Lexical Gaps & Semantic Primitives)** | 上游基礎原語層 (`upstream`) | 西方核心厚概念與中文文化性詞彙空缺（Cultural Lacuna）、不可變父卡＋盧曼式分支演化、中立人類處境四軸與 AI 湧現觀察區 |
| **01** | [[MOC_01_Sandel]] (`01_Cards/01_Sandel/`) | **Michael Sandel 政治哲學系列**（《正義》、《錢買不到的東西》、《反對完美》、《成功的反思》） | 底層基石 + 衍生應用 + 上游指標 | 價值不可通約性、目的論 (*Telos*)、道德任意性與市場邊界審計 |
| **02** | [[MOC_02_Harari]] (`01_Cards/02_Harari/`) | **Yuval Noah Harari 歷史與資訊網路系列**（《人類大歷史》、《人類大命運》、《21堂課》、《連結》） | 底層基石 + 衍生演進 | 互為主體虛構故事、官僚分類抽屜、資訊網路秩序 vs. 真相、自我修正機制 |
| **03** | [[MOC_03_Haidt]] (`01_Cards/03_Haidt/`) | **Jonathan Haidt《失控的焦慮世代》** | 衍生應用層 | 演化心理學、反脆性、防禦模式與多代理人集體行動陷阱 |
| **04** | [[MOC_04_Adler]] (`01_Cards/04_Adler/`) | **Mortimer Adler《如何閱讀一本書》** | 元方法論層 (Meta-Methodology) | 字義共識 (Coming to Terms)、分析閱讀三階段與 AI 時代主題閱讀重構 |
| **05** | [[MOC_05_Munger]] (`01_Cards/05_Munger/`) | **Charlie Munger《窮查理的普通常識》** | 跨學科決策與心理基石 | 多元思維模型格柵、逆向思考、底層金融機制與誤判心理學 25 傾向 |
| **06** | [[MOC_06_Rowling]] (`01_Cards/06_Rowling/`) | **J.K. Rowling《哈利波特》本傳系列** | 衍生應用／文學倫理與權力病理模型 | 主體選擇高於天賦、死亡接納 vs. 分靈體異化、官僚體制傲慢與盲視 |
| **07A** | [[MOC_07a_Epp]] (`01_Cards/07a_Epp/`) | **Susanna S. Epp《Discrete Mathematics》** | 形式邏輯與證明底層基石 | 逆否等價、量詞邏輯、反證法、迴圈不變量、商集抽象、偏序集、不可判定性 |
| **07B** | [[MOC_07b_Friedberg]] (`01_Cards/07b_Friedberg/`) | **Friedberg et al.《Linear Algebra》** | 線性結構與高維空間底層基石 | 基底與維度、Rank-Nullity 降維失真、結構同構、基底轉換不變量（含禁用限制） |
| **08** | [[MOC_08_AIMA]] (`01_Cards/08_AIMA/`) | **Russell & Norvig《AIMA》(前 3 章)** | 智慧體與計算搜尋底層基石 | 理性代理人、環境正交分類、控制論同構、組合爆炸與 $A^*$ 普適序列決策 |
| **09** | [[MOC_09_Manson]] (`01_Cards/09_Manson/`) | **Mark Manson《The Subtle Art...》** | 衍生應用／存在主義與斯多葛通俗轉譯 | 四大上游哲學還原、有限存在頻寬、後設情緒正回饋、Fault vs. Responsibility |
| **10** | [[MOC_10_Cpp]] (`01_Cards/10_Cpp/`) | **C++ 經典系列 (Meyers / Josuttis / Vandevoorde)** | 形式抽象與系統工程底層基石 | `Zero-Cost Abstractions`、`RAII`、`Class Invariants & UB`、`Reference Aliasing`、`Happens-Before` Poset |
| **11** | [[MOC_11_Ikuhara]] (`01_Cards/11_Ikuhara/`) | **幾原邦彥《迴轉企鵝罐》(Mawaru Penguindrum)** | 衍生應用／敘事作品哲學社會學模型 | 優績羞辱與無用階級抹除、高壓育兒、教條劇本崇拜、跨世代原罪連帶、負面效益主義 vs. 休戚與共 |
| **12** | [[MOC_12_Chazelle]] (`01_Cards/12_Chazelle/`) | **Damien Chazelle《進擊的鼓手》&《樂來越愛你》** | 衍生應用／敘事作品哲學與美學模型 | 藝術目的論 (*Telos*)、自我工具化 vs. 構成性敘事自我、機會成本與跨時空關係印記 |
| **13** | [[MOC_13_Kahneman]] (`01_Cards/13_Kahneman/`) | **Daniel Kahneman《快思慢想》(Thinking, Fast and Slow)** | 認知與決策底層基石 | 雙系統運作與最省力法則、認知輕鬆度與問題替換、抽樣與貝氏診斷力、定錨與可得性瀑布、風險政治認識論、均值回歸與統一收縮預測 |
| **14** | [[MOC_14_EdwardYang]] (`01_Cards/14_EdwardYang/`) | **楊德昌《一一》(Yi Yi, 2000)** | 衍生應用／敘事作品哲學與感性基石模型 | 一半的真相與視角盲區、反對無負荷自我與重活幻滅、日常重複的資本主義錯覺、無條件接納與青春現實啟蒙、二手知識警鐘 |

* **跨書同構與辯證連線庫**：[[SYN_Index]] (`02_Synthesis/`)（收錄已驗證之跨學科結構同構與正交視角辯證審查，作為 Step 3 合成標竿）。

---

## 二、 個人記憶邊界與節點使用限制 (Mandatory Usage Constraints)

在進行第二階段選取卡片與第三階段合成（Step 3: Zettelkasten Network Synthesis）時，**必須嚴格遵守以下邊界限制**：

1. **[[MOC_07b_Friedberg]] 禁用與輕量限制**：
   - **[[FRIEDBERG-01]] ~ [[FRIEDBERG-06]]**：可調用作為結構同構基石，但須通過嚴格的形式映射審查，嚴禁對純人文敘事進行牽強附會的「詩意數學比喻」。
   - **[[FRIEDBERG-07]]（特徵值/對角化解耦）與 [[FRIEDBERG-08]]（內積空間/正交投影）**：使用者記憶已淡化，**僅可輕量點到為止引用**，不可展開繁瑣代數細節。
   - **[[FRIEDBERG-09]] ~ [[FRIEDBERG-14]]（Riesz 表示定理、伴隨算子、譜定理、SVD、二次型）**：屬於 AI 預先整理的存檔，使用者目前已遺忘，**嚴格禁止在卡片盒脈絡合成中主動調用**（除非使用者未來在對話中明確要求複習線性代數後半部）。
2. **[[MOC_08_AIMA]] 內部證明深度限制**：
   - **[[AIMA-08]]、[[AIMA-09]]、[[AIMA-10]]** 節點的高層概念（如 $f(n)=g(n)+h(n)$ 前瞻與回顧雙重視角、問題鬆弛超圖、偏序格支配、記憶體受限剪枝 `SMA*`、元層級狀態空間）可正常調用；但**其內部細部數學證明為 AI 補齊之鷹架，使用者已淡忘，合成時請聚焦於高階演算法結構洞見，勿強行展開底層形式證明細節**。
3. **拒絕無實質解釋力的「跳太遠」硬湊比喻**：
   - 嚴禁將線性代數、離散數學或 C++ 語法（如 `Move Semantics`、`Rank-Nullity`）強行套用在純文學／動畫的情感救贖或倫理象徵上。跨領域連結必須具備真實的解釋增益（Explanatory Gain），若人文社科、心理學與文學模型（如 Sandel, Harari, Manson, Munger, Harry Potter）已能精準且自洽地解釋，優先使用同域或鄰近領域模型。

---

## 三、 全局原子節點輕量路由表 (Compact Node Directory)

分析新書或新作品時，請先掃描下方全庫節點標題，挑選出 **5 至 12 張**最能產生「底層溯源」、「跨領域結構同構」或「辯證張力碰撞」的原子卡片（或對應 `MOC_*.md`），再透過 Obsidian MCP (`obsidian_read_note`) 批次載入讀取完整定義。（註：未來當全庫卡片超過約 800～1,000 張時，可將本區收斂至各書系 MOC，讓本檔維持純兩跳路由索引，詳見 `STYLE_GUIDE.md` 第六節。）

### 00. 跨書共用上游基礎原語庫 ([[MOC_00_Concepts]] (`01_Cards/00_Concepts/`))
- [[CONCEPT-01]] `[核心]` 橫向人際比較的「傲慢 (arrogance)」vs. 縱向越界失明的「僭妄 (hubris)」：詞源座標、內建反噬與中文翻譯盲區 (Interpersonal Arrogance vs. Ontological Hubris: Coordinate Axes, Built-In Nemesis, and Chinese Translation Blind Spots)
- [[CONCEPT-02]] `[核心]` 決策與社會科學建模的三元架構：嚴格區分規範性（理想公理）、描述性（真實行為）與處方性（有限人類工程工具）模型 (The Normative–Descriptive–Prescriptive Triad in Decision Science: Distinguishing Ideal Axioms, Actual Behavior, and Pragmatic Interventions)
- [[CONCEPT-03]] `[核心]` 休謨定律（純實然推不出應然）的形式邏輯穩固性、三大哲學反擊的真實邊界與康德逆向原則「應然蘊含能然」 (The Logical Robustness of Hume's Law, the Limits of Counter-Arguments, and Kant's Reverse Principle 'Ought Implies Can')
- [[CONCEPT-04]] `[核心]` 「厚概念（Thick Concepts）」瓦解邏輯實證論的「事實／價值硬二分法」：描述與評價的不可拆解糾纏與認識論價值 (Thick Concepts Collapse the Positivist Hard Fact–Value Dichotomy: Irreducible Entanglement and Epistemic Values)
- [[CONCEPT-05]] `[核心]` 心理物理學（Psychophysics）揭露人類感官本質為「相對變化偵測器」而非絕對量尺：刺激變動與感官適應的底層規律 (Psychophysics: Human Perception Operates as a Relative Change-Detector Rather Than an Absolute Measuring Instrument)
- [[CONCEPT-06]] `[核心]` 衝突的四層認識論光譜：區分同框架邏輯矛盾、價值多元兩難、跨典範不可通約性（含框架重構）與範疇錯誤 (The Four-Tier Epistemological Spectrum of Conflict: Distinguishing Logical Contradiction, Value Pluralism, Paradigm Incommensurability & Reframing, and Category Mistakes)

### 00B. 跨文化核心詞彙空缺與語感原語庫 ([[MOC_00b_Lexicon]] (`01_Cards/00b_Lexicon/`))
- *(首號樣板交叉引用 [[CONCEPT-01]] `hubris`)*
- [[LEX-01]] `[核心]` Agency — 作為因果起點的主體行動力，而非單純「主動」或「自由」 (Agency as Causal Origin vs. Mere Initiative or Freedom)
- [[LEX-02]] `[核心]` Integrity — 不依賴旁人眼光的結構性完整與內外一致，而非「誠信」或「人際信用」 (Integrity as Structural Wholeness vs. Interpersonal Honesty)
- [[LEX-03]] `[核心]` Dignity — 與地位、成敗及他人面子完全脫鉤的內在固有尊嚴 (Inherent Dignity Decoupled from Social Status and Face)
- [[LEX-04]] `[核心]` Possess — 法律排他支配與「被內在力量反過來接管」的一體兩面 (Possess: Total Ownership vs. Being Taken Over from Within)
- [[LEX-04a]] `[機制]` Possessive — 「佔有欲」如何把人或作品降格為私人財產，並反噬成對失控的焦慮 (Possessive: Treating People or Creations as Private Property and the Backlash of Control Anxiety)
- [[LEX-05]] `[核心]` Constitute — 抽掉便不再是其所是的「本質構成」，而非零件拼裝或外在因果 (Constitute: Essential Identity-Making vs. Mechanical Assembly or External Causation)
- [[LEX-06]] `[核心]` Attachment — 健康的深層依附與病態的抓著不放，共用同一套心理黏著機制 (Attachment: How Healthy Bonding and Painful Clinging Share the Same Glue)
- [[LEX-07]] `[核心]` Acedia — 對存在意義與生命張力的深度精神麻木，而非單純偷懶 (Acedia: Spiritual Numbness Toward Meaning vs. Mere Physical Laziness)
- [[LEX-08]] `[核心]` Accountability — 清楚邊界、公開對帳與承擔結果的可歸責性，而非模糊的人情「負責」 (Accountability: Clear Boundaries and Answering for Results vs. Vague Duty)
- [[LEX-09]] `[核心]` Entitlement — 從制度上的「法定領取資格」，延伸到「理所當然覺得世界欠我」的心態 (Entitlement: Legal Right vs. Believing the World Owes You Special Treatment)
- [[LEX-10]] `[核心]` Resentment vs. Ressentiment — 日常「積怨不甘」與哲學「弱者靠反轉善惡標準報復強者」的雙層對照 (Resentment vs. Ressentiment: Everyday Bitterness vs. Moral Revenge That Flips Good and Evil)
- [[LEX-11]] `[核心]` Alienation — 人造系統反過來支配創造者的結構斷裂，以及「適度封裝」與「徹底失感」的邊界 (Alienation: When Human-Made Systems Turn Against Their Creators and Disconnect Us from Reality)
- [[LEX-12]] `[核心]` Sublime — 面對遠超人類尺度的宏大與危險時，同時感到「戰慄恐懼」與「靈魂震撼」的崇高感 (Sublime: Awe Mixed with Fear Before Something Far Larger Than Human Scale)
- [[LEX-13]] `[核心]` Catharsis — 在藝術的安全距離內直面最痛的張力後，心裡堵住的情緒自然被沖通的悲劇洗滌感 (Catharsis: The Quiet Emotional Release That Comes as a Byproduct of Facing Deep Pain Safely Through Art)
- [[LEX-14]] `[核心]` Pathos — 面對不可抗拒命運時的「受苦質地與悲愴重量」，而非廉價賣慘 (Pathos: The Deep Weight of Human Suffering and Vulnerability Before Fate)
- [[LEX-15]] `[核心]` Irony — 命運、預期與現實之間的「結構性錯位悖論」，而非單純「嘲諷挖苦」 (Irony: A Sharp Twist Between Expectation, Effort, and Reality vs. Mere Sarcasm)
- [[LEX-16]] `[核心]` Resignation — 看清現實無力改變、放棄掙扎後的「灰暗平靜認命」，而非「辭職」或豁達「看開」 (Resignation: Quiet, Joyless Acceptance After Giving Up the Fight vs. Peaceful Letting Go)
- [[LEX-17]] `[核心]` Humility — 清醒看見自身有限性與運氣成分的「謙卑」，而非社交客氣或自我貶低 (Humility: Knowing Your True Limits and the Role of Luck vs. Acting Small or Polite)
- [[LEX-18]] `[核心]` Ethos — 一個群體、組織或時代骨子裡真正信奉並主導日常選擇的「底層精神氣質」 (Ethos: The Deep Shared Spirit and Unwritten Values Guiding a Group or Era)
- [[LEX-19]] `[核心]` Ideology — 規範資源與權力分配、落地為制度並替「理想與現實裂縫」進行正當化掩護的系統化觀念劇本 (Ideology: A System of Beliefs That Shapes Power, Runs Institutions, and Justifies the Gap Between Ideal and Reality)
- [[LEX-20]] `[核心]` Solidarity — 基於命運共同體與互負責任的「團結與休戚與共」 (Solidarity: Standing Together Because We Share a Common Fate, Not Out of Pity)
- [[LEX-21]] `[核心]` Common Good — 養護人與人之間關係品質的「共同善」 (Common Good: Caring for the Shared Bonds and Civic Life That No One Can Own Alone)
- [[LEX-22]] `[核心]` Civic / Civic Virtue — 作為共同體成員參與並維護公共生活的「公民身份與公民德行」 (Civic & Civic Virtue: Stepping Out of the Consumer Role to Care for Shared Public Life)
- [[LEX-23]] `[核心]` Contingency / Contingent — 非必然、取決於機運與條件的「偶然性與非必然性」 (Contingency: The Fact That Things Could Have Turned Out Very Differently by Chance)
- [[LEX-24]] `[核心]` Desert / Moral Desert — 在道德上真正配得獎懲的「道德應得」 (Moral Desert: What a Person Truly Deserves Morally Beyond Legal Rules)
- [[LEX-25]] `[核心]` Arbitrary / Moral Arbitrariness — 在道德上毫無正當理由的「武斷與道德任意性」 (Moral Arbitrariness: Factors Based on Chance or Whim with No Fair Moral Reason)
- [[LEX-26]] `[核心]` Deliberation / Deliberate — 公民之間透過理性對話與傾聽來共同權衡的「深思熟慮與公共審議」 (Deliberation: Weighing Reasons Together Openly, Willing to Change Minds)
- [[LEX-27]] `[核心]` Indebted / Indebtedness — 看見自己承接自他人與機運的「受恩與虧欠意識」 (Indebtedness: Knowing What You Have Is Partly Owed to Others and Good Fortune)
- [[LEX-28]] `[核心]` Self-made / Self-made Myth — 誇大個人獨立造就、抹除運氣與公共支撐的「白手起家神話」 (Self-made Myth: Believing You Built Your Success Entirely Alone, Owing Nothing to Others)
- [[LEX-29]] `[核心]` Autonomy vs. Heteronomy — 靠理性自我立法的「自律」vs. 受外力與慾望擺布的「他律」 (Autonomy vs. Heteronomy: Acting from Your Own Reasoned Law vs. Being Pushed by Desires or Pressure)
- [[LEX-30]] `[核心]` Categorical vs. Hypothetical — 不講條件的「定言原則」vs. 交換手段的「假言規則」 (Categorical vs. Hypothetical: Unconditional Duties vs. Conditional Rules for a Wanted Result)
- [[LEX-31]] `[核心]` Telos / Teleological — 追問事物「本質上是為了什麼而存在」的目的論 (Telos: The Essential Purpose That Defines What a Thing or Practice Is Really For)
- [[LEX-32]] `[核心]` Honorific — 透過分配資源或頭銜來公開表態「社會崇尚什麼價值」的榮譽性質 (Honorific: Giving a Role or Award That Also Declares What a Community Values)
- [[LEX-33]] `[核心]` Unencumbered vs. Encumbered — 想像中抽離一切羈絆的「無負荷自我」vs. 承載關係與歷史的「構成性自我」 (Unencumbered vs. Encumbered Self: A Fantasy Self Free of Unchosen Ties vs. a Real Person Shaped by History)
- [[LEX-34]] `[核心]` Coercion / Duress — 表面同意底下的「脅迫與結構性逼迫」 (Coercion & Duress: Pressuring Someone into a Choice So Their 'Yes' Is Not Truly Free)
- [[LEX-35]] `[核心]` Reciprocity — 基於平等尊重與相稱回饋的「互惠」 (Reciprocity: Fair Exchange of Help and Respect Between People on Equal Footing)
- [[LEX-36]] `[核心]` Paternalism — 以「為你好」之名替成年人做決定的「家長主義」 (Paternalism: Limiting People's Freedom 'for Their Own Good,' Like a Parent Deciding for a Child)
- [[LEX-37]] `[核心]` Commensurable / Incommensurable — 能否換算成同一把尺來量度的「可通約性 vs. 不可通約性」 (Commensurable vs. Incommensurable: Whether Different Values Can Be Measured on One Single Scale)
- [[LEX-38]] `[核心]` Corruption / Corrupt — 塞入錯誤評價尺度導致事物本質變質的「腐蝕與變質」 (Corruption: Changing and Spoiling the True Meaning of Something by Judging It with the Wrong Measure)
- [[LEX-39]] `[核心]` Commodification / Commodify — 把原本不該交易的事物拉進市場定價的「商品化」 (Commodification: Turning Things Never Meant to Be Bought and Sold into Market Items)
- [[LEX-40]] `[核心]` Degradation / Degrade / Demean — 把高階價值或人往低處踩、損害固有尊嚴的「貶損與降格」 (Degradation: Treating a Person or a Noble Value as Less Worthy Than It Really Is)
- [[LEX-41]] `[核心]` Crowd out — 外在金錢或規則誘因反過來把內在善意趕走的「排擠效應」 (Crowd out: When Money or Material Rewards Push Away People's Inner Goodwill and Sense of Duty)
- [[LEX-42]] `[核心]` Triumphalism / Market Triumphalism — 認為贏了就代表絕對真理、市場無所不能的「凱旋主義與市場勝利論」 (Triumphalism: The Proud Belief That One System Has Won History and Can Solve Everything)
- [[LEX-43]] `[核心]` Expressive — 不只看實際效果、更用來公開傳遞社會態度的「表現性的／表態功能」 (Expressive: Declaring a Moral Attitude or Public Judgment, Not Just Aiming for a Practical Result)
- [[LEX-44]] `[核心]` Merit / Meritocracy — 以才能與努力分配地位、卻容易演變成贏家暴政的「才德與才德至上制」 (Meritocracy: A System Rewarding Talent and Effort That Can Breed Arrogance in Winners and Shame in Losers)
- [[LEX-45]] `[核心]` Humiliation — 公開無視並踐踏固有尊嚴、把人當成次等品對待的「屈辱與受辱感」 (Humiliation: The Painful Feeling of Having Your Inherent Dignity Trampled on and Being Treated as Inferior)
- [[LEX-46]] `[核心]` Technocracy / Technocratic — 把政治與價值問題通通偽裝成「專家算術題」的技術官僚治國 (Technocracy: Rule by Experts Who Treat Big Moral and Political Choices as Neutral Technical Problems)
- [[LEX-47]] `[核心]` Credentialism — 把「學歷與證照」當成篩選人格與社會地位門票的文憑主義 (Credentialism: Judging People's Worth and Fitness for Respect Mainly by Their Degrees and Certificates)
- [[LEX-48]] `[核心]` Condescension / Condescending — 表面客氣、骨子裡居高臨下施捨耐心的「屈尊俯就」 (Condescension: Talking Down to Someone with a Polite Smile, as If You Are Much Smarter or Better)
- [[LEX-49]] `[核心]` Providential / Providentialism — 把人間成敗當成「老天或市場替善惡打分數」的宿命賞罰觀 (Providentialism: The Belief That Good Fortune Is a Cosmic Reward for Virtue and Misfortune Is Deserved)
- [[LEX-50]] `[核心]` Valorize — 替某種特質或工作「抬高道德身價、賦予崇高光環」的價值拔高 (Valorize: To Praise and Elevate a Skill, Job, or Way of Life So Society Treats It as Deeply Admirable)
- [[LEX-51]] `[核心]` Esteem / Social Esteem & Recognition — 渴望被平等他人看見貢獻與價值的「社會敬重與承認」 (Social Esteem & Recognition: Being Genuinely Respected by Your Community for Who You Are and What You Contribute)
- [[LEX-52]] `[核心]` Mastery / Drive to Mastery — 企圖把自然、生命與不確定性徹底納入掌控的「主宰欲」 (Drive to Mastery: The Relentless Urge to Control, Engineer, and Perfect Every Part of Life)
- [[LEX-53]] `[核心]` Giftedness / Sense of Giftedness — 體認生命與天賦「不是自己掙來的禮物」的恩賜意識 (Sense of Giftedness: Seeing Our Talents and Lives as Gifts We Received Freely, Not Products We Engineered)
- [[LEX-54]] `[核心]` Unbidden / Openness to the Unbidden — 對「不請自來的意外與生命驚喜」保持敞開 (Openness to the Unbidden: Staying Welcoming to What Arrives Unexpectedly Without Trying to Pre-Order It)

### 01. Michael Sandel 政治哲學與倫理學體系 ([[MOC_01_Sandel]] (`01_Cards/01_Sandel/`))
* **1.0 上游源頭指標 (`Liberalism and the Limits of Justice`)**
  - [[SANDEL-UP01]] 無負荷的自我 vs. 構成性社群主義 (The Unencumbered Self vs. Constitutive Communitarianism)
* **1.1 底層基石書：《正義》(Justice)**
  - [[SANDEL-J01]] 邊沁功利主義與量化折算暴力 (Bentham's Utilitarianism & Cost-Benefit Calculus)
  - [[SANDEL-J02]] 密爾對功利主義的修正：高級快樂與個人自由 (J.S. Mill: Higher Pleasures & Individual Liberty)
  - [[SANDEL-J03]] 諾齊克自由至上主義與自我所有權 (Nozick's Libertarianism, Self-Ownership & Entitlement Theory)
  - [[SANDEL-J04]] 自由市場的兩種截然不同辯護 (Two Defenses of Markets: Libertarian Choice vs. Utilitarian Welfare)
  - [[SANDEL-J05]] 康德道德哲學 I：純粹實踐理性、自律 vs. 他律 (Kant: Autonomy vs. Heteronomy)
  - [[SANDEL-J06]] 康德道德哲學 II：假言令式 vs. 定言令式 (Hypothetical vs. Categorical Imperatives)
  - [[SANDEL-J07]] 羅爾斯對現實契約的解構：同意不等於正義 (Rawls: Moral Limits of Actual Contracts)
  - [[SANDEL-J08]] 無知之幕與差異原則 (The Veil of Ignorance & The Difference Principle)
  - [[SANDEL-J09]] 道德任意性與對「個人應得」的徹底拆解 (Moral Arbitrariness & Rejection of Moral Desert)
  - [[SANDEL-J10]] 亞里斯多德目的論與榮譽性分配正義 (Aristotle's Teleology: Telos & Honorific Justice)
  - [[SANDEL-J11]] 政治的目的與公民美德的養成 (Politics as Cultivating Civic Virtue)
  - [[SANDEL-J12]] 麥金泰爾的敘事性自我 (MacIntyre's Narrative Conception of the Self)
  - [[SANDEL-J13]] 道德責任的三層光譜：自然義務、自願義務、連帶與成員義務 (Three Categories of Moral Responsibility)
  - [[SANDEL-J14]] 自由主義「價值中立性」的破產與共同善政治 (Failure of Liberal Neutrality & Politics of the Common Good)
* **1.2 衍生應用書 A：《錢買不到的東西》(What Money Can't Buy)**
  - [[SANDEL-M01]] 市場經濟 vs. 市場社會 (Market Economy vs. Market Society)
  - [[SANDEL-M02]] 反對市場擴張的兩大獨立判準：公平性異議 vs. 腐蝕性異議 (Fairness vs. Corruption Objection)
  - [[SANDEL-M03]] 排隊倫理 vs. 市場出價倫理 (Ethics of the Queue vs. Ethics of the Market)
  - [[SANDEL-M04]] 罰款 (Fine) 變質為規費 (Fee)：標價對社會規範的抹殺
  - [[SANDEL-M05]] 內在道德動機的排擠效應 (The Crowding-Out Effect)
  - [[SANDEL-M06]] 駁斥「經濟學家的愛心節約論 (Economism's Scarcity of Altruism)」：道德作為肌肉
  - [[SANDEL-M07]] 社會包廂化與公民共同體的空洞化 (Skyboxification of Society & Erosion of Common Ground)
* **1.3 衍生應用書 B：《反對完美》(The Case Against Perfection)**
  - [[SANDEL-P01]] 治療 (Treatment) vs. 強化 (Enhancement) 的道德分界
  - [[SANDEL-P02]] 自由主義語彙（自主權與公平性）在基因工程前的失語
  - [[SANDEL-P03]] 普羅米修斯式的極致控制欲 (Promethean Drive to Mastery / Hyper-Agency)
  - [[SANDEL-P04]] 生命的「恩賜意識 (Sense of Giftedness)」與謙卑基石
  - [[SANDEL-P05]] 對「不請自來的意外 (Openness to the Unbidden)」之敞開 (William F. May)
  - [[SANDEL-P06]] 雙親之愛的失衡：接受的愛 vs. 改造的愛 (Accepting Love vs. Transforming Love & Hyper-Parenting)
  - [[SANDEL-P07]] 舊優生學 vs. 自由市場與自由主義優生學 (Old vs. Free-Market & Liberal Eugenics)
  - [[SANDEL-P08]] 消滅偶然性的三大道德災難：謙卑喪失、責任爆炸與社會連帶瓦解
* **1.4 衍生應用書 C：《成功的反思》(The Tyranny of Merit)**
  - [[SANDEL-T01]] 神學救贖論向世俗績優主義的轉化 (From Providentialism to Secular Meritocracy)
  - [[SANDEL-T01a]] 神義論三難推理（Theodicy Trilemma）的「自由意志甩鍋機制」與中西宇宙觀之義命分流
  - [[SANDEL-T02]] 「向上流動修辭 (The Rhetoric of Rising)」的意識形態陷阱
  - [[SANDEL-T02a]] 相對流動率（Relative Mobility）vs. 共同繁榮（Shared Prosperity）的階梯橫檔悖論與語用學偷換
  - [[SANDEL-T03]] 績優主義對靈魂的雙重腐蝕：贏家的傲慢與輸家的屈辱 (Hubris of Winners & Humiliation of Losers)
  - [[SANDEL-T04]] 文憑主義作為最後一個合法的社會偏見 (Credentialism as the Last Acceptable Prejudice)
  - [[SANDEL-T04a]] 代議制「目的 vs. 手段」的切分紅線與「價值框架決定事實感知（Opinion Shapes Perception）」的認識論閉環
  - [[SANDEL-T05]] 技術官僚治國對公共道德辯論的掏空 (Technocratic Governance vs. Moral Judgement)
  - [[SANDEL-T06]] 市場價值與社會貢獻價值的徹底脫鉤 (Market Value != Moral Worth or Social Contribution)
  - [[SANDEL-T06a]] 衍生性金融對賭（Naked CDS / 高頻交易）脫離實體投資的「賭場零和性」與表現性稅制（Expressive Taxation）改革
  - [[SANDEL-T07]] 從分配正義轉向「貢獻正義 (Contributive Justice)」與工作尊嚴 (Dignity of Work)
  - [[SANDEL-T07a]] 「經濟利益 vs. 文化地位」的假二分法、絕望死（Deaths of Despair）與「公民彼此虧欠什麼」的三層構成性論證
  - [[SANDEL-T08]] 「努力（Effort）」作為超驗自由意志構成性要素的武器化迷思與神經／制度解構
  - [[SANDEL-T09]] 羅爾斯「法定資格（Entitlement）vs. 道德應得（Moral Desert）」及「正當優先於善」的心理防禦破產與「過度吹捧才能（Valorizing Talent）」謬誤
  - [[SANDEL-T10]] 優績篩選機器（The Sorting Machine）的「只分流不審判」矛盾、「受傷的贏家」之自動機順從與門檻抽籤制（Lottery of the Qualified
  - [[SANDEL-T11]] 打破高等教育高塔壟斷的「平民人文與公民思辨傳統」及 AI 時代的認知大分野（Cognitive Bifurcation）

### 02. Yuval Noah Harari 歷史與資訊網路體系 ([[MOC_02_Harari]] (`01_Cards/02_Harari/`))
* **2.1 底層基石書：《人類大歷史》(Sapiens)**
  - [[HARARI-S01]] 認知革命：為什麼共同相信虛構的故事，能讓陌生人大規模合作？
  - [[HARARI-S02]] 客觀、主觀與互為主體現實（Objective, Subjective and Intersubjective Reality）有什麼不同？
  - [[HARARI-S03]] 農業革命：為什麼演化上的成功，可能讓個體過得更糟？
  - [[HARARI-S04]] 奢侈品陷阱（The Luxury Trap）：為什麼一連串改善生活的決定，最後反而讓人更辛苦？
  - [[HARARI-S05]] 文字與官僚制度：把資訊記下來之後，要怎麼找回來？
  - [[HARARI-S05a]] （個人延伸）把東西記下來，跟日後有能力把它找回來，是兩種不同的發明
  - [[HARARI-S06]] 金錢如何讓彼此不信任的陌生人合作？
  - [[HARARI-S07]] 帝國如何改變被征服者，甚至改變他們記憶自己歷史的方式？
  - [[HARARI-S07a]] 當被征服者開始要求帝國實踐它自己宣揚的普世價值
  - [[HARARI-S08]] 宗教的定義：相信一套超越人為約定的秩序，並據此決定人應該如何生活
  - [[HARARI-S08a]] 宗教一定要相信神嗎？從佛教到共產主義的自然法則宗教
  - [[HARARI-S08b]] （個人延伸）如果人類具有不由自己決定的終極目的，目的論倫理學是否也符合宗教的定義？
  - [[HARARI-S09]] 科學革命：當人類承認自己可能連最重要的問題都還沒有答案（Ignoramus）
  - [[HARARI-S09a]] 科學能回答我們應該優先研究什麼嗎？
  - [[HARARI-S09b]] 科學與帝國的結盟：為什麼探索未知的科學家與征服者會搭上同一艘船？
  - [[HARARI-S09c]] 地圖上的空白：如何在知識裡保留自己尚未理解的部分？
  - [[HARARI-S10]] 信貸（Credit）：為什麼相信未來可以更富裕，會改變今天的經濟活動？
  - [[HARARI-S10a]] 資本主義的核心信條：為什麼生產所得的利潤應當重新投入生產？
  - [[HARARI-S10b]] 追求私人利益如何取得道德上的正當性？
  - [[HARARI-S11]] 工業革命的核心突破：能源轉換（Energy Conversion）
  - [[HARARI-S11a]] 資本主義鼓勵人們將利潤重新投入生產，為什麼又需要鼓勵人們消費？
  - [[HARARI-S11b]] 演化形成的心理需求，為什麼不會隨著生存條件改變而消失？
  - [[HARARI-S12]] 個人主義的興起：國家與市場如何讓人有能力脫離家庭與地方共同體？
  - [[HARARI-S12a]] （個人延伸）當我不再需要依賴家人，家庭是否仍然構成了我是誰的一部分？
  - [[HARARI-S13]] 主觀幸福感：為什麼生活條件改善了，人卻未必更加滿足？
  - [[HARARI-S13a]] 幸福感的恆溫器假說：生活中的重大變化，能在多大程度上改變長期幸福感？
  - [[HARARI-S13b]] 一段充滿不愉快經驗的人生，仍然可以是幸福的人生嗎？
  - [[HARARI-S13c]] 人生意義是否來自個人敘事與集體想像的一致？
  - [[HARARI-S13d]] 佛教的幸福觀：追求愉快感受的欲望，如何成為痛苦的來源？
  - [[HARARI-S13c1]] （個人延伸）生命有限，我們是否只能在某個地方暫時停止追問？
  - [[HARARI-S13c2]] （個人延伸）在尚未知道自己究竟在意什麼以前，我可以先做做看嗎？
  - [[HARARI-S14]] 從自然選擇到智慧設計：人類為什麼很難只治療疾病，卻不改造自己？
  - [[HARARI-S14a]] 科學怪人真正令人不安的地方，會不會是他成功了？
  - [[HARARI-S14b]] 當人類可以改變自己的欲望，我們希望自己渴望什麼？
* **2.2 衍生演進書：《人類大命運》(Homo Deus) 與《21世紀的21堂課》(21 Lessons)**
  - [[HARARI-H01]] 人文主義的三大教派分裂：自由、社會、演化人文主義
  - [[HARARI-H02]] 生物學教條對自由主義的釜底抽薪：有機體即演算法、體驗自我 vs. 敘事自我
  - [[HARARI-H03]] 意識 (Consciousness) 與智慧 (Intelligence) 的大脫鉤 (The Great Decoupling)
  - [[HARARI-H04]] 可被駭入的人類 (Hackable Humans：生物學知識 × 運算能力 × 感測數據)
  - [[HARARI-H05]] 數據主義 (Dataism)
  - [[HARARI-H06]] 無用階級的崛起 (Rise of the Useless Class：從被剝削者淪為無關緊要者)
* **2.3 資訊網路總論：《連結》(Nexus)**
  - [[HARARI-N01]] 破除「天真資訊觀 (The Naive View of Information)」
  - [[HARARI-N02]] 資訊的本質是「連結 (Nexus)」，且「秩序 (Order)」與「真相 (Truth)」存在結構性張力
  - [[HARARI-N03]] 故事對決故事 (Story-to-Story Networks)
  - [[HARARI-N04]] 文件、清單與官僚體制的「抽屜邏輯」(Documents, Lists, Bureaucracy & Pigeonholing)
  - [[HARARI-N05]] 「永不犯錯之神聖經典」的死胡同與體制劫持 (The Trap of Infallible Texts & Institutional Capture)
  - [[HARARI-N06]] 強大的「自我修正機制 (Strong Self-Correcting Mechanisms)」
  - [[HARARI-N07]] 民主分散式網路 vs. 極權星狀集中網路的資訊拓撲與科技門檻
  - [[HARARI-N08]] AI 的本質定義：非有機自主代理人 (Alien Intelligence / Autonomous Agent)，而非被動工具
  - [[HARARI-N09]] AI 對民主制度的四大結構性衝擊（憤怒演算法、偽造親密、黑箱官僚、全天候生物監控）
  - [[HARARI-N10]] AI 對極權獨裁者的致命威脅 (The Dictator's Dilemma)
  - [[HARARI-N11]] 矽幕降臨與電腦間現實 (The Silicon Curtain & Inter-Computer Reality)

### 03. Jonathan Haidt《失控的焦慮世代》([[MOC_03_Haidt]] (`01_Cards/03_Haidt/`))
- [[HAIDT-01]] 童年大重塑：從玩耍本位到手機本位 (The Great Rewiring of Childhood, 2010–2015)
- [[HAIDT-02]] 反脆性與自由玩耍的演化生物學功能 (Antifragility & Evolutionary Function of Free Play)
- [[HAIDT-03]] 雙重結構失衡：現實過度保護 (Safetyism) vs. 虛擬保護不足
- [[HAIDT-04]] 神經行為模式的鎖死：探索模式 vs. 防禦模式 (Discover Mode vs. Defend Mode)
- [[HAIDT-05]] 演化錯配：實體同步與儀式感 vs. 虛擬非同步展演 (Embodiment & Synchrony vs. Asynchronous Performance)
- [[HAIDT-06]] 手機本位童年的四大基礎傷害機制（社交剝奪、睡眠剝奪、注意力碎片化、多巴胺成癮）
- [[HAIDT-07]] 性別差異的不對稱病理（女孩關係型攻擊/視覺比較 vs. 男孩虛擬退縮 Failure to Launch）
- [[HAIDT-08]] 集體行動困境與協調陷阱 (Collective Action Problems & Nash Equilibrium Traps)

### 04. Mortimer Adler《如何閱讀一本書》([[MOC_04_Adler]] (`01_Cards/04_Adler/`))
- [[ADLER-01]] 獲得更多資訊，與增進理解有什麼差別？（Reading for Information vs. Reading for Understanding）
- [[ADLER-01a]] 主動閱讀：為什麼讀者更像棒球捕手？（Active Reading）
- [[ADLER-01b]] AI 摘要原文時，也可能像捕手 framing 一樣影響讀者的判斷嗎？
- [[ADLER-02]] 閱讀一本書時，應該試著回答哪四個問題？（The Four Basic Questions of a Demanding Reader）
- [[ADLER-03]] 第一層次：基礎閱讀關心的是「這個句子說了什麼？」（Elementary Reading）
- [[ADLER-03a]] 當我已經理解一個概念，卻因為翻譯而沒有認出它
- [[ADLER-03a1]] 當一個詞需要用一整句話翻譯，如何與作者達成詞義共識？
- [[ADLER-04]] 系統化略讀：如何在有限的時間內，判斷一本書值得怎麼讀？（Systematic Skimming）
- [[ADLER-04a]] 如果連完整目錄與索引都看不到，還能如何檢視一本書？
- [[ADLER-05]] 粗淺閱讀：第一次讀困難的書時，為什麼應該暫時放過不懂的地方？（Superficial Reading）
- [[ADLER-05a]] 當取得解釋的成本愈來愈低，我該如何決定何時停止追問？
- [[ADLER-05b]] 閱讀速度應該隨閱讀目的與材料調整（Reading Speed）
- [[ADLER-06]] 有了 AI，檢視閱讀還有哪些事情值得自己做？
- [[ADLER-07]] 分析閱讀（一）：如何掌握一本書的整體結構？（Finding What a Book Is About）
- [[ADLER-08]] 分析閱讀（二）：如何從作者的文字重建他的思想？（Interpreting a Book's Contents）
- [[ADLER-08a]] 同一個命題可以用不同的句子表達，為什麼這能用來檢驗理解？
- [[ADLER-08a1]] 能否透過改變抽象層次或思考框架，重新表達同一個命題？
- [[ADLER-08a2]] 在腦中推演一個概念，與向別人解釋它，需要哪些不同的能力？
- [[ADLER-09]] 分析閱讀（三）：我憑什麼同意或反對作者？（Criticizing a Book Fairly）
- [[ADLER-09a]] 批評一本書的分析不完整時，應該以誰提出的問題為準？
- [[ADLER-10]] 當 AI 替我重建作者的論證，我還完成了多少分析閱讀？
- [[ADLER-10a]] 尊重一個人的觀點，是否意味著我有義務仔細分析它？
- [[ADLER-11]] 主題閱讀：如何讓不同作者共同回答一個問題？（Syntopical Reading）
- [[ADLER-11a]] 兩位作者都說人類正在「進步」，他們同意的是同一件事嗎？
- [[ADLER-11b]] 即使沒有表明立場，整理不同觀點的人仍然可能影響讀者的判斷
- [[ADLER-12]] 使用 AI 串聯卡片時，我真的在進行主題閱讀嗎？
- [[ADLER-12a]] 每次閱讀一本新書，都有必要同時進行主題閱讀嗎？

### 05. Charlie Munger《窮查理的普通常識》([[MOC_05_Munger]] (`01_Cards/05_Munger/`))
* **5.1 跨學科思維模型格柵與底層金融機制**
  - [[MUNGER-M01]] 多元思維模型格柵與鐵鎚人症候群 (Latticework of Mental Models & Man-with-a-Hammer Syndrome)
  - [[MUNGER-M02]] 逆向思考法 (Inversion — Jacobi's Dictum: "Invert, always invert")
  - [[MUNGER-M03]] 能力圈與邊界自知 (Circle of Competence & Epistemic Humility)
  - [[MUNGER-M04]] 機會成本作為終極決策濾鏡 (Opportunity Cost as the Ultimate Filter)
  - [[MUNGER-M05]] 工程學與物理學模型：安全邊際、備援系統與臨界質量 (Margin of Safety, Backup Systems & Critical Mass)
  - [[MUNGER-M06]] 生物演化與微觀經濟學模型：紅皇后競爭與商業護城河 (Red Queen Effect & Economic Moats)
  - [[MUNGER-M07]] 內在價值、自由現金流折現 (DCF) vs. 市場先生 (Mr. Market)
  - [[MUNGER-M08]] 複利機器、保險浮存金 (Insurance Float) 與資本配置
  - [[MUNGER-M09]] 委託—代理問題 (Principal-Agent Problem) 與制度性強制力 (The Institutional Imperative)
* **5.2 人類誤判心理學：25 個標準成因**
  - [[MUNGER-P01]] 獎勵與懲罰超級反應傾向 (Reward and Punishment Superresponse / Incentive-Caused Bias)
  - [[MUNGER-P02]] 喜歡/熱愛傾向 (Liking/Loving Tendency)
  - [[MUNGER-P03]] 討厭/憎恨傾向 (Disliking/Hating Tendency)
  - [[MUNGER-P04]] 避免懷疑傾向 (Doubt-Avoidance Tendency)
  - [[MUNGER-P05]] 避免不一致傾向（承諾與一致性偏誤 Inconsistency-Avoidance Tendency）
  - [[MUNGER-P06]] 好奇心傾向 (Curiosity Tendency)
  - [[MUNGER-P07]] 康德式公平傾向 (Kantian Fairness Tendency)
  - [[MUNGER-P08]] 羨慕/妒忌傾向 (Envy/Jealousy Tendency)
  - [[MUNGER-P09]] 回饋傾向（互惠與報復 Reciprocation Tendency）
  - [[MUNGER-P10]] 受簡單聯想影響傾向（巴夫洛夫制約與波斯信使症候群 Influence-from-Mere-Association）
  - [[MUNGER-P11]] 簡單的、避免痛苦的心理否認 (Simple, Pain-Avoiding Psychological Denial)
  - [[MUNGER-P12]] 自視過高傾向（稟賦效應與自我中心偏誤 Excessive Self-Regard Tendency）
  - [[MUNGER-P13]] 過度樂觀傾向 (Overoptimism Tendency)
  - [[MUNGER-P14]] 被剝奪超級反應傾向（損失趨避與差一點就得到的暴怒 Deprival-Superreaction Tendency）
  - [[MUNGER-P15]] 社會認同傾向（從眾與旁觀者效應 Social-Proof Tendency）
  - [[MUNGER-P16]] 對比錯誤反應傾向（溫水煮青蛙與錨定陷阱 Contrast-Misreaction Tendency）
  - [[MUNGER-P17]] 壓力影響傾向 (Stress-Influence Tendency)
  - [[MUNGER-P18]] 錯誤衡量易得性傾向（可得性偏誤與生動性陷阱 Availability-Misweighing Tendency）
  - [[MUNGER-P19]] 不用就忘傾向 (Use-It-or-Lose-It Tendency)
  - [[MUNGER-P20]] 化學物質錯誤影響傾向 (Drug-Misinfluence Tendency)
  - [[MUNGER-P21]] 衰老錯誤影響傾向 (Senescence-Misinfluence Tendency)
  - [[MUNGER-P22]] 權威錯誤影響傾向（米爾格倫服從實驗與機長症候群 Authority-Misinfluence Tendency）
  - [[MUNGER-P23]] 廢話傾向 (Twaddle Tendency)
  - [[MUNGER-P24]] 重視理由傾向 (Reason-Respecting Tendency)
  - [[MUNGER-P25]] Lollapalooza 傾向——多重心理傾向非線性共振爆炸 (Lollapalooza Tendency)

### 06. J.K. Rowling《哈利波特》本傳系列 ([[MOC_06_Rowling]] (`01_Cards/06_Rowling/`))
- [[HP-01]] 主體選擇高於天賦與宿命論 (Agency & Choice over Innate Ability)
- [[HP-02]] 死亡的坦然接納 vs. 恐懼死亡導致的靈魂異化 (Acceptance of Mortality vs. Horcrux Pathology)
- [[HP-03]] 鄧不利多的權力戒慎與能力圈自知 (Dumbledore's Epistemic Humility & Distrust of Power)
- [[HP-04]] 官僚體制的認知防禦與拒絕面對不適真相 (Institutional Willful Blindness & Ministry Pathology)
- [[HP-05]] 預言的自我實現機制與控制悖論 (Self-Fulfilling Prophecy & Epistemic Trap)
- [[HP-06]] 血統純潔論、種族階級迷思與隱性制度壓迫 (Blood Purity Ideology & Structural Subjugation)
- [[HP-07]] 石內卜與道德複雜性：超越善惡二元論 (Moral Ambiguity & The Divided Heart)
- [[HP-08]] 非工具性的愛與犧牲作為功利算計者的絕對盲區 (Non-Instrumental Love vs. Utilitarian Blindness)

### 07A. Susanna S. Epp《Discrete Mathematics》([[MOC_07a_Epp]] (`01_Cards/07a_Epp/`))
- [[EPP-01]] 命題邏輯、充分/必要條件與逆否等價 (Propositional Logic, Sufficiency/Necessity & Contrapositive Equivalence)
- [[EPP-02]] 量詞邏輯、De Morgan 否定律與多重限定詞順序 (Quantifiers, De Morgan's Laws & Nested Quantifier Order)
- [[EPP-03]] 嚴密證明的展開步驟：通用實例化與直接證明 (Universal Instantiation, Method of Direct Proof & Generic Particular)
- [[EPP-04]] 間接證明與分情況窮盡法 (Proof by Contradiction / Reductio ad Absurdum & Division into Cases)
- [[EPP-05]] 存在性證明：構造性 vs. 非構造性證明 (Constructive vs. Non-Constructive Existence Proofs)
- [[EPP-06]] 數學歸納法、強歸納法與良序原則的邏輯三合一 (Mathematical Induction, Strong Induction & Well-Ordering Principle)
- [[EPP-07]] 迴圈不變量定理與演算法形式驗證 (Loop Invariant Theorem & Formal Verification)
- [[EPP-08]] 二元關係：等價關係、等價類與集合分割商集抽象 (Equivalence Relations, Equivalence Classes & Partitions $A/R$)
- [[EPP-09]] 偏序關係 (Poset) vs. 全序關係 (Total Order) 與不可比較元素 (Incomparable Elements)
- [[EPP-10]] 函數映射、鴿籠原理與無限的階層：康托爾對角線論證 (Mappings, Pigeonhole Principle & Cantor's Diagonalization)
- [[EPP-11]] 羅素悖論與樸素集合論的崩潰 (Russell's Paradox & Self-Referential Antinomy)
- [[EPP-12]] 停機問題、不可判定性與形式系統的絕對極限 (The Halting Problem, Undecidability & Gödelian Limits)

### 07B. Friedberg et al.《Linear Algebra》([[MOC_07b_Friedberg]] (`01_Cards/07b_Friedberg/`))
- [[FRIEDBERG-01]] 向量空間公理化與子空間封閉性 (Axiomatic Vector Spaces over a Field $F$ & Subspaces)
- [[FRIEDBERG-02]] 線性獨立、生成空間、基底與維度不變量 (Linear Independence, Span, Ordered Basis & Dimension)
- [[FRIEDBERG-03]] 線性變換、零空間（核）與值域 (Linear Transformations, Null Space / Kernel & Range / Image)
- [[FRIEDBERG-04]] 秩—零度定理：維度守恆與降維壓縮鐵律 (Dimension Theorem / Rank-Nullity Theorem)
- [[FRIEDBERG-05]] 向量空間的結構同構 (Isomorphism of Vector Spaces, $V \cong W$)
- [[FRIEDBERG-06]] 基底變換、相似矩陣與視角不變量 (Change of Coordinate Matrix $B = Q^{-1}AQ$ & Invariants)
- [[FRIEDBERG-07]] *[輕量引用]* 特徵值、特徵向量與對角化解耦 (Eigenvalues, Eigenvectors & Diagonalization)
- [[FRIEDBERG-08]] *[輕量引用]* 內積空間、標準正交基底與正交投影最佳近似 (Inner Product Spaces & Orthogonal Projection)
- [[FRIEDBERG-09]] ~ [[FRIEDBERG-14]] *[禁用：使用者已遺忘]* (里斯表示定理、伴隨算子、正規/自伴算子、酉算子、譜定理、SVD 與偽逆、雙線性形式與二次型)

### 08. Russell & Norvig《AIMA》([[MOC_08_AIMA]] (`01_Cards/08_AIMA/`))
- [[AIMA-01]] AI 的四象限分野與「理性代理人 (Rational Agent)」典範確立
- [[AIMA-02]] 代理人的數學定義 ($f: \mathcal{P}^* \to \mathcal{A}$)、PEAS 框架與理性 vs. 全知的嚴格區分
- [[AIMA-03]] AI 與控制理論、控制論及動力系統的深層結構同構 (Isomorphism with Control Theory & Cybernetics)
- [[AIMA-04]] 任務環境的七大獨立正交維度 (The 7 Orthogonal Dimensions of Task Environments)
- [[AIMA-05]] 代理人內部心智架構的五層演化階層與三種狀態表徵粒度 (Atomic, Factored, Structured)
- [[AIMA-06]] 問題求解的形式化與「組合爆炸 / NP 難題」作為智慧的本質挑戰 ($O(b^d)$ & Heuristic Pruning)
- [[AIMA-07]] 盲目搜尋的時空極限與迭代加深搜尋的工程智慧 (Uninformed Search Trade-offs & IDS)
- [[AIMA-08]] *[勿展開細部證明]* $A^*$ 搜尋：統攝全局的普適序列決策框架 ($f(n) = g(n) + h(n)$、Admissibility 與 Consistency)
- [[AIMA-09]] *[勿展開細部證明]* 啟發式函數的生成機制：問題鬆弛超圖、支配性偏序格與有效分支因子
- [[AIMA-10]] *[勿展開細部證明]* 組合爆炸、記憶體瓶頸 (`IDA*`, `SMA*`) 與元層級狀態空間 (Meta-Level State Space)

### 09. Mark Manson《The Subtle Art...》([[MOC_09_Manson]] (`01_Cards/09_Manson/`))
* **上游哲學還原指標**
  - [[MANSON-UPSTREAM-1]] 晚期斯多葛學派：控制二分法 (Dichotomy of Control) 與無記之物 (*Adiaphora*)
  - [[MANSON-UPSTREAM-2]] 存在主義哲學：存在先於本質、激進自由與自欺 (Bad Faith)
  - [[MANSON-UPSTREAM-3]] 佛教「苦諦／愛取 (*Taṇhā*)」與阿蘭・瓦茨 (Alan Watts)
  - [[MANSON-UPSTREAM-4]] 歐內斯特・貝克爾《拒斥死亡》(Ernest Becker) 與恐懼管理理論、不朽計畫 (*Causa Sui*)
* **核心原子節點**
  - [[MANSON-01]] 有限存在頻寬與終極關懷的優先序篩選 (Finite Existential Bandwidth & Hierarchy of Ultimate Concerns)
  - [[MANSON-02]] 逆向法則與後設情緒正回饋發散 (The Backwards Law & Meta-Emotional Positive Feedback Loop)
  - [[MANSON-03]] 痛苦選擇權與過程導向的目的論 (Pain Selection & Process-Oriented Teleology)
  - [[MANSON-04]] 因果過錯與存在主義責任的嚴格解耦 (Strict Decoupling of Causal Fault vs. Existential Responsibility)
  - [[MANSON-05]] 價值判準的結構性審計：內在可控 vs. 外在比較 (Internal/Controllable vs. External/Comparative Values)
  - [[MANSON-06]] 激進可錯論與敘事自我的解構 (Radical Fallibilism & Deconstruction of the Narrative Self)
  - [[MANSON-07]] 死亡意識（Memento Mori）與虛假不朽計畫的剝離

### 10. C++ 經典技術書籍系列 ([[MOC_10_Cpp]] (`01_Cards/10_Cpp/`))
- [[CPP-01]] `Zero-Cost Abstractions` & `Leaky Abstractions`
- [[CPP-02]] `RAII (Resource Acquisition Is Initialization)` & Deterministic Scope-Bound Lifetime
- [[CPP-03]] `Class Invariants`, Design by Contract & `Undefined Behavior (UB)`
- [[CPP-04]] `Value Semantics` vs. `Reference Aliasing` & Shared Mutable State
- [[CPP-05]] `Move Semantics`, `Value Categories` (`lvalue`, `prvalue`, `xvalue`) & Ownership Transfer
- [[CPP-06]] `Type Deduction` (`auto`, `decltype`), `Universal/Forwarding References` (`T&&`) & `Reference Collapsing`
- [[CPP-07]] Compile-Time Metaprogramming (`Templates`, `SFINAE`, `constexpr`, C++20 `concepts`)
- [[CPP-08]] Exception Safety Guarantees (`Basic`, `Strong`, `noexcept`) & Transactional Semantics
- [[CPP-09]] Abstract Machine Memory Model, `std::atomic` & `Happens-Before` Poset
- [[CPP-10]] Meyers' Interface Contract Design Principle ("Make interfaces easy to use correctly and hard to use incorrectly")

### 11. 幾原邦彥《迴轉企鵝罐》([[MOC_11_Ikuhara]] (`01_Cards/11_Ikuhara/`))
* **11.0 上游文學與歷史源頭指標**
  - [[PENGUIN-UP01]] 宮澤賢治《銀河鐵道之夜》(Kenji Miyazawa's *Night on the Galactic Railroad*) 與「天蠍之火 (The Scorpion's Fire)」
  - [[PENGUIN-UP02]] 1995 東京地鐵沙林毒氣事件與村上春樹《地下鐵事件》／《1Q84》(1995 Sarin Attack & Murakami's *Underground* / *1Q84*)
* **11.1 敘事哲學與社會學核心原子節點（去劇情化標題 API）**
  - [[PENGUIN-01]] 優績篩選體制下的自我羞辱內化與「無用階級」的社會性抹除 (Internalized Meritocratic Humiliation & Social Erasure of the Useless Class)
  - [[PENGUIN-02]] 高壓育兒（Hyper-Parenting）與過度主宰欲對「無條件接納之愛」的吞噬 (Hyper-Parenting & Hyper-Agency Destroying Unconditional Accepting Love)
  - [[PENGUIN-03]] 教條劇本崇拜與自我修正機制的喪失：當「秩序神話」凌駕於「血肉現實」 (Infallible Script Worship & Loss of Self-Correction: Order Overriding Biological Reality)
  - [[PENGUIN-04]] 跨世代歷史原罪的道德連帶悖論：在「原子化切割」與「部落式護短」之間 (The Paradox of Intergenerational Moral Liability: Between Atomistic Disavowal and Tribalism)
  - [[PENGUIN-05]] 救贖與生命延續的市場化腐蝕效應，以及贏家與輸家的「社會包廂化」 (Market Corruption of Redemption & Skyboxification of Class Space)
  - [[PENGUIN-06]] 解構虛構神話後的「負面效益主義」虛無死局：為何看穿一切的冷血理性會導向毀滅世界？ (Post-Deconstruction Nihilism & Negative Utilitarian World-Formatting)
  - [[PENGUIN-07]] 苦難的本體論真實性作為反擊虛無的支點：從解構舊神話到以血肉重寫互為主體敘事 (Ontological Realness of Suffering as the Fulcrum Against Nihilism: Rewriting Intersubjective Myth)
  - [[PENGUIN-08]] 道德任意性下的「休戚與共（Solidarity）」與跨世代自我犧牲贖罪 (Solidarity under Moral Arbitrariness & Intergenerational Atonement)

### 12. Damien Chazelle《進擊的鼓手》&《樂來越愛你》([[MOC_12_Chazelle]] (`01_Cards/12_Chazelle/`))
- [[CHAZELLE-01]] 美學原教旨主義的「自我工具化與標本死局」vs. 作為互為主體動態對話的藝術目的論 (*Telos*) (Aesthetic Fundamentalism & Self-Instrumentalization vs. Art's *Telos* as Generative Intersubjective Dialogue)
- [[CHAZELLE-02]] 「無負荷／工具化自我」對決「構成性敘事自我」：藝術追夢中的機會成本與跨時空關係印記 (Unencumbered/Instrumentalized Self vs. Constitutive Narrative Self: Opportunity Cost & Enduring Relational Imprints in Artistic Pursuit)

### 13. Daniel Kahneman《快思慢想》(Thinking, Fast and Slow) ([[MOC_13_Kahneman]] (`01_Cards/13_Kahneman/`))
* **Part I：雙系統 (Two Systems — 導論 & Ch. 1–9)**
  - [[KAHNEMAN-01]] 雙系統分工與「最省力法則」：快直覺預設領航、慢理性惰性把關 (Dual-Process Architecture & The Law of Least Effort)
  - [[KAHNEMAN-02]] 任務組態（Task Set）、單一專注空位與「被迫快想的慢思考」 (Task Sets, Single-Slot Focus & High-Speed System 2 Overload)
  - [[KAHNEMAN-03]] 聯想機器的自動擴散、促發效應與「心智霰彈槍」的過度運算 (Associative Activation, Priming & The Mental Shotgun)
  - [[KAHNEMAN-04]] 認知輕鬆度（Cognitive Ease）：把不同感受壓進同一條光譜、「過去感」錯覺與真相錯覺 (Cognitive Ease: Collapsing Diverse Sources onto One Spectrum, Pastness & Illusion of Truth)
  - [[KAHNEMAN-05]] 常態預期（Norms）、瞬間違和感警報與「萬物皆有意圖」的腦補本能 (Norm Theory, Instant Anomaly Alerts & Hyperactive Intention Projection)
  - [[KAHNEMAN-06]] 專家直覺（Skill）與啟發式捷思（Heuristics）的雙來源判準及「跨出能力圈無警報」盲點 (True Expert Skill vs. Heuristic Shortcuts & The Silent Boundary of Competence)
  - [[KAHNEMAN-07]] 眼見即全貌（WYSIATI）、先相信後懷疑與「知道越少越自信」的連貫度陷阱 (What You See Is All There Is, Default Belief & The Coherence-Confidence Trap)
  - [[KAHNEMAN-08]] 搞丟加法器的殘障功利主義：原型平均值替換、規模不敏感與「少即是多」悖論 (Crippled Utilitarianism Without an Adder: Prototype Averaging, Scope Insensitivity & Less-is-More)
  - [[KAHNEMAN-09]] 問題替換（Attribute Substitution）、跨維度強度匹配與情感捷思法 (Attribute Substitution, Cross-Dimensional Intensity Matching & The Affect Heuristic)
  - [[KAHNEMAN-10]] 系統 1 直覺必死無疑的「七大複雜系統禁區」與四大反直覺悖論算術模型 (The Seven Forbidden Zones of System 1 Intuition & Four Counter-Intuitive Quantitative Paradoxes)
* **Part II：捷思與偏誤 (Heuristics and Biases — Ch. 10–18)**
  - **第一層：基礎核心原語 (`[核心]`)**
    - [[KAHNEMAN-11]] `[核心]` `[延伸]` 許多看似驚人的數據規律並非真實因果，而是測量方法或制度流程自動製造的「結構性假象」 (Data Anomalies Often Stem from Methodological or Institutional Artifacts Rather Than Real Causes)
    - [[KAHNEMAN-12]] `[核心]` `[延伸]` 真實機制通常會把數據單向推偏，小樣本偶然則會雙尾對稱霸佔極端：區分「診斷偏誤」與抽樣隨機性 (Real Mechanisms Like Detection Bias Push Data One Way, Whereas Small-Sample Noise Populates Both Extremes Symmetrically)
    - [[KAHNEMAN-13]] `[核心]` 統計思維與直覺思維的根本分野：不幫單一事件編寫前因故事，而是將它放進「原本可能發生的平行宇宙」比對 (The Statistical View Relates an Event to What Could Have Happened Instead, Rather Than Narrating How It Came to Be)
    - [[KAHNEMAN-14]] `[核心]` 系統 1 對資訊品質呈現「二分式開關」失明：訊息只要沒被當場判定造假，就會被當成百分百可靠的事實使用 (System 1 Evaluates Information Quality as a Dichotomous Switch: Anything Not Rejected as False Is Treated as Fully Reliable)
    - [[KAHNEMAN-15]] `[核心]` 單獨評估與並列評估會啟動截然不同的大腦模式：沒有對照組時系統 1 只看平均印象，並排比較才能喚醒系統 2 計算總量 (Single Evaluation Triggers System 1 Prototype Averaging, Whereas Joint Evaluation Wakes System 2 to Compare Totals and Logic)
    - [[KAHNEMAN-16]] `[核心]` `[延伸]` 條件機率不具方向對稱性：把「猜測成立時出現線索的機率」誤當成「出現線索時猜測成立的機率」，即離散邏輯逆命題謬誤的機率版 (Conditional Probability Is Directionally Asymmetric: Confusing the Inverse Turns Probabilistic Evidence into the Converse Error)
    - [[KAHNEMAN-17]] `[核心]` 貝氏更新是合法反轉條件機率方向的引擎：想從線索反推猜測有多真，必須結合「基準率」與「猜測真假兩邊的線索留存比例」 (Bayesian Updating Legally Reverses Conditional Direction by Combining Base Rates with Diagnosticity Across True and Alternative Cases)
    - [[KAHNEMAN-18]] `[核心]` `[延伸]` 辯論當下為何極難抓出對手反駁裡的明顯謬誤：被鎖在當下爭論的議題領域裡接招，就會漏看真正的破綻其實在另一個領域（如邏輯或統計） (Why Obvious Fallacies in an Opponent's Rebuttal Are Hard to Spot Live: Answering Within the Current Topic's Domain Blinds You to Flaws That Actually Lie in Another Domain, Such as Logic or Statistics)
    - [[KAHNEMAN-19]] `[核心]` 預測偏誤三關卡與統一「收縮」校正引擎：忽略基準率與忽略均值回歸，本質都是忘了將不完美證據往預設起點拉回 (The Three-Stage Prediction Bias Pipeline & Unified Shrinkage: Both Base-Rate Neglect and Ignoring Regression Fail to Pull Imperfect Evidence Back Toward the Default Anchor)
    - [[KAHNEMAN-20]] `[核心]` `[延伸]` 「危險」是客觀物理事實，「風險」卻是鑲嵌分母選擇與權力的互為主體建構；但反對「數值獨裁」不等於反對「數值工具」 (Danger Is Objective, but Risk Is an Intersubjective Power Construct — Opposing Metric Tyranny Does Not Mean Rejecting Quantification as a Tool)
    - [[KAHNEMAN-21]] `[核心]` `[延伸]` 將帶有階級暗語與價值偏見的修辭強行投影為單一客觀分數，本身即一種「認識論不正義」 (Forcing Thick, Class-Coded Evaluative Rhetoric onto a Single Quantitative Scale Inflicts Epistemic Injustice)
    - [[KAHNEMAN-22]] `[核心]` `[延伸]` 非理性樂觀與恐懼畏縮皆屬物種層級的「演化避險」：古人的保守並非統計理性，而是另一種口味的系統 1 (Irrational Optimism and Fearful Caution Both Serve Species-Level Evolutionary Bet-Hedging — Neither Is Modern Statistical Rationality)
  - **第二層：具體偏誤與現象機制 (`[機制]`)**
    - [[KAHNEMAN-23]] `[機制]` 小數法則迷信讓人把小樣本的劇烈隨機波動誤當成母體縮影，甚至對純粹運氣硬套因果而製造虛假道德歸責 (Belief in the Law of Small Numbers Mistakes Small-Sample Noise for Representative Truth and Invents Unfair Causal Blame)
    - [[KAHNEMAN-24]] `[機制]` 定錨效應由系統 1 聯想促發與系統 2 調整不足雙引擎驅動，在缺乏客觀標準的模糊高利害場景中最致命，且專家因擅長合理化而最具盲點 (Anchoring Operates via System 1 Suggestion and System 2 Insufficient Adjustment, Peaks Under Ambiguity, and Evades Experts via Rationalization)
    - [[KAHNEMAN-25]] `[機制]` 可得性捷思以腦中畫面浮現的容易度取代客觀頻率，且「提取過程有多順暢」往往打敗「實際舉出的例子數量」 (Availability Heuristic Replaces Frequency with Retrieval Ease, Where Subjective Fluency Often Overrides the Actual Number of Examples)
    - [[KAHNEMAN-26]] `[機制]` 第一人稱攝影機的記憶不對稱讓合作雙方連「挑起吵架」的貢獻估算都雙雙破百，而長期掌權則會誘發高位者的直覺盲信 (First-Person Memory Asymmetry Inflates Perceived Contributions Even to Negative Outcomes Like Quarrels, While Real-World Power Breeds Heuristic Overconfidence)
    - [[KAHNEMAN-27]] `[機制]` 恐懼與畫面鮮明度形成正回饋螺旋，並經由媒體流量與政治不對稱問責湧現為集體「可得性瀑布」 (Fear and Vividness Form a Feedback Spiral That Escalates via Media Incentives and Asymmetric Political Accountability into Collective Availability Cascades)
    - [[KAHNEMAN-28]] `[機制]` 情感捷思法以「個人好惡」將事物簡化為「高效益低風險」或「低效益高風險」，藉此逃避痛苦取捨並使理性淪為情緒的辯護尾巴 (The Affect Heuristic Uses Personal Liking to Judge Options as Either "High-Benefit/Low-Risk" or "Low-Benefit/High-Risk," Evading Trade-offs and Reducing Reason to an Emotional Rationalizer)
    - [[KAHNEMAN-29]] `[機制]` 風險治理的民主雙向夾擊：既不能放任受情緒支配的大眾恐慌劫持公帑，也不能放任技術官僚以單一功利公式架空價值審議 (The Dual Bind of Risk Governance: Guarding Against Both Emotion-Driven Public Panic and Technocratic Utilitarian Monopolies)
    - [[KAHNEMAN-30]] `[機制]` 代表性捷思在個人故事登場的瞬間踢飛基準率，使人把「長得最像刻板印象」偷換成「實際上最有可能」 (The Representativeness Heuristic Discards Base Rates the Moment a Vivid Individual Profile Appears, Substituting Stereotype Similarity for Actual Probability)
    - [[KAHNEMAN-31]] `[機制]` 合取謬誤源自大腦將「故事合理性」誤當成「發生機率」：因果充分條件越具體順暢，系統 1 就越容易忘記驗證前提本身根本還沒發生 (The Conjunction Fallacy Confuses Narrative Plausibility with Probability: Richer Sufficient Conditions Make Conclusions Feel Compelling While Masking How Unlikely the Premises Themselves Are)
    - [[KAHNEMAN-32]] `[機制]` 呈現者悖論與稀釋效應：賣家以為多給東西只會加分，買家在單獨評估時卻以整體平均品質打分，導致「多加進品質不如主體的附贈品或次要項目」反而拉低整包估值 (The Presenter's Paradox and Dilution Effect: Presenters Assume Extra Items Only Add Value, While Evaluators in Single Evaluation Average Overall Quality—So Adding Extras or Secondary Items of Lower Quality Than the Core Drags Down Total Valuation)
    - [[KAHNEMAN-33]] `[機制]` 系統 1 只吸收「因果故事格式」的刻板印象基準率而無視純數量背景，並將任何活生生的具體個案直接豁免於群體統計之外 (System 1 Adopts Causal Stereotypes While Ignoring Pure Statistical Base Rates, and Exempts Vivid Individuals from General Statistics)
    - [[KAHNEMAN-34]] `[機制]` 只要兩項測量並非完全鎖死，極端組的另一端表現必然無成因地「均值回歸」；且經高門檻篩選後的「全距受限」會讓原本有效的指標預測力暴跌 (Imperfectly Linked Measures Inevitably Regress to the Mean Without Any Causal Force, While Restriction of Range in Pre-Selected Elites Collapses Metric Predictive Power)
    - [[KAHNEMAN-35]] `[機制]` `[延伸]` 迴歸型古德哈特：就算無人作弊且篩選指標完全有效，極端挑選最頂尖者仍必然挑中最大正向雜訊而註定後續失望 (Regressional Goodhart: Even Without Gaming and With a Valid Metric, Selecting the Extreme Top Tail Inevitably Picks the Largest Measurement Noise and Guarantees Subsequent Disappointment)
    - [[KAHNEMAN-36]] `[機制]` 直覺預測在「僅需排序」與「定價下注」之間存在分水嶺，而平均斯坦的收縮校正一旦踏入黑天鵝戰場便必須切換為結構防禦 (Shrinkage Matters Little for Pure Ranking but Saves Fortunes in Pricing and Betting — Yet Fails in Black Swan Domains Where Structural Robustness Must Replace Point Prediction)
  - **第三層：實戰防禦與應用操作 (`[應用]`)**
    - [[KAHNEMAN-37]] `[應用]` `[延伸]` 依「利益對立度與後果嚴重性」分場景切換合作信任與防禦戒備：日常省電維持社會連帶，高利害對立場合強制隔離對方設下的定錨與框架 (Switch Between Cooperative Trust and Defensive Guard by Conflict of Interest and Stakes: Trust in Low-Stakes Daily Life, Isolate Opponent-Set Anchors and Frames in Adversarial Negotiations)
    - [[KAHNEMAN-38]] `[應用]` 實證有效的反定錨防禦三步流程：場外先立外部基準、強制反面思考、遇離譜開價直接掀桌重開 (Evidence-Based Three-Step Anti-Anchoring Protocol: Set Independent Benchmarks Offline, Force Consider-the-Opposite Reasoning, and Reset Outrageous Offers)
    - [[KAHNEMAN-39]] `[應用]` `[延伸]` 為破解集體對微小風險的「非零即百」恐慌且拒絕專家功利獨裁，應以「知情公民審議、多維風險儀表板、紅線與冷卻分流、落日條款問責」四重制度改寫風險賽局 (To Counter Collective "Zero-or-Hundred" Risk Panics Without Technocratic Utilitarianism, Reshape the Game via Citizens' Assemblies, Multi-Metric Risk Dashboards, Irreversibility/Cooling-Off Triage, and Sunset-Clause Accountability)
    - [[KAHNEMAN-40]] `[應用]` 提案、定價與談判中的「評估模式切換」策略：在單獨評估中狠心刪減低於平均水準的項目防止稀釋，具總量優勢時則主動引入並排對照表喚醒加法思考 (Evaluation-Mode Switching in Proposals and Negotiations: Prune Below-Average Additions Under Single Evaluation to Prevent Dilution, and Introduce Side-by-Side Comparison Tables When Total Volume Wins)
    - [[KAHNEMAN-41]] `[應用]` `[延伸]` 破解「小樣本親身驚訝教學」雙面刃的兩階段內化紀律：先以系統 2 大樣本驗證真偽，確認為真後再借道系統 1 鮮明個案完成長期記憶編譯 (Two-Stage Discipline for the Double-Edged Sword of Vivid Surprise Learning: Verify Truth with System 2 Large-Sample Evidence First, Then Compile Verified Principles into System 1 via Personal Surprise)
    - [[KAHNEMAN-42]] `[應用]` 日常馴服直覺預測的四步防呆流程與「因果 vs. 均值回歸」現場剝離三工具 (Four-Step Protocol for Taming Intuitive Predictions and Three Field Tools for Separating True Causality from Regression to the Mean)
  - **第四層：實證校準與文獻勘誤 (`[實證]`)**
    - [[KAHNEMAN-43]] `[實證]` 籃球「手感火熱」並非純屬錯覺：1985 年經典否定論文藏有「有限序列選樣偏誤」，校正量尺後證實真實手感確實存在 (The Basketball "Hot Hand" Was Not Pure Illusion: A Finite-Sequence Selection Bias Distorted the 1985 Study, and Correcting the Yardstick Confirms a Real Effect)
    - [[KAHNEMAN-44]] `[實證]` 實驗室裡的「多元無知」確實會抑制路人行動，但真實街頭衝突有逾九成獲旁觀者干預，打破「人多必冷血」的教科書神話 (Pluralistic Ignorance Suppresses Action in Ambiguous Labs, Yet Over 90% of Real Street Conflicts Receive Bystander Intervention—Overturning the "Cold Crowd" Myth)
    - [[KAHNEMAN-45]] `[實證]` `[延伸]` 競技關鍵失常（Choking）的真兇往往不是「單純心跳加速」，而是認知焦慮迫使系統 2 強行接管並卡死系統 1 的自動化肌肉記憶 (Choking Under Pressure Is Rarely Caused by Elevated Heart Rate Alone, but by Cognitive Anxiety Forcing System 2 to Override and Jam System 1's Automated Motor Skills)
* **Part III：過度自信 (Overconfidence — Ch. 19–24)**
  - **第一層：基礎核心原語與邊界定律 (`[核心]`)**
    - [[KAHNEMAN-46]] `[核心]` 敘事謬誤與「理解過去的錯覺」是過度自信的總開關：大腦把充滿運氣的歷史編織成必然劇本，進而誤以為未來同樣可被預測 (Narrative Fallacy and the Illusion of Understanding: Turning Luck-Driven History into Inevitable Stories Fuels the Delusion That the Future Is Predictable)
    - [[KAHNEMAN-50]] `[核心]` 有效性的錯覺：主觀自信只反映腦中故事的連貫度，即使統計證據證明預測幾乎無效，直覺自信依然紋絲不動 (The Illusion of Validity: Subjective Confidence Measures Story Coherence Rather Than Accuracy, Persisting Even After Statistical Proof Shows Near-Zero Predictive Power)
    - [[KAHNEMAN-53]] `[核心]` `[延伸]` 混沌系統的可預測地平線與環境非平穩性：初始誤差的指數放大速率劃定短期與長期的分界，而典範轉移會使過去的高規律專家共識瞬間失效 (Predictability Horizons in Chaotic Systems and Environmental Non-Stationarity: Exponential Error Growth Sets the Short-to-Long Boundary, While Regime Shifts Invalidate Past Expert Consensus)
    - [[KAHNEMAN-54]] `[核心]` 簡單等權重公式擊敗專家直覺的雙重原因：消滅人類的「前後不一致雜訊」，並避開複雜統計加權對歷史樣本的過度擬合 (Why Simple Equal-Weight Formulas Beat Expert Intuition: Eliminating Human Inconsistency Noise and Avoiding Overfitting to Historical Sample Noise)
    - [[KAHNEMAN-58]] `[核心]` 環境缺乏穩定規律（或存在誤導／截斷式回饋）即為「直覺不可靠」的充分證偽條件，且任何專業皆為多項「子技能」的集合而非單一能力 (Lack of Environmental Regularity or Presence of Wicked/Censored Feedback Sufficiently Falsifies Intuitive Reliability, and Expertise Is Always a Collection of Uneven Sub-Skills Rather Than a Monolithic Trait)
    - [[KAHNEMAN-61]] `[核心]` `[延伸]` 辨識環境結構特質本身是一種高階「後設技能（Meta-Skill）」，必須在跨異質環境組成的「後設環境（Meta-Environment）」中透過對照採樣才能習得 (Recognizing Environmental Structure Is a Higher-Order Meta-Skill That Can Only Be Acquired Inside a Cross-Domain Meta-Environment)
    - [[KAHNEMAN-62]] `[核心]` 規劃謬誤源於只採「內部觀點（Inside View）」將最佳劇本誤當成預期結果，唯有用「外部觀點（Outside View）」導入參照類別基準分佈才能隱性打包未知的未知 (The Planning Fallacy Stems from Mistaking Best-Case Inside-View Scenarios for Expected Outcomes; Only the Outside View's Reference Class Distribution Implicitly Prices In Unknown Unknowns)
    - [[KAHNEMAN-65]] `[核心]` `[延伸]` 嚴格區分「非理性堅持（沉沒成本謬誤與認知麻木）」與「前期投入已改變當前狀態」：跨領域切換或止損應比較剩餘時間地平線下的未來收益積分 (Strictly Distinguish Irrational Perseverance from Past Investments That Altered the Current State: Quit or Pivot Decisions Should Compare Forward-Looking Cumulative Payoffs Over the Remaining Time Horizon)
    - [[KAHNEMAN-66]] `[核心]` `[延伸]` 樂觀偏誤的雙層張力：對整體社會與混沌演化是試錯引擎，對單一決策者卻常釀成「風險失明」；必須嚴格區分「認知失真的盲目樂觀」與「面對逆境的韌性樂觀」 (The Dual-Level Tension of Optimism Bias: A Trial-and-Error Engine for Society and Chaotic Systems, Yet Often Risk Blindness for Individuals—Distinguishing Epistemic Optimism Bias from Resilient Optimism)
  - **第二層：具體過度自信機制與制度扭曲 (`[機制]`)**
    - [[KAHNEMAN-47]] `[機制]` 語言的「雙標記帳」與後見之明偏誤：把猜中叫做預感、把猜錯開除記憶，並用現在的信念覆寫過去 (Linguistic Double-Standard Bookkeeping and Hindsight Bias: Labeling Hits as Premonitions, Erasing Misses, and Overwriting Past Beliefs with Present Knowledge)
    - [[KAHNEMAN-48]] `[機制]` 結果偏誤與後見之明對代理決策者的雙向扭曲：一邊逼出極度避險的官僚防禦，一邊獎賞純靠運氣賭贏的魯莽狂徒 (Outcome Bias and Hindsight Distort Agent Incentives Both Ways: Driving Risk-Averse Bureaucratic Defensiveness While Rewarding Reckless Gamblers Who Got Lucky)
    - [[KAHNEMAN-51]] `[機制]` `[延伸]` 高度效率與競爭環境中的「技能錯覺」與制度維繫：當公開資訊皆已反映在價格或均衡裡，專業預測不比盲猜準，卻靠收費結構、集體自欺與「容忍貪婪卻痛恨失敗」的結果論文化長期存續 (The Illusion of Skill in Competitive Efficient Environments: Once Public Information Is Priced In, Expert Forecasting Barely Beats Chance Yet Persists Through Fee Structures, Collective Self-Deception, and Outcome-Driven Moral Judgment)
    - [[KAHNEMAN-52]] `[機制]` 刺蝟與狐狸的認知風格分野及社會自信悖論：緊抱單一大理論的專家預測最不可靠，卻最受渴望確定性的媒體與大眾追捧 (Hedgehogs vs. Foxes and the Social Confidence Paradox: Single-Theory Experts Are the Worst Forecasters Yet Command the Most Attention from Certainty-Hungry Audiences)
    - [[KAHNEMAN-55]] `[機制]` 演算法厭惡、揭開專業神祕面紗的抗拒與資訊不對稱權力：人們對公式犯錯零容忍，且專業社群為保超額利潤與社會地位而本能排斥透明規則 (Algorithm Aversion, Resistance to Demystifying Expertise, and Information Asymmetry: Zero Tolerance for Mechanical Errors and Status-Defense Against Transparent Rules)
    - [[KAHNEMAN-56]] `[機制]` `[延伸]` 演算法的預測準確性（實然）推不出「應將人類生活與社會決策全面交給演算法（應然）」：工具效率與主體性、價值審議的結構張力 (Algorithmic Predictive Accuracy (Is) Does Not Justify Delegating Human Life and Social Decisions to Algorithms (Ought): Structural Tensions Between Efficiency, Agency, and Moral Deliberation)
    - [[KAHNEMAN-59]] `[機制]` 辨識促發決策（RPD）揭露高壓專家的雙系統協作：系統 1 靠記憶識別吐出單一方案，系統 2 以「心智模擬」快轉驗算，卻也因黑箱體感與「信心＝故事連貫性」而掩蓋偽專家的盲區 (Recognition-Primed Decision Reveals Dual-System Collaboration Under Pressure: System 1 Retrieves One Plausible Option and System 2 Runs Mental Simulation, Yet Opaque Fluency and Coherence-Driven Confidence Mask Fake Expertise)
    - [[KAHNEMAN-63]] `[機制]` `[延伸]` 大型專案預算暴衝與拒絕外部觀點的雙重制度根源：專業倫理將「逃避統計」誤包裝為個體關懷，而低價搶標與成本加成賽局更造成「最不適者生存」 (Dual Institutional Roots of Megaproject Overruns and Resistance to the Outside View: Misframing Statistical Avoidance as Ethical Care, and Low-Balling/Cost-Plus Games Selecting the Most Optimistic or Dishonest Bidders)
    - [[KAHNEMAN-67]] `[機制]` 過度自信的三種實戰變形：「競爭忽視（自我中心盲視而非傲慢）」、「控制錯覺」與將風險分佈畫得過窄的「過度精確」 (Three Operational Forms of Overconfidence: Competition Neglect as Egocentric Hubris Rather Than Arrogance, Illusion of Control, and Overprecision That Underestimates Outcome Variance)
  - **第三層：實戰防呆協議與決策操作 (`[應用]`)**
    - [[KAHNEMAN-49]] `[應用]` `[延伸]` 對抗後見之明與結果偏誤的個人與制度防呆：事前決策日誌、結果盲審、商業判斷法則與區分「運氣瘋子」的四重檢核 (Personal and Institutional Defenses Against Hindsight and Outcome Bias: Immutable Decision Logs, Outcome-Blind Audits, the Business Judgment Rule, and Four Tests to Spot a Lucky Gambler)
    - [[KAHNEMAN-57]] `[應用]` 讓直覺真正發揮威力的「結構化評估三步防呆流程」：先拆獨立維度逐項收集事實打分、再等權重加總、最後才讓整體直覺出場 (Structured Evaluation Protocol for Disciplining Intuition: Decompose into Independent Traits, Score Factually One by One, Aggregate Equally First, and Delay Holistic Intuition Until the End)
    - [[KAHNEMAN-60]] `[應用]` `[延伸]` 對立合作（Adversarial Collaboration）與「子技能回饋審計表」：破解學術門戶之見與加速個人新領域學習的雙重操作協議 (Adversarial Collaboration and the Sub-Skill Feedback Audit: Two Operational Protocols for Resolving Expert Deadlocks and Accelerating New-Domain Learning)
    - [[KAHNEMAN-64]] `[應用]` 參照類別預測（RCF）三步防呆協議：即使面對看似「史無前例」的創新專案，仍可透過拉高抽象層級或拆解子模組取得外部基準分佈 (The Three-Step Reference Class Forecasting Protocol: Even Seemingly Unprecedented Projects Can Anchor on an Outside Baseline by Raising Abstraction Levels or Decomposing into Known Sub-Modules)
    - [[KAHNEMAN-68]] `[應用]` 事前驗屍法（Premortem）：透過假設「一年後計畫已徹底災難化」，合法化異議並把系統 1 的聯想機器強制反轉為逆向排雷引擎 (The Premortem Protocol: Assuming Catastrophic Failure One Year Ahead Legitimizes Dissent and Reverses System 1's Associative Engine into an Inversion Hazard Detector)
* **Part IV：選擇 (Choices — Ch. 25–34，進行中：Ch. 25–27)**
  - [[KAHNEMAN-69]] `[核心]` 伯努利「絕對財富效用論」的兩大直覺反例與「經濟人 vs. 真實人類」分水嶺：人類大腦的估值載體是相對於參照點的變化而非無記憶的最終狀態 (Two Intuitive Counterexamples to Bernoulli's Final-Wealth Utility Model and the Econs vs. Humans Divide)
  - [[KAHNEMAN-70]] `[機制]` 「理論誘發的盲目」與專家社群護盾：一旦接納一套理論作為思考工具，明顯反例會被自動歸咎於個人疏漏而非質疑模型本身 (Theory-Induced Blindness and the Expert-Community Shield: Treating Glaring Anomalies as Personal Mistakes Rather Than Model Flaws)
  - [[KAHNEMAN-71]] `[核心]` 展望理論 S 型價值函數的三重幾何骨架：「逃避損失」與兩側遞減敏感度聯手動態翻轉人類對已知風險的態度 (The Three Geometric Pillars of Prospect Theory's S-Shaped Value Function: How Loss Aversion and Diminishing Sensitivity Dynamically Flip Risk Attitudes)
  - [[KAHNEMAN-72]] `[核心]` 拉賓定理（Rabin's Theorem）歸謬證成：若平滑財富效用曲線連「50% 贏 110／輸 100」都拒絕，數學上將被迫拒絕「50% 贏 20,000／輸 200」 (Rabin's Theorem by Reductio ad Absurdum: A Smooth Concave Utility Curve That Rejects a 50/50 +110/-100 Bet Must Absurdly Reject a 50/50 +20,000/-200 Bet)
  - [[KAHNEMAN-73]] `[機制]` `[跨領域延伸]` 個體損失趨避如何湧現為總體經濟僵固與異象：房市下跌急凍、名目工資向下僵固與股權超額溢價之謎 (How Individual Loss Aversion Emerges into Macroeconomic Rigidities: Housing Market Freezes, Downward Wage Rigidity, and the Equity Premium Puzzle)
  - [[KAHNEMAN-74]] `[機制]` 經典展望理論的兩大情緒盲區（失望 vs. 後悔與 Kőszegi–Rabin 動態期待參照點補完）及科學建模的「複雜度成本」權衡 (Prospect Theory's Emotional Blind Spots—Disappointment vs. Regret & Kőszegi–Rabin Expectations-Based Reference Points—and the Complexity-Cost Trade-Off in Scientific Modeling)
  - [[KAHNEMAN-75]] `[核心]` 稟賦效應與二維「尖角無異曲線」：把物品當成「自己要用的東西」還是「拿來交換的籌碼」，會直接切換大腦的估值模式 (The Endowment Effect and Kinked Indifference Curves: Treating an Object as 'For Personal Use' vs. 'For Exchange' Switches Valuation Mode)
  - [[KAHNEMAN-76]] `[實證校準]` 稟賦效應的實證邊界與「單次人生困境」：重複多回合交易練習雖能消融實驗室偏誤，但一次性重大人生抉擇無法喚醒系統 1 交易員直覺 (Empirical Boundaries of the Endowment Effect and the One-Shot Life Dilemma: Why Lab Trading Experience Fails to Transfer to Rare, Novel Life Stakes)
  - [[KAHNEMAN-77]] `[機制]` 貧窮作為「長期停留在價值函數陡峭損失段」的結構性心理壓力：嚴格區分「基本生存匱乏」與「期待參照點過高的相對貧窮」 (Poverty as Permanent Residence on the Steep Loss Slope: Distinguishing Structural Subsistence Scarcity from Reference-Point Inflation)
* **Part V（Ch. 35–38）**：[預留區段，待後續閱讀推進後追加節點]

### 14. 楊德昌《一一》(Yi Yi, 2000) ([[MOC_14_EdwardYang]] (`01_Cards/14_EdwardYang/`))
- [[YIYI-01]] `[核心]` 我們永遠只能看到眼前的一半真相，唯有借他人的眼睛與笨拙的親自驗證，才看得見自己的背面 (We Only Ever See Half the Truth: Seeing Our Blind Spots Through Others and Direct Verification)
- [[YIYI-02]] `[機制]` 人不是能隨時重置參數的「無負荷自我」：不改變內在的自己，就算回到過去重活一次，還是會走向差不多的遺憾 (Against the Unencumbered Self: Re-Living the Past Without Changing Who You Are Yields the Same Life)
- [[YIYI-03]] `[機制]` 覺得「每天過一樣的日子就是白活」，是資本主義成長焦慮偷渡進生活的錯覺；逃去遠方求標準答案，只會發現日子本來就沒那麼複雜 (The Capitalist Illusion That Ordinary Repetition Means a Wasted Life—and Why Outsourced Salvation Fails)
- [[YIYI-04]] `[機制]` 把無法控制的意外硬扛成「都是我的錯」會壓垮靈魂，唯有在無條件的溫柔接納裡，才能把偶然過錯與未來人生分開 (Over-Internalizing Accidental Tragedy as Personal Guilt vs. Unconditional Acceptance Decoupling Fault from Living Forward)
- [[YIYI-05]] `[機制]` 長大的起點是撞破「世界理應照童話運作」的幻想：看清人性的混亂與不對稱後，依然選擇閉上眼也能看見美 (Facing Reality After the Fairy Tale Breaks: Holding Onto Tenderness Inside a Morally Complex World)
- [[YIYI-06]] `[核心]` 把未知當成要靠算計與抄襲去控制的風險只會活得空洞，願意相信「每天都是第一次」，真誠的創造與愛才會發生 (Treating the Unknown as a Risk to Control Hollows Life Out; Trusting That Every Day Is a First Time Opens Creativity and Love)
- [[YIYI-07]] `[應用]` `[延伸]` 借來的二手洞見與無摩擦的純知識累積，練不出真實高壓現場裡直面摩擦與冷靜分析的肌肉 (Vicarious Wisdom and Frictionless Knowledge Consumption Cannot Build Real-World System 1/System 2 Resilience Under Pressure)

- [[YIYI-08]] `[機制]` `[延伸]` 衣食無虞的都市中產脈絡往往比明顯困境更難破立：承認出身脈絡不代表向異化投降，而是區分性破立，同時警惕把「反思本身」變成新的優越感門票 (Breaking Out of Comfortable Middle-Class Alienation: Selective Renewal Within a Constitutive Context and Guarding Against Secondary Intellectual Elitism)

- [[YIYI-09]] `[應用]` `[延伸]` 要穿透都市異化的玻璃迷霧，必須同時握住三把鑰匙——不帶防禦的坦誠自我告白、看穿體制與盲區的外在省思，以及願意笨拙動手的具體理想實踐；別讓擅長分析的頭腦悄悄取代了另兩把 (Escaping Urban Alienation Requires Three Keys Together—Unguarded Self-Confession, Clear-Eyed Reflection on the Outside World, and Clumsy Hands-On Idealism—Without Letting Analytical Thinking Replace the Other Two)
