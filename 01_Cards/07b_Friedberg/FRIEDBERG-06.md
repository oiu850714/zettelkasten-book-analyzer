---
id: FRIEDBERG-06
title: "基底變換、相似矩陣與視角不變量 (Change of Coordinate Matrix, Similar Matrices & Invariants)"
aliases:
  - "[FRIEDBERG-06]"
  - "基底變換、相似矩陣與視角不變量"
  - "Change of Coordinate Matrix, Similar Matrices & Invariants"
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

# FRIEDBERG-06 基底變換、相似矩陣與視角不變量 (Change of Coordinate Matrix, Similar Matrices & Invariants)

- 同一個線性算子 $T: V \to V$（代表一個客觀存在的物理或系統轉換過程），當觀察者選取不同的有序基底 $\beta$ 與 $\beta'$（代表不同的觀察座標系或語言框架）時，會寫出長相完全不同的兩個矩陣 $A = [T]_\beta$ 與 $B = [T]_{\beta'}$。
- 這兩個矩陣之間透過**基底變換矩陣 (Change of Coordinate Matrix $Q = [I]_{\beta'}^\beta$)** 滿足**相似關係 (Similarity)**：
  $$B = Q^{-1}AQ$$
- **核心洞察（表象 vs. 本質不變量）**：矩陣裡的個別數字會隨著你換一套座標系（換一個觀察視角）而劇烈改變，但只要是**相似矩陣（代表同一個底層算子 $T$）**，它們的**行列式 (Determinant $\det(A)$)、跡 (Trace $\text{tr}(A)$)、秩 (Rank)、特徵多項式 (Characteristic Polynomial) 與特徵值 (Eigenvalues)** 永遠保持絕對不變！認識一個複雜系統的最高境界，就是不被特定座標系下的表象數字迷惑，直接找出那個座標系無關（Coordinate-Free）的**內在不變量 (Invariants)**。
