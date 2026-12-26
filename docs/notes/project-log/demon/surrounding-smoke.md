---
title: 周圍環繞煙霧
note_id: demon-surrounding-smoke
category: project-log
aliases: []
tags: [Houdini, POP, 煙霧]
summary: 以環繞曲線引導粒子，再整理拖尾並轉成煙霧體積。
created: 2026-12-17
updated: 2026-12-27
status: 依截圖整理，細節待實測
favorite: false
sources: []
---

# 周圍環繞煙霧

先建立繞著角色的曲線，讓粒子沿曲線形成拖尾；再調整粒子形狀與密度，轉成環繞角色的煙霧。以下依截圖順序記錄。

## 建立引導曲線

### 01｜兩條製作線

![曲線與環繞拖尾煙霧的完整節點網路](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-16_23-15-23.png)

左側是曲線：在圓上散佈起點，複製線段並扭轉、加入 Noise，輸出 [`out_curves`](../../sop/null.md)。右側以圓盤建立粒子來源，經 POP 模擬和後續整理，最後轉成煙霧體積。這張圖可用來對照後面每一步的位置。

### 02｜為每條曲線保留原始 ID

![散佈起點及 set_id Wrangle](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-16_23-15-24.png)

[`circle2`](../../sop/circle.md) 經 [Scatter](../../sop/scatter.md) 與 [Point Jitter](../../sop/point-jitter.md) 決定曲線起點；[`set_id`](../../sop/attribute-wrangle.md) [Attribute Wrangle](../../sop/attribute-wrangle.md) 中的 `@id_orig = @ptnum;` 把起點編號存成 `id_orig`。接著用 [Copy to Points](../../sop/copy-to-points.md) 將重取樣的線段複製到這些點上。`id_orig` 讓後面的曲線變形可以按原始起點區分。

### 03｜每條曲線取得不同的 Twist

![id_orig 經 Random 和 Fit 寫入 twist](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-16_23-17-22.png)

在 [Attribute VOP](../../sop/attribute-vop.md) 中，以 `id_orig` 作為 [Random](../../vop/random.md) 的輸入，經 [Fit Range](../../vop/fit-range.md) 調整後由 [Bind](../../vop/bind.md) 寫入 `twist`。同一原始 ID 會得到一致的數值，讓各條曲線的扭轉量不同；[Fit](../../vop/fit-range.md) 的實際輸出範圍需看節點參數確認。

### 04｜沿曲線施加扭轉

![Bend 使用 twist 屬性形成螺旋曲線](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-16_23-17-39.png)

[Bend](../../sop/bend.md) 的 Twist 設為 **Scale by Attribute**，屬性名稱是 `twist`；基礎角度顯示為 `360`。各條線因此依前一步的屬性取得不同扭轉，形成環繞角色的螺旋引導線。

### 05｜打破曲線的規則形狀

![Curl Noise 擾動扭轉後的曲線](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-16_23-18-46.png)

[`attribvop2`](../../sop/attribute-vop.md) 用 [Curl Noise](../../vop/curl-noise.md) 產生位移並加回 `P`，讓螺旋線不再過於工整。圖中可見 Amplitude `0.16`、Turbulence `3`，並把 `id_orig` 接入 Noise 的取樣設定，使各條線得到不同的擾動。

## 建立粒子來源

### 06｜大小不一的圓盤

![複製圓盤並隨機設定 pscale](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-16_23-20-54.png)

右側製作線把 [`circle1`](../../sop/circle.md) 複製到參考點，再以 [Attribute Randomize](../../sop/attribute-randomize.md) 設定 `pscale`。畫面顯示隨機值範圍 `0.5–1.2`、Global Scale `1.2`；後續 [Scatter](../../sop/scatter.md) 讓點分布在大小不同的圓盤上，成為粒子來源。

### 07｜觀察初始煙團

![set_gradient 後的破碎煙團](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-16_23-25-27.png)

[`set_gradient`](../../sop/attribute-vop.md) [Attribute VOP](../../sop/attribute-vop.md) 後，散佈點聚成一團團邊緣不規則的形狀。這些點還不是最後的體積煙，而是送入 POP 前的來源分布。

### 08｜用距離與 Noise 切碎圓盤邊緣

![set_gradient 內部的距離遮罩和刪點網路](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-16_23-37-55.png)

[Near Point](../../vop/near-point.md) 找到最近的圓盤中心點；[Import Point Attribute](../../vop/import-point-attribute.md) 讀取該中心的 `P` 與 `pscale`。以擾動後的位置計算距離，並用 `pscale × 0.563` 控制 [Fit Range](../../vop/fit-range.md) 的影響範圍。距離遮罩再乘上 [Anti-Aliased Flow Noise](../../vop/anti-aliased-flow-noise.md)；結果低於 `0.05` 時，[Snippet](../../vop/snippet.md) 執行 `removepoint(0, @ptnum)`，留下破碎邊緣。

