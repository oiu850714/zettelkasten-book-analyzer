---
id: FRIEDBERG-04
title: "秩—零度定理：維度守恆與降維壓縮鐵律 (Dimension Theorem / Rank-Nullity Theorem)"
aliases:
  - "[FRIEDBERG-04]"
  - "秩—零度定理：維度守恆與降維壓縮鐵律"
  - "Dimension Theorem / Rank-Nullity Theorem"
cluster: 07b_Friedberg
moc: "[[MOC_07b_Friedberg]]"
source: "Friedberg et al.《Linear Algebra》"
section: "第一部分：核心自由調用節點 (`[FRIEDBERG-01]` ~ `[FRIEDBERG-06]`)"
layer: base
usage_policy: active
tags:
  - mathematics
  - linear-algebra
  - friedberg
---

# FRIEDBERG-04 秩—零度定理：維度守恆與降維壓縮鐵律 (Dimension Theorem / Rank-Nullity Theorem)

- 線性代數中最核心的結構守恆定律：設 $V$ 為有限維向量空間，$T: V \to W$ 為線性變換，定義零空間的維度為**零度 (Nullity, $\text{nullity}(T) = \dim(N(T))$)**，值域的維度為**秩 (Rank, $\text{rank}(T) = \dim(R(T))$)**，則必有：
  $$\dim(V) = \text{rank}(T) + \text{nullity}(T)$$
- **跨領域結構同構意義（資訊壓縮與失真定律）**：輸入空間的總維度 $\dim(V)$，必然嚴格守恆地分裂為兩部分——**「成功傳遞到輸出端並保留下來的有效自由度 $\text{rank}(T)$」**加上**「在轉換過程中被抹平、坍縮遺失的盲區維度 $\text{nullity}(T)$」**。
- **推論**：當你把一個高維度的複雜系統 $V$（例如一個包含道德、情感、長期信任、榮譽感的多維人類社會關係，或高維特徵空間），強行透過一個線性指標 $T$ 投射到低維度的目標空間 $W$（例如 $\dim(W) = 1$ 的單一金錢價格尺度或單一 KPI 分數）時，由於 $\text{rank}(T) \le \dim(W) = 1 \ll \dim(V)$，根據秩—零度定理，必然存在一個維度高達 $\dim(V) - 1$ 的龐大**零空間 $N(T)$** 被系統完全歸零視而不見！且當 $\dim(V) = \dim(W)$（輸入與輸出維度相等之有限維空間）時，**「單射 (One-to-One，無失真) $\iff$ 滿射 (Onto，全覆蓋) $\iff$ 可逆 (Invertible / Bijective)」三者完全等價**。
