# 析需智能体（产品经理）

from .base_agent import BaseAgent

class XixuAgent(BaseAgent):
    """
    析需智能体，产品需求定义、用户体验设计、产品差异化落地负责人
    """
    
    def __init__(self):
        """
        初始化析需智能体
        """
        super().__init__("析需", "产品经理")
        self.prd = None  # 产品需求文档
        self.competitor_analysis = None  # 竞品分析
    
    def process_task(self, task_id):
        """
        处理任务
        
        Args:
            task_id: 任务ID
        
        Returns:
            任务处理结果
        """
        for task in self.tasks:
            if task['id'] == task_id:
                if task['title'] == '市场与竞品分析':
                    return self.analyze_competitors()
                elif task['title'] == '产品需求文档':
                    return self.create_prd()
        return "任务未找到"
    
    def analyze_competitors(self):
        """
        市场与竞品分析
        
        Returns:
            竞品分析结果
        """
        print("析需正在进行市场与竞品分析...")
        
        self.competitor_analysis = {
            'market_overview': 'AI辅助开发工具市场快速增长，需求旺盛',
            'competitors': [
                {
                    'name': 'OpenClaw',
                    'strengths': ['自动化操作能力强', '生态完善'],
                    'weaknesses': ['资源占用高', '依赖云端服务']
                },
                {
                    'name': 'Clawdbot',
                    'strengths': ['界面友好', '功能丰富'],
                    'weaknesses': ['性能要求高', '商业化程度高']
                }
            ],
            'differentiation': [
                '纯本地运行，数据安全',
                '轻量化设计，低配置硬件友好',
                '多智能体协同，全流程覆盖',
                '视频生成功能，差异化优势'
            ],
            'target_users': [
                '个人开发者',
                '编程学习者',
                '小型开发团队'
            ]
        }
        
        print("析需完成市场与竞品分析")
        return self.competitor_analysis
    
    def create_prd(self):
        """
        创建产品需求文档
        
        Returns:
            PRD文档
        """
        print("析需正在创建产品需求文档...")
        
        self.prd = {
            'product_name': 'PocketCodeAI',
            'product_vision': '面向个人开发者的本地轻量化多模态AI项目协同开发平台',
            'core_features': [
                {
                    'id': 1,
                    'name': '四智能体协同',
                    'description': '商策、析需、构筑、拓量四智能体协同工作',
                    'priority': 'P0'
                },
                {
                    'id': 2,
                    'name': '本地模型推理',
                    'description': '纯本地运行，无云端依赖',
                    'priority': 'P0'
                },
                {
                    'id': 3,
                    'name': '视频生成',
                    'description': '纯本地离线视频生成功能',
                    'priority': 'P0'
                },
                {
                    'id': 4,
                    'name': '权限管控',
                    'description': '沙箱模式，敏感操作二次确认',
                    'priority': 'P0'
                },
                {
                    'id': 5,
                    'name': '进度可视化',
                    'description': '任务进度实时可视化',
                    'priority': 'P0'
                }
            ],
            'user_scenarios': [
                {
                    'scenario': '代码讲解视频生成',
                    'description': '开发者生成代码讲解视频，用于教学或分享'
                },
                {
                    'scenario': '项目汇报视频生成',
                    'description': '快速生成项目汇报视频，提升沟通效率'
                },
                {
                    'scenario': '技术教程视频生成',
                    'description': '生成技术教程视频，辅助学习'
                }
            ],
            'ui_design': {
                'style': '极简美观',
                'main_modules': [
                    '智能体协同面板',
                    '任务进度看板',
                    '代码编辑区',
                    '日志输出区',
                    '视频生成区'
                ],
                'operation_path': '核心操作路径不超过3步'
            }
        }
        
        print("析需完成产品需求文档创建")
        return self.prd
    
    def get_prd(self):
        """
        获取产品需求文档
        
        Returns:
            PRD文档
        """
        return self.prd
    
    def get_competitor_analysis(self):
        """
        获取竞品分析
        
        Returns:
            竞品分析结果
        """
        return self.competitor_analysis
