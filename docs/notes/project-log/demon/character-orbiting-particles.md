---
title: 角色環繞粒子
note_id: demon-character-orbiting-particles
category: project-log
aliases: []
tags: [Houdini, POP, 粒子]
summary: 建立角色環繞粒子，將粒子轉成煙霧，再用煙霧場驅動另一批粒子。
created: 2026-12-18
updated: 2026-12-19
status: 依截圖整理，細節待實測
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/vdbfrompolygons.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/convertvdb.html
  - https://www.sidefx.com/docs/houdini/nodes/vop/volumegradient.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/findshortestpath.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/vdbadvectpoints.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/trail.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/volumerasterizeattributes.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/pyrosolver.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/volumeanalysis.html
  - https://www.sidefx.com/docs/houdini/nodes/dop/popadvectbyvolumes.html
  - https://www.sidefx.com/docs/houdini/nodes/vop/minpos.html
  - https://www.sidefx.com/docs/houdini/nodes/vop/aaflownoise.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/rest.html
verified_on: 2026-12-19
---

# 角色環繞粒子

從角色表面做出貼身曲線，選取四肢作為發射區，再用 POP 讓粒子沿角色流動、繞著曲線旋轉。接著把這批粒子轉成煙霧，並用煙霧場帶動另一批粒子。以下依截圖順序記錄；尚未截到的後續步驟會再補上。

## 網路總覽

### 01｜五段製作線

![角色放大、中心線、環繞粒子及煙霧驅動的 SOP 網路總覽](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-30-42.png)

網路由左至右標成「角色放大」「角色中心線」「角色環繞粒子」「利用粒子環繞煙霧」「利用環繞煙霧驅動粒子」。這篇依序記錄後四段的串接；另外一套獨立的煙霧做法見 [周圍環繞煙霧](surrounding-smoke.md)。

## 建立貼身的引導曲線

### 02｜整理角色比例

![角色網格經 Object Merge、Blast、Transform 和 Time Shift](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-32-05.png)

`object_merge1` 讀入角色，經 `blast1` 篩選後由 `transform1` 將 **Uniform Scale 設為 3**。這條線另分出 `geo_rest` 與 `geo_anim`，供後面建立曲線及把粒子帶回動畫角色。

### 03｜將角色表面轉成 SDF

![VDB from Polygons 從角色表面建立 surface 距離場](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-32-36.png)

`vdbfrompolygons1` 的 Voxel Size 為 `0.02`，啟用 Distance VDB `surface` 與 **Fill Interior**。這會把角色內部的 signed distance 值延伸到中心，供後面的梯度計算使用。這裡的 SDF 表面值是 `0`、內部為負值；它本身不是 `0–1` 的霧密度漸層。

### 04｜準備向量 VDB

![Convert VDB 將體素值類型改為 Vector Float](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-35-08.png)

`convertvdb1` 保持輸出為 VDB，並把 VDB Type 改為 **Vector Float**、Precision 設為 **32-bit**。此時只是把 scalar 值轉成向量型別；真正的方向向量在後面的 `vel_field` 才計算出來。

### 05｜將輸出場命名為 vel

![Name SOP 把 VDB primitive 的名稱設成 vel](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-35-20.png)

`name1` 在 Primitive 層級把場命名為 `vel`。這個名稱讓下游以同名欄位讀取速度場；命名本身不會產生速度。

### 06｜梯度反向，形成指向角色內部的場

![Volume VOP 以 Volume Gradient、Normalize、Negate 輸出 vel](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-40-14.png)

`vel_field` 裡的 [Volume Gradient](../../vop/volume-gradient.md) 取 `surface` SDF 的梯度；SDF 在角色內部往表面數值增加，所以梯度朝外。經 `Normalize` 只保留方向，再用 `Negate` 翻成**朝內**的方向，寫入 `vel`。左側彩色線段是方向檢查畫面。

### 07｜用 Volume Trail 檢查場線

![Volume Trail 把角色表面的場線視覺化](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-40-54.png)

