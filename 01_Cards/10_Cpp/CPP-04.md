---
id: CPP-04
title: "`Value Semantics` vs. `Reference Aliasing` & Shared Mutable State"
aliases:
  - "[CPP-04]"
  - "`Value Semantics` vs. `Reference Aliasing` & Shared Mutable State"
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
isomorphic_to:
  - "[[SYN-ISO-01]]"
---

# CPP-04 `Value Semantics` vs. `Reference Aliasing` & Shared Mutable State

* **核心機制**：C++ 預設採用 `value semantics`（object assignment 與 pass-by-value 預設為獨立 state 而非隱式共用 pointer）。當系統引入跨 module 的 `reference aliasing`（多個 `pointer`、Lvalue Reference `T&` 或 `std::shared_ptr` 同時指向同一塊 mutable memory）時，對單一 alias 的修改會瞬間改變遠端 module 觀測到的 state。
* **抽象思維訓練**：揭示 **Local Reasoning** 得以成立的充要條件：`Immutability`（如 `const` correctness）或 `Unaliased Exclusivity`（獨立 value／unique ownership）。只要 `Aliasing` 與 `Mutability` 同時存在，module 間的 encapsulation boundary 即告瓦解，系統 complexity 從線性可加轉為指數級 coupling。
