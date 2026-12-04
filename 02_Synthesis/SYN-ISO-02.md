---
id: SYN-ISO-02
title: "Meyers 介面防呆設計原則 $\\cong$ 激勵與系統結構中心論 $\\times$ 集體規範重構"
aliases:
  - "[SYN-ISO-02]"
synthesis_type: isomorphism
moc: "[[SYN_Index]]"
tags:
  - synthesis
  - synthesis/isomorphism
isomorphic_to:
  - "[[CPP-07]]"
  - "[[CPP-10]]"
  - "[[MUNGER-P01]]"
  - "[[HAIDT-08]]"
---

# SYN-ISO-02 Meyers 介面防呆設計原則 $\cong$ 激勵與系統結構中心論 $\times$ 集體規範重構

* **涉及節點與卡片檔**：
  - [[MOC_10_Cpp]]：[[CPP-07]], [[CPP-10]]
  - [[MOC_05_Munger]]：[[MUNGER-P01]]
  - [[MOC_03_Haidt]]：[[HAIDT-08]]
* **形式結構定義與映射機制**：
  1. 無論是軟體工程（Scott Meyers）、行為經濟與投資學（Charlie Munger），還是社會心理學（Jonathan Haidt），三者皆導向同一個底層系統定理：**當系統頻繁出現災難性錯誤時，譴責個體的「道德意志力不足或粗心」是無效的；真正有效的解法是重構「環境的介面與型別約束」，讓錯誤行為在結構上難以發生**。
  2. 在 C++ 中，透過強型別與 `concepts`（[[CPP-07]] / [[CPP-10]]）讓錯誤的參數組合無法通過編譯；在組織管理中（[[MUNGER-P01]]），透過修改獎懲結構消除誘導舞弊的誘因；在青少年數位成癮問題中（[[HAIDT-08]]），不靠要求未成年人自我克制，而是直接透過「無手機校園」的物理環境約束改變納許均衡。
