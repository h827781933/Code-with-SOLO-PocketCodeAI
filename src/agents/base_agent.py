# 智能体基类

class BaseAgent:
    """
    智能体基类，定义所有智能体的基本接口
    """
    
    def __init__(self, name, role):
        """
        初始化智能体
        
        Args:
            name: 智能体名称
            role: 智能体角色
        """
        self.name = name
        self.role = role
        self.tasks = []
        self.completed_tasks = []
    
    def receive_task(self, task):
        """
        接收任务
        
        Args:
            task: 任务对象
        """
        self.tasks.append(task)
        print(f"{self.name} 接收到任务: {task['title']}")
    
    def process_task(self, task_id):
        """
        处理任务
        
        Args:
            task_id: 任务ID
        
        Returns:
            任务处理结果
        """
        pass
    
    def submit_task(self, task_id, result):
        """
        提交任务
        
        Args:
            task_id: 任务ID
            result: 任务结果
        """
        for task in self.tasks:
            if task['id'] == task_id:
                task['status'] = 'completed'
                task['result'] = result
                self.completed_tasks.append(task)
                self.tasks.remove(task)
                print(f"{self.name} 完成任务: {task['title']}")
                return True
        return False
    
    def get_status(self):
        """
        获取智能体状态
        
        Returns:
            智能体状态
        """
        return {
            'name': self.name,
            'role': self.role,
            'pending_tasks': len(self.tasks),
            'completed_tasks': len(self.completed_tasks)
        }
