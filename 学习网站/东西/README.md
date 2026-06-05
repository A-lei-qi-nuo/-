# Python四级考试学习系统

基于2020-2025年Python四级考试真题的学习系统，提供知识点学习、真题练习和AI实时指导功能。

## 快速启动

### 方法一：环境变量（推荐）

**Windows PowerShell:**
```powershell
$env:DASHSCOPE_API_KEY = "sk-你的实际密钥"
python server.py
```

**Windows CMD:**
```cmd
set DASHSCOPE_API_KEY=sk-你的实际密钥
python server.py
```

**macOS/Linux:**
```bash
export DASHSCOPE_API_KEY="sk-你的实际密钥"
python3 server.py
```

### 方法二：使用启动脚本

1. 编辑 `start_server.bat`（Windows CMD）或 `start_server.ps1`（PowerShell）
2. 将 `sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` 替换为你的实际API密钥
3. 双击运行脚本

### 方法三：系统环境变量（永久生效）

**Windows:**
1. 右键「此电脑」→ 属性 → 高级系统设置 → 环境变量
2. 在「用户变量」或「系统变量」中点击「新建」
3. 变量名：`DASHSCOPE_API_KEY`
4. 变量值：你的API密钥
5. 确定保存，重新打开终端即可

**macOS/Linux:**
编辑 `~/.bashrc` 或 `~/.zshrc`，添加：
```bash
export DASHSCOPE_API_KEY="sk-你的实际密钥"
```
然后执行 `source ~/.bashrc` 或 `source ~/.zshrc`

## 获取API密钥

1. 访问 [阿里云DashScope](https://dashscope.aliyun.com/)
2. 注册/登录阿里云账号
3. 进入「API-KEY管理」创建新密钥
4. 复制密钥并设置到环境变量

## 访问系统

启动服务器后，浏览器访问：http://localhost:8080

## 文件说明

- `server.py` - Python代理服务器（端口8080）
- `index.html` - 主页面（暗黑主题UI）
- `app.js` - 前端逻辑（AI交互、对话历史管理）
- `data.js` - 学习数据和题库
