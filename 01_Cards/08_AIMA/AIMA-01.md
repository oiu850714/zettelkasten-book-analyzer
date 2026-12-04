---
id: AIMA-01
title: "AI 的四象限分野與「理性代理人 (Rational Agent)」典範確立 (Chapter 1: The Four Approaches to AI & The Rational Agent Paradigm)"
aliases:
  - "[AIMA-01]"
  - "AI 的四象限分野與「理性代理人 (Rational Agent)」典範確立"
  - "Chapter 1: The Four Approaches to AI & The Rational Agent Paradigm"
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
contrasts_with:
  - "[[SYN-DIA-02]]"
related:
  - "[[EPP-01]]"
  - "[[EPP-02]]"
---

# AIMA-01 AI 的四象限分野與「理性代理人 (Rational Agent)」典範確立 (Chapter 1: The Four Approaches to AI & The Rational Agent Paradigm)

- Russell & Norvig 在開篇將歷史上對 AI 的定義沿著兩個正交維度——**「思考 (Thinking / 內部推理過程) vs. 行動 (Acting / 外部行為表現)」**與**「像人類 (Humanly / 經驗心理學標準) vs. 理想理性 (Rationally / 數學最佳化標準)」**——切分為四大流派：
  1. **像人一樣行動 (Acting Humanly — 圖靈測試 Turing Test)**：要求具備自然語言處理、知識表徵、自動推理與機器學習。
  2. **像人一樣思考 (Thinking Humanly — 認知建模 Cognitive Modeling)**：透過內省、心理實驗與腦造影模仿人類實際的思維步驟（包含人類的偏誤）。
  3. **理性地思考 (Thinking Rationally — 思維法則 "Laws of Thought")**：源於亞里斯多德三段論與一階邏輯（連結 [[EPP-01]] / [[EPP-02]]），但面臨兩大瓶頸：難以將非確定性的現實知識形式化，且在面對指數級邏輯推導時會發生組合爆炸（Combinatorial Explosion）。
  4. **理性地行動 (Acting Rationally — 理性代理人 Rational Agent)**：**現代 AI 最終採納的統一工程典範！** 就像打造飛機的工程師是研究空氣動力學以達成「穩定飛行」的目標，而非盲目模仿鴿子拍動翅膀並拉屎；AI 作為一門工程與科學，核心是打造「在給定感知與環境限制下，採取能最大化期望績效目標之行動的理性代理人」。正确地推理（Thinking Rationally）只是達成理性行動的重要手段之一，而非全部（例如手碰到火爐瞬間縮回的反射動作不經邏輯推導，卻是高度理性的生存行動）。
