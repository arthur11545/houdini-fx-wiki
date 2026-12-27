---
title: Karma Render Settings
note_id: solaris-usd-karma-render-settings
category: solaris-usd
node_type: lop/karmarendersettings
aliases: []
tags:
- Houdini
- Demon
summary: 集中設定 Karma 算圖、影像輸出、AOV 與降噪。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 未重新執行 Houdini 實測；專案依作者截圖記錄
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/lop/karmarendersettings.html
- https://www.sidefx.com/docs/houdini/render/lpe.html
---

# Karma Render Settings

集中設定 Karma 算圖、影像輸出、AOV 與降噪。

## 運作原理

建立 RenderSettings、RenderProduct 與 RenderVar prim，描述攝影機、輸出影像和需要儲存的通道；實際執行算圖由渲染流程負責。AOV 可依原始變數、primvar 或 LPE 指定來源。

## 常用設定

- Camera 與 Output Picture 決定視角、輸出位置；動畫檔名要有影格編號。
- Engine Settings 選 CPU／XPU；提高取樣後依 AOV 檢查雜訊。
- Split per LPE Tag 依標籤拆分光照分量。
- Denoiser 的 AOVs 只列需要降噪的通道；深度、ID 等資料通道保留其資料用途。
- Pixel Oracle 的 Uniform 讓各像素使用相同 ray-sample 數；Variance 依影像變異分配。

## Demon 的自訂 AOV

| 輸出 Name | Source Type | Source Name | 用途 |
| --- | --- | --- | --- |
| `volume_particles` | LPE | `CV.*<L.'particles'>` | 粒子光源對煙霧的照明貢獻 |
| `smoke_alpha` | Primvar | `smoke` | 讀取煙霧的自訂識別值 |
| `diffuse_particles` | LPE | `C<RD>.*<L.'particles'>` | 粒子光源對物體表面的漫反射貢獻 |
| `prt_diffuse_alpha` | Primvar | `diffuse` | 讀取漫反射粒子的自訂識別值 |

`C` 是 Camera，`V` 是 Volume 散射，`.*` 允許零次或多次後續事件，`<L.'particles'>` 指定帶該標籤的光源。`CV` 是連續事件，不是 Combine Volume 的縮寫。

`<RD>` 表示同一次表面漫反射事件：`R` 是表面反射，`D` 指定漫反射。相較之下，`V` 是光在煙霧內散射；兩個 LPE 分離的是粒子光源造成的照明貢獻，並非直接可見的粒子自發光顏色。

`particles` 標籤篩選光源，不限定接收照明的幾何。因此 `diffuse_particles` 可包含角色或地面上的漫反射，與 `/FX/prt_diffuse` 這條粒子分支不同。

`smoke_alpha`、`prt_diffuse_alpha` 是作者自訂名稱，分別讀取 `primvars:smoke`、`primvars:diffuse`；名稱不會自動讓它們成為物理透明度。應查看實際通道，確認是否符合合成需求。

## 深度與取樣

本案額外使用 `ray:hitPz` 的 Raw AOV，命名 `depth_smooth` 並採 `ubox` 平均濾波；輪廓邊緣會混合樣本，與保留最近深度的濾波用途不同。Uniform 是作者對發光場景採用的設定，不保證任何場景都更乾淨或更快。

![Demon 專案的 Karma Render Settings 設定](../../assets/images/demon-solaris/Snipaste_2026-12-27_04-05-15.png)

[查看 Demon Solaris 製作流程](../project-log/demon/solaris.md)。
