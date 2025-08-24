@echo off
chcp 65001 >nul
echo.
echo ========================================
echo 🎵 音频字幕识别器 - 安装和启动脚本
echo ========================================
echo.

:: 检查Python是否安装
echo 🔍 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 未找到Python，请先安装Python 3.8+
    echo 📥 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python环境检查通过
echo.

:: 升级pip
echo 🔄 升级pip...
python -m pip install --upgrade pip
echo.

:: 安装依赖
echo 📦 安装依赖包...
echo 这可能需要几分钟时间，请耐心等待...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ 依赖安装失败，请检查网络连接
    pause
    exit /b 1
)

echo ✅ 依赖安装完成
echo.

:: 检查FFmpeg
echo 🔍 检查FFmpeg...
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  未找到FFmpeg，音频处理可能会失败
    echo 💡 请下载并安装FFmpeg: https://ffmpeg.org/download.html
    echo 📝 安装后请将FFmpeg添加到系统PATH中
    echo.
    echo 是否继续启动应用？ (y/n)
    set /p continue="请输入选择: "
    if /i not "%continue%"=="y" (
        echo 👋 已取消启动
        pause
        exit /b 0
    )
) else (
    echo ✅ FFmpeg检查通过
)
echo.

:: 启动应用
echo 🚀 启动Web应用...
echo 📱 应用将在浏览器中自动打开
echo 🌐 如果没有自动打开，请访问: http://localhost:8501
echo ⏹️  按 Ctrl+C 停止应用
echo ========================================
echo.

python run_web.py

echo.
echo 👋 应用已停止
pause