---
title: 場景火星
note_id: demon-environment-sparks
category: project-log
aliases: [環境火星, 場景火花]
tags: [Houdini, POP, 粒子, 火星]
summary: 從地面來源建立飄動火星，以風場與粒徑變化打散規律，再分出前後景供算圖。
created: 2026-12-25
updated: 2026-12-27
status: 依作者截圖記錄・官方節點已核對，完整流程待實測
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/nodes/dop/popsource.html
  - https://www.sidefx.com/docs/houdini/nodes/dop/popwind.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/timeshift.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/split.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/copytopoints.html
verified_on: 2026-12-25
documentation_version: Houdini 22.0 線上文件
tested_version: 待確認；本篇未重新執行 Houdini 實測
---

# 場景火星

用飄動的小粒子填出角色周圍的空間層次。先從地面來源建立 POP 粒子，再用風場打散運動、依年齡與隨機值改變大小，最後分成前後景兩組輸出。

## 製作流程

### 01｜從地面來源建立場景粒子

![場景火星的整體節點網路與角色周圍的粒子分布](../../../assets/images/demon-environment-sparks/Snipaste_2026-12-25_23-32-41.png)

[Object Merge](../../sop/object-merge.md) 讀取地面輸出，接進 [POP Network](../../pop/pop-network.md) 作為粒子來源。後面依序經 [TimeShift](../../sop/time-shift.md)、`set_pscale` 與 [Split](../../sop/split.md)，整理成 `env_prt_front`、`env_prt_back` 兩組算圖輸出。

圖中另以 [Sphere](../../sop/sphere.md) 接到 [Copy to Points](../../sop/copy-to-points.md) 第一輸入，前景粒子接第二輸入，方便查看小球複製後的形狀與大小。

### 02｜用風場讓火星向上飄動

![POP Wind 的主風向、Noise 與依 id 變化的 VEXpressions](../../../assets/images/demon-environment-sparks/Snipaste_2026-12-25_23-34-31.png)

[POP Source](../../pop/pop-source.md) 後接 [POP Wind](../../pop/pop-wind.md)，以向上且略帶側向的風帶動粒子，再疊加 Noise，避免所有火星沿相同直線移動。

作者在 [POP Wind](../../pop/pop-wind.md) 的 **Use VEXpressions** 中加入以下程式。它在 DOP 的 POP 粒子 context 逐粒子執行，使用來源已有的整數 Point 屬性 `id` 調整 Noise 的向量參數 `offset` 與浮點參數 `windspeed`：

```vex
offset = set(@id,0,0);
windspeed *= fit01(rand(@id),0.0,1.4);
```

`id` 讓每顆粒子取到不同的 Noise 位置與風速倍率，形成有共同飄移方向、但速度與擺動各異的火星。這段是 [POP Wind](../../pop/pop-wind.md) 參數的 VEXpression。

### 03｜以年齡與隨機值控制粒徑

![set_pscale 以 nage Ramp 和 id Random 建立粒徑變化](../../../assets/images/demon-environment-sparks/Snipaste_2026-12-25_23-34-52.png)

`set_pscale` 是 SOP 的 Point [Attribute VOP](../../sop/attribute-vop.md)。上路以 `id` 經 [Random](../../vop/random.md)、[Ramp](../../vop/ramp-parameter.md) 和 [Fit Range](../../vop/fit-range.md) 產生大小差異；下路讀取 `nage`，透過 [Ramp](../../vop/ramp-parameter.md) 控制年齡對尺寸的影響。兩路再乘上整體倍率，寫入 float Point 屬性 `pscale`。

### 04｜讓火星先長大、再縮小

![年齡 Ramp 與隨機 Ramp 分別控制生命週期的尺寸和大小分布](../../../assets/images/demon-environment-sparks/Snipaste_2026-12-25_23-35-13.png)

年齡 [Ramp](../../vop/ramp-parameter.md) 讓火星由小變大，後段逐漸縮回零；隨機 [Ramp](../../vop/ramp-parameter.md) 則改變尺寸分布，讓多數粒子偏小、少數較大。兩者相乘後，火星的大小與出現節奏便不會過於一致。

### 05｜分成前景與後景輸出

![Split 依點位置的 Z 分量將火星分成前後兩組](../../../assets/images/demon-environment-sparks/Snipaste_2026-12-25_23-35-35.png)

[Split](../../sop/split.md) 的 **Group Type** 設為 **Points**，以 `@P.z>0` 把點分成符合條件與其餘兩路，再接到前後景 [Null](../../sop/null.md)。這是此場景依 Z 位置劃分的做法，方便後續分別算圖及調整層次。
