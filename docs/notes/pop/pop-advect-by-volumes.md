---
title: POP Advect by Volumes
note_id: pop-pop-advect-by-volumes
category: pop
node_type: dop/popadvectbyvolumes
aliases: []
tags:
- Houdini
- Demon
summary: 取樣體積速度場，用來帶動 POP 粒子。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/dop/popadvectbyvolumes.html
---

# POP Advect by Volumes

**Context／Operator：** `dop/popadvectbyvolumes`

取樣體積速度場，用來帶動 POP 粒子。

## 運作原理

在粒子位置讀取向量場，再依 Advection Type 更新力、速度或位置。Velocity Blend 只用於 Update Velocity，控制每個時間步混入多少場速度。

## 三種 Advection Type 的差異

三種模式都取樣同一份速度場，差別在於把取樣結果用在哪一層：

| 模式 | 怎麼影響粒子 | 運動特性 | 適合情境 |
| --- | --- | --- | --- |
| **Update Force** | 把向量場用來施力，再由求解器改變速度、推進位置。 | 透過加速度改變運動，仍會與原本速度和其他力共同作用。 | 想保留慣性，讓煙霧流場推動火星、碎屑。 |
| **Update Velocity** | 把粒子目前速度混合到取樣的場速度。 | 直接改速度，較快跟上流場；混合越強，越會壓過原本的運動方向。 | 想讓粒子明顯跟隨煙霧流動。 |
| **Update Position** | 依速度場直接搬動位置。 | 流場搬運與粒子自身速度可以分開考慮。 | 想讓整體隨煙霧搬運，同時保留粒子自己的飛行或下落。 |

可記成：**Force 施力改變速度、Velocity 直接混合速度、Position 直接搬位置。**

![POP Advect by Volumes 的三種 Advection Type 選項](../../assets/images/pop-pop-advect-by-volumes/advection-types.png)

### 常用控制與容易混淆的地方

- **Update Force**：Force Scale 控制施力大小；Ignore Mass 控制是否忽略質量差異。若使用 Treat as Wind，則以場速度作為追趕目標，由 Air Resistance 控制跟隨強度，避免持續施力造成速度超過目標。
- **Update Velocity**：Velocity Blend 控制每個時間步的混合量。設為 `1` 時，這一步直接採用場速度；較低值會保留部分原速度。
- **Update Position**：不必先把場速度寫進粒子自身速度就能搬運。若另外透過 Velocity Update 寫入場速度，求解器也可能再用該速度推進，造成**同一份流動重複位移**。

例如粒子原本往上飛、流場往右：Force 是向右施力，讓軌跡逐漸偏轉；Velocity 是把運動方向往右混合；Position 則直接向右搬，同時可保留原本向上的自身運動。這是理解模式的概念例子，實際結果仍取決於其他力與求解設定。

## 使用重點

- SOP 與 Field Name 選取真正的向量場。
- Velocity Scale 控制場強度；Advection Type 決定更新方式。

## Demon 專案中的用法

先讀取煙霧 vel，再讀密度梯度向量場，讓第二批粒子受到煙霧流動與聚集方向影響。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 POP Advect by Volumes 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-38-05.png)

## 注意事項

名稱叫 density 的 scalar 密度不能直接當速度使用；此專案第二路先由 [Volume Analysis](../sop/volume-analysis.md) 計算成梯度向量場。