`pointsfromvolume1` 提供取樣點，`volumetrail1` 沿 `vel` 畫出軌跡。畫面中角色網格上疊著彩色短線，可用來確認場方向與覆蓋範圍；這些線是檢查用，並非最終粒子。

### 08｜從軀幹到四肢畫表面路徑

![Find Shortest Path 從上背一個起點連向四肢四個終點](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-46-31.png)

`findshortestpath1` 以角色網格上的點作起終點：Start Points 顯示 `3725`，End Points 顯示 `2411 3255 6237 7081`。它沿網格邊找出從背部通往手腳的路徑；畫面也顯示 Point Number Attribute 為 `origpt`。這些點號屬於此版網格，改動拓樸後需重查。

### 09｜把路徑推向身體內部

![VDB Advect Points 讓表面曲線沿 vel 場往內移動](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-47-34.png)

`vdbadvectpoints1` 的第二個 input 接 `vel_field`，使用 **Advection**；畫面顯示 Timestep `0.41`、Substeps `10`。這個輸入只有一個向量 VDB `vel`，Velocity VDB 選取欄位可以留空，曲線仍會沿場往角色內部移動。已用 Houdini 21.0.440 的單場測試確認：留空與填 `@name=vel` 的位移相同。

### 10｜平滑、重取樣並取得曲線方向

![Smooth、Resample 和 PolyFrame 整理曲線並輸出 N](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-48-03.png)

內移後依序經 `smooth2`、`resample1`、`polyframe2`，輸出 `OUT_Curve`。`polyframe2` 勾選 **Tangent Name** 並命名為 `N`，所以後續 POP 中讀到的 `N` 是沿引導曲線的切線方向；畫面中的藍線是整理後的曲線。

## 建立粒子來源與模擬

### 11｜選取四肢發射區並散點

![Scatter 在手腳的篩選區域產生發射點](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-56-31.png)

另一條線從角色 `geo_rest` 出發，經 `group1`、`blast2` 留下手腳區域，再用 [Scatter](../../sop/scatter.md) 產生來源點。畫面顯示 **Force Total Count 12500**；這是散點目標數，最終保留數量仍受後續刪點影響。

### 12｜用 Noise 打散來源點

![Attribute VOP 用 Anti-Aliased Flow Noise 與門檻刪去部分點](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-59-06.png)

`attribvop1` 以時間驅動 [Anti-Aliased Flow Noise](../../vop/anti-aliased-flow-noise.md)，經 [Fit Range](../../vop/fit-range.md) 後與 `0.01` 比較；條件成立時，畫面中的 Snippet 執行 `removepoint(0, @ptnum)`。用途是把均勻散點打散成不規則的發射分布；Noise 的其他參數未在圖中完整顯示。

### 13｜保存 Noise 的原始取樣位置

![Rest SOP 位於發射點整理與 POP Network 之間](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-02-32.png)

來源點經 `rest1` 保存初始位置，再進入 `popnet`。後面 `pop_force` 內會用這個 `rest` 位置取樣 Noise：粒子移動時，Noise 不會因為目前的 `P` 改變而在粒子身上滑動。

### 14｜POP Force 讀入引導曲線

![POP Network 內 Geometry VOP 的第一個 SOP 輸入指向 OUT_Curve](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-03-53.png)

在 `popnet` 內，`pop_force` Geometry VOP 的 **Input 1** 設為 SOP Path，連向前面輸出的 `OUT_Curve`。因此 VOP 裡的點雲節點可以查詢曲線的位置與 `N`，用來決定粒子的主方向和旋轉方向。

### 15｜POP 力場總覽

![pop_force 的點雲、旋轉、Noise 和輸出分支總覽](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-30-58.png)

這張是 `pop_force` 的完整網路：左側讀取曲線點雲，中間組合前進、環繞與擾動，右側把合成結果接到 Geometry VOP 的 `P` 輸出。因整張截圖很寬，細節以接下來兩張放大的局部圖為準。

### 16｜沿曲線前進，同時繞曲線轉

![PC Open、PC Filter、Subtract、Cross 建立沿線和環繞方向](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-32-05.png)

