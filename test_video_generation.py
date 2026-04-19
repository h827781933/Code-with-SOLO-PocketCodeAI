# 测试视频生成功能

from src.video.video_scenarios import VideoScenarios

# 创建视频场景实例
scenarios = VideoScenarios()

# 测试代码讲解视频生成
print("测试代码讲解视频生成:")
test_code = "def fibonacci(n):\n    if n <= 0:\n        return 0\n    elif n == 1:\n        return 1\n    else:\n        return fibonacci(n-1) + fibonacci(n-2)"
code_output = "/workspace/PocketCodeAI/data/output/code_explanation.mp4"
scenarios.generate_code_explanation_video(test_code, code_output)
print()

# 测试项目汇报视频生成
print("测试项目汇报视频生成:")
project_summary = "PocketCodeAI是一款面向个人开发者的本地轻量化多模态AI项目协同开发平台，包含四智能体协同和视频生成功能。"
project_output = "/workspace/PocketCodeAI/data/output/project_report.mp4"
scenarios.generate_project_report_video(project_summary, project_output)
print()

# 测试技术教程视频生成
print("测试技术教程视频生成:")
tutorial_content = "本教程将介绍如何使用PocketCodeAI进行项目开发，包括智能体协同、代码生成、视频生成等功能。"
tutorial_output = "/workspace/PocketCodeAI/data/output/technical_tutorial.mp4"
scenarios.generate_technical_tutorial_video(tutorial_content, tutorial_output)
print()

print("视频生成功能测试完成！")
