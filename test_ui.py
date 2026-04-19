# 测试UI模块

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from src.ui.app import PocketCodeAIApp

print("UI模块导入成功")

# 创建应用实例
app = PocketCodeAIApp()
print("应用实例创建成功")

# 测试项目创建
project_name = "测试项目"
requirements = "测试需求"
result = app.create_project(project_name, requirements)
print(f"项目创建结果: {result}")

# 测试项目启动
result = app.start_project()
print(f"项目启动结果: {result}")

print("UI模块测试完成")