[PC Open](../../vop/pc-open.md) 查詢附近曲線點，[PC Filter](../../vop/pc-filter.md) 分別取篩選後的 `P` 和 `N`。`P_粒子 − P_曲線` 得到粒子相對曲線的偏移方向；正規化後與曲線切線 `N` 做 **Cross**，得到繞著曲線的切向方向。另一支直接用 `N` 作沿線前進方向。圖中的 `Bind rest → Turbulence Noise.pos` 讓每個粒子固定以自己的原始位置取樣 Noise，不因粒子移動而改變取樣位置。

下方用 `age` 控制一段反向位移，讓新生粒子起初不會飛得太遠；畫面註解標示 **`age` 超過 1 後不再限制**。最後將各分支相加並接到 `P`。Cross 只提供方向；粒子怎麼移動還取決於各分支的倍率與逐幀求值。

### 17｜再加兩層 Curl Noise

![兩組不同尺度的 Curl Noise 疊加到粒子運動](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-33-12.png)

兩組 [Curl Noise](../../vop/curl-noise.md) 使用不同的空間與時間倍率，再加到前面的運動向量，打破規則環繞，讓肩膀、手臂及腿部周圍的粒子形成局部起伏。畫面可見兩支分別由 `P × 1`、`P × 2` 輸入；其餘看不清的 Noise 參數不在此記成固定值。

### 18｜跟隨動畫並計算輸出速度

![Point Deform、Trail 和 Attribute Delete 整理動畫粒子輸出](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-35-17.png)

POP 結果經 `retime1`，與靜止及動畫角色一起送進 `pointdeform1`，讓粒子隨角色動作變形。`trail1` 設為 **Compute Velocity**，勾選 **Match by Attribute**，以 `id` 對應不同幀的同一粒子，再計算速度；`attribdelete1` 清掉不需要的屬性，輸出至 `prt_velocities`。左側是目前截圖可見的粒子環繞效果。

## 由環繞粒子產生煙霧

### 19｜接入環繞粒子輸出

![將前段角色環繞粒子輸出接到煙霧製作網路](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-02-12.png)

`object_merge7` 讀入前段的 `OUT_PRT_velocities`，作為這一段煙霧的來源。圖中同時標出煙霧來源、Pyro 以及右邊另一批受煙霧驅動的粒子，方便對照整條製作線。

### 20｜用粒子顏色建立密度

![set_density Wrangle 將粒子 Cd.x 寫入 density](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-02-23.png)

`set_density` 在 **Run Over: Points** 中執行 `@density = @Cd.x;`，把粒子顏色的紅色分量轉成 `density`，供下一步體積化。左邊可見來源粒子集中在角色四肢周圍。

### 21｜分別轉出密度與速度體積

![兩個 Volume Rasterize Attributes 分別輸出 density 與 v](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-04-25.png)

兩個 [Volume Rasterize Attributes](../../sop/volume-rasterize-attributes.md) 分別把點上的 `density` 和 `v` 轉成 VDB，Voxel Size 都是 `0.035`；`density` 的 Particle Scale 為 `0.04`，`v` 為 `0.05`。把 `v` 的取樣範圍設得稍寬，是要讓密度所在區域能讀到速度。兩支都啟用 Velocity Blur，再由 `merge1` 合併送入 Pyro。

### 22｜以動畫角色建立碰撞場

![VDB from Polygons 將動畫角色轉成 collision SDF 和 v](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-06-19.png)

動畫角色經 `trail2` 後進入 `vdbfrompolygons2`，產生名為 `collision` 的 SDF，並將表面 `point.v` 建成向量 VDB `v`。Voxel Size 為 `0.035`，Exterior Band 為 `0.175`（約 5 個 voxel），且啟用 Fill Interior。外側距離場與 `v` 的覆蓋帶因此較寬；**碰撞表面的 0 值位置並沒有被往外推**。這條支線接到 Pyro Solver 的碰撞輸入。

### 23｜以密度和速度模擬煙霧

