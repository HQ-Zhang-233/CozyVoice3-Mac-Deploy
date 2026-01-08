# CozyVoice3 Mac 本地部署包

这是一个专门为 macOS (Apple Silicon 芯片) 优化的 CozyVoice3 部署方案。本项目对原仓库进行了精简，去除了冗余文件，并提供了针对 Mac 环境的依赖配置和启动脚本。

## 功能特点

- **开箱即用**：配置文件已针对 Mac 优化，去除 Linux/CUDA 依赖。
- **一键下载**：提供脚本自动从 HuggingFace/ModelScope 下载 `Fun-CosyVoice3-0.5B` 模型。
- **API 服务**：内置 FastAPI 服务，支持文本到语音的合成接口。

## 目录结构

```
.
├── CosyVoice/            # CozyVoice 核心算法库
├── cosyvoice_service.py  # 服务逻辑封装
├── server.py             # API 服务入口
├── download_model.py     # 模型下载脚本
├── requirements.txt      # Mac 专用依赖列表
└── setup_env.sh          # (可选) 环境设置脚本
```

## 快速开始

### 1. 环境准备

建议使用 Python 3.9 或 3.10 环境。

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate
```

### 2. 安装依赖

```bash
# 安装 ffmpeg (如果尚未安装)
brew install ffmpeg

# 安装 Python 依赖
pip install -r requirements.txt
```

### 3. 下载模型

运行下载脚本，自动获取 `Fun-CosyVoice3-0.5B` 模型。

```bash
python download_model.py
```

> **注意**：模型文件较大，请确保网络通畅。模型将下载到 `pretrained_models/` 目录。

### 4. 启动服务

启动 API 服务：

```bash
python server.py
```

服务默认运行在 `http://0.0.0.0:8000`。

## API 使用说明

### 语音合成 `/clone`

- **URL**: `POST /clone`
- **参数**:
  - `text`: (String) 需要合成的文本内容。
  - `prompt_text`: (String) 参考音频的对应文本。
  - `prompt_audio`: (File) 参考音频文件 (.wav/.mp3)。
  - `stream`: (Boolean) 是否流式返回 (部分支持)。

## 常见问题

**Q: 遇到 `onnxruntime` 错误？**
A: 本项目使用 CPU 版 `onnxruntime`，请确保没有安装 `onnxruntime-gpu`。

**Q: 需要 CUDA 吗？**
A: 不需要。本项目利用 Mac 的 CPU/MPS 加速，无需 NVIDIA 显卡。

---
**致谢**: 本项目基于 FunAudioLLM 的 CozyVoice3 修改而来。
