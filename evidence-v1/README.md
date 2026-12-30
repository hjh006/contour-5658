# Contour · 体重秤　#5658　原交付核验

[时间轴总览](https://raw.githubusercontent.com/hjh006/contour-5658/3fa239863867ab1596edb43799bfa2cd41618ef2/08_preview/Sequence.jpg)　[低码率预览](https://raw.githubusercontent.com/hjh006/contour-5658/3fa239863867ab1596edb43799bfa2cd41618ef2/08_preview/SH010.mp4)　[镜头表](https://github.com/hjh006/contour-5658/blob/3fa239863867ab1596edb43799bfa2cd41618ef2/shotlist.csv)　[文件清单](https://github.com/hjh006/contour-5658/blob/3fa239863867ab1596edb43799bfa2cd41618ef2/manifest.json)　[原摘要表](https://github.com/hjh006/contour-5658/blob/3fa239863867ab1596edb43799bfa2cd41618ef2/SHA256SUMS)

从 [正式原件固定树](https://github.com/hjh006/contour-5658/tree/3fa239863867ab1596edb43799bfa2cd41618ef2) 或 [完整源包](https://github.com/hjh006/contour-5658/archive/3fa239863867ab1596edb43799bfa2cd41618ef2.zip) 取件。原始工程和 336 张 PNG 均在此提交内。平台第 1 版对应制作标记 CONTOUR V3，V3 仅指制作修订。[无声版](https://raw.githubusercontent.com/hjh006/contour-5658/3fa239863867ab1596edb43799bfa2cd41618ef2/07_output/Contour-Silent.mp4) · [有声版](https://raw.githubusercontent.com/hjh006/contour-5658/3fa239863867ab1596edb43799bfa2cd41618ef2/07_output/Contour-Sound.mp4)。

## 1　画面与动作

从 0 秒开始计时，帧号从 1 开始，帧区间含两端。播放器取样时可用 (帧号 − 1) ÷ 24。

| 时间 | 镜头与帧 | 核对位置 |
|---|---|---|
| 00:00–00:02 | SH010 · 1–48 | 贴近玻璃边与底壳，确认玻璃厚度及支脚接触。 |
| 00:02–00:04.5 | 49–108 | 镜头沿钢片交界抬升。第 78–82 帧可核对接缝及反光层次。 |
| 00:04.5–00:09.167 | 109–220 | 扫光依次经过四片金属。第 158–162 帧可看局部反射。 |
| 00:09.167–00:14 | 221–336 | 先见整机，241–288 帧数码段自检，289–336 帧归零并缓推。显示内容及提示声只用于广告表现。 |

## 2　工程、镜头与模拟

单个 SH010 场景，镜头首、中、尾三个相机矩阵均不同。动画参数、灯光与显示控制见原包 Workshop.md、08_preview/path.csv、motion.csv 和 light.json。

相机、条光及显示由可编辑动画控制。无刚体或流体求解，03_cache/README.txt 说明无缓存。若验收要求每镜必须有实体物理解算及烘焙，本镜不具备该项，需由委托方明确适用性。源工程共有 56 个对象，产品网格为 13 个机身部件、1 片玻璃、4 片金属和 31 个显示部件，合计 49。再计入集合 06 的两张影棚曲面，共 51 个网格。08_preview/scene.json 的 49 与产品口径一致。

## 3　通用核验入口

[复验步骤](REPRODUCE.md) · [实测字段与摘要](actual.json) · [按文件对应的来源和使用范围](authorization-index.json)

## 4　可编辑性与迁移边界

在 Linux x86_64 的干净目录用 Blender 4.3.2 出厂启动参数、禁止自动运行脚本，重新打开 `01_project/Contour.blend`。未发现链接库或未打包的外部文件图像，输出目录为相对路径。核对到 Cycles CPU、AgX、每帧采样上限 36、1280 × 720、24 fps 和 RGB 16 位 PNG。本次比对两版视频载荷 SHA-256 相同，AAC 解码正常退出，未重新主观试听。载荷摘要为 `SHA256=2a6df0254eec9865a371a8d07885cabd01dc743934f5e9a8fd36c7c9de6eeb3c`。

原 08_preview/scene.json 记录第 1、48、80、168、336 帧换目录重渲，5 对原摘要相同。 本轮只核对这些既有记录，没有重新渲染，亦未验证另一台物理机或其他 Blender 版本。原工程 SHA-256 为 `64af7a794e76d335e2dc6a5f737225355ec539bc844724db2aac3c9d879336d1`。

## 5　目录与完整性

从原件解压目录读取 01_project 原生工程，02_assets 有资源说明，03_cache 依照第 2 节使用。04_render/SH010 为唯一逐帧源。05_edit/README.txt 说明无外部画面后期。06_audio 含自制音效源 synthesize.py、说明和 WAV 母带。07_output 内两版采用同一视频流，只有有声版另含双声道 48 kHz AAC。08_preview 含 Contact.png、Sequence.jpg、Same-frame.png、SH010.mp4 与 Review.md。

清单中 362 条文件名、大小和 SHA-256 均匹配。加上 manifest.json 共 363 条摘要均通过，再计入 SHA256SUMS 本身，原件合计 364 个文件。后加的网页说明不计入原件。三百三十六张 PNG 编号连续、位深和块 CRC 均通过。逐帧解码母版及原图到 96 × 54 RGB24 比较，对应帧绝对误差均值 2.0424/255，最大单帧均值 2.1558/255。这是缩小后的一致性抽查，不能证明有损编码逐像素相同。

## 6　来源、署名及约定用途

[原权属记录](https://github.com/hjh006/contour-5658/blob/3fa239863867ab1596edb43799bfa2cd41618ef2/Rights.md) · [原清单](https://github.com/hjh006/contour-5658/blob/3fa239863867ab1596edb43799bfa2cd41618ef2/ThirdParty.csv) · [逐文件对照](authorization-index.json)

使用 AI 编程助手辅助自建模型、材质、动画、影棚与提示声。母带来自项目合成程序，未采样外部录音。原 manifest.json 的 362 条路径均有来源、署名、Rights.md 指向和摘要，无第三方资产 ID。原 ThirdParty.csv 仅有表头，表示无随附第三方创意资产。制作软件未随包分发。 范围仅指本次体重秤商业广告及其随附文件。实际使用和署名以原平台订单及有效书面约定为准。 本页作为对应原文件的技术索引，未另附新签署的合同，未增加独占、转让、再许可或模型训练权。第三方工具信息和预览标注以原说明为准。

## 7　时长

本片共 336 帧，24 fps 下 14.000 秒，最后一帧于 13.958333 秒开始。两版共用一条画面时间线。结算仍以原订单约定为准。

## 8　确认范围

上述为原文件及可复验记录。画面观感、实际设备的可移植性和最终接受由委托方核对，本文不代表平台重新评分或买方已确认。