![Pyro Solver 的碰撞、來源、形狀與輸出設定](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-08-40.png)

`pyrosolver1` 從第 `30` 幀開始、Voxel Size 為 `0.035`。來源設定把 `density` 加進同名場，並把 `v` 以 Source Scale `0.2` 加進 `vel`；碰撞欄使用 `collision` SDF 和 `v`。畫面還顯示 Density Dissipation `0.2`、Turbulence `0.25`；輸出勾選 `density` 與 `vel`。煙霧結果由 `ch_smoke` 快取，後續可讀取 `out_vel`。

### 24｜從煙霧密度取得梯度

![Volume Analysis 對煙霧 density 執行 Gradient 分析](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-09-35.png)

`volumeanalysis1` 以 `@name=density` 選取快取後的密度場，Analysis 設為 **Gradient**，求出密度往增加方向變化最快的向量，輸出到 `Out_Gradient`。這裡使用的是 Pyro 輸出的 Houdini Volume；截圖中的 **Convert to VDB** 未勾選。

## 用煙霧場驅動另一批粒子

### 25｜在角色表面散佈新來源點

![scatter2 在角色表面產生大量點作為第二批粒子來源](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-24-21.png)

另一條線從 `geo_rest` 讀入角色，經 `group2`、`blast3` 後用 [Scatter](../../sop/scatter.md) 建立點。畫面中的 **Force Total Count** 為 `820000`，這是散點設定值；後面仍會依遮罩刪去部分點。

### 26｜放置中心參考點

![Add SOP 在角色身體中央放置單一參考點](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-24-46.png)

`add1` 建立單一參考點，放在角色身體中央附近。它接到下一個 [Attribute VOP](../../sop/attribute-vop.md) 的另一個輸入，供每個來源點計算與中心的距離。

### 27｜觀察遮罩隨時間往內推進

![attribvop2 的第 1 幀和第 175 幀結果對比](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-28-18.png)

`attribvop2` 整理散點的保留範圍。對照圖中第 `1` 幀與第 `175` 幀，可見保留的點逐漸沿四肢擴展；畫面右側露出一個 `offset` 參數，值為 `-1.4`。這一步的 Noise 與距離遮罩連線見下一張。

### 28｜Noise 乘上由外往內的距離遮罩

![attribvop2 內部的 Noise、中心距離、Fit 與刪點網路](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-29-48.png)

上方以位置與時間驅動 [Anti-Aliased Flow Noise](../../vop/anti-aliased-flow-noise.md)，再經 [Fit Range](../../vop/fit-range.md) 調整。下方用 `importpoint1` 讀取第 `1` 號中心參考點的 `P`，以 `distance1` 計算每個來源點離中心的距離；經 `add1`、`fit2` 後形成由遠到近的遮罩。兩支相乘，與 `0.01` 比較；條件成立時 Snippet 執行 `removepoint(0, @ptnum)`。因此畫面的亮點／保留範圍可隨時間向角色中心推進；`fit2` 目前使用預設參數，這裡不記成自訂數值。

### 29｜保存原始位置並帶回角色動畫

![Rest、Point Deform、Trail 與 Attribute Transfer 把角色速度交給新粒子](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-29-50.png)

篩選後的點先經 `rest2` 保存原始位置，再以 `pointdeform2` 跟隨動畫角色。另一條動畫角色支線經 `trail3`，由 `attribtransfer1` 將 `v` 傳給點，讓粒子起始運動帶有角色本身的動態。整理後送入 `popnet1`。

### 30｜先受煙霧速度驅動，再受密度梯度影響

![POP Advect by Volumes 讀取煙霧 vel 與 density 梯度](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-38-05.png)

在 `popnet1` 中，第一個 `POP Advect by Volumes` 從 `out_vel` 讀取 `vel`，Velocity Scale `0.8`、Velocity Blend `0.7`；第二個從 `Out_Gradient` 讀取名為 `density` 的梯度場，Velocity Scale `0.025`、Velocity Blend `0.2`。兩者都設為 **Update Velocity**，依序將煙霧流動與密度變化方向混入粒子速度。

