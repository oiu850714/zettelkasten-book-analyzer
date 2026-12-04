---
id: CPP-07
title: "Compile-Time Metaprogramming (`Templates`, `SFINAE`, `constexpr`, C++20 `concepts`)"
aliases:
  - "[CPP-07]"
  - "Compile-Time Metaprogramming (`Templates`, `SFINAE`, `constexpr`, C++20 `concepts`)"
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
  - "[[SYN-ISO-02]]"
---

# CPP-07 Compile-Time Metaprogramming (`Templates`, `SFINAE`, `constexpr`, C++20 `concepts`)

* **核心機制**：Josuttis 與 Vandevoorde 在《C++ Templates: The Complete Guide》與《C++20: The Complete Guide》中展現的極致 abstraction：將 `Types` 視為 `First-Class Citizens`，將 `template` 視為「以 type 為 input、在 compile-time 生成新 type 或 code 的 pure `Meta-Function`」。
* **演進與思維訓練**：早期透過 `SFINAE (Substitution Failure Is Not An Error)` 與 `std::enable_if` 利用 substitution failure 的 side effect 進行 type 篩選；到了 C++20 `concepts` 與 `requires` clause，則正式升級為 **Explicit Predicate Logic Constraints**。這體現了 software engineering 最高階的設計哲學：**"Make illegal states unrepresentable at compile time"**——將原本會在 runtime crash 的動態 bug，Shift-Left 至 compile-time type checking 階段直接拒絕 compile。