## 粒子環繞與拖尾

### 09｜以引導曲線帶動 POP

![POP Source 與 move、Height_limit 節點](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-16_23-45-51.png)

[POP Source](../../pop/pop-source.md) 發射前面建立的來源點。[`move`](../../dop/geometry-vop.md) VOP 的 SOP Path 指向 [`out_curves`](../../sop/null.md)，因此能在模擬中讀取引導曲線；接著經 [`Height_limit`](../../dop/geometry-vop.md) 控制拖尾高度。左側是此階段粒子環繞角色的結果。

### 10｜靠近並沿著曲線移動

![POP move VOP 以點雲查詢曲線並加入 Curl Noise](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-16_23-46-10.png)

[`move`](../../dop/geometry-vop.md) 先用 [PC Open](../../vop/pc-open.md) 查詢附近的曲線點，再用 [PC Filter](../../vop/pc-filter.md) 取得其 `P` 的篩選結果。畫面標出「push long curve」與「push to center」兩組位置運算，並加上 [Curl Noise](../../vop/curl-noise.md)，讓粒子既受曲線引導又保有流動起伏；各分支的精確強度以 VOP 參數為準。

### 11｜限制拖尾高度

![Height_limit 以 Y 座標和隨機值刪除高處粒子](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-16_23-48-09.png)

[`Height_limit`](../../dop/geometry-vop.md) 取 `P.y`，加上由 [Random](../../vop/random.md) 經 [Fit](../../vop/fit-range.md) 映射到 `-1–1` 的數值；比較結果大於 `3` 就刪掉該點。這讓高度界線帶些變化，避免上緣被切成完全水平的一條線。

## 整理拖尾與收放動態

### 12｜取得最大粒子年齡

![Attribute Promote 將 age 的最大值存成 age_max](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-17_00-11-21.png)

[Attribute Promote](../../sop/attribute-promote.md) 將 Point `age` 以 Maximum 方式提升為 Detail 屬性 `age_max`。後面的 VOP 用它決定原始位置和模糊位置的混合時段。

### 13｜模糊粒子位置

![Attribute Blur 的 P 模糊前後比較](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-17_00-12-21.png)

[Attribute Blur](../../sop/attribute-blur.md) 對 `P` 做平滑，畫面可見 Iterations `80`、Step Size `0.5`。圖中的「前／後」對比顯示拖尾的局部尖刺和塊狀輪廓被整理得較連續。

### 14｜依年齡混合兩組位置

![以 age 和 age_max 控制原位置與 Blur 位置的 Mix](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-17_00-18-33.png)

[`attribvop3`](../../sop/attribute-vop.md) 同時讀入原始 `P` 和 Blur 後的 `P`。`age`、`age_max` 經 [Subtract](../../vop/subtract.md) 與 [Fit](../../vop/fit-range.md) 形成 [Mix](../../vop/mix.md) 的 bias，再輸出混合後的位置；因此不是整條拖尾都套用相同的模糊量。

### 15｜製作內縮與外炸的動態

![push_out2 製作向中心內縮與向外炸開的位移](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-17_00-36-03.png)

這段 [`push_out2`](../../sop/attribute-vop.md) 是用來做**向中心內縮、再向外炸開**的動態。先用 `P - (0, 15, 0)` 取得放射方向，正規化後乘 `(1, 0.3, 1)`，讓垂直方向的位移較小；再由 `input5` 和 id_orig → [Random](../../vop/random.md) → [Fit](../../vop/fit-range.md) 控制位移量。[Anti-Aliased Flow Noise](../../vop/anti-aliased-flow-noise.md) 加入隨時間變化的擾動，並以 `id_orig` 錯開各組的 Noise 紋理，最後把位移加回 `P`。截圖沒有顯示 `input5` 的外部動畫設定，因此無法僅憑這張圖還原收縮與外炸的切換時序。

## 轉成煙霧體積

### 16｜把顏色值寫成密度

![set_density Wrangle 與 Volume Rasterize Attributes](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-17_00-36-39.png)

在 [`remove`](../../sop/attribute-vop.md) 整理粒子後，[`set_density`](../../sop/attribute-wrangle.md) 執行 `@density = @Cd.x;`，把紅色通道值存為密度屬性。[Volume Rasterize Attributes](../../sop/volume-rasterize-attributes.md) 再把點上的 `density` 轉為 VDB 體積。

### 17｜檢查最後的環繞煙霧

![Volume Visualization 顯示惡魔周圍的環繞煙霧](../../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-17_00-37-26.png)

最後以 [Volume Visualization](../../sop/volume-visualization.md) 的 Smoke 模式檢查 `density`。畫面中的煙從角色周圍掠過，保留了引導曲線帶出的長條流向，同時由粒子密度形成較厚的煙帶。這是 Houdini 視窗中的檢查畫面；專案頁影片則呈現整個作品的成品鏡頭。
