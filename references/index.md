# Personal Knowledge Graph: Master Index & Routing Table (卡片盒全局路由索引)

本檔案為 `zettelkasten-book-analyzer` 的**第一階段必載路由中心 (Stage-1 Routing Index)**。
全知識庫採用三層繼承拓撲（有向無環圖 DAG）組織，將「全局目錄索引 (`index.md`)」、「跨書同構連線庫 (`network_synthesis.md`)」與「各領域原子卡片檔 (`references/cards/*.md`)」分離儲存。

---

## 一、 三層繼承拓撲與全局卡片盒檔案總覽

1. **底層基石書 (Foundational Base Layer)**：提供跨領域公理、形式邏輯、數學結構、理性決策或元方法論的著作。
2. **衍生與領域應用書／作品 (Derived / Applied Layer & Narrative Works)**：繼承底層基石書的推論框架，在特定現象（如市場邊界、基因工程、資訊網路、青少年心理、通俗哲學）或敘事作品（文學、動畫／電影）進行實例化與極端邊界壓力測試。
3. **上游源頭與待讀延伸指標 (Upstream & Future Pointers)**：標記更深層的理論源頭或未來計畫推進的進階領域。

| 編號 | 卡片盒檔案路徑 (`references/cards/...`) | 書籍／作品叢集名稱 | 圖譜層級定位 | 核心跨域角色 |
| :--- | :--- | :--- | :--- | :--- |
| **01** | `references/cards/01_sandel_ethics.md` | **Michael Sandel 政治哲學系列**（《正義》、《錢買不到的東西》、《反對完美》、《成功的反思》） | 底層基石 + 衍生應用 + 上游指標 | 價值不可通約性、目的論 (*Telos*)、道德任意性與市場邊界審計 |
| **02** | `references/cards/02_harari_history_nexus.md` | **Yuval Noah Harari 歷史與資訊網路系列**（《人類大歷史》、《人類大命運》、《21堂課》、《連結》） | 底層基石 + 衍生演進 | 互為主體虛構故事、官僚分類抽屜、資訊網路秩序 vs. 真相、自我修正機制 |
| **03** | `references/cards/03_haidt_anxious_generation.md` | **Jonathan Haidt《失控的焦慮世代》** | 衍生應用層 | 演化心理學、反脆性、防禦模式與多代理人集體行動陷阱 |
| **04** | `references/cards/04_adler_how_to_read.md` | **Mortimer Adler《如何閱讀一本書》** | 元方法論層 (Meta-Methodology) | 字義共識 (Coming to Terms)、分析閱讀三階段與 AI 時代主題閱讀重構 |
| **05** | `references/cards/05_munger_mental_models.md` | **Charlie Munger《窮查理的普通常識》** | 跨學科決策與心理基石 | 多元思維模型格柵、逆向思考、底層金融機制與誤判心理學 25 傾向 |
| **06** | `references/cards/06_rowling_harry_potter.md` | **J.K. Rowling《哈利波特》本傳系列** | 衍生應用／文學倫理與權力病理模型 | 主體選擇高於天賦、死亡接納 vs. 分靈體異化、官僚體制傲慢與盲視 |
| **07A** | `references/cards/07a_epp_discrete_math.md` | **Susanna S. Epp《Discrete Mathematics》** | 形式邏輯與證明底層基石 | 逆否等價、量詞邏輯、反證法、迴圈不變量、商集抽象、偏序集、不可判定性 |
| **07B** | `references/cards/07b_friedberg_linear_algebra.md` | **Friedberg et al.《Linear Algebra》** | 線性結構與高維空間底層基石 | 基底與維度、Rank-Nullity 降維失真、結構同構、基底轉換不變量（含禁用限制） |
| **08** | `references/cards/08_aima_rational_agents.md` | **Russell & Norvig《AIMA》(前 3 章)** | 智慧體與計算搜尋底層基石 | 理性代理人、環境正交分類、控制論同構、組合爆炸與 $A^*$ 普適序列決策 |
| **09** | `references/cards/09_manson_subtle_art.md` | **Mark Manson《The Subtle Art...》** | 衍生應用／存在主義與斯多葛通俗轉譯 | 四大上游哲學還原、有限存在頻寬、後設情緒正回饋、Fault vs. Responsibility |
| **10** | `references/cards/10_cpp_abstraction.md` | **C++ 經典系列 (Meyers / Josuttis / Vandevoorde)** | 形式抽象與系統工程底層基石 | `Zero-Cost Abstractions`、`RAII`、`Class Invariants & UB`、`Reference Aliasing`、`Happens-Before` Poset |
| **11** | `references/cards/11_ikuhara_penguindrum.md` | **幾原邦彥《迴轉企鵝罐》(Mawaru Penguindrum)** | 衍生應用／敘事作品哲學社會學模型 | 優績羞辱與無用階級抹除、高壓育兒、教條劇本崇拜、跨世代原罪連帶、負面效益主義 vs. 休戚與共 |
| **12** | `references/cards/12_chazelle_whiplash_lalaland.md` | **Damien Chazelle《進擊的鼓手》&《樂來越愛你》** | 衍生應用／敘事作品哲學與美學模型 | 藝術目的論 (*Telos*)、自我工具化 vs. 構成性敘事自我、機會成本與跨時空關係印記 |
| **13** | `references/cards/13_kahneman_fast_slow.md` | **Daniel Kahneman《快思慢想》(Thinking, Fast and Slow)** | 認知與決策底層基石 | 雙系統運作與最省力法則、專注空位與任務組態、認知輕鬆度與過去感、問題替換與複雜系統禁區 |

