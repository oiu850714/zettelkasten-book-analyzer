---
id: CPP-06
title: "`Type Deduction` (`auto`, `decltype`), `Universal/Forwarding References` (`T&&`) & `Reference Collapsing`"
aliases:
  - "[CPP-06]"
  - "`Type Deduction` (`auto`, `decltype`), `Universal/Forwarding References` (`T&&`) & `Reference Collapsing`"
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
related:
  - "[[EPP-01]]"
---

# CPP-06 `Type Deduction` (`auto`, `decltype`), `Universal/Forwarding References` (`T&&`) & `Reference Collapsing`

* **核心機制**：《Effective Modern C++》開篇第一章的抽象基石。同一個 syntax 符號 `&&`，在 concrete type 後（如 `Widget&&`）代表 `rvalue reference`；但在涉及 type deduction 的 template parameter 後（`template<typename T> void f(T&& param)` 或 `auto&&`），卻代表能夠同時 bind `lvalue` 與 `rvalue` 的 `forwarding reference`（Meyers 稱之為 `universal reference`）。
* **抽象思維訓練**：理解符號表象背後的 **Algebraic Composition Rules**。當傳入 `lvalue` 時，`T` 被 deduce 為 `Widget&`，進而觸發 C++ 的 `reference collapsing` 規則（唯有 rvalue reference to rvalue reference collapse 為 `&&`，其餘只要含有一個 `&` 皆 collapse 為 `&`：$\& + \& \to \&,\; \& + \&\& \to \&,\; \&\& + \& \to \&,\; \&\& + \&\& \to \&\&$，在結構上完全 isomorphic 於邏輯 AND 運算 [[EPP-01]]），並搭配 `std::forward<T>` 達成不損失任何 Value Category 資訊的 `perfect forwarding`。
