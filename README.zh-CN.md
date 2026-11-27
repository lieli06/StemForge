# StemForge

**本地优先的 AI 音频工作站｜个人改进分支**

[English](README.md) · [简体中文](README.zh-CN.md) · [使用指南](docs/INSTRUCTIONS.md)

StemForge 将多种 AI 音频工作流整合到一个本地 Web 应用中：音轨分离、MIDI 提取、音频增强、AI 音频生成、歌曲创作、多轨混音与格式导出。

本仓库是基于 [tsondo/StemForge](https://github.com/tsondo/StemForge) 建立的**个人改进分支（personal improvement fork）**。它保留上游项目的主体结构，并维护一组面向本地使用体验的增强。

> **来源说明：** StemForge 原项目由 Todd Green（`tsondo/StemForge`）开发。本仓库由个人独立维护，不是上游项目本身，也不是上游官方发行版。

## 功能概览

| 模块 | 功能 |
|---|---|
| **Separate** | 使用 Demucs、BS-Roformer 等模型进行人声、鼓、贝斯、其他乐器及扩展音轨分离 |
| **Enhance** | 人声清理与音高修正；具体能力取决于模型和依赖 |
| **MIDI** | 乐器与人声 MIDI 提取、钢琴卷帘预览、MIDI 渲染与导出 |
| **Synth** | 文本、音频或 MIDI 条件控制的音频生成，以及 SFX Stem Builder |
| **Compose** | AceStep 歌曲生成与 RVC 人声转换 |
| **Mix** | 混合分离音轨、MIDI 渲染音频和生成音频 |
| **Export** | 将支持的结果导出为常见音频格式 |

各模块的详细操作请查看[使用指南](docs/INSTRUCTIONS.md)。功能是否可用还取决于依赖安装、模型访问权限、显存以及可选后端是否启动。

## 本分支维护的改进

以下改动属于本分支的本地工作流增强，并已在维护者的本地环境中测试：

- **六轨 BS-Roformer 兼容性：** 将六轨模型指向可用的 `enerjazzer/BS-ROFO-SW-Fixed` 模型来源，并使用与该 checkpoint 兼容的 Vendor BS-Roformer 实现。
- **更易读的分离文件名：** 从输出文件名中移除 StemForge 内部上传 ID；遇到同名结果时自动添加序号，避免覆盖旧文件。
- **MIDI 输出目录：** 允许在 `utils/paths.py` 中配置 MIDI 输出位置，使 MIDI 文件可以保存到临时输出工作区之外。
- **临时输出清理：** 启动时清理应用临时输出目录；正常关闭时等待已跟踪的后台任务结束后再清理。模型缓存和指定的外部数据目录会被保留。
- **依赖可复现性：** 使用 `uv.lock` 记录经过测试的依赖解析结果。

这些改进针对维护者的本地工作流，不代表所有模型和操作系统都已经经过独立验证。

## 快速开始

### 1. 安装系统依赖

Ubuntu / WSL2：

```bash
sudo apt update
sudo apt install -y ffmpeg libavcodec-dev libavformat-dev \\
  libfluidsynth3 libfluidsynth-dev fluid-soundfont-gm
```

安装 [`uv`](https://docs.astral.sh/uv/)。

使用 NVIDIA GPU 加速需要兼容的 NVIDIA 驱动。CPU 模式可能可以运行，但速度会明显更慢。GPU 与 PyTorch 的具体要求请参考上游 README 及对应平台文档。

### 2. 克隆本分支

```bash
git clone --recursive https://github.com/lieli06/StemForge.git
cd StemForge
```

如果之前没有初始化子模块：

```bash
git submodule update --init --recursive
```

### 3. 安装 Python 依赖

```bash
uv sync
```

首次安装需要下载 Python 包，PyTorch 和音频机器学习依赖可能占用较多时间与磁盘空间。

### 4. 启动

标准启动：

```bash
uv run python run.py
```

如果暂时不需要 AceStep 后端：

```bash
uv run python run.py --no-acestep
```

浏览器打开 <http://localhost:8765>。

## 数据保存与自动清理说明

本分支增加了应用临时输出工作区的自动清理机制：

- 启动时清理配置的 StemForge 临时输出工作区。
- 正常关闭时，先等待已跟踪的后台任务，再清理该工作区。
- 如果后台任务超过等待时限仍未结束，则跳过本次关闭清理，避免任务仍在写文件时删除数据。
- 模型缓存及明确保护的外部目录会保留。

**不要只把需要长期保存的文件留在临时输出目录中。** 关闭 StemForge 前，请先下载或复制重要音频结果到其他目录。MIDI 输出位置可以通过 `utils/paths.py` 配置到外部目录。

## 文档

- [使用指南](docs/INSTRUCTIONS.md)：各功能模块的详细操作说明。
- [英文 README](README.md)：项目英文介绍。
- [本分支改动说明](docs/LOCAL_ENHANCEMENTS.md)：改进内容及设计原因。
- [上游项目](https://github.com/tsondo/StemForge)：原始项目与上游历史。
- [致谢](ACKNOWLEDGMENTS.md) 与 [第三方声明](THIRD-PARTY-NOTICES.md)：上游及第三方项目归属信息。

## 项目来源与许可证

本仓库 Fork 自 [tsondo/StemForge](https://github.com/tsondo/StemForge)。请保留上游来源、版权声明、许可证文件、第三方声明以及子模块引用。

当前仓库中的 `LICENSE` 文件包含 **Apache License 2.0**。该许可证适用于其覆盖的项目代码，但**不会自动授予所有第三方模型权重、数据集、声音模型或生成素材的使用权**。下载、再分发或商业使用相关模型与素材前，应单独核对其许可条款。尤其是本分支使用的六轨 BS-Roformer checkpoint，目前尚未在本仓库中确认其许可证。

本 README 仅用于说明本分支，不构成法律意见。

## 维护者

由 [@lieli06](https://github.com/lieli06) 维护。
