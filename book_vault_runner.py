#!/usr/bin/env python
"""
图书保管库系统启动入口
"""
import os
import sys
import subprocess

def main():
    # Resolve paths correctly
    current_dir = os.path.dirname(os.path.abspath(__file__))
    manage_py = os.path.join(current_dir, "library", "book_vault_manage.py")
    
    # Run django server
    try:
        subprocess.run([sys.executable, manage_py, "runserver"], check=True)
    except KeyboardInterrupt:
        print("\n服务已关闭。")
    except Exception as e:
        print(f"服务运行出错: {e}")

if __name__ == "__main__":
    main()
