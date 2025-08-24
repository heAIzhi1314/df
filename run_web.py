#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
启动Web应用的便捷脚本
"""

import subprocess
import sys
import os

def check_dependencies():
    """检查依赖包是否安装"""
    required_packages = [
        'streamlit',
        'yt_dlp', 
        'whisper',
        'srt',
        'pydub',
        'torch'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ 缺少以下依赖包:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n请运行以下命令安装依赖:")
        print("pip install -r requirements.txt")
        return False
    
    return True

def main():
    """主函数"""
    print("🎵 音频字幕识别器 - Web版本")
    print("=" * 40)
    
    # 检查依赖
    print("🔍 检查依赖包...")
    if not check_dependencies():
        sys.exit(1)
    
    print("✅ 依赖检查通过")
    
    # 启动Streamlit应用
    print("🚀 启动Web应用...")
    print("\n📱 应用将在浏览器中自动打开")
    print("🌐 如果没有自动打开，请访问: http://localhost:8501")
    print("⏹️  按 Ctrl+C 停止应用")
    print("=" * 40)
    
    try:
        # 运行Streamlit应用
        subprocess.run([
            sys.executable, 
            "-m", 
            "streamlit", 
            "run", 
            "web_app.py",
            "--server.address", "localhost",
            "--server.port", "8501",
            "--browser.gatherUsageStats", "false"
        ])
    except KeyboardInterrupt:
        print("\n👋 应用已停止")
    except Exception as e:
        print(f"\n❌ 启动失败: {e}")
        print("\n💡 请尝试手动运行:")
        print("streamlit run web_app.py")

if __name__ == "__main__":
    main()