---
id: CPP-09
title: "Abstract Machine Memory Model, `std::atomic` & `Happens-Before` Poset"
aliases:
  - "[CPP-09]"
  - "Abstract Machine Memory Model, `std::atomic` & `Happens-Before` Poset"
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
  - "[[SYN-ISO-03]]"
related:
  - "[[EPP-09]]"
---

# CPP-09 Abstract Machine Memory Model, `std::atomic` & `Happens-Before` Poset

* **核心機制**：在 multi-core processor 與 compiler `Instruction Reordering` 下，「source code 的 `Program Order`」並不等於「其他 thread 觀測到的 memory write order」。
* **抽象思維訓練**：這是理解非直覺 abstraction 概念的終極試金石。C++11 memory model 放棄了「全局 `Total Order`」的古典幻覺，改以 **`Partially Ordered Set` ([[EPP-09]] Poset — `synchronizes-with` 與 `happens-before`)** 來定義跨 thread 的 memory visibility。透過 `std::memory_order_acquire` 與 `std::memory_order_release` 建立 synchronization boundary（`Release-Acquire Ordering`），engineer 得以在不付出 `memory_order_seq_cst`（Sequential Consistency）高昂 hardware overhead 的前提下，精確證明兩個 event 之間不存在 `Data Race UB`。
