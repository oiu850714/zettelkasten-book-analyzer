---
id: CPP-10
title: "Meyers' Interface Contract Design Principle"
aliases:
  - "[CPP-10]"
  - "Meyers' Interface Contract Design Principle"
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

# CPP-10 Meyers' Interface Contract Design Principle

* **核心機制**：Scott Meyers 在《Effective C++》Item 18 提出的不朽定律：**"Make interfaces easy to use correctly and hard to use incorrectly."**
* **抽象思維訓練**：例如 function signature `Date(int month, int day, int year)` 極易被 caller 傳顛倒順序或傳入 invalid value；若改為引入 strong type wrapper `Date(Month m, Day d, Year y)` 並在 type construction 階段約束合法 range，就能把「仰賴人類閱讀 doc 並保持高度專注」的脆弱防線，轉化為「compiler type system 自動攔截 bug」的結構性防線。
