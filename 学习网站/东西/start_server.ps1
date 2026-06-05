# Python四级考试学习系统 - 启动脚本
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Python四级考试学习系统 - 启动脚本" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# 设置API密钥（修改为你的实际密钥）
$env:DASHSCOPE_API_KEY = "sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

# 启动服务器
python server.py
