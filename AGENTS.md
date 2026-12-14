# Zettelkasten Obsidian Vault Rules (`AGENTS.md`)

本 Vault 為個人跨學科知識圖譜（Obsidian Zettelkasten），由 `zettelkasten-book-analyzer` Skill 與 Obsidian / Git 共同維護。凡新增、修改或重組卡片，必須嚴格遵守本檔與 `STYLE_GUIDE.md` 的撰寫規範。

## 1. 目錄架構

- `STYLE_GUIDE.md`：卡片撰寫與分層架構完整規範（單一職責、去劇情化一句話標題、四層知識架構、零未吃透公式、單卡自足與雙速工作流）。
- `00_Index/Index.md`：全局第一階段路由索引（Stage-1 Routing Index）。
- `00_Index/MOC/MOC_<編號>_<名稱>.md`：各書系／作品叢集的 Map of Content（保留叢集結構定位、閱讀進度、重現危機防雷與跨盒連結指標）。
- `01_Cards/<編號>_<名稱>/<NODE-ID>.md`：單一原子概念卡片，依書系分資料夾，檔名一律使用不可變簡短 ID（如 `SANDEL-J09.md`、`KAHNEMAN-16.md`）。
- `02_Synthesis/SYN_Index.md` 與 `02_Synthesis/SYN-*.md`：跨書結構同構（`SYN-ISO-*`）與辯證張力（`SYN-DIA-*`）高階連線卡。

## 2. 原子卡片 YAML Frontmatter 規格

每張卡片必須具備合法的 YAML Frontmatter：

```yaml
---
id: KAHNEMAN-16
title: "一句話核心命題或機制介面標題（含英文原文對照）"
aliases:
  - "[KAHNEMAN-16]"
  - "中文簡短標題"
  - "English Canonical Title"
cluster: 13_Kahneman
moc: "[[MOC_13_Kahneman]]"
source: "Daniel Kahneman《快思慢想》"
section: "所屬分層或章節"
layer: base          # base | derived | upstream | meta
usage_policy: active # active | light_only | high_level_only | forbidden
tags:
  - cognitive-psychology
  - kahneman
  - type/core        # type/core | type/mechanism | type/application | type/empirical
extends:
  - "[[EPP-01]]"
---
```

- 僅需填寫非空的 typed link 欄位，保持 YAML 簡潔。
- 所有 `usage_policy: forbidden`（如 `FRIEDBERG-09` ~ `FRIEDBERG-14`）嚴禁於一般分析主動調用；`light_only` 僅可輕量點到為止；`high_level_only` 勿展開細部形式證明。

## 3. Typed Links（有型別關聯）詞彙表

卡片間關聯一律同時寫入 YAML Frontmatter（供 Obsidian Properties / Graph View / Backlinks / Bases 原生索引）與正文雙鏈 `[[NODE-ID]]`：

| YAML 欄位 | 語意關係 | 使用時機 |
| :--- | :--- | :--- |
| `extends` | 繼承／延伸／前置依賴 | 衍生應用繼承底層公理、或進階卡片依賴前置原語（對應 `↑ 繼承擴充` / `依賴脈絡`） |
| `causes` | 成因／導致 | 本節點機制直接引發目標節點現象（$A \to B$） |
| `caused_by` | 由…引起 | 本節點現象源於目標節點機制（$B \leftarrow A$） |
| `isomorphic_to` | 結構同構 | 跨領域具備實質解釋增益(explanatory gain)之相同生成機制（對應 `↔ 結構同構` / `SYN-ISO-*`） |
| `contrasts_with` | 相違背／辯證張力 | 前提衝突、價值碰撞或正交視角張力（對應 `SYN-DIA-*`；正文宜引用 `[[CONCEPT-06]]` 標註衝突層級） |
| `related` | 一般相關 | 正文提及但未歸類至上述五種語意的關聯節點 |

> **架構演進觸發旗標（Edge Type Upgrade Trigger）**：現行維持上述 6 種一級關聯不擴增，以控管建卡判斷成本與遷移技術債；當圖譜中累積達 **5～10 組**「僅標記 `contrasts_with` 明顯失真、實為跨典範不可通約或拆解重構原命題框架」的實例時，由 Agent 主動提醒評估升級引入 `incommensurable_with` 或 `reframes`（規格詳見 `[[CONCEPT-06]]` 與 `SKILL.md`）。

## 4. 維護與提交紀律（雙速工作流）

1. **先審核、後入庫**：新增或大規模修改卡片前，先於對話中呈現候選草案供使用者確認。
2. **逐章微更新（Chapter Incremental）**：讀完單章即可新增原子卡至 `01_Cards/<Cluster>/`，同步更新該書 `MOC_*.md` 與 `00_Index/Index.md` 並 commit。
3. **全書完結翻新（Book-End Consolidation）**：讀完整本書後，重整四層結構與 Typed Links，並在編號鎖定後產出跨書合成卡至 `02_Synthesis/`。
4. 正文引用其他節點一律使用 Obsidian 原生雙鏈 `[[NODE-ID]]`（嚴禁殘留舊式 `[NODE-ID]` 或無效斜線縮寫如 `[SANDEL-J09/T03]`）。
5. 每次批次更新完成後，使用 Git MCP 檢查 `git_status` 並以語意化 commit message 提交紀錄。
