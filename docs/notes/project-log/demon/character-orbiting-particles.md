---
title: 角色環繞粒子
note_id: demon-character-orbiting-particles
category: project-log
aliases: []
tags: [Houdini, POP, 粒子]
summary: 建立角色環繞粒子，將粒子轉成煙霧，再用煙霧場驅動另一批粒子。
created: 2026-12-18
updated: 2026-12-27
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

[`object_merge1`](../../sop/object-merge.md) 讀入角色，經 [`blast1`](../../sop/blast.md) 篩選後由 [`transform1`](../../sop/transform.md) [Transform](../../sop/transform.md) 放大製作。這條線另分出 [`geo_rest`](../../sop/null.md) 與 [`geo_anim`](../../sop/null.md)，供後面建立曲線及把粒子帶回動畫角色。

### 03｜將角色表面轉成 SDF

![VDB from Polygons 從角色表面建立 surface 距離場](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-32-36.png)

`vdbfrompolygons1` [VDB from Polygons](../../vdb/vdb-from-polygons.md) 將角色表面轉成 `surface` SDF，並以 **Fill Interior** 延伸內部距離值，供後面計算梯度。SDF 在表面為零、內部為負值。

### 04｜準備向量 VDB

![Convert VDB 將體素值類型改為 Vector Float](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-35-08.png)

[`convertvdb1`](../../vdb/convert-vdb.md) [Convert VDB](../../vdb/convert-vdb.md) 將場轉為向量 VDB；真正的方向向量在後面的 [`vel_field`](../../sop/volume-vop.md) 才計算出來。

### 05｜將輸出場命名為 vel

![Name SOP 把 VDB primitive 的名稱設成 vel](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-35-20.png)

[`name1`](../../sop/name.md) [Name](../../sop/name.md) 在 Primitive 層級把場命名為 `vel`。這個名稱讓下游以同名欄位讀取速度場；命名本身不會產生速度。

### 06｜梯度反向，形成指向角色內部的場

![Volume VOP 以 Volume Gradient、Normalize、Negate 輸出 vel](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-40-14.png)

[`vel_field`](../../sop/volume-vop.md) 裡的 [Volume Gradient](../../vop/volume-gradient.md) 取 `surface` SDF 的梯度；SDF 在角色內部往表面數值增加，所以梯度朝外。經 [Normalize](../../vop/normalize.md) 只保留方向，再用 [Negate](../../vop/negate.md) 翻成**朝內**的方向，寫入 `vel`。左側彩色線段是方向檢查畫面。

### 07｜用 [Volume Trail](../../sop/volume-trail.md) 檢查場線

![Volume Trail 把角色表面的場線視覺化](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-40-54.png)

[`pointsfromvolume1`](../../sop/points-from-volume.md) 提供取樣點，[`volumetrail1`](../../sop/volume-trail.md) 沿 `vel` 畫出軌跡。畫面中角色網格上疊著彩色短線，可用來確認場方向與覆蓋範圍；這些線是檢查用，並非最終粒子。

### 08｜從軀幹到四肢畫表面路徑

![Find Shortest Path 從上背一個起點連向四肢四個終點](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-46-31.png)

`findshortestpath1` [Find Shortest Path](../../sop/find-shortest-path.md) 從背部的起點沿網格邊尋找通往四肢的路徑，作為粒子運動的引導曲線。

### 09｜把路徑推向身體內部

![VDB Advect Points 讓表面曲線沿 vel 場往內移動](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-47-34.png)

[`vdbadvectpoints1`](../../vdb/vdb-advect-points.md) 讀取 [`vel_field`](../../sop/volume-vop.md)，讓引導曲線沿向內的速度場移動。第二個輸入只有 `vel` 這個向量 VDB 時，Velocity VDB 欄位留空仍可運作。

### 10｜平滑、重取樣並取得曲線方向

![Smooth、Resample 和 PolyFrame 整理曲線並輸出 N](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-48-03.png)

內移後依序經 [`smooth2`](../../sop/smooth.md)、[`resample1`](../../sop/resample.md)、[`polyframe2`](../../sop/polyframe.md)，輸出至 [`OUT_Curve`](../../sop/null.md) [Null](../../sop/null.md)。[`polyframe2`](../../sop/polyframe.md) [PolyFrame](../../sop/polyframe.md) 勾選 **Tangent Name** 並命名為 `N`，所以後續 POP 中讀到的 `N` 是沿引導曲線的切線方向；畫面中的藍線是整理後的曲線。

## 建立粒子來源與模擬

