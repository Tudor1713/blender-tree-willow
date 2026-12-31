# 垂柳 · Weeping Willow

[下载完整工程](https://github.com/Tudor1713/blender-tree-willow/releases/latest) · [直接查看脚本](scripts) · [场景规格](#场景规格) · [复现方法](#复现方法)

五根主干从基部散开，主枝先向外拱起，再让约 1,400 条细枝垂向地面。210,534 片狭长柳叶沿枝条排列。低角度阳光穿过树冠时，枝条的疏密会在地面投下层次不同的阴影。

<p align="center"><img src="renders/tree_hero.png" width="610" alt="垂柳全景，低角度阳光穿过树冠，地面有草丛与薄雾"></p>

**树高 6.0 m　·　冠幅 9.0 m　·　Blender 5.2　·　Cycles**

![从树冠下仰望垂柳的枝叶](renders/tree_canopy.png)

从里向外看，叶片会随着枝条转向。外缘垂下的长枝之间还留有透光的间隙。在 Blender 里切到 Cam_Trunk，沿着主干向上看，可以辨认支撑外圈垂枝的骨架。

## 打开场景

下载发行页的 ZIP，解压后打开 [`model/willow_tree.blend`](model/willow_tree.blend)。材质、灯光和三个相机都已放进场景，主视角为 `Cam_Hero`。如果只想看成图，可直接浏览 [renders](renders)。从 Git 克隆时需要 Git LFS，发行页的工程包已包含完整模型。

树木系列　[阔叶树](https://github.com/Tudor1713/blender-tree-broadleaf) · [欧洲赤松](https://github.com/Tudor1713/blender-tree-pine) · **垂柳**

## 场景规格

| 项目 | 数值 |
| --- | --- |
| 树高 | 6.0 m |
| 冠幅 | 9.0 m |
| 网格对象 | 6 个 |
| 场景总顶点数 | 6,154,711 |
| `Forest_Floor` | 90,601 |
| `Grass` | 3,434,394 |
| `Litter` | 84,000 |
| `MistVolume` | 8 |
| `Willow_Bark` | 440,368 |
| `Willow_Leaves` | 2,105,340 |

## 复现方法

需要 **Blender 5.2 或更新版本**（在 [blender.org](https://www.blender.org/download/) 下载）。
无需任何 Python 第三方库，脚本只用 `bpy` 与 `mathutils`。

```bash
# 生成场景并写出 .blend
blender --background --factory-startup \
        --python scripts/build_willow.py -- \
        --rw 2000 --rh 2500 --spp 256 --cam hero --out ./out

# 从已有 .blend 批量出图（hero / trunk / canopy 三个机位）
blender --background out/willow_tree.blend \
        --python scripts/render_all.py -- --out ./renders --rw 2000 --rh 2500 --spp 256
```

### 选择渲染设备

默认使用 `AUTO` 探测可用的 Cycles 后端，找不到受支持的显卡时回退到 CPU。可以在脚本参数末尾添加 `--device CPU` 强制使用处理器，或指定 `HIP`、`OPTIX`、`CUDA`、`METAL`、`ONEAPI`。手动指定的设备不可用时，脚本会列出回退方法。

首次试光可把采样数降到 8，用较小尺寸检查构图。以下命令直接使用已有场景。

```bash
blender -b model/willow_tree.blend -P scripts/render_all.py -- --cam hero --rw 480 --rh 600 --spp 8 --device CPU --out ./preview
```

### 常用参数

| 参数 | 含义 | 默认 |
| --- | --- | --- |
| `--seed` | 随机种子，決定整棵树的形态 | 各树不同 |
| `--rw` / `--rh` | 渲染分辨率 | 2000 / 2500 |
| `--spp` | 采样数 | 256 |
| `--cam` | `hero` / `trunk` / `canopy` | `hero` |
| `--nomist` | 关闭体积雾 | 关闭雾时加上 |
| `--norender` | 只建模存盘，不渲染 | — |

## 实现要点

### 结构

5 根倾斜主干自共享根盘分出，主枝先拱起再翻转下垂，1,400 余条垂枝自次级枝与主枝
外段垂挂而下，形成连续"流苏"。另有 10 根内层骨架枝用于填实冠心。

### 叶片

狭长披针形，宽长比 0.165–0.22，最宽处在叶长 28% 处，带中脉隆起、5 对侧脉、
轻微扭转。共 210,534 片，每片 20 顶点。

> 踩坑记录：垂枝路径必须按每米 30 点采样。若路径分辨率低于叶距，一根 2 m 垂枝
> 物理上只能挂 9 片叶——密度瓶颈从来不在叶子数，而在枝条采样率。

### 冠顶

主枝抬升角压到 34°、上限高度 7.7 m，垂枝起点提前到主枝 15% 处，
避免拱出的褐色主枝裸露在叶幕之上。

## 渲染

- 引擎：Cycles，AgX 色彩变换 + Punchy 观感
- 光照：低角度暖色太阳（逆光，制造叶缘透光）、冷色天空补光、地面反弹光、有界体积雾
- 设备选择由 [cycles_device.py](scripts/cycles_device.py) 统一处理，生成场景和批量出图使用相同规则。

## 许可

MIT，见 [LICENSE](LICENSE)。
`model/*.blend` 使用 [Git LFS](https://git-lfs.github.com/) 存储——Blender 场景文件
通常超过 GitHub 单文件 100 MB 硬上限。克隆前请确保已安装 Git LFS：

```bash
git lfs install
git clone https://github.com/Tudor1713/blender-tree-willow.git
```

## 致谢

本项目使用 [Blender](https://www.blender.org/)（GPL）创作，场景文件按 MIT 授权发布。
