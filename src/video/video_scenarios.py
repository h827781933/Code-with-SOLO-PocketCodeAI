# 视频生成场景模块

import os
from .video_generator import VideoGenerator
from .tts import TTS
from .video_editor import VideoEditor

class VideoScenarios:
    """
    视频生成场景模块，支持三个核心职场场景
    """
    
    def __init__(self):
        """
        初始化视频场景模块
        """
        self.video_generator = VideoGenerator()
        self.tts = TTS()
        self.video_editor = VideoEditor()
    
    def generate_code_explanation_video(self, code, output_path, duration=10):
        """
        生成代码讲解视频
        
        Args:
            code: 代码内容
            output_path: 输出视频路径
            duration: 视频时长（秒）
        
        Returns:
            生成状态
        """
        print("正在生成代码讲解视频...")
        
        # 创建临时目录
        temp_dir = os.path.join("/workspace/PocketCodeAI/data", "temp")
        os.makedirs(temp_dir, exist_ok=True)
        
        # 生成代码讲解文本
        explanation_text = f"这是一段代码讲解视频，代码内容如下：\n{code}\n\n代码的主要功能是..."
        
        # 生成语音
        audio_path = os.path.join(temp_dir, "code_explanation.wav")
        self.tts.text_to_speech(explanation_text, audio_path)
        
        # 生成视频（使用默认图片）
        default_image = os.path.join("/workspace/PocketCodeAI/data", "default.jpg")
        # 创建默认图片
        import cv2
        import numpy as np
        default_img = np.zeros((720, 1280, 3), dtype=np.uint8)
        cv2.putText(default_img, "Code Explanation", (400, 360), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.imwrite(default_image, default_img)
        
        video_path = os.path.join(temp_dir, "code_video.mp4")
        self.video_generator.generate_video(default_image, video_path, duration)
        
        # 合成视频和音频
        final_output = output_path
        self.video_editor.combine_video_audio(video_path, audio_path, final_output)
        
        print(f"代码讲解视频生成完成，保存到: {final_output}")
        return True
    
    def generate_project_report_video(self, project_summary, output_path, duration=15):
        """
        生成项目汇报视频
        
        Args:
            project_summary: 项目摘要
            output_path: 输出视频路径
            duration: 视频时长（秒）
        
        Returns:
            生成状态
        """
        print("正在生成项目汇报视频...")
        
        # 创建临时目录
        temp_dir = os.path.join("/workspace/PocketCodeAI/data", "temp")
        os.makedirs(temp_dir, exist_ok=True)
        
        # 生成项目汇报文本
        report_text = f"项目汇报：\n{project_summary}\n\n项目的主要成果包括..."
        
        # 生成语音
        audio_path = os.path.join(temp_dir, "project_report.wav")
        self.tts.text_to_speech(report_text, audio_path)
        
        # 生成视频（使用默认图片）
        default_image = os.path.join("/workspace/PocketCodeAI/data", "default.jpg")
        video_path = os.path.join(temp_dir, "project_video.mp4")
        self.video_generator.generate_video(default_image, video_path, duration)
        
        # 合成视频和音频
        final_output = output_path
        self.video_editor.combine_video_audio(video_path, audio_path, final_output)
        
        print(f"项目汇报视频生成完成，保存到: {final_output}")
        return True
    
    def generate_technical_tutorial_video(self, tutorial_content, output_path, duration=20):
        """
        生成技术教程视频
        
        Args:
            tutorial_content: 教程内容
            output_path: 输出视频路径
            duration: 视频时长（秒）
        
        Returns:
            生成状态
        """
        print("正在生成技术教程视频...")
        
        # 创建临时目录
        temp_dir = os.path.join("/workspace/PocketCodeAI/data", "temp")
        os.makedirs(temp_dir, exist_ok=True)
        
        # 生成教程文本
        tutorial_text = f"技术教程：\n{tutorial_content}\n\n本教程将介绍..."
        
        # 生成语音
        audio_path = os.path.join(temp_dir, "tutorial.wav")
        self.tts.text_to_speech(tutorial_text, audio_path)
        
        # 生成视频（使用默认图片）
        default_image = os.path.join("/workspace/PocketCodeAI/data", "default.jpg")
        video_path = os.path.join(temp_dir, "tutorial_video.mp4")
        self.video_generator.generate_video(default_image, video_path, duration)
        
        # 合成视频和音频
        final_output = output_path
        self.video_editor.combine_video_audio(video_path, audio_path, final_output)
        
        print(f"技术教程视频生成完成，保存到: {final_output}")
        return True