* **跨書同構與辯證連線庫**：`references/network_synthesis.md`（收錄已驗證之跨學科結構同構與正交視角辯證審查，作為 Step 3 合成標竿）。

---

## 二、 個人記憶邊界與節點使用限制 (Mandatory Usage Constraints)

在進行第二階段選取卡片與第三階段合成（Step 3: Zettelkasten Network Synthesis）時，**必須嚴格遵守以下邊界限制**：

1. **`07b_friedberg_linear_algebra.md` 禁用與輕量限制**：
   - **`[FRIEDBERG-01]` ~ `[FRIEDBERG-06]`**：可調用作為結構同構基石，但須通過嚴格的形式映射審查，嚴禁對純人文敘事進行牽強附會的「詩意數學比喻」。
   - **`[FRIEDBERG-07]`（特徵值/對角化解耦）與 `[FRIEDBERG-08]`（內積空間/正交投影）**：使用者記憶已淡化，**僅可輕量點到為止引用**，不可展開繁瑣代數細節。
   - **`[FRIEDBERG-09]` ~ `[FRIEDBERG-14]`（Riesz 表示定理、伴隨算子、譜定理、SVD、二次型）**：屬於 AI 預先整理的存檔，使用者目前已遺忘，**嚴格禁止在卡片盒脈絡合成中主動調用**（除非使用者未來在對話中明確要求複習線性代數後半部）。
2. **`08_aima_rational_agents.md` 內部證明深度限制**：
   - **`[AIMA-08]`、`[AIMA-09]`、`[AIMA-10]`** 節點的高層概念（如 $f(n)=g(n)+h(n)$ 前瞻與回顧雙重視角、問題鬆弛超圖、偏序格支配、記憶體受限剪枝 `SMA*`、元層級狀態空間）可正常調用；但**其內部細部數學證明為 AI 補齊之鷹架，使用者已淡忘，合成時請聚焦於高階演算法結構洞見，勿強行展開底層形式證明細節**。
3. **拒絕無實質解釋力的「跳太遠」硬湊比喻**：
   - 嚴禁將線性代數、離散數學或 C++ 語法（如 `Move Semantics`、`Rank-Nullity`）強行套用在純文學／動畫的情感救贖或倫理象徵上。跨領域連結必須具備真實的解釋增益（Explanatory Gain），若人文社科、心理學與文學模型（如 Sandel, Harari, Manson, Munger, Harry Potter）已能精準且自洽地解釋，優先使用同域或鄰近領域模型。

---

## 三、 全局原子節點輕量路由表 (Compact Node Directory)

分析新書或新作品時，請先掃描下方全庫節點標題，挑選出 **3 至 5 個**最能產生「底層溯源」、「跨領域結構同構」或「辯證張力碰撞」的卡片盒檔案，再透過 `skills:get_skill_resources` 批次載入該檔案讀取完整定義。

### 01. Michael Sandel 政治哲學與倫理學體系 (`references/cards/01_sandel_ethics.md`)
* **1.0 上游源頭指標 (`Liberalism and the Limits of Justice`)**
  - `[SANDEL-UP01]` 無負荷的自我 vs. 構成性社群主義 (The Unencumbered Self vs. Constitutive Communitarianism)
