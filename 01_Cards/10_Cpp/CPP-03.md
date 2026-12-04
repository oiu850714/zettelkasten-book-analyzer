---
id: CPP-03
title: "`Class Invariants`, Design by Contract & `Undefined Behavior (UB)`"
aliases:
  - "[CPP-03]"
  - "`Class Invariants`, Design by Contract & `Undefined Behavior (UB)`"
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
related:
  - "[[EPP-01]]"
---

# CPP-03 `Class Invariants`, Design by Contract & `Undefined Behavior (UB)`

* **核心機制**：一個 `class` 存在的根本意義在於 encapsulate 並維護一條 **`class invariant`**（例如 `std::vector` 永遠保證 `size() <= capacity()` 且內部 pointer 要麼為 `nullptr` 要麼指向合法 allocate 的 contiguous array）。`Constructor` 負責建立 invariant，每個 `public member function` 假設進入時 invariant 成立，並在退出前恢復 invariant。
* **抽象思維訓練**：理解 formal system 中 **Axiomatic Boundary** 的絕對冷酷性。在 C++ Abstract Machine 中，compiler 的 `Optimizer` 是以「programmer 絕對不會觸發 `Undefined Behavior (UB)`（如 Signed Integer Overflow、Dereferencing Null/Dangling Pointer、Out-of-Bounds Access）」作為邏輯推演的真值前提（[[EPP-01]]）。一旦 `Precondition` 被違反、踏入 `UB` 領域，formal system 即發生「Principle of Explosion（*Ex falso quodlibet*：從假前提可推導出任意結論）」，compiler 甚至會合法刪除你的 safety check branch。