### 11｜選取四肢發射區並散點

![Scatter 在手腳的篩選區域產生發射點](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-56-31.png)

另一條線從角色 [`geo_rest`](../../sop/null.md) 出發，經 [`group1`](../../sop/group.md)、[`blast2`](../../sop/blast.md) 留下手腳區域，再用 [Scatter](../../sop/scatter.md) 產生粒子來源點。

### 12｜用 Noise 打散來源點

![Attribute VOP 用 Anti-Aliased Flow Noise 與門檻刪去部分點](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-59-06.png)

[`attribvop1`](../../sop/attribute-vop.md) 以時間驅動 [Anti-Aliased Flow Noise](../../vop/anti-aliased-flow-noise.md)，經 [Fit Range](../../vop/fit-range.md) 和門檻判斷後刪去部分點，把均勻散點打散成不規則的發射分布。

### 13｜保存 Noise 的原始取樣位置

![Rest SOP 位於發射點整理與 POP Network 之間](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-02-32.png)

來源點經 `rest1` [Rest Position](../../sop/rest-position.md) 保存初始位置，再進入 [`popnet`](../../pop/pop-network.md)。後面 [`pop_force`](../../dop/geometry-vop.md) 內會用這個 `rest` 位置取樣 Noise：粒子移動時，Noise 不會因為目前的 `P` 改變而在粒子身上滑動。

### 14｜[Geometry VOP](../../dop/geometry-vop.md) 讀入引導曲線

![POP Network 內 Geometry VOP 的第一個 SOP 輸入指向 OUT_Curve](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-03-53.png)

在 [`popnet`](../../pop/pop-network.md) 內，[`pop_force`](../../dop/geometry-vop.md) [Geometry VOP](../../dop/geometry-vop.md) 的 **Input 1** 設為 SOP Path，連向前面輸出的 [`OUT_Curve`](../../sop/null.md)。因此 VOP 裡的點雲節點可以查詢曲線的位置與 `N`，用來決定粒子的主方向和旋轉方向。

### 15｜POP 力場總覽

![pop_force 的點雲、旋轉、Noise 和輸出分支總覽](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-30-58.png)

這張是 [`pop_force`](../../dop/geometry-vop.md) 的完整網路：左側讀取曲線點雲，中間組合前進、環繞與擾動，右側把合成結果接到 [Geometry VOP](../../dop/geometry-vop.md) 的 `P` 輸出。因整張截圖很寬，細節以接下來兩張放大的局部圖為準。

### 16｜沿曲線前進，同時繞曲線轉

![PC Open、PC Filter、Subtract、Cross 建立沿線和環繞方向](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-32-05.png)

[PC Open](../../vop/pc-open.md) 查詢附近曲線點，[PC Filter](../../vop/pc-filter.md) 分別取篩選後的 `P` 和 `N`。`P_粒子 − P_曲線` 得到粒子相對曲線的偏移方向；正規化後與曲線切線 `N` 做 **[Cross](../../math/cross-product.md)**，得到繞著曲線的切向方向。另一支直接用 `N` 作沿線前進方向。圖中的 [Bind](../../vop/bind.md) rest → [Turbulence Noise](../../vop/turbulent-noise.md).pos 讓每個粒子固定以自己的原始位置取樣 Noise，不因粒子移動而改變取樣位置。

下方用 `age` 控制新生粒子的位移，避免起初飛得太遠。最後將各分支合成，決定粒子如何沿曲線前進並環繞。

### 17｜再加兩層 [Curl Noise](../../vop/curl-noise.md)

![兩組不同尺度的 Curl Noise 疊加到粒子運動](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-33-12.png)

兩組 [Curl Noise](../../vop/curl-noise.md) 以不同尺度疊加到運動方向，打破規則環繞，讓角色周圍的粒子形成局部起伏。

### 18｜跟隨動畫並計算輸出速度

![Point Deform、Trail 和 Attribute Delete 整理動畫粒子輸出](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-35-17.png)

POP 結果經 [`retime1`](../../sop/retime.md)，與靜止及動畫角色一起送進 `pointdeform1` [Point Deform](../../sop/point-deform.md)，讓粒子隨角色動作變形。`trail1` [Trail](../../sop/trail.md) 設為 **Compute Velocity**，勾選 **Match by Attribute**，以 `id` 對應不同幀的同一粒子，再計算速度；[`attribdelete1`](../../sop/attribute-delete.md) [Attribute Delete](../../sop/attribute-delete.md) 清掉不需要的屬性，輸出至 `prt_velocities`。左側是目前截圖可見的粒子環繞效果。

