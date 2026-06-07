#!/usr/bin/env python3
"""
PromptLens-CLI Entry Point
轻量级终端AI系统提示词提取与安全审计引擎 - 入口文件
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from promptlens.__init__ import __version__
from promptlens.cli import main

if __name__ == "__main__":
    sys.exit(main())
