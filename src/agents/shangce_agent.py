# 商策智能体（项目经理）

from .base_agent import BaseAgent

class ShangceAgent(BaseAgent):
    """
    商策智能体，项目总入口、总协调中枢、全流程管控第一责任人
    """
    
    def __init__(self):
        """
        初始化商策智能体
        """
        super().__init__("商策", "项目经理")
        self.agents = []  # 管理其他智能体
        self.projects = []  # 项目列表
        self.current_project = None  # 当前项目
    
    def add_agent(self, agent):
        """
        添加智能体
        
        Args:
            agent: 智能体对象
        """
        self.agents.append(agent)
        print(f"商策添加智能体: {agent.name}")
    
    def create_project(self, project_name, requirements):
        """
        创建项目
        
        Args:
            project_name: 项目名称
            requirements: 项目需求
        """
        project = {
            'id': len(self.projects) + 1,
            'name': project_name,
            'requirements': requirements,
            'status': 'planning',
            'tasks': [],
            'created_at': '2026-04-17'
        }
        self.projects.append(project)
        self.current_project = project
        print(f"商策创建项目: {project_name}")
        return project
    
    def decompose_requirements(self, requirements):
        """
        需求拆解
        
        Args:
            requirements: 项目需求
        
        Returns:
            拆解后的任务列表
        """
        # 简单的需求拆解逻辑
        tasks = [
            {
                'id': 1,
                'title': '市场与竞品分析',
                'description': '完成市场与竞品分析，明确产品差异化定位',
                'assignee': '析需',
                'status': 'pending',
                'deadline': '2026-04-18'
            },
            {
                'id': 2,
                'title': '产品需求文档',
                'description': '输出完整PRD产品需求文档',
                'assignee': '析需',
                'status': 'pending',
                'deadline': '2026-04-19'
            },
            {
                'id': 3,
                'title': '技术架构设计',
                'description': '设计轻量化本地技术架构',
                'assignee': '构筑',
                'status': 'pending',
                'deadline': '2026-04-19'
            },
            {
                'id': 4,
                'title': '核心功能开发',
                'description': '开发核心编程功能',
                'assignee': '构筑',
                'status': 'pending',
                'deadline': '2026-04-21'
            },
            {
                'id': 5,
                'title': '视频生成功能',
                'description': '开发纯本地视频生成功能',
                'assignee': '构筑',
                'status': 'pending',
                'deadline': '2026-04-22'
            },
            {
                'id': 6,
                'title': '市场调研',
                'description': '完成目标用户市场调研',
                'assignee': '拓量',
                'status': 'pending',
                'deadline': '2026-04-20'
            },
            {
                'id': 7,
                'title': '推广方案',
                'description': '制定零预算冷启动推广方案',
                'assignee': '拓量',
                'status': 'pending',
                'deadline': '2026-04-23'
            }
        ]
        return tasks
    
    def assign_tasks(self, tasks):
        """
        分配任务
        
        Args:
            tasks: 任务列表
        """
        for task in tasks:
            for agent in self.agents:
                if agent.name == task['assignee']:
                    agent.receive_task(task)
                    break
        print(f"商策分配了 {len(tasks)} 个任务")
    
    def process_task(self, task_id):
        """
        处理任务（商策主要负责协调）
        
        Args:
            task_id: 任务ID
        
        Returns:
            任务处理结果
        """
        # 商策主要负责协调和管理，不直接处理具体任务
        print(f"商策正在协调任务: {task_id}")
        return "任务协调中"
    
    def get_project_status(self):
        """
        获取项目状态
        
        Returns:
            项目状态
        """
        if not self.current_project:
            return "无当前项目"
        
        status = {
            'project': self.current_project,
            'agents': [agent.get_status() for agent in self.agents]
        }
        return status
