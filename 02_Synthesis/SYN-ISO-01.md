---
id: SYN-ISO-01
title: "有限存在頻寬與內部可控價值 $\\cong$ 記憶體受限剪枝 (`SMA*`) $\\times$ 拒絕外部 `Reference Aliasing` 污染"
aliases:
  - "[SYN-ISO-01]"
synthesis_type: isomorphism
moc: "[[SYN_Index]]"
tags:
  - synthesis
  - synthesis/isomorphism
isomorphic_to:
  - "[[MANSON-01]]"
  - "[[MANSON-05]]"
  - "[[MANSON-UPSTREAM-1]]"
  - "[[AIMA-06]]"
  - "[[AIMA-08]]"
  - "[[AIMA-10]]"
  - "[[CPP-03]]"
  - "[[CPP-04]]"
  - "[[HAIDT-06]]"
  - "[[HAIDT-07]]"
---

# SYN-ISO-01 有限存在頻寬與內部可控價值 $\cong$ 記憶體受限剪枝 (`SMA*`) $\times$ 拒絕外部 `Reference Aliasing` 污染

* **涉及節點與卡片檔**：
  - [[MOC_09_Manson]]：[[MANSON-01]], [[MANSON-05]], [[MANSON-UPSTREAM-1]]
  - [[MOC_08_AIMA]]：[[AIMA-06]], [[AIMA-08]], [[AIMA-10]]
  - [[MOC_10_Cpp]]：[[CPP-03]], [[CPP-04]]
  - [[MOC_03_Haidt]]：[[HAIDT-06]], [[HAIDT-07]]
* **形式結構定義與映射機制**：
  1. **資源受限與剪枝同構**：在 [[AIMA-10]] 中，有限理性主體因記憶體容量上限，無法保存所有搜尋分支，必須透過評估函數將無望分支剪除；在 [[MANSON-01]] 中，人類的注意力與壽命即為有限的工作記憶體（Working Memory），對外部無記之物（*Adiaphora*）說「不」，在演算法上正是將無法控制之外部狀態分支賦予零權重並執行硬性剪枝，以防止心智發生 `Out of Memory`（焦慮崩潰）。
  2. **封裝邊界與狀態隔離同構**：在 [[CPP-04]] 中，若一個物件將內部核心狀態透過非受控的 `reference aliasing` 暴露給外部未知模組隨意修改，該物件便喪失了局部推理與維持 `class invariants`（[[CPP-03]]）的能力；在 [[MANSON-05]] 與斯多葛學派中，當一個人將自我價值判準（Internal Invariant）綁定在「他人的按讚數、世俗名聲或同儕比較」上時，在系統架構上就等於把自身心理狀態的 Mutable Pointer 交給外部多代理人環境（[[HAIDT-06]] / [[HAIDT-07]]）任意寫入，必然引發無窮的狀態競爭與焦慮震盪。
