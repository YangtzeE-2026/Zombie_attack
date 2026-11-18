import sys
from pathlib import Path

if hasattr(sys, '_MEIPASS'):
    # PyInstaller 打包后的临时解压目录
    BASE_DIR = Path(sys._MEIPASS)
else:
    # 正常开发环境
    BASE_DIR = Path(__file__).resolve().parent