---
id: CPP-02
title: "`RAII (Resource Acquisition Is Initialization)` & Deterministic Scope-Bound Lifetime"
aliases:
  - "[CPP-02]"
  - "`RAII (Resource Acquisition Is Initialization)` & Deterministic Scope-Bound Lifetime"
cluster: 10_Cpp
moc: "[[MOC_10_Cpp]]"
source: "C++ 經典系列 (Meyers / Josuttis / Vandevoorde)"
section: "—— 多層次形式抽象的認知訓練場與系統工程基石 (Cognitive Gymnasium for Multi-Layered Formal Abstraction)"
layer: base
usage_policy: active
tags:
  - cpp
  - systems-engineering
  - abstraction
---

# CPP-02 `RAII (Resource Acquisition Is Initialization)` & Deterministic Scope-Bound Lifetime

* **核心機制**：將任何動態或有限 resource（Heap Memory、File Handle、Socket、`std::mutex` Lock）的 ownership，嚴格綁定至一個 stack-allocated object 的語法 lifetime 內：在 `constructor` 中完成 resource acquisition 與 validation，在 `destructor` 中無條件 release。
* **抽象思維訓練**：無論 Control Flow 是因為正常 `return`、`break` 還是跨越多層 Call Stack 的 `exception stack unwinding` 而離開 Scope，compiler 保證以 construction 相反順序 deterministic 地呼叫 `destructor`。這是「將動態 runtime 的 resource safety 問題，轉化為靜態 Lexical Scope 拓撲結構問題」的 abstraction 典範。
