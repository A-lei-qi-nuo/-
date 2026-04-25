import pyautogui
import time
import ctypes
import sys

# 检查Caps Lock状态的函数（使用Windows API）
def is_caps_lock_on():
    return ctypes.windll.user32.GetKeyState(0x14) & 0x0001 != 0

def main():
    try:
        # 确保程序有管理员权限（可选，仅当遇到权限问题时需要）
        # 模拟按下Win+X键
        pyautogui.hotkey('winleft', 'x')
        time.sleep(0.5)  # 等待菜单弹出
        
        # 检查Caps Lock状态，若关闭则打开
        if not is_caps_lock_on():
            print("Caps Lock当前关闭，正在打开...")
            pyautogui.press('capslock')
            time.sleep(0.2)  # 确保状态切换
        else:
            print("Caps Lock已经打开")
        
        # 模拟按下U键两次
        print("正在模拟按下U键两次...")
        for _ in range(2):
            pyautogui.press('u')
            time.sleep(0.1)  # 按键间短暂延迟
        
        print("操作完成！")
        return True
        
    except Exception as e:
        print(f"出现错误: {e}")
        print("提示：请确保以管理员身份运行此程序")
        return False

if __name__ == "__main__":
    success = main()
    
    if success:
        print("\n程序执行成功！")
    else:
        print("\n程序执行失败，请检查以上提示。")
    
    input("\n按Enter键退出...")
