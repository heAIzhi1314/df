# 🎵 音频字幕识别器

一个基于AI的音频字幕识别程序，支持从音频链接自动生成SRT字幕文件。

## ✨ 功能特点

- 🌐 **多平台支持**: 支持YouTube、Bilibili等主流平台的音频链接
- 🎯 **高精度识别**: 基于OpenAI Whisper模型，识别准确率高
- 📝 **自动生成字幕**: 自动生成标准SRT格式字幕文件
- 🌍 **多语言支持**: 支持中文、英文、日文、韩文等多种语言
- 🖥️ **双界面模式**: 提供命令行和Web界面两种使用方式
- 💾 **一键下载**: Web界面支持直接下载生成的字幕文件

## 🚀 快速开始

### 环境要求

- Python 3.8+
- Windows/macOS/Linux
- 稳定的网络连接

### 安装步骤

1. **克隆或下载项目文件**
   ```bash
   # 确保所有文件都在同一目录下
   ```

2. **安装依赖包**
   ```bash
   pip install -r requirements.txt
   ```

3. **安装FFmpeg** (音频处理必需)
   - Windows: 下载FFmpeg并添加到PATH
   - macOS: `brew install ffmpeg`
   - Linux: `sudo apt install ffmpeg`

## 📖 使用方法

### 方式一: Web界面 (推荐)

1. **启动Web应用**
   ```bash
   python run_web.py
   ```
   或者
   ```bash
   streamlit run web_app.py
   ```

2. **在浏览器中使用**
   - 应用会自动在浏览器中打开 (http://localhost:8501)
   - 输入音频链接
   - 选择语言和模型
   - 点击"开始处理"
   - 等待处理完成后下载SRT文件

### 方式二: 命令行界面

```bash
# 基本用法
python audio_subtitle_generator.py "https://www.youtube.com/watch?v=VIDEO_ID"

# 指定输出文件和语言
python audio_subtitle_generator.py "https://www.youtube.com/watch?v=VIDEO_ID" -o "my_subtitle.srt" -l "zh"

# 使用更大的模型提高精度
python audio_subtitle_generator.py "https://www.youtube.com/watch?v=VIDEO_ID" -m "large"
```

#### 命令行参数说明

- `url`: 音频链接 (必需)
- `-o, --output`: 输出SRT文件路径 (默认: subtitle.srt)
- `-l, --language`: 语言代码 (默认: zh)
- `-m, --model`: Whisper模型大小 (默认: base)

## 🔧 配置选项

### Whisper模型选择

| 模型 | 大小 | 速度 | 精度 | 推荐用途 |
|------|------|------|------|----------|
| tiny | ~39MB | 最快 | 较低 | 快速测试 |
| base | ~74MB | 快 | 良好 | 日常使用 |
| small | ~244MB | 中等 | 较好 | 平衡选择 |
| medium | ~769MB | 慢 | 很好 | 高质量需求 |
| large | ~1550MB | 最慢 | 最好 | 专业用途 |

### 支持的语言

- `zh`: 中文
- `en`: 英文
- `ja`: 日文
- `ko`: 韩文
- `fr`: 法文
- `de`: 德文
- `es`: 西班牙文
- 更多语言请参考Whisper文档

## 📁 项目结构

```
音频字幕识别器/
├── audio_subtitle_generator.py  # 核心处理模块
├── web_app.py                   # Web界面应用
├── run_web.py                   # Web应用启动脚本
├── requirements.txt             # 依赖包列表
├── README.md                    # 项目说明文档
└── subtitle_generator.log       # 运行日志文件
```

## 🔍 使用示例

### 示例1: 处理YouTube视频

```bash
# 命令行方式
python audio_subtitle_generator.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -o "rick_roll.srt" -l "en"
```

### 示例2: 处理中文音频

```bash
# 使用更大的模型处理中文
python audio_subtitle_generator.py "https://example.com/chinese_audio.mp3" -m "medium" -l "zh"
```

### 示例3: Web界面处理

1. 运行 `python run_web.py`
2. 在浏览器中打开应用
3. 输入链接: `https://www.bilibili.com/video/BV1xx411c7mu`
4. 选择语言: 中文
5. 选择模型: base
6. 点击"开始处理"
7. 下载生成的SRT文件

## ⚠️ 注意事项

1. **首次使用**: 首次运行时会自动下载Whisper模型文件，请耐心等待
2. **网络要求**: 需要稳定的网络连接来下载音频和模型
3. **处理时间**: 处理时间取决于音频长度和选择的模型大小
4. **存储空间**: 大模型需要更多存储空间，请确保有足够的磁盘空间
5. **版权声明**: 请确保您有权处理所使用的音频内容

## 🐛 常见问题

### Q: 安装依赖时出现错误
A: 请确保Python版本为3.8+，并尝试升级pip: `pip install --upgrade pip`

### Q: FFmpeg相关错误
A: 请确保已正确安装FFmpeg并添加到系统PATH中

### Q: 模型下载失败
A: 请检查网络连接，或尝试使用VPN。模型文件较大，需要稳定的网络

### Q: 识别精度不高
A: 尝试使用更大的模型(如medium或large)，或确保音频质量良好

### Q: Web界面无法访问
A: 请检查防火墙设置，确保8501端口未被占用

## 📝 更新日志

### v1.0.0
- ✅ 基础音频下载和转录功能
- ✅ SRT字幕文件生成
- ✅ 命令行界面
- ✅ Web界面
- ✅ 多语言支持
- ✅ 多模型选择

## 🤝 贡献

欢迎提交Issue和Pull Request来改进这个项目！

## 📄 许可证

本项目仅供学习和研究使用。请遵守相关平台的使用条款和版权法律。

## 🙏 致谢

- [OpenAI Whisper](https://github.com/openai/whisper) - 强大的语音识别模型
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - 音频下载工具
- [Streamlit](https://streamlit.io/) - 快速Web应用框架
- [PyDub](https://github.com/jiaaro/pydub) - 音频处理库

---

🎵 **享受AI驱动的字幕识别体验！**