## 由環繞粒子產生煙霧

### 19｜接入環繞粒子輸出

![將前段角色環繞粒子輸出接到煙霧製作網路](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-02-12.png)

[`object_merge7`](../../sop/object-merge.md) 讀入前段的 [`OUT_PRT_velocities`](../../sop/null.md)，作為這一段煙霧的來源。圖中同時標出煙霧來源、Pyro 以及右邊另一批受煙霧驅動的粒子，方便對照整條製作線。

### 20｜用粒子顏色建立密度

![set_density Wrangle 將粒子 Cd.x 寫入 density](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-02-23.png)

[`set_density`](../../sop/attribute-wrangle.md) 在 **Run Over: Points** 中執行 `@density = @Cd.x;`，把粒子顏色的紅色分量轉成 `density`，供下一步體積化。左邊可見來源粒子集中在角色四肢周圍。

### 21｜分別轉出密度與速度體積

![兩個 Volume Rasterize Attributes 分別輸出 density 與 v](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-04-25.png)

兩個 [Volume Rasterize Attributes](../../sop/volume-rasterize-attributes.md) 分別把粒子的 `density` 與 `v` 轉成 VDB。速度場的覆蓋範圍略寬，讓煙霧來源能讀到粒子速度；兩支合併後送入 Pyro。

### 22｜以動畫角色建立碰撞場

![VDB from Polygons 將動畫角色轉成 collision SDF 和 v](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-06-19.png)

動畫角色經 [`trail2`](../../sop/trail.md) 後進入 [`vdbfrompolygons2`](../../vdb/vdb-from-polygons.md)，產生 `collision` SDF 與表面速度場 `v`。Exterior Band 擴大場在表面外的覆蓋範圍，讓煙霧更早讀到角色運動；碰撞表面本身不會因此外移。這條支線接到 [Pyro Solver](../../pyro/pyro-solver.md) 的碰撞輸入。

### 23｜以密度和速度模擬煙霧

![Pyro Solver 的碰撞、來源、形狀與輸出設定](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-08-40.png)

[`pyrosolver1`](../../pyro/pyro-solver.md) [Pyro Solver](../../pyro/pyro-solver.md) 讀取粒子提供的 `density` 和 `v`，以及角色提供的 `collision` 與碰撞速度，模擬跟隨角色運動的煙霧。結果由 [`ch_smoke`](../../sop/file-cache.md) 快取，後續從 [`out_vel`](../../sop/null.md) 取得煙霧速度。

### 24｜從煙霧密度取得梯度

![Volume Analysis 對煙霧 density 執行 Gradient 分析](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-09-35.png)

`volumeanalysis1` [Volume Analysis](../../sop/volume-analysis.md) 以 `@name=density` 選取快取後的密度場，Analysis 設為 **Gradient**，求出密度往增加方向變化最快的向量，輸出到 [`Out_Gradient`](../../sop/null.md)。這裡使用的是 Pyro 輸出的 Houdini Volume；截圖中的 **Convert to VDB** 未勾選。

## 用煙霧場驅動另一批粒子

### 25｜在角色表面散佈新來源點

![scatter2 在角色表面產生大量點作為第二批粒子來源](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-24-21.png)

另一條線從 [`geo_rest`](../../sop/null.md) 讀入角色，經 [`group2`](../../sop/group.md)、[`blast3`](../../sop/blast.md) 後用 [Scatter](../../sop/scatter.md) 建立第二批粒子來源點；後面再依遮罩刪去部分點。

### 26｜放置中心參考點

![Add SOP 在角色身體中央放置單一參考點](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-24-46.png)

[`add1`](../../sop/add.md) [Add](../../sop/add.md) 建立單一參考點，放在角色身體中央附近。它接到下一個 [Attribute VOP](../../sop/attribute-vop.md) 的另一個輸入，供每個來源點計算與中心的距離。

### 27｜觀察遮罩隨時間往內推進

![attribvop2 的第 1 幀和第 175 幀結果對比](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-28-18.png)

[`attribvop2`](../../sop/attribute-vop.md) 控制散點的保留範圍。對照兩個時間點，可見保留的點逐漸沿四肢擴展；Noise 與距離遮罩的連線見下一張。

### 28｜Noise 乘上由外往內的距離遮罩

![attribvop2 內部的 Noise、中心距離、Fit 與刪點網路](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-29-48.png)

