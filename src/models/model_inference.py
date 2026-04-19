# 模型推理模块

from .model_manager import ModelManager

class ModelInference:
    """
    模型推理模块，负责执行模型推理任务
    """
    
    def __init__(self):
        """
        初始化模型推理模块
        """
        self.model_manager = ModelManager()
    
    def code_generation(self, prompt, model_name="DeepSeek-R1-8B"):
        """
        代码生成
        
        Args:
            prompt: 提示文本
            model_name: 模型名称
        
        Returns:
            生成的代码
        """
        print(f"正在生成代码，使用模型: {model_name}...")
        
        # 构建代码生成提示
        code_prompt = f"""\nYou are a helpful code assistant. Please generate code based on the following prompt:\n\n{prompt}\n\nCode:\n"""
        
        # 生成代码
        generated_code = self.model_manager.generate(model_name, code_prompt)
        
        print("代码生成完成")
        return generated_code
    
    def code_debugging(self, code, error_message, model_name="DeepSeek-R1-8B"):
        """
        代码调试
        
        Args:
            code: 代码
            error_message: 错误信息
            model_name: 模型名称
        
        Returns:
            调试后的代码
        """
        print(f"正在调试代码，使用模型: {model_name}...")
        
        # 构建代码调试提示
        debug_prompt = f"""\nYou are a helpful code assistant. Please debug the following code based on the error message:\n\nCode:\n{code}\n\nError Message:\n{error_message}\n\nDebugged Code:\n"""
        
        # 生成调试后的代码
        debugged_code = self.model_manager.generate(model_name, debug_prompt)
        
        print("代码调试完成")
        return debugged_code
    
    def code_explanation(self, code, model_name="DeepSeek-R1-8B"):
        """
        代码解释
        
        Args:
            code: 代码
            model_name: 模型名称
        
        Returns:
            代码解释
        """
        print(f"正在解释代码，使用模型: {model_name}...")
        
        # 构建代码解释提示
        explanation_prompt = f"""\nYou are a helpful code assistant. Please explain the following code:\n\nCode:\n{code}\n\nExplanation:\n"""
        
        # 生成代码解释
        explanation = self.model_manager.generate(model_name, explanation_prompt)
        
        print("代码解释完成")
        return explanation
    
    def text_generation(self, prompt, model_name="GLM-4-9B"):
        """
        文本生成
        
        Args:
            prompt: 提示文本
            model_name: 模型名称
        
        Returns:
            生成的文本
        """
        print(f"正在生成文本，使用模型: {model_name}...")
        
        # 生成文本
        generated_text = self.model_manager.generate(model_name, prompt)
        
        print("文本生成完成")
        return generated_text
    
    def get_available_models(self):
        """
        获取可用模型
        
        Returns:
            模型列表
        """
        return self.model_manager.list_models()
    
    def unload_model(self, model_name):
        """
        卸载模型
        
        Args:
            model_name: 模型名称
        """
        self.model_manager.unload_model(model_name)
    
    def clear_models(self):
        """
        清空所有模型
        """
        self.model_manager.clear_all()
