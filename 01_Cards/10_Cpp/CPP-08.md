---
id: CPP-08
title: "Exception Safety Guarantees (`Basic`, `Strong`, `noexcept`) & Transactional Semantics"
aliases:
  - "[CPP-08]"
  - "Exception Safety Guarantees (`Basic`, `Strong`, `noexcept`) & Transactional Semantics"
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

# CPP-08 Exception Safety Guarantees (`Basic`, `Strong`, `noexcept`) & Transactional Semantics

* **核心機制**：David Abrahams 與 Scott Meyers 定義的 exception safety 三層 contract：
  1. `Basic Guarantee`：若 throw exception，program 所有 `class invariants` 依然完好，且絕無 resource leak（但 state 可能已改變）。
  2. `Strong Guarantee`（Commit-or-Rollback）：操作具備 `Atomicity`——要麼完全成功，要麼若途中 throw exception，系統 state 必須精確 `Rollback` 至 call 前的初始 state（常透過 `Copy-and-Swap Idiom` 實現：先在旁支 copy 完成所有可能失敗的運算，最後以 `noexcept` 的 `swap` 瞬間切換 state）。
  3. `No-Throw Guarantee` (`noexcept`)：保證絕對在內部消化所有問題、永不向外 throw exception。
* **抽象思維訓練**：理解為何 `std::vector` 在 `Reallocation` 時，唯有當 element 的 `move constructor` 標註為 `noexcept` 時才敢呼叫 `move constructor`，否則必須 fallback 去呼叫成本高昂的 `copy constructor`（`std::move_if_noexcept`）——因為一旦 move 到一半 throw exception，原有 buffer 已被破壞，將無法維持 `Strong Guarantee`。這是「局部 function contract（`noexcept`）如何直接決定全局 container algorithm complexity」的嚴密演繹。
