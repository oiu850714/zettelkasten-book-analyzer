---
id: EPP-12
title: "停機問題、不可判定性與形式系統的絕對極限 (The Halting Problem, Undecidability & Gödelian Limits)"
aliases:
  - "[EPP-12]"
  - "停機問題、不可判定性與形式系統的絕對極限"
  - "The Halting Problem, Undecidability & Gödelian Limits"
cluster: 07a_Epp
moc: "[[MOC_07a_Epp]]"
source: "Susanna S. Epp《Discrete Mathematics》"
layer: base
usage_policy: active
tags:
  - mathematics
  - discrete-math
  - formal-logic
  - epp
related:
  - "[[EPP-10]]"
  - "[[EPP-11]]"
---

# EPP-12 停機問題、不可判定性與形式系統的絕對極限 (The Halting Problem, Undecidability & Gödelian Limits)

- 將康托爾的「對角線構造法 ([[EPP-10]])」與羅素的「自我指涉悖論 ([[EPP-11]])」完美結合，投射至計算機科學的基石（Alan Turing, 1936）：
- **基數不對稱的直觀洞察**：所有可能的電腦程式（C++ / 圖靈機原始碼）都是由有限字母表構成的有限長度字串，因此**所有可能的演算法集合是「可數無限 ($\aleph_0$)」的**；然而，所有從自然數映射到 $\{0,1\}$ 的決策問題（函數 $f: \mathbb{N} \to \{0,1\}$，等價於 $\mathcal{P}(\mathbb{N})$）卻是**「不可數無限 ($2^{\aleph_0}$)」的**！光憑基數差就以非構造性方式證明了：**絕大多數的數學函數與問題，在宇宙中根本不存在任何演算法能夠計算它（Uncomputable）**。
- **停機問題 (The Halting Problem) 的構造性反證**：假設存在一個萬能的靜態分析演算法 `Halt(P, I)`，能在有限時間內判定任意程式 $P$ 在輸入字串 $I$ 下最終會「停機 (Halt)」還是「進入無窮迴圈 (Loop Forever)」。我們立刻可以利用 `Halt` 作為子程式，構造一個自指對角線怪獸程式 `Contrary(P)`：將程式 $P$ 的原始碼本身當作輸入傳給自己，即檢查 `Halt(P, P)`——若 `Halt(P, P)` 回傳「會停機」，`Contrary` 就故意跳進 `while(true)` 無窮迴圈；若 `Halt(P, P)` 回傳「無窮迴圈」，`Contrary` 就立刻 `return` 停機。現在執行 **`Contrary(Contrary)`**：若它停機，則它必不停止；若它不停止，則它必停機！矛盾證明 `Halt` 演算法在邏輯上絕對不可能存在。
- **哲學延伸（連結哥德爾不完備定理與萊斯定理 Rice's Theorem）**：證明了在任何夠強大、能表達基本算術或通用計算的形式公理系統中，「機械化的語法推導 (Syntactic Computability/Provability)」永遠無法完整覆蓋「語義上的真實性 (Semantic Truth)」，系統內部必然存在不可判定（Undecidable）的命題。
