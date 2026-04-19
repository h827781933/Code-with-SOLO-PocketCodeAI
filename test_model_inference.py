# 测试模型推理模块

from src.models.model_inference import ModelInference

# 创建模型推理实例
inference = ModelInference()

# 测试代码生成
print("测试代码生成:")
prompt = "写一个Python函数，计算斐波那契数列"
code = inference.code_generation(prompt)
print("生成的代码:", code)
print()

# 测试代码调试
print("测试代码调试:")
test_code = "def fibonacci(n):\n    if n <= 0:\n        return 0\n    elif n == 1:\n        return 1\n    else:\n        return fibonacci(n-1) + fibonacci(n-2)"
error_message = "RecursionError: maximum recursion depth exceeded"
debugged_code = inference.code_debugging(test_code, error_message)
print("调试后的代码:", debugged_code)
print()

# 测试代码解释
print("测试代码解释:")
explanation = inference.code_explanation(test_code)
print("代码解释:", explanation)
print()

# 测试文本生成
print("测试文本生成:")
text_prompt = "写一个关于AI辅助开发的简短介绍"
generated_text = inference.text_generation(text_prompt)
print("生成的文本:", generated_text)
print()

# 测试模型管理
print("测试模型管理:")
available_models = inference.get_available_models()
print("可用模型:", available_models)

# 卸载模型
inference.unload_model("DeepSeek-R1-8B")
available_models_after_unload = inference.get_available_models()
print("卸载后的可用模型:", available_models_after_unload)

# 清空所有模型
inference.clear_models()
available_models_after_clear = inference.get_available_models()
print("清空后的可用模型:", available_models_after_clear)

print("模型推理模块测试完成！")
