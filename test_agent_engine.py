# 测试智能体引擎

from src.agents.agent_engine import AgentEngine

# 创建智能体引擎
engine = AgentEngine()

# 创建项目
project = engine.create_project(
    "PocketCodeAI MVP开发",
    "开发一个本地轻量化多模态AI项目协同开发平台，包含四智能体协同和视频生成功能"
)
print("项目创建成功:", project)

# 启动项目
tasks = engine.start_project()
print("任务分配成功，共", len(tasks), "个任务")

# 处理任务
results = engine.process_tasks()
print("任务处理完成，共", len(results), "个任务结果")

# 获取项目状态
status = engine.get_project_status()
print("项目状态:", status)

# 获取智能体状态
print("商策状态:", engine.get_agent_status('商策'))
print("析需状态:", engine.get_agent_status('析需'))
print("构筑状态:", engine.get_agent_status('构筑'))
print("拓量状态:", engine.get_agent_status('拓量'))

print("智能体引擎测试完成！")
