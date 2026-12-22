# 三个常用修改

请先复制整个工程目录。以下操作在副本进行，保留原始摘要对应的文件。

### 玻璃换色，保留金属和边缘

在集合 03 选中 Polished glass。在着色器编辑器选 G1，找到名为 **Tinted glass** 的混色节点，只改两端的深浅颜色。先在第 168 帧比较宽反射，再在第 336 帧确认数字可读。G2 控制抛光倒角，G3 控制玻璃侧缘。若要改金属明暗，在集合 04 的 Electrode 上选 M1，调整 **Broadbox** 的两端颜色或发光节点强度。M2 控制微倒角。四枚电极共用材质，需要单独调整时先复制相应材质。

### 保持接合自然

玻璃顶部与钢片底部直接贴合，钢片顶面高出 0.18 mm。G1 的 **Contact falloff** 控制玻璃接触处的明暗过渡，M2 的 **Machined flank** 与 **Satin bevel return** 分别控制钢片侧面和倒角的反光，M1 的 **Satin to arris roll** 让拉丝平滑过渡到边缘。要收淡接缝，先调接触处反射，再看第 78–82 帧和第 158–162 帧。保持钢片底面与台面接触，可防止低机位出现悬空阴影。

### 调扫光与机位

集合 01 的 STRIP 空物体驱动玻璃与电极的程序化条灯反射。选择它，在曲线编辑器中同时移动 X、Y 位移动画的关键帧，可改变扫光时机。只调玻璃时使用 G1 的 **Strip / feather** 和 **Negative fill** 两个节点。两盏日光灯照亮壳体，玻璃透色、棚拍反光和地面软影另由节点控制。切换到渲染视图判断。若改变扫光节奏，可同步修改音效源码里的 GLINTS。

相机为 76 mm，景深关闭。时间线可独立编辑位置和旋转。显示窗的 L1 控制自检多余笔段，L2 在归零后保持点亮。产品静置，无仿真缓存。1 个 Blender 单位对应 100 毫米。

### 重渲与出片

在副本根目录执行下列命令。第一行重渲首、中、尾，第二行渲染全片，选其一即可。

```sh
blender -b --factory-startup 01_project/Contour.blend -f 1,168,336
blender -b --factory-startup 01_project/Contour.blend -a
```

原动画路径为 `//../04_render/SH010/SH010_`。Cycles CPU，最多 36 采样，自适应阈值 0.032，AgX / Medium High Contrast，曝光 0，Gamma 1，快门 0.27。封面使用同一工程第 336 帧，分辨率比例设 200%，最多 64 采样，阈值 0.013，F12 后另存为 16 位 PNG。请勿将这些封面设定覆盖到动画工程。

FFmpeg 编码命令如下。音效母带已提供，无需预装合成依赖。以下命令在根目录生成新文件。

```sh
ffmpeg -framerate 24 -start_number 1 -i 04_render/SH010/SH010_%04d.png -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=lanczos+accurate_rnd,format=yuv420p" -colorspace bt709 -color_range tv -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 11 -preset slow -movflags +faststart -an Silent.mp4
ffmpeg -i Silent.mp4 -i 06_audio/Contour-SFX.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart Sound.mp4
```

重渲后不同平台、运行时间和计算设备可能造成整文件摘要差异。修改后请同时更新预览与相关清单。