### 31｜提供動畫角色給回拉節點

![move_back_to_geo_ 的 Geometry VOP 第一輸入指向 geo_anim](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-38-50.png)

兩個 Advect 節點之後接 `move_back_to_geo_`。它的 **Input 1** 設為動畫角色的 `geo_anim`，供內部節點尋找角色表面；當粒子被煙霧帶得太遠時，可逐步把它拉回角色周圍。

### 32｜按離角色表面的距離逐步拉回

![Minimum Position、Distance、Fit Range 和 Mix 控制粒子回拉](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-48-28.png)

`minpos1` 找到動畫角色表面上離目前粒子最近的位置；`distance1` 計算粒子到該位置的距離。[Fit Range](../../vop/fit-range.md) 將距離 `0–4` 映射為 Mix 權重 `0–0.1`。`mix1` 在原本的 `P` 與最近的表面位置間插值，輸出新的 `P`：離角色越遠，回拉比例越大；距離達 `4` 以上時，單次混合比例最多為 `0.1`。這張圖顯示的是一次求值的回拉權重，實際軌跡仍由 POP 逐幀模擬決定。

## 整理粒子形狀與輸出

### 33｜從粒子快取接續調整形狀

![ch_prt_final 快取後的 push_out 主線與第 175 幀粒子效果](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-19_14-33-23.png)

`popnet1` 的結果先經 `attribdelete2`、`ch_prt_final` 快取，再交給 `push_out` [Attribute VOP](../../sop/attribute-vop.md)。畫面是第 `175` 幀，`push_out` 顯示 Strength `3.41188`、Noise `0.698`；左側可見被推成一團的粒子形狀。這條主線接著進入 `remove` 篩點與輸出整理。

### 34｜以中心方向和 Noise 向外推散

![push_out 的 VOP 將中心放射方向與 Anti-Aliased Flow Noise 相加](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-19_14-34-34.png)

`push_out` 先用目前 `P` 減去參考位置 `(0, 3, 0)`，正規化後取得**相對中心向外**的方向，再用 `(1, 0.3, 1)` 降低垂直分量。另一支以位置與時間驅動 [Anti-Aliased Flow Noise](../../vop/anti-aliased-flow-noise.md)，加入不規則位移。兩支位移合成後加回原本的 `P`；此專案用 Strength 控制向外推散的幅度，Noise 讓邊緣不會整齊地一起移動。

### 35｜用固定位置的 Noise 刪出破碎輪廓

![remove VOP 以 rest 取樣 Flow Noise 並透過 Compare 刪點](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-19_14-35-31.png)

`remove` 讀取粒子的 `rest` 作為 [Anti-Aliased Flow Noise](../../vop/anti-aliased-flow-noise.md) 的取樣位置，再將結果送進 `Add`、`Compare`。畫面標示判斷為 **`> 0`**；條件成立時 Snippet 執行 `removepoint(0, @ptnum)`，刪去對應點，讓粒子團產生不規則的空洞與邊緣。使用 `rest` 可讓 Noise 圖案跟著原始粒子位置，不因當前 `P` 的推拉而滑動。

### 36｜清理屬性、調整尺寸與預覽顏色

![輸出前的 Attribute Delete、pscale、Transform、Color 與 preview Wrangle](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-19_14-37-54.png)

刪點後依序經 `attribdelete3` 清理屬性、`set_pscale` 設定點尺寸、`transform2` 將前面放大的製作比例調回輸出比例，再由 `color2` 整理顏色，輸出到 `OUT_PRT`。截圖沒有顯示刪除的屬性名稱、`pscale` 值與縮放倍率，這裡不補造數字。`OUT_PRT` 後面的 `preview` [Attribute Wrangle](../../sop/attribute-wrangle.md) 只供檢視：畫面中 `@Cd *= ch("Cd_mult");` 將顏色乘以 `15`，`@Alpha = ch("alpha");` 設為 `0.0583`。左側橘色畫面是這個預覽效果，不會回寫到前面的 `OUT_PRT`。
