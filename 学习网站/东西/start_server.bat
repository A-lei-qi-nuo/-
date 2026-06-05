@echo off
chcp 65001 >nul
echo ==========================================
echo Python四级考试学习系统 - 启动脚本
echo ==========================================
echo.

REM 设置API密钥（修改为你的实际密钥）
set DASHSCOPE_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

REM 启动服务器
python server.py

pause