上方以位置與時間驅動 [Anti-Aliased Flow Noise](../../vop/anti-aliased-flow-noise.md)；下方計算來源點到中心參考點的距離，形成由遠到近的遮罩。兩者結合後刪去不符合條件的點，讓保留範圍隨時間向角色中心推進。

### 29｜保存原始位置並帶回角色動畫

![Rest、Point Deform、Trail 與 Attribute Transfer 把角色速度交給新粒子](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-29-50.png)

篩選後的點先經 [`rest2`](../../sop/rest-position.md) 保存原始位置，再以 [`pointdeform2`](../../sop/point-deform.md) 跟隨動畫角色。另一條動畫角色支線經 [`trail3`](../../sop/trail.md)，由 [`attribtransfer1`](../../sop/attribute-transfer.md) [Attribute Transfer](../../sop/attribute-transfer.md) 將 `v` 傳給點，讓粒子起始運動帶有角色本身的動態。整理後送入 [`popnet1`](../../pop/pop-network.md)。

### 30｜先受煙霧速度驅動，再受密度梯度影響

![POP Advect by Volumes 讀取煙霧 vel 與 density 梯度](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-38-05.png)

在 [`popnet1`](../../pop/pop-network.md) 中，第一個 [POP Advect by Volumes](../../pop/pop-advect-by-volumes.md) 用煙霧 `vel` 帶動粒子；第二個讀取煙霧密度梯度，讓粒子朝煙霧較密的區域聚集。兩者依序影響粒子速度。

### 31｜提供動畫角色給回拉節點

![move_back_to_geo_ 的 Geometry VOP 第一輸入指向 geo_anim](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-38-50.png)

兩個 Advect 節點之後接 [`move_back_to_geo_`](../../dop/geometry-vop.md)。它的 **Input 1** 設為動畫角色的 [`geo_anim`](../../sop/null.md)，供內部節點尋找角色表面；當粒子被煙霧帶得太遠時，可逐步把它拉回角色周圍。

### 32｜按離角色表面的距離逐步拉回

![Minimum Position、Distance、Fit Range 和 Mix 控制粒子回拉](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-48-28.png)

[`minpos1`](../../vop/minimum-position.md) 找到角色表面離粒子最近的位置；[`distance1`](../../vop/distance.md) 算出距離，再由 [Fit Range](../../vop/fit-range.md) 控制 [`mix1`](../../vop/mix.md) 的回拉比例。粒子離角色越遠，就越朝表面位置移動。

## 整理粒子形狀與輸出

### 33｜從粒子快取接續調整形狀

![ch_prt_final 快取後的 push_out 主線與第 175 幀粒子效果](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-19_14-33-23.png)

[`popnet1`](../../pop/pop-network.md) 的結果經 [`ch_prt_final`](../../sop/file-cache.md) 快取後，進入 [`push_out`](../../sop/attribute-vop.md) [Attribute VOP](../../sop/attribute-vop.md) 向外推散，再由 [`remove`](../../sop/attribute-vop.md) 刪出不規則輪廓，最後整理輸出。

### 34｜以中心方向和 Noise 向外推散

![push_out 的 VOP 將中心放射方向與 Anti-Aliased Flow Noise 相加](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-19_14-34-34.png)

[`push_out`](../../sop/attribute-vop.md) 用目前 `P` 減去參考中心，取得向外方向，並壓低垂直位移；再疊加 [Anti-Aliased Flow Noise](../../vop/anti-aliased-flow-noise.md) 打散推開的方向。合成後加回 `P`，讓粒子向外擴散並形成不規則邊緣。

### 35｜用固定位置的 Noise 刪出破碎輪廓

![remove VOP 以 rest 取樣 Flow Noise 並透過 Compare 刪點](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-19_14-35-31.png)

[`remove`](../../sop/attribute-vop.md) 用粒子的 `rest` 取樣 [Anti-Aliased Flow Noise](../../vop/anti-aliased-flow-noise.md)，依 Noise 結果刪去部分點，形成空洞與破碎邊緣。固定以原始位置取樣，可避免圖案隨粒子移動而滑動。

### 36｜清理屬性、調整尺寸與預覽顏色

![輸出前的 Attribute Delete、pscale、Transform、Color 與 preview Wrangle](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-19_14-37-54.png)

刪點後清理屬性、設定 `pscale`、恢復輸出比例並整理顏色，輸出到 [`OUT_PRT`](../../sop/null.md)。後面的 `preview` [Attribute Wrangle](../../sop/attribute-wrangle.md) 只調整顯示用的顏色與透明度，方便檢查粒子效果。
