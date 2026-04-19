# PocketCodeAI Web UI

import gradio as gr
import os
import sys

# 添加项目根目录到Python路径
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.agents.agent_engine import AgentEngine
from src.models.model_inference import ModelInference
from src.video.video_scenarios import VideoScenarios

class PocketCodeAIApp:
    """
    PocketCodeAI Web UI应用
    """
    
    def __init__(self):
        """
        初始化应用
        """
        self.agent_engine = AgentEngine()
        self.model_inference = ModelInference()
        self.video_scenarios = VideoScenarios()
        self.project = None
        self.tasks = []
    
    def create_project(self, project_name, requirements):
        """
        创建项目
        
        Args:
            project_name: 项目名称
            requirements: 项目需求
        
        Returns:
            项目信息
        """
        self.project = self.agent_engine.create_project(project_name, requirements)
        return f"项目创建成功: {project_name}"
    
    def start_project(self):
        """
        启动项目
        
        Returns:
            任务列表
        """
        if not self.project:
            return "请先创建项目"
        
        self.tasks = self.agent_engine.start_project()
        task_list = "\n".join([f"- {task['title']} (截止日期: {task['deadline']})" for task in self.tasks])
        return f"项目启动成功，共 {len(self.tasks)} 个任务:\n{task_list}"
    
    def process_tasks(self):
        """
        处理任务
        
        Returns:
            任务处理结果
        """
        if not self.tasks:
            return "请先启动项目"
        
        results = self.agent_engine.process_tasks()
        result_list = "\n".join([f"- {r['task']}: 处理完成" for r in results])
        return f"任务处理完成，共 {len(results)} 个任务:\n{result_list}"
    
    def get_project_status(self):
        """
        获取项目状态
        
        Returns:
            项目状态
        """
        status = self.agent_engine.get_project_status()
        project_info = status['project']
        agent_status = "\n".join([f"- {agent['name']}: 待处理任务 {agent['pending_tasks']}, 已完成任务 {agent['completed_tasks']}" for agent in status['agents']])
        return f"项目名称: {project_info['name']}\n状态: {project_info['status']}\n\n智能体状态:\n{agent_status}"
    
    def generate_code(self, prompt):
        """
        生成代码
        
        Args:
            prompt: 提示文本
        
        Returns:
            生成的代码
        """
        code = self.model_inference.code_generation(prompt)
        return code
    
    def generate_video(self, scenario, content, duration):
        """
        生成视频
        
        Args:
            scenario: 场景类型
            content: 内容
            duration: 时长
        
        Returns:
            视频路径
        """
        output_dir = "/workspace/PocketCodeAI/data/output"
        os.makedirs(output_dir, exist_ok=True)
        
        if scenario == "代码讲解":
            output_path = os.path.join(output_dir, "code_explanation.mp4")
            self.video_scenarios.generate_code_explanation_video(content, output_path, duration)
        elif scenario == "项目汇报":
            output_path = os.path.join(output_dir, "project_report.mp4")
            self.video_scenarios.generate_project_report_video(content, output_path, duration)
        elif scenario == "技术教程":
            output_path = os.path.join(output_dir, "technical_tutorial.mp4")
            self.video_scenarios.generate_technical_tutorial_video(content, output_path, duration)
        else:
            return "无效的场景类型"
        
        return f"视频生成完成，保存到: {output_path}"
    
    def create_ui(self):
        """
        创建UI界面
        
        Returns:
            Gradio界面
        """
        with gr.Blocks(title="PocketCodeAI") as app:
            gr.Markdown("# PocketCodeAI - 本地轻量化多模态AI项目协同开发平台")
            
            with gr.Tab("智能体协同"):
                with gr.Row():
                    with gr.Column():
                        project_name = gr.Textbox(label="项目名称")
                        requirements = gr.Textbox(label="项目需求", lines=5)
                        create_btn = gr.Button("创建项目")
                        start_btn = gr.Button("启动项目")
                        process_btn = gr.Button("处理任务")
                        status_btn = gr.Button("查看状态")
                    with gr.Column():
                        project_output = gr.Textbox(label="项目状态", lines=10)
                
                create_btn.click(self.create_project, inputs=[project_name, requirements], outputs=project_output)
                start_btn.click(self.start_project, outputs=project_output)
                process_btn.click(self.process_tasks, outputs=project_output)
                status_btn.click(self.get_project_status, outputs=project_output)
            
            with gr.Tab("代码生成"):
                code_prompt = gr.Textbox(label="代码提示", lines=5)
                generate_code_btn = gr.Button("生成代码")
                code_output = gr.Code(label="生成的代码", language="python")
                generate_code_btn.click(self.generate_code, inputs=code_prompt, outputs=code_output)
            
            with gr.Tab("视频生成"):
                scenario = gr.Dropdown(label="视频场景", choices=["代码讲解", "项目汇报", "技术教程"])
                video_content = gr.Textbox(label="视频内容", lines=5)
                duration = gr.Slider(label="视频时长（秒）", minimum=5, maximum=30, value=10)
                generate_video_btn = gr.Button("生成视频")
                video_output = gr.Textbox(label="视频状态")
                generate_video_btn.click(self.generate_video, inputs=[scenario, video_content, duration], outputs=video_output)
            
            with gr.Tab("关于"):
                gr.Markdown("""
                # PocketCodeAI
                
                面向个人开发者、编程学习者、小型团队的本地轻量化多模态AI项目协同开发平台。
                
                ## 核心功能
                - 四智能体协同开发
                - 本地模型推理
                - 纯本地视频生成
                - 权限管控与数据安全
                - 任务进度可视化
                
                ## 技术特点
                - 纯本地运行，无云端依赖
                - 轻量化设计，低配置硬件友好
                - 全流程数据安全
                - 开箱即用
                """)
        
        return app
    
    def run(self):
        """
        运行应用
        """
        app = self.create_ui()
        app.launch(share=True)

if __name__ == "__main__":
    app = PocketCodeAIApp()
    app.run()
