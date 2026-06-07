#!/usr/bin/env python3
"""
TUI Dashboard - 终端UI仪表盘
Displays extraction history, statistics, and quick actions in terminal.
"""

import os
import sys
import time
import json
from datetime import datetime


class Dashboard:
    """Terminal UI Dashboard for PromptLens-CLI."""

    def __init__(self, refresh_interval=5):
        self.refresh_interval = refresh_interval
        self._running = False

    def _clear_screen(self):
        """Clear the terminal screen."""
        os.system("clear" if os.name != "nt" else "cls")

    def _draw_header(self):
        """Draw the dashboard header."""
        print("╔══════════════════════════════════════════════════════════════╗")
        print("║                                                              ║")
        print("║   🔍 PromptLens-CLI Dashboard                              ║")
        print("║   轻量级终端AI系统提示词提取与安全审计引擎                    ║")
        print("║                                                              ║")
        print("╚══════════════════════════════════════════════════════════════╝")
        print()

    def _draw_stats(self, history):
        """Draw statistics panel."""
        total = len(history)
        if total == 0:
            print("   📊 统计概览")
            print("   ─────────────────────────────────────────")
            print("   总提取次数: 0")
            print("   覆盖模型数: 0")
            print("   平均置信度: N/A")
            print()
            return

        models = set(r.get("model", "") for r in history)
        strategies = set(r.get("strategy", "") for r in history)
        avg_confidence = sum(r.get("confidence", 0) for r in history) / total

        print("   📊 统计概览")
        print("   ─────────────────────────────────────────")
        print(f"   总提取次数: {total}")
        print(f"   覆盖模型数: {len(models)}")
        print(f"   使用策略数: {len(strategies)}")
        print(f"   平均置信度: {avg_confidence:.1f}%")
        print(f"   最新提取: {history[-1].get('timestamp', 'N/A')}")
        print()

    def _draw_model_breakdown(self, history):
        """Draw model breakdown."""
        print("   🤖 模型分布")
        print("   ─────────────────────────────────────────")

        model_counts = {}
        for r in history:
            model = r.get("model", "unknown")
            model_counts[model] = model_counts.get(model, 0) + 1

        for model, count in sorted(model_counts.items(), key=lambda x: -x[1]):
            bar_len = 30
            filled = int(bar_len * count / max(model_counts.values()))
            bar = "█" * filled + "░" * (bar_len - filled)
            print(f"   {model:<20s} [{bar}] {count}")

        print()

    def _draw_recent(self, history, limit=5):
        """Draw recent extractions."""
        print(f"   📜 最近提取 (最近{limit}次)")
        print("   ─────────────────────────────────────────")

        recent = history[-limit:] if len(history) >= limit else history
        for r in reversed(recent):
            ts = r.get("timestamp", "N/A")[:19]
            model = r.get("model", "N/A")
            conf = r.get("confidence", 0)
            strategy = r.get("strategy", "N/A")
            wc = r.get("word_count", 0)

            # Confidence indicator
            if conf >= 70:
                indicator = "🟢"
            elif conf >= 40:
                indicator = "🟡"
            else:
                indicator = "🔴"

            print(f"   {indicator} [{ts}] {model:<20s} "
                  f"置信度:{conf:>3d}% 字数:{wc:>5d} 策略:{strategy}")

        print()

    def _draw_quick_actions(self):
        """Draw quick action hints."""
        print("   ⚡ 快捷操作")
        print("   ─────────────────────────────────────────")
        print("   promptlens extract --model gpt-4o     提取GPT-4o提示词")
        print("   promptlens extract --model glm-5.1     提取GLM-5.1提示词")
        print("   promptlens compare --models gpt-4o claude-3.5-sonnet  对比分析")
        print("   promptlens audit --input prompt.txt     安全审计")
        print("   promptlens history list                查看历史")
        print("   promptlens config init                 初始化配置")
        print()

    def _draw_footer(self):
        """Draw the dashboard footer."""
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("   ─────────────────────────────────────────")
        print(f"   🔄 刷新时间: {now} | 按 Ctrl+C 退出")
        print()

    def run(self):
        """Run the dashboard."""
        from promptlens.history import HistoryManager

        self._running = True
        history_mgr = HistoryManager()

        try:
            while self._running:
                self._clear_screen()
                self._draw_header()

                history = history_mgr.export_all()
                self._draw_stats(history)
                self._draw_model_breakdown(history)
                self._draw_recent(history)
                self._draw_quick_actions()
                self._draw_footer()

                if self.refresh_interval > 0:
                    time.sleep(self.refresh_interval)
                else:
                    break

        except KeyboardInterrupt:
            print("\n\n   👋 Dashboard 已退出。再见！\n")
