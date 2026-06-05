#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python四级考试学习系统 - 本地服务器
提供静态文件服务和API代理
"""

import os
import sys
import json
import http.client
from http.server import HTTPServer, SimpleHTTPRequestHandler
from socketserver import ThreadingMixIn
from urllib.parse import urlparse, parse_qs
import ssl

# 强制 stdout/stderr 使用 UTF-8，解决 Windows GBK 编码问题
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

# 配置
PORT = 8088
API_BASE_URL = "dashscope.aliyuncs.com"
API_PORT = 443
API_PATH = "/compatible-mode/v1"
# 优先从环境变量读取，否则使用内置API Key
API_KEY = os.environ.get("DASHSCOPE_API_KEY", "sk-5db951a59740459c95a28808e3408d80")

class LearningSystemHandler(SimpleHTTPRequestHandler):
    """自定义HTTP请求处理器"""
    
    def __init__(self, *args, **kwargs):
        # 设置静态文件根目录
        super().__init__(*args, directory=os.path.dirname(os.path.abspath(__file__)), **kwargs)
    
    def log_message(self, format, *args):
        """自定义日志格式"""
        print(f"[{self.log_date_time_string()}] {args[0]}")
    
    def do_OPTIONS(self):
        """处理OPTIONS请求（CORS预检）"""
        self.send_response(200)
        self.send_cors_headers()
        self.end_headers()
    
    def send_cors_headers(self):
        """发送CORS响应头"""
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
    
    def do_POST(self):
        """处理POST请求"""
        parsed_path = urlparse(self.path)
        
        # API代理请求
        if parsed_path.path.startswith('/proxy/llm'):
            self.proxy_api_request()
        else:
            # 其他POST请求返回404
            self.send_error(404)
    
    def proxy_api_request(self):
        """代理API请求到阿里云DashScope云端服务"""
        try:
            # 读取请求体
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            
            print(f"[API代理] 请求模型: {json.loads(body.decode('utf-8')).get('model', 'unknown')}")
            
            # 连接到阿里云DashScope API (HTTPS)
            conn = http.client.HTTPSConnection(API_BASE_URL, API_PORT, timeout=60)
            
            # 构建请求头
            headers = {
                'Content-Type': 'application/json',
                'Authorization': f'Bearer {API_KEY}'
            }
            
            # 构建OpenAI兼容格式的请求体
            request_json = json.loads(body.decode('utf-8'))
            openai_body = {
                "model": request_json.get("model", "qwen-turbo"),
                "messages": request_json.get("messages", []),
                "max_tokens": request_json.get("max_tokens", 1500),
                "temperature": request_json.get("temperature", 0.7)
            }
            
            # 转发请求
            conn.request('POST', API_PATH + '/chat/completions', json.dumps(openai_body).encode('utf-8'), headers)
            response = conn.getresponse()
            
            # 读取响应
            response_body = response.read()
            
            # 发送响应给客户端
            self.send_response(response.status)
            self.send_cors_headers()
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(response_body)
            
            conn.close()
            print(f"[API代理] 响应状态: {response.status}")
            
        except Exception as e:
            err_msg = str(e).encode('ascii', errors='replace').decode('ascii')
            print(f"[API代理错误] {str(e)}", flush=True)
            self.send_error(500, f"API proxy error: {err_msg}")
    
    def end_headers(self):
        """结束响应头（添加CORS + 禁用缓存）"""
        self.send_cors_headers()
        # 禁用浏览器缓存，确保始终加载最新文件
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()


class ThreadedHTTPServer(ThreadingMixIn, HTTPServer):
    """多线程HTTP服务器，避免单线程阻塞"""
    allow_reuse_address = True
    daemon_threads = True


def main():
    """主函数"""
    # 获取脚本所在目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    print("=" * 60)
    print("Python四级考试学习系统")
    print("=" * 60)
    print(f"\n静态文件目录: {script_dir}")
    print(f"服务器端口: {PORT}")
    print(f"API代理: https://{API_BASE_URL}{API_PATH} (阿里云DashScope)")
    
    # 检查API服务
    print("\n检查API服务...")
    if API_KEY:
        print(f"[OK] 已配置阿里云DashScope API")
        print(f"      使用模型: qwen-turbo")
    else:
        print("[警告] 未找到 DASHSCOPE_API_KEY 环境变量，AI功能可能不可用")
        print("      请设置环境变量: set DASHSCOPE_API_KEY=your_api_key")
    
    # 检查必要文件
    required_files = ['index.html', 'data.js', 'app.js']
    print("\n检查必要文件...")
    for file in required_files:
        if os.path.exists(file):
            print(f"[OK] {file}")
        else:
            print(f"[错误] 缺少文件: {file}")
            sys.exit(1)
    
    # 启动服务器
    print("\n" + "=" * 60)
    print(f"服务器已启动！")
    print(f"访问地址: http://localhost:{PORT}")
    print(f"备用地址: http://127.0.0.1:{PORT}")
    print(f"\n注意：前端API调用已改为通过代理访问，无需配置API Key到前端")
    print("=" * 60 + "\n")
    
    try:
        server = ThreadedHTTPServer(('0.0.0.0', PORT), LearningSystemHandler)
        print(f"[DEBUG] HTTPServer created on port {PORT}")
        server.serve_forever()
    except Exception as e:
        print(f"[错误] 服务器异常: {e}")
        import traceback
        traceback.print_exc()
    except KeyboardInterrupt:
        print("\n\n服务器已停止")
        server.shutdown()


if __name__ == '__main__':
    main()
