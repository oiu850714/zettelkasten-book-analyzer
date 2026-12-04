---
id: CPP-01
title: "`Zero-Cost Abstractions` & `Leaky Abstractions`"
aliases:
  - "[CPP-01]"
  - "`Zero-Cost Abstractions` & `Leaky Abstractions`"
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

# CPP-01 `Zero-Cost Abstractions` & `Leaky Abstractions`

* **核心機制**：Bjarne Stroustrup 確立的 C++ design axiom——「你不應為你沒用到的東西付出代價；你用到的 abstraction 機制，compile 後應與你親手寫出的最優 low-level code 一樣高效。」例如 `std::sort` 透過 `template instantiation` 將 comparator function 直接 `inline` 展開，徹底消除 C 語言 `qsort` 透過 `function pointer` 進行 indirect call 的 runtime overhead。
* **抽象思維訓練**：教導讀者區分「expressiveness 上的 high-level abstraction」與「runtime cost」。同時結合 Joel Spolsky 的 `Law of Leaky Abstractions`：任何 high-level abstraction 都無法完全屏蔽底層物理限制（例如 `std::list` 雖然在 algorithm abstraction 層提供 $\mathcal{O}(1)$ insertion，但在現代 CPU hardware 層卻因 pointer chasing 造成毀滅性的 cache miss，performance 遠遜於 contiguous memory 的 `std::vector`）。
