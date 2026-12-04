---
id: CPP-05
title: "`Move Semantics`, `Value Categories` (`lvalue`, `prvalue`, `xvalue`) & Ownership Transfer"
aliases:
  - "[CPP-05]"
  - "`Move Semantics`, `Value Categories` (`lvalue`, `prvalue`, `xvalue`) & Ownership Transfer"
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

# CPP-05 `Move Semantics`, `Value Categories` (`lvalue`, `prvalue`, `xvalue`) & Ownership Transfer

* **核心機制**：Scott Meyers 在《Effective Modern C++》中精確剖析的核心 abstraction：C++11 將 `Expressions` 依「是否具備 `Has Identity`」與「是否可被安全 move／掠奪（`Can be Moved From`）」正交劃分為 `lvalue`、`xvalue`（eXpiring value）與 `prvalue`。
* **抽象思維訓練**：破除初學者對字面名稱的直覺誤解——Scott Meyers 名言：**"`std::move` doesn't move anything; `std::forward` doesn't forward anything."** 在 compile-time abstraction 層，`std::move` 僅僅是一個無條件將 argument 轉型為 `rvalue reference` (`static_cast<remove_reference_t<T>&&>`) 的 type cast operator，旨在向 `Overload Resolution` 發出「此 object 之底層 resource ownership 已可被合法 pilfer」的語義授權。
