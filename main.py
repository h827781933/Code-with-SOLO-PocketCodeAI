# PocketCodeAI 主入口文件

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from src.ui.app import PocketCodeAIApp

def main():
    """
    主函数
    """
    print("启动 PocketCodeAI...")
    app = PocketCodeAIApp()
    app.run()

if __name__ == "__main__":
    main()
