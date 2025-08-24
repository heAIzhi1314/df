#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
音频字幕识别Web应用
基于Streamlit的用户界面
"""

import streamlit as st
import os
import tempfile
import logging
from pathlib import Path
import time
from audio_subtitle_generator import AudioSubtitleGenerator

# 配置页面
st.set_page_config(
    page_title="音频字幕识别器",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式
st.markdown("""
<style>
.main-header {
    font-size: 2.5rem;
    color: #1f77b4;
    text-align: center;
    margin-bottom: 2rem;
}
.feature-box {
    background-color: #f0f2f6;
    padding: 1rem;
    border-radius: 10px;
    margin: 1rem 0;
}
.success-box {
    background-color: #d4edda;
    border: 1px solid #c3e6cb;
    color: #155724;
    padding: 1rem;
    border-radius: 5px;
    margin: 1rem 0;
}
.error-box {
    background-color: #f8d7da;
    border: 1px solid #f5c6cb;
    color: #721c24;
    padding: 1rem;
    border-radius: 5px;
    margin: 1rem 0;
}
</style>
""", unsafe_allow_html=True)

def main():
    """主应用函数"""
    
    # 标题
    st.markdown('<h1 class="main-header">🎵 音频字幕识别器</h1>', unsafe_allow_html=True)
    
    # 侧边栏配置
    with st.sidebar:
        st.header("⚙️ 配置选项")
        
        # 模型选择
        model_size = st.selectbox(
            "选择Whisper模型",
            options=["tiny", "base", "small", "medium", "large"],
            index=1,
            help="模型越大，识别精度越高，但处理时间越长"
        )
        
        # 语言选择
        language_options = {
            "中文": "zh",
            "英文": "en",
            "日文": "ja",
            "韩文": "ko",
            "法文": "fr",
            "德文": "de",
            "西班牙文": "es",
            "自动检测": None
        }
        
        selected_language = st.selectbox(
            "选择音频语言",
            options=list(language_options.keys()),
            index=0
        )
        
        language_code = language_options[selected_language]
        
        # 繁体转简体选项
        convert_to_simplified = st.checkbox(
            "繁体转简体",
            value=True,
            help="自动将识别出的繁体中文转换为简体中文"
        )
        
        st.markdown("---")
        
        # 功能说明
        st.markdown("""
        ### 📋 功能特点
        - 🌐 支持多种音频链接
        - 🎯 高精度语音识别
        - 📝 自动生成SRT字幕
        - 🌍 多语言支持
        - 💾 一键下载结果
        """)
    
    # 主界面
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<div class="feature-box">', unsafe_allow_html=True)
        st.subheader("🔗 输入音频链接")
        
        # 音频链接输入
        audio_url = st.text_input(
            "请输入音频链接",
            placeholder="例如: https://www.youtube.com/watch?v=...",
            help="支持YouTube、Bilibili等主流平台的音频链接"
        )
        
        # 输出文件名
        output_filename = st.text_input(
            "输出文件名",
            value="subtitle.srt",
            help="生成的SRT字幕文件名"
        )
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="feature-box">', unsafe_allow_html=True)
        st.subheader("📊 处理状态")
        
        # 状态显示区域
        status_placeholder = st.empty()
        progress_placeholder = st.empty()
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # 处理按钮
    col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
    
    with col_btn2:
        process_button = st.button(
            "🚀 开始处理",
            type="primary",
            use_container_width=True,
            disabled=not audio_url
        )
    
    # 处理逻辑
    if process_button and audio_url:
        try:
            # 初始化生成器
            with status_placeholder.container():
                st.info("🔄 正在初始化...")
            
            generator = AudioSubtitleGenerator(model_size=model_size)
            
            # 创建进度条
            progress_bar = progress_placeholder.progress(0)
            
            # 步骤1: 下载音频
            with status_placeholder.container():
                st.info("📥 正在下载音频...")
            progress_bar.progress(20)
            
            audio_path = generator.download_audio(audio_url)
            
            # 步骤2: 转换格式
            with status_placeholder.container():
                st.info("🔄 正在转换音频格式...")
            progress_bar.progress(40)
            
            wav_path = generator.convert_to_wav(audio_path)
            
            # 步骤3: 语音识别
            with status_placeholder.container():
                st.info("🎤 正在进行语音识别...")
            progress_bar.progress(60)
            
            transcription = generator.transcribe_audio(wav_path, language_code)
            
            # 步骤4: 生成字幕
            with status_placeholder.container():
                st.info("📝 正在生成SRT字幕...")
            progress_bar.progress(80)
            
            # 创建临时输出文件
            temp_output = os.path.join(tempfile.gettempdir(), output_filename)
            srt_path = generator.generate_srt(transcription, temp_output, convert_to_simplified)
            
            progress_bar.progress(100)
            
            # 显示成功信息
            with status_placeholder.container():
                st.success("✅ 处理完成！")
            
            # 显示结果
            st.markdown("---")
            st.subheader("📋 处理结果")
            
            # 读取生成的SRT文件
            with open(srt_path, 'r', encoding='utf-8') as f:
                srt_content = f.read()
            
            # 显示字幕预览
            col_preview, col_download = st.columns([2, 1])
            
            with col_preview:
                st.text_area(
                    "字幕预览",
                    value=srt_content,
                    height=300,
                    help="生成的SRT字幕内容预览"
                )
            
            with col_download:
                st.markdown("### 📥 下载文件")
                
                # 下载按钮
                st.download_button(
                    label="下载SRT文件",
                    data=srt_content,
                    file_name=output_filename,
                    mime="text/plain",
                    use_container_width=True
                )
                
                # 统计信息
                st.markdown("### 📊 统计信息")
                segments_count = len(transcription.get('segments', []))
                total_duration = transcription.get('segments', [{}])[-1].get('end', 0) if segments_count > 0 else 0
                
                st.metric("字幕条数", segments_count)
                st.metric("总时长", f"{total_duration:.1f}秒")
                st.metric("模型", model_size.upper())
            
            # 清理临时文件
            generator.cleanup()
            
        except Exception as e:
            with status_placeholder.container():
                st.error(f"❌ 处理失败: {str(e)}")
            
            progress_placeholder.empty()
            
            # 显示错误详情
            with st.expander("查看错误详情"):
                st.code(str(e))
    
    # 使用说明
    st.markdown("---")
    st.subheader("📖 使用说明")
    
    col_help1, col_help2 = st.columns(2)
    
    with col_help1:
        st.markdown("""
        ### 🎯 支持的链接类型
        - YouTube视频链接
        - Bilibili视频链接
        - 直接音频文件链接
        - 其他主流平台链接
        
        ### 🔧 模型选择建议
        - **tiny**: 最快，适合快速测试
        - **base**: 平衡速度和精度
        - **small**: 更好的精度
        - **medium**: 高精度识别
        - **large**: 最高精度，处理较慢
        """)
    
    with col_help2:
        st.markdown("""
        ### 📝 输出格式
        生成的SRT文件包含:
        - 时间戳信息
        - 分段文本内容
        - 标准SRT格式
        
        ### ⚠️ 注意事项
        - 首次使用会下载模型文件
        - 处理时间取决于音频长度和模型大小
        - 建议使用稳定的网络连接
        - 支持的音频语言取决于Whisper模型
        """)
    
    # 页脚
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: #666;'>" +
        "🎵 音频字幕识别器 | 基于Whisper AI技术" +
        "</div>",
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()