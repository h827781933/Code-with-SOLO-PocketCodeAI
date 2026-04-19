@echo off

rem 打包PocketCodeAI为exe安装包

echo 开始打包 PocketCodeAI...

rem 设置Python环境
set PYTHONPATH=%~dp0..

rem 安装PyInstaller
pip install pyinstaller

rem 执行打包
pyinstaller --onefile --name PocketCodeAI main.py

echo 打包完成！
echo 可执行文件位于 dist/PocketCodeAI.exe

pause