* **1.1 底層基石書：《正義》(Justice)**
  - `[SANDEL-J01]` 邊沁功利主義與量化折算暴力 (Bentham's Utilitarianism & Cost-Benefit Calculus)
  - `[SANDEL-J02]` 密爾對功利主義的修正：高級快樂與個人自由 (J.S. Mill: Higher Pleasures & Individual Liberty)
  - `[SANDEL-J03]` 諾齊克自由至上主義與自我所有權 (Nozick's Libertarianism, Self-Ownership & Entitlement Theory)
  - `[SANDEL-J04]` 自由市場的兩種截然不同辯護 (Two Defenses of Markets: Libertarian Choice vs. Utilitarian Welfare)
  - `[SANDEL-J05]` 康德道德哲學 I：純粹實踐理性、自律 vs. 他律 (Kant: Autonomy vs. Heteronomy)
  - `[SANDEL-J06]` 康德道德哲學 II：假言令式 vs. 定言令式 (Hypothetical vs. Categorical Imperatives)
  - `[SANDEL-J07]` 羅爾斯對現實契約的解構：同意不等於正義 (Rawls: Moral Limits of Actual Contracts)
  - `[SANDEL-J08]` 無知之幕與差異原則 (The Veil of Ignorance & The Difference Principle)
  - `[SANDEL-J09]` 道德任意性與對「個人應得」的徹底拆解 (Moral Arbitrariness & Rejection of Moral Desert)
  - `[SANDEL-J10]` 亞里斯多德目的論與榮譽性分配正義 (Aristotle's Teleology: Telos & Honorific Justice)
  - `[SANDEL-J11]` 政治的目的與公民美德的養成 (Politics as Cultivating Civic Virtue)
  - `[SANDEL-J12]` 麥金泰爾的敘事性自我 (MacIntyre's Narrative Conception of the Self)
  - `[SANDEL-J13]` 道德責任的三層光譜：自然義務、自願義務、連帶與成員義務 (Three Categories of Moral Responsibility)
  - `[SANDEL-J14]` 自由主義「價值中立性」的破產與共同善政治 (Failure of Liberal Neutrality & Politics of the Common Good)
* **1.2 衍生應用書 A：《錢買不到的東西》(What Money Can't Buy)**
  - `[SANDEL-M01]` 市場經濟 vs. 市場社會 (Market Economy vs. Market Society)
  - `[SANDEL-M02]` 反對市場擴張的兩大獨立判準：公平性異議 vs. 腐蝕性異議 (Fairness vs. Corruption Objection)
  - `[SANDEL-M03]` 排隊倫理 vs. 市場出價倫理 (Ethics of the Queue vs. Ethics of the Market)
  - `[SANDEL-M04]` 罰款 (Fine) 變質為規費 (Fee)：標價對社會規範的抹殺
  - `[SANDEL-M05]` 內在道德動機的排擠效應 (The Crowding-Out Effect)
  - `[SANDEL-M06]` 駁斥「經濟學家的愛心節約論 (Economism's Scarcity of Altruism)」：道德作為肌肉
  - `[SANDEL-M07]` 社會包廂化與公民共同體的空洞化 (Skyboxification of Society & Erosion of Common Ground)
* **1.3 衍生應用書 B：《反對完美》(The Case Against Perfection)**
  - `[SANDEL-P01]` 治療 (Treatment) vs. 強化 (Enhancement) 的道德分界
  - `[SANDEL-P02]` 自由主義語彙（自主權與公平性）在基因工程前的失語
  - `[SANDEL-P03]` 普羅米修斯式的極致控制欲 (Promethean Drive to Mastery / Hyper-Agency)
  - `[SANDEL-P04]` 生命的「恩賜意識 (Sense of Giftedness)」與謙卑基石
  - `[SANDEL-P05]` 對「不請自來的意外 (Openness to the Unbidden)」之敞開 (William F. May)
  - `[SANDEL-P06]` 雙親之愛的失衡：接受的愛 vs. 改造的愛 (Accepting Love vs. Transforming Love & Hyper-Parenting)
  - `[SANDEL-P07]` 舊優生學 vs. 自由市場與自由主義優生學 (Old vs. Free-Market & Liberal Eugenics)
  - `[SANDEL-P08]` 消滅偶然性的三大道德災難：謙卑喪失、責任爆炸與社會連帶瓦解
* **1.4 衍生應用書 C：《成功的反思》(The Tyranny of Merit)**
  - `[SANDEL-T01]` 神學救贖論向世俗績優主義的轉化 (From Providentialism to Secular Meritocracy)
  - `[SANDEL-T01a]` 神義論三難推理（Theodicy Trilemma）的「自由意志甩鍋機制」與中西宇宙觀之義命分流
  - `[SANDEL-T02]` 「向上流動修辭 (The Rhetoric of Rising)」的意識形態陷阱
  - `[SANDEL-T02a]` 相對流動率（Relative Mobility）vs. 共同繁榮（Shared Prosperity）的階梯橫檔悖論與語用學偷換
  - `[SANDEL-T03]` 績優主義對靈魂的雙重腐蝕：贏家的傲慢與輸家的屈辱 (Hubris of Winners & Humiliation of Losers)
  - `[SANDEL-T04]` 文憑主義作為最後一個合法的社會偏見 (Credentialism as the Last Acceptable Prejudice)
  - `[SANDEL-T04a]` 代議制「目的 vs. 手段」的切分紅線與「價值框架決定事實感知（Opinion Shapes Perception）」的認識論閉環
  - `[SANDEL-T05]` 技術官僚治國對公共道德辯論的掏空 (Technocratic Governance vs. Moral Judgement)
  - `[SANDEL-T06]` 市場價值與社會貢獻價值的徹底脫鉤 (Market Value != Moral Worth or Social Contribution)
  - `[SANDEL-T06a]` 衍生性金融對賭（Naked CDS / 高頻交易）脫離實體投資的「賭場零和性」與表現性稅制（Expressive Taxation）改革
  - `[SANDEL-T07]` 從分配正義轉向「貢獻正義 (Contributive Justice)」與工作尊嚴 (Dignity of Work)
  - `[SANDEL-T07a]` 「經濟利益 vs. 文化地位」的假二分法、絕望死（Deaths of Despair）與「公民彼此虧欠什麼」的三層構成性論證
  - `[SANDEL-T08]` 「努力（Effort）」作為超驗自由意志構成性要素的武器化迷思與神經／制度解構
  - `[SANDEL-T09]` 羅爾斯「法定資格（Entitlement）vs. 道德應得（Moral Desert）」及「正當優先於善」的心理防禦破產與「過度吹捧才能（Valorizing Talent）」謬誤
  - `[SANDEL-T10]` 優績篩選機器（The Sorting Machine）的「只分流不審判」矛盾、「受傷的贏家」之自動機順從與門檻抽籤制（Lottery of the Qualified
  - `[SANDEL-T11]` 打破高等教育高塔壟斷的「平民人文與公民思辨傳統」及 AI 時代的認知大分野（Cognitive Bifurcation）

### 02. Yuval Noah Harari 歷史與資訊網路體系 (`references/cards/02_harari_history_nexus.md`)
* **2.1 底層基石書：《人類大歷史》(Sapiens)**
  - `[HARARI-S01]` 認知革命與虛構語言的誕生 (The Cognitive Revolution & Fictive Language / 突破鄧巴數)
  - `[HARARI-S02]` 三重現實架構：客觀、主觀與互為主體現實 (Objective, Subjective, and Intersubjective Reality)
  - `[HARARI-S03]` 農業革命：歷史上最大的演化騙局 (DNA 拷貝數極大化 vs. 個體主觀幸福感)
  - `[HARARI-S04]` 奢侈品陷阱與棘輪效應 (The Luxury Trap & Ratchet Effect)
  - `[HARARI-S05]` 文字的起源：大腦外部的官僚記帳系統 (Writing as an External Bureaucratic Data-Processing System)
  - `[HARARI-S06]` 人類歷史的三大普世統合引擎 I：金錢 (Money as the Universal Medium of Trust)
  - `[HARARI-S07]` 人類歷史的三大普世統合引擎 II：帝國主義的雙面性 (Imperial Visions)
  - `[HARARI-S08]` 人類歷史的三大普世統合引擎 III：普世宗教與現代意識形態 (Natural-Law Religions & Humanism)
  - `[HARARI-S09]` 科學革命的真正奇點：「承認無知 (Ignoramus)」
  - `[HARARI-S10]` 科學、帝國與資本主義的正回饋飛輪與「信貸 (Credit)」
* **2.2 衍生演進書：《人類大命運》(Homo Deus) 與《21世紀的21堂課》(21 Lessons)**
  - `[HARARI-H01]` 人文主義的三大教派分裂：自由、社會、演化人文主義
  - `[HARARI-H02]` 生物學教條對自由主義的釜底抽薪：有機體即演算法、體驗自我 vs. 敘事自我
  - `[HARARI-H03]` 意識 (Consciousness) 與智慧 (Intelligence) 的大脫鉤 (The Great Decoupling)
  - `[HARARI-H04]` 可被駭入的人類 (Hackable Humans：生物學知識 × 運算能力 × 感測數據)
  - `[HARARI-H05]` 數據主義 (Dataism)
  - `[HARARI-H06]` 無用階級的崛起 (Rise of the Useless Class：從被剝削者淪為無關緊要者)
* **2.3 資訊網路總論：《連結》(Nexus)**
  - `[HARARI-N01]` 破除「天真資訊觀 (The Naive View of Information)」
  - `[HARARI-N02]` 資訊的本質是「連結 (Nexus)」，且「秩序 (Order)」與「真相 (Truth)」存在結構性張力
  - `[HARARI-N03]` 故事對決故事 (Story-to-Story Networks)
  - `[HARARI-N04]` 文件、清單與官僚體制的「抽屜邏輯」(Documents, Lists, Bureaucracy & Pigeonholing)
  - `[HARARI-N05]` 「永不犯錯之神聖經典」的死胡同與體制劫持 (The Trap of Infallible Texts & Institutional Capture)
  - `[HARARI-N06]` 強大的「自我修正機制 (Strong Self-Correcting Mechanisms)」
  - `[HARARI-N07]` 民主分散式網路 vs. 極權星狀集中網路的資訊拓撲與科技門檻
  - `[HARARI-N08]` AI 的本質定義：非有機自主代理人 (Alien Intelligence / Autonomous Agent)，而非被動工具
  - `[HARARI-N09]` AI 對民主制度的四大結構性衝擊（憤怒演算法、偽造親密、黑箱官僚、全天候生物監控）
  - `[HARARI-N10]` AI 對極權獨裁者的致命威脅 (The Dictator's Dilemma)
  - `[HARARI-N11]` 矽幕降臨與電腦間現實 (The Silicon Curtain & Inter-Computer Reality)

### 03. Jonathan Haidt《失控的焦慮世代》(`references/cards/03_haidt_anxious_generation.md`)
- `[HAIDT-01]` 童年大重塑：從玩耍本位到手機本位 (The Great Rewiring of Childhood, 2010–2015)
- `[HAIDT-02]` 反脆性與自由玩耍的演化生物學功能 (Antifragility & Evolutionary Function of Free Play)
- `[HAIDT-03]` 雙重結構失衡：現實過度保護 (Safetyism) vs. 虛擬保護不足
- `[HAIDT-04]` 神經行為模式的鎖死：探索模式 vs. 防禦模式 (Discover Mode vs. Defend Mode)
- `[HAIDT-05]` 演化錯配：實體同步與儀式感 vs. 虛擬非同步展演 (Embodiment & Synchrony vs. Asynchronous Performance)
- `[HAIDT-06]` 手機本位童年的四大基礎傷害機制（社交剝奪、睡眠剝奪、注意力碎片化、多巴胺成癮）
- `[HAIDT-07]` 性別差異的不對稱病理（女孩關係型攻擊/視覺比較 vs. 男孩虛擬退縮 Failure to Launch）
- `[HAIDT-08]` 集體行動困境與協調陷阱 (Collective Action Problems & Nash Equilibrium Traps)

### 04. Mortimer Adler《如何閱讀一本書》(`references/cards/04_adler_how_to_read.md`)
- `[ADLER-01]` 主動閱讀與理解梯度的跨越：資訊 vs. 理解 (Reading for Information vs. Understanding)
- `[ADLER-02]` 主動閱讀者的四個基本義務提問 (The Four Basic Questions of a Demanding Reader)
- `[ADLER-03]` 第一層次：基礎閱讀 (Elementary Reading) 與【AI 時代的語法降維協作】
- `[ADLER-04]` 第二層次 A：檢視閱讀一——系統化略讀 (Inspectional Reading I: Systematic Skimming)
- `[ADLER-05]` 第二層次 B：檢視閱讀二——粗淺閱讀 (Inspectional Reading II: Superficial Reading)
- `[ADLER-06]` 【AI 時代對檢視閱讀的戰略調整：升級為「人機雙軌勘探」】
- `[ADLER-07]` 第三層次：分析閱讀第一階段——掌握結構大綱的四條規則 (分類、單句濃縮、架構拆解、問題意識)
- `[ADLER-08]` 第三層次：分析閱讀第二階段——詮釋內容與邏輯鏈的四條規則 (達成字義共識 Coming to Terms、抓取主旨、重構論證、解答狀態)
- `[ADLER-09]` 第三層次：分析閱讀第三階段——公正評斷的智慧禮節與四個客觀批評判準 (知識不足、知識有誤、推論不合邏輯、分析不夠完整)
- `[ADLER-10]` 【AI 時代對分析閱讀的重構：從孤獨解碼到「形式化邏輯壓力測試」】
- `[ADLER-11]` 第四層次：主題閱讀 (Syntopical Reading) 的五個標準步驟（含建立中立主題詞彙表 Neutral Terminology）
- `[ADLER-12]` 【AI 時代對主題閱讀的革命：個人輕量卡片盒 (Zettelkasten) 的即時實踐】

### 05. Charlie Munger《窮查理的普通常識》(`references/cards/05_munger_mental_models.md`)
* **5.1 跨學科思維模型格柵與底層金融機制**
  - `[MUNGER-M01]` 多元思維模型格柵與鐵鎚人症候群 (Latticework of Mental Models & Man-with-a-Hammer Syndrome)
  - `[MUNGER-M02]` 逆向思考法 (Inversion — Jacobi's Dictum: "Invert, always invert")
  - `[MUNGER-M03]` 能力圈與邊界自知 (Circle of Competence & Epistemic Humility)
  - `[MUNGER-M04]` 機會成本作為終極決策濾鏡 (Opportunity Cost as the Ultimate Filter)
  - `[MUNGER-M05]` 工程學與物理學模型：安全邊際、備援系統與臨界質量 (Margin of Safety, Backup Systems & Critical Mass)
  - `[MUNGER-M06]` 生物演化與微觀經濟學模型：紅皇后競爭與商業護城河 (Red Queen Effect & Economic Moats)
  - `[MUNGER-M07]` 內在價值、自由現金流折現 (DCF) vs. 市場先生 (Mr. Market)
  - `[MUNGER-M08]` 複利機器、保險浮存金 (Insurance Float) 與資本配置
  - `[MUNGER-M09]` 委託—代理問題 (Principal-Agent Problem) 與制度性強制力 (The Institutional Imperative)
* **5.2 人類誤判心理學：25 個標準成因**
  - `[MUNGER-P01]` 獎勵與懲罰超級反應傾向 (Reward and Punishment Superresponse / Incentive-Caused Bias)
  - `[MUNGER-P02]` 喜歡/熱愛傾向 (Liking/Loving Tendency)
  - `[MUNGER-P03]` 討厭/憎恨傾向 (Disliking/Hating Tendency)
  - `[MUNGER-P04]` 避免懷疑傾向 (Doubt-Avoidance Tendency)
  - `[MUNGER-P05]` 避免不一致傾向（承諾與一致性偏誤 Inconsistency-Avoidance Tendency）
  - `[MUNGER-P06]` 好奇心傾向 (Curiosity Tendency)
  - `[MUNGER-P07]` 康德式公平傾向 (Kantian Fairness Tendency)
  - `[MUNGER-P08]` 羨慕/妒忌傾向 (Envy/Jealousy Tendency)
  - `[MUNGER-P09]` 回饋傾向（互惠與報復 Reciprocation Tendency）
  - `[MUNGER-P10]` 受簡單聯想影響傾向（巴夫洛夫制約與波斯信使症候群 Influence-from-Mere-Association）
  - `[MUNGER-P11]` 簡單的、避免痛苦的心理否認 (Simple, Pain-Avoiding Psychological Denial)
  - `[MUNGER-P12]` 自視過高傾向（稟賦效應與自我中心偏誤 Excessive Self-Regard Tendency）
  - `[MUNGER-P13]` 過度樂觀傾向 (Overoptimism Tendency)
  - `[MUNGER-P14]` 被剝奪超級反應傾向（損失趨避與差一點就得到的暴怒 Deprival-Superreaction Tendency）
  - `[MUNGER-P15]` 社會認同傾向（從眾與旁觀者效應 Social-Proof Tendency）
  - `[MUNGER-P16]` 對比錯誤反應傾向（溫水煮青蛙與錨定陷阱 Contrast-Misreaction Tendency）
  - `[MUNGER-P17]` 壓力影響傾向 (Stress-Influence Tendency)
  - `[MUNGER-P18]` 錯誤衡量易得性傾向（可得性偏誤與生動性陷阱 Availability-Misweighing Tendency）
  - `[MUNGER-P19]` 不用就忘傾向 (Use-It-or-Lose-It Tendency)
  - `[MUNGER-P20]` 化學物質錯誤影響傾向 (Drug-Misinfluence Tendency)
  - `[MUNGER-P21]` 衰老錯誤影響傾向 (Senescence-Misinfluence Tendency)
  - `[MUNGER-P22]` 權威錯誤影響傾向（米爾格倫服從實驗與機長症候群 Authority-Misinfluence Tendency）
  - `[MUNGER-P23]` 廢話傾向 (Twaddle Tendency)
  - `[MUNGER-P24]` 重視理由傾向 (Reason-Respecting Tendency)
  - `[MUNGER-P25]` Lollapalooza 傾向——多重心理傾向非線性共振爆炸 (Lollapalooza Tendency)

### 06. J.K. Rowling《哈利波特》本傳系列 (`references/cards/06_rowling_harry_potter.md`)
- `[HP-01]` 主體選擇高於天賦與宿命論 (Agency & Choice over Innate Ability)
- `[HP-02]` 死亡的坦然接納 vs. 恐懼死亡導致的靈魂異化 (Acceptance of Mortality vs. Horcrux Pathology)
- `[HP-03]` 鄧不利多的權力戒慎與能力圈自知 (Dumbledore's Epistemic Humility & Distrust of Power)
- `[HP-04]` 官僚體制的認知防禦與拒絕面對不適真相 (Institutional Willful Blindness & Ministry Pathology)
- `[HP-05]` 預言的自我實現機制與控制悖論 (Self-Fulfilling Prophecy & Epistemic Trap)
- `[HP-06]` 血統純潔論、種族階級迷思與隱性制度壓迫 (Blood Purity Ideology & Structural Subjugation)
- `[HP-07]` 石內卜與道德複雜性：超越善惡二元論 (Moral Ambiguity & The Divided Heart)
- `[HP-08]` 非工具性的愛與犧牲作為功利算計者的絕對盲區 (Non-Instrumental Love vs. Utilitarian Blindness)

### 07A. Susanna S. Epp《Discrete Mathematics》(`references/cards/07a_epp_discrete_math.md`)
- `[EPP-01]` 命題邏輯、充分/必要條件與逆否等價 (Propositional Logic, Sufficiency/Necessity & Contrapositive Equivalence)
- `[EPP-02]` 量詞邏輯、De Morgan 否定律與多重限定詞順序 (Quantifiers, De Morgan's Laws & Nested Quantifier Order)
- `[EPP-03]` 嚴密證明的展開步驟：通用實例化與直接證明 (Universal Instantiation, Method of Direct Proof & Generic Particular)
- `[EPP-04]` 間接證明與分情況窮盡法 (Proof by Contradiction / Reductio ad Absurdum & Division into Cases)
- `[EPP-05]` 存在性證明：構造性 vs. 非構造性證明 (Constructive vs. Non-Constructive Existence Proofs)
- `[EPP-06]` 數學歸納法、強歸納法與良序原則的邏輯三合一 (Mathematical Induction, Strong Induction & Well-Ordering Principle)
- `[EPP-07]` 迴圈不變量定理與演算法形式驗證 (Loop Invariant Theorem & Formal Verification)
- `[EPP-08]` 二元關係：等價關係、等價類與集合分割商集抽象 (Equivalence Relations, Equivalence Classes & Partitions $A/R$)
- `[EPP-09]` 偏序關係 (Poset) vs. 全序關係 (Total Order) 與不可比較元素 (Incomparable Elements)
- `[EPP-10]` 函數映射、鴿籠原理與無限的階層：康托爾對角線論證 (Mappings, Pigeonhole Principle & Cantor's Diagonalization)
- `[EPP-11]` 羅素悖論與樸素集合論的崩潰 (Russell's Paradox & Self-Referential Antinomy)
- `[EPP-12]` 停機問題、不可判定性與形式系統的絕對極限 (The Halting Problem, Undecidability & Gödelian Limits)

### 07B. Friedberg et al.《Linear Algebra》(`references/cards/07b_friedberg_linear_algebra.md`)
- `[FRIEDBERG-01]` 向量空間公理化與子空間封閉性 (Axiomatic Vector Spaces over a Field $F$ & Subspaces)
- `[FRIEDBERG-02]` 線性獨立、生成空間、基底與維度不變量 (Linear Independence, Span, Ordered Basis & Dimension)
- `[FRIEDBERG-03]` 線性變換、零空間（核）與值域 (Linear Transformations, Null Space / Kernel & Range / Image)
- `[FRIEDBERG-04]` 秩—零度定理：維度守恆與降維壓縮鐵律 (Dimension Theorem / Rank-Nullity Theorem)
- `[FRIEDBERG-05]` 向量空間的結構同構 (Isomorphism of Vector Spaces, $V \cong W$)
- `[FRIEDBERG-06]` 基底變換、相似矩陣與視角不變量 (Change of Coordinate Matrix $B = Q^{-1}AQ$ & Invariants)
- `[FRIEDBERG-07]` *[輕量引用]* 特徵值、特徵向量與對角化解耦 (Eigenvalues, Eigenvectors & Diagonalization)
- `[FRIEDBERG-08]` *[輕量引用]* 內積空間、標準正交基底與正交投影最佳近似 (Inner Product Spaces & Orthogonal Projection)
- `[FRIEDBERG-09]` ~ `[FRIEDBERG-14]` *[禁用：使用者已遺忘]* (里斯表示定理、伴隨算子、正規/自伴算子、酉算子、譜定理、SVD 與偽逆、雙線性形式與二次型)

### 08. Russell & Norvig《AIMA》(`references/cards/08_aima_rational_agents.md`)
- `[AIMA-01]` AI 的四象限分野與「理性代理人 (Rational Agent)」典範確立
- `[AIMA-02]` 代理人的數學定義 ($f: \mathcal{P}^* \to \mathcal{A}$)、PEAS 框架與理性 vs. 全知的嚴格區分
- `[AIMA-03]` AI 與控制理論、控制論及動力系統的深層結構同構 (Isomorphism with Control Theory & Cybernetics)
- `[AIMA-04]` 任務環境的七大獨立正交維度 (The 7 Orthogonal Dimensions of Task Environments)
- `[AIMA-05]` 代理人內部心智架構的五層演化階層與三種狀態表徵粒度 (Atomic, Factored, Structured)
- `[AIMA-06]` 問題求解的形式化與「組合爆炸 / NP 難題」作為智慧的本質挑戰 ($O(b^d)$ & Heuristic Pruning)
- `[AIMA-07]` 盲目搜尋的時空極限與迭代加深搜尋的工程智慧 (Uninformed Search Trade-offs & IDS)
- `[AIMA-08]` *[勿展開細部證明]* $A^*$ 搜尋：統攝全局的普適序列決策框架 ($f(n) = g(n) + h(n)$、Admissibility 與 Consistency)
- `[AIMA-09]` *[勿展開細部證明]* 啟發式函數的生成機制：問題鬆弛超圖、支配性偏序格與有效分支因子
- `[AIMA-10]` *[勿展開細部證明]* 組合爆炸、記憶體瓶頸 (`IDA*`, `SMA*`) 與元層級狀態空間 (Meta-Level State Space)

### 09. Mark Manson《The Subtle Art...》(`references/cards/09_manson_subtle_art.md`)
* **上游哲學還原指標**
  - `[MANSON-UPSTREAM-1]` 晚期斯多葛學派：控制二分法 (Dichotomy of Control) 與無記之物 (*Adiaphora*)
  - `[MANSON-UPSTREAM-2]` 存在主義哲學：存在先於本質、激進自由與自欺 (Bad Faith)
  - `[MANSON-UPSTREAM-3]` 佛教「苦諦／愛取 (*Taṇhā*)」與阿蘭・瓦茨 (Alan Watts)
  - `[MANSON-UPSTREAM-4]` 歐內斯特・貝克爾《拒斥死亡》(Ernest Becker) 與恐懼管理理論、不朽計畫 (*Causa Sui*)
* **核心原子節點**
  - `[MANSON-01]` 有限存在頻寬與終極關懷的優先序篩選 (Finite Existential Bandwidth & Hierarchy of Ultimate Concerns)
  - `[MANSON-02]` 逆向法則與後設情緒正回饋發散 (The Backwards Law & Meta-Emotional Positive Feedback Loop)
  - `[MANSON-03]` 痛苦選擇權與過程導向的目的論 (Pain Selection & Process-Oriented Teleology)
  - `[MANSON-04]` 因果過錯與存在主義責任的嚴格解耦 (Strict Decoupling of Causal Fault vs. Existential Responsibility)
  - `[MANSON-05]` 價值判準的結構性審計：內在可控 vs. 外在比較 (Internal/Controllable vs. External/Comparative Values)
  - `[MANSON-06]` 激進可錯論與敘事自我的解構 (Radical Fallibilism & Deconstruction of the Narrative Self)
  - `[MANSON-07]` 死亡意識（Memento Mori）與虛假不朽計畫的剝離

### 10. C++ 經典技術書籍系列 (`references/cards/10_cpp_abstraction.md`)
- `[CPP-01]` `Zero-Cost Abstractions` & `Leaky Abstractions`
- `[CPP-02]` `RAII (Resource Acquisition Is Initialization)` & Deterministic Scope-Bound Lifetime
- `[CPP-03]` `Class Invariants`, Design by Contract & `Undefined Behavior (UB)`
- `[CPP-04]` `Value Semantics` vs. `Reference Aliasing` & Shared Mutable State
- `[CPP-05]` `Move Semantics`, `Value Categories` (`lvalue`, `prvalue`, `xvalue`) & Ownership Transfer
- `[CPP-06]` `Type Deduction` (`auto`, `decltype`), `Universal/Forwarding References` (`T&&`) & `Reference Collapsing`
- `[CPP-07]` Compile-Time Metaprogramming (`Templates`, `SFINAE`, `constexpr`, C++20 `concepts`)
- `[CPP-08]` Exception Safety Guarantees (`Basic`, `Strong`, `noexcept`) & Transactional Semantics
- `[CPP-09]` Abstract Machine Memory Model, `std::atomic` & `Happens-Before` Poset
- `[CPP-10]` Meyers' Interface Contract Design Principle ("Make interfaces easy to use correctly and hard to use incorrectly")

### 11. 幾原邦彥《迴轉企鵝罐》(`references/cards/11_ikuhara_penguindrum.md`)
* **11.0 上游文學與歷史源頭指標**
  - `[PENGUIN-UP01]` 宮澤賢治《銀河鐵道之夜》(Kenji Miyazawa's *Night on the Galactic Railroad*) 與「天蠍之火 (The Scorpion's Fire)」
  - `[PENGUIN-UP02]` 1995 東京地鐵沙林毒氣事件與村上春樹《地下鐵事件》／《1Q84》(1995 Sarin Attack & Murakami's *Underground* / *1Q84*)
* **11.1 敘事哲學與社會學核心原子節點（去劇情化標題 API）**
  - `[PENGUIN-01]` 優績篩選體制下的自我羞辱內化與「無用階級」的社會性抹除 (Internalized Meritocratic Humiliation & Social Erasure of the Useless Class)
  - `[PENGUIN-02]` 高壓育兒（Hyper-Parenting）與過度主宰欲對「無條件接納之愛」的吞噬 (Hyper-Parenting & Hyper-Agency Destroying Unconditional Accepting Love)
  - `[PENGUIN-03]` 教條劇本崇拜與自我修正機制的喪失：當「秩序神話」凌駕於「血肉現實」 (Infallible Script Worship & Loss of Self-Correction: Order Overriding Biological Reality)
  - `[PENGUIN-04]` 跨世代歷史原罪的道德連帶悖論：在「原子化切割」與「部落式護短」之間 (The Paradox of Intergenerational Moral Liability: Between Atomistic Disavowal and Tribalism)
  - `[PENGUIN-05]` 救贖與生命延續的市場化腐蝕效應，以及贏家與輸家的「社會包廂化」 (Market Corruption of Redemption & Skyboxification of Class Space)
  - `[PENGUIN-06]` 解構虛構神話後的「負面效益主義」虛無死局：為何看穿一切的冷血理性會導向毀滅世界？ (Post-Deconstruction Nihilism & Negative Utilitarian World-Formatting)
  - `[PENGUIN-07]` 苦難的本體論真實性作為反擊虛無的支點：從解構舊神話到以血肉重寫互為主體敘事 (Ontological Realness of Suffering as the Fulcrum Against Nihilism: Rewriting Intersubjective Myth)
  - `[PENGUIN-08]` 道德任意性下的「休戚與共（Solidarity）」與跨世代自我犧牲贖罪 (Solidarity under Moral Arbitrariness & Intergenerational Atonement)

### 12. Damien Chazelle《進擊的鼓手》&《樂來越愛你》(`references/cards/12_chazelle_whiplash_lalaland.md`)
- `[CHAZELLE-01]` 美學原教旨主義的「自我工具化與標本死局」vs. 作為互為主體動態對話的藝術目的論 (*Telos*) (Aesthetic Fundamentalism & Self-Instrumentalization vs. Art's *Telos* as Generative Intersubjective Dialogue)
- `[CHAZELLE-02]` 「無負荷／工具化自我」對決「構成性敘事自我」：藝術追夢中的機會成本與跨時空關係印記 (Unencumbered/Instrumentalized Self vs. Constitutive Narrative Self: Opportunity Cost & Enduring Relational Imprints in Artistic Pursuit)

### 13. Daniel Kahneman《快思慢想》(Thinking, Fast and Slow) (`references/cards/13_kahneman_fast_slow.md`)
* **Part I：雙系統 (Two Systems — 導論 & Ch. 1–9)**
  - `[KAHNEMAN-01]` 雙系統分工與「最省力法則」：快直覺預設領航、慢理性惰性把關 (Dual-Process Architecture & The Law of Least Effort)
  - `[KAHNEMAN-02]` 任務組態（Task Set）、單一專注空位與「被迫快想的慢思考」 (Task Sets, Single-Slot Focus & High-Speed System 2 Overload)
  - `[KAHNEMAN-03]` 聯想機器的自動擴散、促發效應與「心智霰彈槍」的過度運算 (Associative Activation, Priming & The Mental Shotgun)
  - `[KAHNEMAN-04]` 認知輕鬆度（Cognitive Ease）：把不同感受壓進同一條光譜、「過去感」錯覺與真相錯覺 (Cognitive Ease: Collapsing Diverse Sources onto One Spectrum, Pastness & Illusion of Truth)
  - `[KAHNEMAN-05]` 常態預期（Norms）、瞬間違和感警報與「萬物皆有意圖」的腦補本能 (Norm Theory, Instant Anomaly Alerts & Hyperactive Intention Projection)
  - `[KAHNEMAN-06]` 專家直覺（Skill）與啟發式捷思（Heuristics）的雙來源判準及「跨出能力圈無警報」盲點 (True Expert Skill vs. Heuristic Shortcuts & The Silent Boundary of Competence)
  - `[KAHNEMAN-07]` 眼見即全貌（WYSIATI）、先相信後懷疑與「知道越少越自信」的連貫度陷阱 (What You See Is All There Is, Default Belief & The Coherence-Confidence Trap)
  - `[KAHNEMAN-08]` 搞丟加法器的殘障功利主義：原型平均值替換、規模不敏感與「少即是多」悖論 (Crippled Utilitarianism Without an Adder: Prototype Averaging, Scope Insensitivity & Less-is-More)
  - `[KAHNEMAN-09]` 問題替換（Attribute Substitution）、跨維度強度匹配與情感捷思法 (Attribute Substitution, Cross-Dimensional Intensity Matching & The Affect Heuristic)
  - `[KAHNEMAN-10]` 系統 1 直覺必死無疑的「七大複雜系統禁區」與四大反直覺悖論算術模型 (The Seven Forbidden Zones of System 1 Intuition & Four Counter-Intuitive Quantitative Paradoxes)
* **Part II ~ Part V（Ch. 10–38）**：[預留區段，待後續閱讀推進後追加節點]
