# 智能体引擎

from .shangce_agent import ShangceAgent
from .xixu_agent import XixuAgent
from .gouzhu_agent import GouzhuAgent
from .tuoliang_agent import TuoliangAgent

class AgentEngine:
    """
    智能体引擎，负责协调和管理四智能体
    """
    
    def __init__(self):
        """
        初始化智能体引擎
        """
        # 创建四智能体
        self.shangce = ShangceAgent()
        self.xixu = XixuAgent()
        self.gouzhu = GouzhuAgent()
        self.tuoliang = TuoliangAgent()
        
        # 将其他智能体添加到商策智能体中
        self.shangce.add_agent(self.xixu)
        self.shangce.add_agent(self.gouzhu)
        self.shangce.add_agent(self.tuoliang)
        
        self.project = None
        self.tasks = []
    
    def create_project(self, project_name, requirements):
        """
        创建项目
        
        Args:
            project_name: 项目名称
            requirements: 项目需求
        
        Returns:
            项目对象
        """
        self.project = self.shangce.create_project(project_name, requirements)
        return self.project
    
    def start_project(self):
        """
        启动项目
        
        Returns:
            任务列表
        """
        if not self.project:
            return "请先创建项目"
        
        # 需求拆解
        requirements = self.project['requirements']
        self.tasks = self.shangce.decompose_requirements(requirements)
        
        # 分配任务
        self.shangce.assign_tasks(self.tasks)
        
        # 更新项目状态
        self.project['status'] = 'in_progress'
        self.project['tasks'] = self.tasks
        
        return self.tasks
    
    def process_tasks(self):
        """
        处理任务
        
        Returns:
            任务处理结果
        """
        results = []
        
        # 处理析需的任务
        for task in self.xixu.tasks:
            result = self.xixu.process_task(task['id'])
            self.xixu.submit_task(task['id'], result)
            results.append({'task': task['title'], 'result': result})
        
        # 处理构筑的任务
        for task in self.gouzhu.tasks:
            result = self.gouzhu.process_task(task['id'])
            self.gouzhu.submit_task(task['id'], result)
            results.append({'task': task['title'], 'result': result})
        
        # 处理拓量的任务
        for task in self.tuoliang.tasks:
            result = self.tuoliang.process_task(task['id'])
            self.tuoliang.submit_task(task['id'], result)
            results.append({'task': task['title'], 'result': result})
        
        return results
    
    def get_project_status(self):
        """
        获取项目状态
        
        Returns:
            项目状态
        """
        return self.shangce.get_project_status()
    
    def get_agent_status(self, agent_name):
        """
        获取智能体状态
        
        Args:
            agent_name: 智能体名称
        
        Returns:
            智能体状态
        """
        if agent_name == '商策':
            return self.shangce.get_status()
        elif agent_name == '析需':
            return self.xixu.get_status()
        elif agent_name == '构筑':
            return self.gouzhu.get_status()
        elif agent_name == '拓量':
            return self.tuoliang.get_status()
        else:
            return "智能体不存在"
    
    def get_all_agents(self):
        """
        获取所有智能体
        
        Returns:
            智能体列表
        """
        return {
            'shangce': self.shangce,
            'xixu': self.xixu,
            'gouzhu': self.gouzhu,
            'tuoliang': self.tuoliang
        }
