---
id: KAHNEMAN-72
title: "拉賓定理（Rabin's Theorem）歸謬證成：若平滑財富效用曲線連「50% 贏 110／輸 100」都拒絕，數學上將被迫拒絕「50% 贏 20,000／輸 200」 (Rabin's Theorem by Reductio ad Absurdum: A Smooth Concave Utility Curve That Rejects a 50/50 +110/-100 Bet Must Absurdly Reject a 50/50 +20,000/-200 Bet)"
aliases:
  - "[KAHNEMAN-72]"
  - "拉賓定理歸謬證成"
  - "Rabin's Calibration Theorem"
cluster: 13_Kahneman
moc: "[[MOC_13_Kahneman]]"
source: "Daniel Kahneman《快思慢想》"
section: "Part IV：選擇 — Ch. 26 展望理論"
layer: base
usage_policy: active
tags:
  - cognitive-psychology
  - decision-making
  - kahneman
  - type/core
extends:
  - "[[KAHNEMAN-69]]"
  - "[[EPP-04]]"
related:
  - "[[KAHNEMAN-71]]"
---

# KAHNEMAN-72 拉賓定理（Rabin's Theorem）歸謬證成：若平滑財富效用曲線連「50% 贏 110／輸 100」都拒絕，數學上將被迫拒絕「50% 贏 20,000／輸 200」 (Rabin's Theorem by Reductio ad Absurdum: A Smooth Concave Utility Curve That Rejects a 50/50 +110/-100 Bet Must Absurdly Reject a 50/50 +20,000/-200 Bet)

* **來源定位**：Ch. 26 展望理論（Matthew Rabin 2000）
* **類型標籤**：`[核心]`
* **依賴脈絡 (Inputs)**：[[KAHNEMAN-69]]（伯努利平滑效用論）、[[EPP-04]]（反證法／歸謬法）；關聯 [[KAHNEMAN-71]]（原點尖銳折角）
* **核心命題 (Claim)**：經濟學家 Matthew Rabin (2000) 透過嚴密的歸謬法（[[EPP-04]]）證明：**你永遠不可能靠「伯努利式的平滑遞減財富效用曲線」來解釋人類在小額賭局裡的保守**；唯一能同時相容「小額怕輸」與「大額敢贏」的數學結構，正是展望理論在參照點處不可微的**尖銳折角（Kink，[[KAHNEMAN-71]]）**。
* **白話三步完整推導 (Mechanism)**：
  1. **前提（小額拒賭）**：假設無論你現在身家 $W$ 是多少，你都拒絕「50% 贏 110 美元、50% 輸 100 美元」。在伯努利效用曲線 $U(W)$ 上，這代表「輸掉 100 美元扣掉的總效用」大於「贏得 110 美元加上的總效用」。
  2. **算出「打九折（0.91）」的斜率衰減**：把上述兩段總效用各自除以金額，換算成「平均每 1 美元帶來的效用（斜率）」。左邊（$W-100$ 到 $W$）只用 100 美元就產生比右邊（$W$ 到 $W+110$）110 美元更多的效用，因此**右邊平均每 1 美元的效用，最多只能是左邊的 $\frac{100}{110} \approx 0.909$（至少打九折）**。
  3. **複利雪崩推出荒謬大額結論**：因為伯努利曲線是平滑單調遞減（上凸）的，斜率一路往下掉——每往前跨出一個約百美元級距的財富區間，下一美元的邊際效用就必須再乘一次 $0.91$。當財富往右跨出 100 個區間（約多贏一兩萬美元）時，每美元的邊際效用暴跌成 $0.91^{100} \approx 0.00008$（幾乎歸零）。於是把贏 20,000 美元一路累積起來的總效用上限加總，竟然還比不上輸掉眼前 200 美元扣掉的效用——這條平滑曲線被迫預測你會拒絕「50% 贏 20,000／輸 200」這種天大好康，證明原模型徹底失效。
