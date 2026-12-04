---
id: EPP-04
title: "間接證明與分情況窮盡法 (Proof by Contradiction / Reductio ad Absurdum, Contraposition & Division into Cases)"
aliases:
  - "[EPP-04]"
  - "間接證明與分情況窮盡法"
  - "Proof by Contradiction / Reductio ad Absurdum, Contraposition & Division into Cases"
cluster: 07a_Epp
moc: "[[MOC_07a_Epp]]"
source: "Susanna S. Epp《Discrete Mathematics》"
layer: base
usage_policy: active
tags:
  - mathematics
  - discrete-math
  - formal-logic
  - epp
---

# EPP-04 間接證明與分情況窮盡法 (Proof by Contradiction / Reductio ad Absurdum, Contraposition & Division into Cases)

- **反證法 (Proof by Contradiction)**：為了證明命題 $S$ 為真，假設其否定 $\neg S$ 為真（對於 $P \to Q$，即同時假設 $P \land \neg Q$ 為真），接著透過有效推論導出一個明顯的邏輯矛盾 $R \land \neg R$（例如某數同時為奇數與偶數、或某分數同時為最簡分數又可約分）。由於邏輯系統不容許矛盾，假設 $\neg S$ 必為假，故 $S$ 必為真（經典實例：證明 $\sqrt{2}$ 為無理數、歐幾里得證明質數有無窮多個）。
- **分情況討論 (Proof by Division into Cases)**：將前提 $P$ 分解為 $P_1 \lor P_2 \lor \dots \lor P_n$，必須嚴格證明這 $n$ 個子情況是**窮盡所有可能 (Exhaustive)** 的，且每一個子情況 $P_i \to Q$ 皆獨立成立。
