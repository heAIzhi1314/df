#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试示例脚本
用于验证音频字幕识别程序是否正常工作
"""

import os
import sys
import tempfile
from audio_subtitle_generator import AudioSubtitleGenerator

def test_basic_functionality():
    """测试基本功能"""
    print("🧪 开始基本功能测试...")
    
    try:
        # 创建生成器实例
        print("📝 创建AudioSubtitleGenerator实例...")
        generator = AudioSubtitleGenerator(model_size="tiny")
        print("✅ 实例创建成功")
        
        # 测试模型加载
        print("🔄 测试Whisper模型加载...")
        generator.load_whisper_model()
        print("✅ 模型加载成功")
        
        print("🎉 基本功能测试通过！")
        return True
        
    except Exception as e:
        print(f"❌ 基本功能测试失败: {e}")
        return False
    finally:
        # 清理
        if 'generator' in locals():
            generator.cleanup()

def test_dependencies():
    """测试依赖包"""
    print("🔍 检查依赖包...")
    
    dependencies = {
        'yt_dlp': 'yt-dlp',
        'whisper': 'openai-whisper', 
        'srt': 'srt',
        'pydub': 'pydub',
        'torch': 'torch',
        'streamlit': 'streamlit'
    }
    
    missing = []
    
    for module, package in dependencies.items():
        try:
            __import__(module)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - 未安装")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  缺少 {len(missing)} 个依赖包")
        print("请运行: pip install -r requirements.txt")
        return False
    else:
        print("\n🎉 所有依赖包检查通过！")
        return True

def test_with_sample_url():
    """使用示例URL测试完整流程"""
    print("\n🎬 完整流程测试...")
    print("⚠️  注意: 这将下载真实音频文件进行测试")
    
    # 询问用户是否继续
    response = input("是否继续完整测试？这需要网络连接 (y/n): ")
    if response.lower() != 'y':
        print("⏭️  跳过完整流程测试")
        return True
    
    try:
        # 使用一个短的测试音频
        test_url = input("请输入测试音频链接 (或按回车跳过): ")
        if not test_url.strip():
            print("⏭️  跳过完整流程测试")
            return True
        
        print(f"🔗 测试链接: {test_url}")
        
        # 创建生成器
        generator = AudioSubtitleGenerator(model_size="tiny")
        
        # 创建临时输出文件
        temp_output = os.path.join(tempfile.gettempdir(), "test_subtitle.srt")
        
        # 处理音频
        print("🚀 开始处理...")
        result_path = generator.process_audio_url(test_url, temp_output, "zh")
        
        # 检查结果
        if os.path.exists(result_path):
            with open(result_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            print(f"✅ 字幕文件生成成功: {result_path}")
            print(f"📄 文件大小: {len(content)} 字符")
            
            # 显示前几行内容
            lines = content.split('\n')[:10]
            print("\n📋 字幕预览:")
            print("=" * 40)
            for line in lines:
                print(line)
            if len(content.split('\n')) > 10:
                print("...")
            print("=" * 40)
            
            # 清理测试文件
            os.remove(result_path)
            print("🧹 测试文件已清理")
            
            return True
        else:
            print("❌ 字幕文件未生成")
            return False
            
    except Exception as e:
        print(f"❌ 完整流程测试失败: {e}")
        return False
    finally:
        if 'generator' in locals():
            generator.cleanup()

def main():
    """主测试函数"""
    print("🎵 音频字幕识别器 - 测试脚本")
    print("=" * 50)
    
    # 测试依赖
    deps_ok = test_dependencies()
    
    if not deps_ok:
        print("\n❌ 依赖检查失败，请先安装依赖包")
        return
    
    print("\n" + "=" * 50)
    
    # 测试基本功能
    basic_ok = test_basic_functionality()
    
    if not basic_ok:
        print("\n❌ 基本功能测试失败")
        return
    
    print("\n" + "=" * 50)
    
    # 完整流程测试
    full_ok = test_with_sample_url()
    
    print("\n" + "=" * 50)
    print("📊 测试结果汇总:")
    print(f"   依赖检查: {'✅ 通过' if deps_ok else '❌ 失败'}")
    print(f"   基本功能: {'✅ 通过' if basic_ok else '❌ 失败'}")
    print(f"   完整流程: {'✅ 通过' if full_ok else '❌ 失败'}")
    
    if deps_ok and basic_ok:
        print("\n🎉 程序已准备就绪！")
        print("\n🚀 启动方式:")
        print("   Web界面: python run_web.py")
        print("   命令行: python audio_subtitle_generator.py <音频链接>")
    else:
        print("\n⚠️  程序可能无法正常工作，请检查错误信息")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 测试已中断")
    except Exception as e:
        print(f"\n\n❌ 测试过程中发生错误: {e}")
    
    input("\n按回车键退出...")