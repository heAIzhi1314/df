#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
音频字幕识别程序
支持从音频链接生成SRT字幕文件
"""

import os
import sys
import tempfile
import logging
from pathlib import Path
from typing import Optional, List, Tuple
import argparse
import time

try:
    import yt_dlp
    import whisper
    import srt
    from pydub import AudioSegment
    import torch
    try:
        import zhconv
        ZHCONV_AVAILABLE = True
    except ImportError:
        ZHCONV_AVAILABLE = False
except ImportError as e:
    print(f"缺少必要的依赖包: {e}")
    print("请运行: pip install -r requirements.txt")
    sys.exit(1)

# 繁体转简体字典
TRADITIONAL_TO_SIMPLIFIED = {
    '這': '这', '個': '个', '們': '们', '來': '来', '時': '时', '會': '会', '說': '说',
    '對': '对', '現': '现', '開': '开', '關': '关', '過': '过', '還': '还', '沒': '没',
    '見': '见', '聽': '听', '讓': '让', '給': '给', '從': '从', '當': '当', '應': '应',
    '經': '经', '動': '动', '發': '发', '學': '学', '業': '业', '問': '问', '題': '题',
    '點': '点', '線': '线', '間': '间', '長': '长', '車': '车', '門': '门', '電': '电',
    '話': '话', '書': '书', '買': '买', '賣': '卖', '錢': '钱', '銀': '银', '頭': '头',
    '臉': '脸', '眼': '眼', '聲': '声', '風': '风', '雨': '雨', '雪': '雪', '雲': '云',
    '國': '国', '華': '华', '語': '语', '種': '种', '類': '类', '樣': '样', '處': '处',
    '裡': '里', '邊': '边', '麼': '么', '麼': '什么', '為': '为', '與': '与', '於': '于',
    '則': '则', '卻': '却', '並': '并', '況': '况', '況且': '况且', '總': '总', '終': '终',
    '結': '结', '果': '果', '導': '导', '領': '领', '帶': '带', '護': '护', '衛': '卫',
    '維': '维', '護': '护', '確': '确', '實': '实', '際': '际', '證': '证', '認': '认',
    '識': '识', '記': '记', '憶': '忆', '忘': '忘', '想': '想', '思': '思', '考': '考',
    '慮': '虑', '決': '决', '定': '定', '選': '选', '擇': '择', '準': '准', '備': '备',
    '預': '预', '計': '计', '劃': '划', '設': '设', '計': '计', '建': '建', '設': '设',
    '構': '构', '造': '造', '製': '制', '作': '作', '創': '创', '造': '造', '產': '产',
    '生': '生', '活': '活', '命': '命', '死': '死', '亡': '亡', '殺': '杀', '害': '害',
    '傷': '伤', '痛': '痛', '苦': '苦', '樂': '乐', '快': '快', '慢': '慢', '急': '急',
    '忙': '忙', '閒': '闲', '空': '空', '滿': '满', '夠': '够', '少': '少', '多': '多',
    '大': '大', '小': '小', '高': '高', '低': '低', '深': '深', '淺': '浅', '厚': '厚',
    '薄': '薄', '寬': '宽', '窄': '窄', '遠': '远', '近': '近', '新': '新', '舊': '旧',
    '老': '老', '年': '年', '輕': '轻', '重': '重', '輕': '轻', '強': '强', '弱': '弱',
    '硬': '硬', '軟': '软', '冷': '冷', '熱': '热', '溫': '温', '涼': '凉', '乾': '干',
    '濕': '湿', '淨': '净', '髒': '脏', '亮': '亮', '暗': '暗', '明': '明', '清': '清',
    '楚': '楚', '白': '白', '黑': '黑', '紅': '红', '綠': '绿', '藍': '蓝', '黃': '黄',
    '紫': '紫', '粉': '粉', '灰': '灰', '棕': '棕', '橙': '橙', '銀': '银', '金': '金',
    '鐵': '铁', '鋼': '钢', '銅': '铜', '鋁': '铝', '錫': '锡', '鉛': '铅', '鋅': '锌',
    '鎳': '镍', '鈦': '钛', '鉑': '铂', '銀': '银', '金': '金', '鑽': '钻', '石': '石',
    '玉': '玉', '珠': '珠', '寶': '宝', '貝': '贝', '殼': '壳', '骨': '骨', '肉': '肉',
    '皮': '皮', '毛': '毛', '羽': '羽', '翅': '翅', '膀': '膀', '腿': '腿', '腳': '脚',
    '手': '手', '指': '指', '甲': '甲', '牙': '牙', '齒': '齿', '舌': '舌', '嘴': '嘴',
    '鼻': '鼻', '耳': '耳', '朵': '朵', '眉': '眉', '毛': '毛', '髮': '发', '鬍': '胡',
    '鬚': '须', '頸': '颈', '脖': '脖', '子': '子', '肩': '肩', '膀': '膀', '胸': '胸',
    '背': '背', '腰': '腰', '肚': '肚', '子': '子', '臀': '臀', '部': '部', '心': '心',
    '肝': '肝', '肺': '肺', '腎': '肾', '胃': '胃', '腸': '肠', '血': '血', '氣': '气',
    '息': '息', '呼': '呼', '吸': '吸', '咳': '咳', '嗽': '嗽', '打': '打', '噴': '喷',
    '嚏': '嚏', '哭': '哭', '笑': '笑', '唱': '唱', '歌': '歌', '跳': '跳', '舞': '舞',
    '走': '走', '跑': '跑', '飛': '飞', '游': '游', '泳': '泳', '爬': '爬', '坐': '坐',
    '站': '站', '躺': '躺', '睡': '睡', '覺': '觉', '醒': '醒', '夢': '梦', '餓': '饿',
    '飽': '饱', '渴': '渴', '累': '累', '病': '病', '健': '健', '康': '康', '醫': '医',
    '藥': '药', '針': '针', '線': '线', '布': '布', '衣': '衣', '服': '服', '褲': '裤',
    '裙': '裙', '鞋': '鞋', '襪': '袜', '帽': '帽', '眼': '眼', '鏡': '镜', '錶': '表',
    '項': '项', '鍊': '链', '戒': '戒', '指': '指', '耳': '耳', '環': '环', '手': '手',
    '鐲': '镯', '包': '包', '袋': '袋', '箱': '箱', '盒': '盒', '瓶': '瓶', '杯': '杯',
    '碗': '碗', '盤': '盘', '筷': '筷', '叉': '叉', '刀': '刀', '湯': '汤', '匙': '匙',
    '桌': '桌', '椅': '椅', '床': '床', '櫃': '柜', '門': '门', '窗': '窗', '牆': '墙',
    '地': '地', '板': '板', '天': '天', '花': '花', '板': '板', '燈': '灯', '開': '开',
    '關': '关', '鎖': '锁', '鑰': '钥', '匙': '匙', '鈴': '铃', '鐘': '钟', '錶': '表',
    '時': '时', '鐘': '钟', '分': '分', '秒': '秒', '小': '小', '時': '时', '天': '天',
    '週': '周', '月': '月', '年': '年', '春': '春', '夏': '夏', '秋': '秋', '冬': '冬',
    '早': '早', '晨': '晨', '上': '上', '午': '午', '下': '下', '午': '午', '晚': '晚',
    '上': '上', '夜': '夜', '晚': '晚', '深': '深', '夜': '夜', '半': '半', '夜': '夜',
    '昨': '昨', '天': '天', '今': '今', '天': '天', '明': '明', '天': '天', '後': '后',
    '天': '天', '前': '前', '天': '天', '星': '星', '期': '期', '禮': '礼', '拜': '拜',
    '日': '日', '一': '一', '二': '二', '三': '三', '四': '四', '五': '五', '六': '六',
    '七': '七', '八': '八', '九': '九', '十': '十', '百': '百', '千': '千', '萬': '万',
    '億': '亿', '兆': '兆', '零': '零', '壹': '一', '貳': '二', '參': '三', '肆': '四',
    '伍': '五', '陸': '六', '柒': '七', '捌': '八', '玖': '九', '拾': '十', '佰': '百',
    '仟': '千', '萬': '万', '億': '亿'
}

def convert_traditional_to_simplified(text):
    """将繁体中文转换为简体中文"""
    if ZHCONV_AVAILABLE:
        # 使用zhconv库进行更准确的转换
        return zhconv.convert(text, 'zh-cn')
    else:
        # 使用内置字典进行基本转换
        result = text
        for traditional, simplified in TRADITIONAL_TO_SIMPLIFIED.items():
            result = result.replace(traditional, simplified)
        return result

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('subtitle_generator.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class AudioSubtitleGenerator:
    """音频字幕生成器"""
    
    def __init__(self, model_size: str = "base"):
        """
        初始化字幕生成器
        
        Args:
            model_size: Whisper模型大小 (tiny, base, small, medium, large)
        """
        self.model_size = model_size
        self.model = None
        self.temp_dir = tempfile.mkdtemp()
        logger.info(f"临时目录: {self.temp_dir}")
        
    def load_whisper_model(self):
        """加载Whisper模型"""
        try:
            logger.info(f"正在加载Whisper模型: {self.model_size}")
            self.model = whisper.load_model(self.model_size)
            logger.info("模型加载成功")
        except Exception as e:
            logger.error(f"模型加载失败: {e}")
            raise
    
    def download_audio(self, url: str) -> str:
        """
        下载音频文件
        
        Args:
            url: 音频链接
            
        Returns:
            下载的音频文件路径
        """
        try:
            logger.info(f"正在下载音频: {url}")
            
            # 配置yt-dlp选项
            ydl_opts = {
                'format': 'bestaudio/best',
                'outtmpl': os.path.join(self.temp_dir, '%(title)s.%(ext)s'),
                'extractaudio': True,
                'audioformat': 'wav',
                'audioquality': '192K',
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # 获取视频信息
                info = ydl.extract_info(url, download=False)
                title = info.get('title', 'audio')
                
                # 下载音频
                ydl.download([url])
                
                # 查找下载的文件
                for file in os.listdir(self.temp_dir):
                    if file.startswith(title.replace('/', '_')[:50]):
                        audio_path = os.path.join(self.temp_dir, file)
                        logger.info(f"音频下载完成: {audio_path}")
                        return audio_path
                        
            raise FileNotFoundError("未找到下载的音频文件")
            
        except Exception as e:
            logger.error(f"音频下载失败: {e}")
            raise
    
    def convert_to_wav(self, audio_path: str) -> str:
        """
        转换音频为WAV格式
        
        Args:
            audio_path: 原始音频文件路径
            
        Returns:
            转换后的WAV文件路径
        """
        try:
            logger.info("正在转换音频格式为WAV")
            
            # 加载音频文件
            audio = AudioSegment.from_file(audio_path)
            
            # 转换为WAV格式
            wav_path = os.path.join(self.temp_dir, "audio.wav")
            audio.export(wav_path, format="wav")
            
            logger.info(f"音频转换完成: {wav_path}")
            return wav_path
            
        except Exception as e:
            logger.error(f"音频转换失败: {e}")
            raise
    
    def transcribe_audio(self, audio_path: str, language: str = "zh") -> dict:
        """
        转录音频为文本
        
        Args:
            audio_path: 音频文件路径
            language: 语言代码 (zh, en, etc.)
            
        Returns:
            转录结果字典
        """
        try:
            if self.model is None:
                self.load_whisper_model()
            
            logger.info("正在进行语音识别...")
            
            # 使用Whisper进行转录
            result = self.model.transcribe(
                audio_path,
                language=language,
                verbose=True
            )
            
            logger.info("语音识别完成")
            return result
            
        except Exception as e:
            logger.error(f"语音识别失败: {e}")
            raise
    
    def generate_srt(self, transcription: dict, output_path: str, convert_to_simplified: bool = True) -> str:
        """
        生成SRT字幕文件

        Args:
            transcription: 转录结果
            output_path: 输出文件路径
            convert_to_simplified: 是否将繁体转换为简体

        Returns:
            生成的SRT文件路径
        """
        try:
            logger.info("正在生成SRT字幕文件")
            
            # 创建字幕条目
            subtitles = []
            for i, segment in enumerate(transcription['segments']):
                start_time = segment['start']
                end_time = segment['end']
                text = segment['text'].strip()
                
                # 将繁体中文转换为简体中文（如果启用）
                if convert_to_simplified:
                    text = convert_traditional_to_simplified(text)
                
                # 创建SRT字幕条目
                subtitle = srt.Subtitle(
                    index=i + 1,
                    start=srt.timedelta(seconds=start_time),
                    end=srt.timedelta(seconds=end_time),
                    content=text
                )
                subtitles.append(subtitle)
            
            # 生成SRT内容
            srt_content = srt.compose(subtitles)
            
            # 写入文件
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(srt_content)
            
            logger.info(f"SRT字幕文件生成完成: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"SRT文件生成失败: {e}")
            raise
    
    def process_audio_url(self, url: str, output_path: str, language: str = "zh", convert_to_simplified: bool = True) -> str:
        """
        处理音频链接，生成字幕文件

        Args:
            url: 音频链接
            output_path: 输出SRT文件路径
            language: 语言代码
            convert_to_simplified: 是否将繁体转换为简体

        Returns:
            生成的SRT文件路径
        """
        try:
            # 下载音频
            audio_path = self.download_audio(url)
            
            # 转换为WAV格式
            wav_path = self.convert_to_wav(audio_path)
            
            # 进行语音识别
            transcription = self.transcribe_audio(wav_path, language)
            
            # 生成SRT文件
            srt_path = self.generate_srt(transcription, output_path, convert_to_simplified)
            
            return srt_path
            
        except Exception as e:
            logger.error(f"处理失败: {e}")
            raise
        finally:
            # 清理临时文件
            self.cleanup()
    
    def cleanup(self):
        """清理临时文件"""
        try:
            import shutil
            if os.path.exists(self.temp_dir):
                shutil.rmtree(self.temp_dir)
                logger.info("临时文件清理完成")
        except Exception as e:
            logger.warning(f"临时文件清理失败: {e}")

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='音频字幕识别程序')
    parser.add_argument('url', help='音频链接')
    parser.add_argument('-o', '--output', default='subtitle.srt', help='输出SRT文件路径')
    parser.add_argument('-l', '--language', default='zh', help='语言代码 (zh, en, etc.)')
    parser.add_argument('-m', '--model', default='base', 
                       choices=['tiny', 'base', 'small', 'medium', 'large'],
                       help='Whisper模型大小')
    parser.add_argument('--no-convert', action='store_true',
                       help='不将繁体中文转换为简体中文')
    
    args = parser.parse_args()
    
    try:
        # 创建字幕生成器
        generator = AudioSubtitleGenerator(model_size=args.model)
        
        # 处理音频链接
        print(f"正在处理音频链接: {args.url}")
        convert_to_simplified = not args.no_convert
        srt_path = generator.process_audio_url(args.url, args.output, args.language, convert_to_simplified)
        
        print(f"\n字幕文件生成成功: {srt_path}")
        print(f"日志文件: subtitle_generator.log")
        
    except KeyboardInterrupt:
        print("\n用户中断操作")
        sys.exit(1)
    except Exception as e:
        print(f"\n错误: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()