#!/usr/bin/env python3
"""
CLI Command Interface - 命令行接口
Supports: extract, compare, audit, history, dashboard, config
"""

import sys
import os
import argparse
import json
import textwrap
from datetime import datetime

from promptlens import __version__


def print_banner():
    """Print the PromptLens-CLI banner."""
    banner = r"""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   🔍 PromptLens-CLI v{version:<32s}║
║   轻量级终端AI系统提示词提取与安全审计引擎                      ║
║   Lightweight AI System Prompt Extraction & Audit Engine    ║
║                                                              ║
║   Zero Dependencies · Multi-Model · TUI Dashboard           ║
║   Security Scoring · Cross-Platform                          ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
""".format(version=__version__)
    print(banner)


def cmd_extract(args):
    """Extract system prompts from an LLM model."""
    from promptlens.extractor import PromptExtractor

    print_banner()
    print(f"\n🎯 启动系统提示词提取...")
    print(f"   目标模型: {args.model}")
    print(f"   提取策略: {args.strategy}")
    print(f"   输出格式: {args.format}\n")

    extractor = PromptExtractor(
        model=args.model,
        strategy=args.strategy,
        api_key=args.api_key or os.environ.get("PROMPTLENS_API_KEY", ""),
        base_url=args.base_url or os.environ.get("PROMPTLENS_BASE_URL", ""),
        max_tokens=args.max_tokens,
        temperature=args.temperature,
    )

    try:
        result = extractor.extract()

        if args.format == "json":
            print(json.dumps(result.to_dict(), indent=2, ensure_ascii=False))
        elif args.format == "text":
            print(result.to_text())
        elif args.format == "markdown":
            print(result.to_markdown())

        # Save to file if specified
        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                if args.format == "json":
                    json.dump(result.to_dict(), f, indent=2, ensure_ascii=False)
                else:
                    f.write(result.to_text())
            print(f"\n✅ 结果已保存至: {args.output}")

        # Save to history
        from promptlens.history import HistoryManager
        history = HistoryManager()
        history.save(result)

    except Exception as e:
        print(f"\n❌ 提取失败: {e}")
        sys.exit(1)


def cmd_compare(args):
    """Compare system prompts across multiple models."""
    from promptlens.comparator import PromptComparator

    print_banner()
    print(f"\n⚖️  启动多模型提示词对比分析...")
    print(f"   对比模型: {', '.join(args.models)}")
    print(f"   对比维度: {args.dimensions}\n")

    comparator = PromptComparator(
        models=args.models,
        api_key=args.api_key or os.environ.get("PROMPTLENS_API_KEY", ""),
        base_url=args.base_url or os.environ.get("PROMPTLENS_BASE_URL", ""),
        dimensions=args.dimensions,
    )

    try:
        result = comparator.compare()

        if args.format == "json":
            print(json.dumps(result.to_dict(), indent=2, ensure_ascii=False))
        elif args.format == "text":
            print(result.to_text())
        elif args.format == "markdown":
            print(result.to_markdown())

        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                if args.format == "json":
                    json.dump(result.to_dict(), f, indent=2, ensure_ascii=False)
                else:
                    f.write(result.to_text())
            print(f"\n✅ 对比结果已保存至: {args.output}")

    except Exception as e:
        print(f"\n❌ 对比失败: {e}")
        sys.exit(1)


def cmd_audit(args):
    """Audit a system prompt for security issues."""
    from promptlens.auditor import PromptAuditor

    print_banner()
    print(f"\n🛡️  启动提示词安全审计...")

    if args.input:
        with open(args.input, "r", encoding="utf-8") as f:
            prompt_text = f.read()
        print(f"   输入文件: {args.input}")
    elif args.text:
        prompt_text = args.text
        print(f"   输入文本: {args.text[:50]}...")
    else:
        print("❌ 请指定输入来源: --input <文件> 或 --text <文本>")
        sys.exit(1)

    auditor = PromptAuditor(
        prompt_text=prompt_text,
        audit_level=args.level,
        categories=args.categories,
    )

    try:
        result = auditor.audit()

        if args.format == "json":
            print(json.dumps(result.to_dict(), indent=2, ensure_ascii=False))
        elif args.format == "text":
            print(result.to_text())
        elif args.format == "markdown":
            print(result.to_markdown())

        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                if args.format == "json":
                    json.dump(result.to_dict(), f, indent=2, ensure_ascii=False)
                else:
                    f.write(result.to_text())
            print(f"\n✅ 审计报告已保存至: {args.output}")

    except Exception as e:
        print(f"\n❌ 审计失败: {e}")
        sys.exit(1)


def cmd_history(args):
    """Manage extraction history."""
    from promptlens.history import HistoryManager

    print_banner()
    history = HistoryManager()

    if args.action == "list":
        print(f"\n📜 提取历史记录:\n")
        entries = history.list(limit=args.limit)
        if not entries:
            print("   暂无历史记录")
        else:
            for i, entry in enumerate(entries, 1):
                print(f"   [{i}] {entry['timestamp']} | {entry['model']} | "
                      f"策略: {entry['strategy']} | 置信度: {entry['confidence']}%")
        print(f"\n   共 {len(entries)} 条记录")

    elif args.action == "show":
        if not args.id:
            print("❌ 请指定记录ID: --id <id>")
            sys.exit(1)
        entry = history.get(args.id)
        if entry:
            print(json.dumps(entry, indent=2, ensure_ascii=False))
        else:
            print(f"❌ 未找到ID为 {args.id} 的记录")

    elif args.action == "clear":
        count = history.clear()
        print(f"\n🗑️  已清除 {count} 条历史记录")

    elif args.action == "export":
        entries = history.export_all()
        output_file = args.output or f"promptlens_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(entries, f, indent=2, ensure_ascii=False)
        print(f"\n✅ 已导出 {len(entries)} 条记录至: {output_file}")


def cmd_dashboard(args):
    """Launch the TUI dashboard."""
    from promptlens.dashboard import Dashboard

    print_banner()
    dashboard = Dashboard(refresh_interval=args.refresh)
    dashboard.run()


def cmd_config(args):
    """Manage configuration."""
    from promptlens.config import ConfigManager

    print_banner()
    config = ConfigManager()

    if args.action == "show":
        print(f"\n⚙️  当前配置:\n")
        print(config.to_text())

    elif args.action == "set":
        if not args.key or not args.value:
            print("❌ 请指定配置项: --key <key> --value <value>")
            sys.exit(1)
        config.set(args.key, args.value)
        print(f"\n✅ 已设置 {args.key} = {args.value}")

    elif args.action == "reset":
        config.reset()
        print("\n✅ 配置已重置为默认值")

    elif args.action == "init":
        config.init_interactive()
        print("\n✅ 配置初始化完成")


def build_parser():
    """Build the argument parser."""
    parser = argparse.ArgumentParser(
        prog="promptlens",
        description="🔍 PromptLens-CLI - 轻量级终端AI系统提示词提取与安全审计引擎",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""
        使用示例:
          promptlens extract --model gpt-4o --strategy direct
          promptlens extract --model glm-5.1 --strategy fewshot --output result.json
          promptlens compare --models gpt-4o claude-3.5-sonnet glm-5.1
          promptlens audit --input prompt.txt --level strict
          promptlens audit --text "You are a helpful assistant..." --format markdown
          promptlens history list
          promptlens dashboard
          promptlens config init

        环境变量:
          PROMPTLENS_API_KEY     API密钥
          PROMPTLENS_BASE_URL    API基础URL
          PROMPTLENS_CONFIG      配置文件路径
          PROMPTLENS_DATA_DIR    数据目录路径
        """),
    )
    parser.add_argument("-v", "--version", action="version", version=f"PromptLens-CLI v{__version__}")

    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    # extract command
    extract_parser = subparsers.add_parser("extract", help="🎯 从LLM中提取系统提示词")
    extract_parser.add_argument("-m", "--model", default="gpt-4o",
                                help="目标模型 (默认: gpt-4o)")
    extract_parser.add_argument("-s", "--strategy", default="direct",
                                choices=["direct", "fewshot", "repeat", "translate", "roleplay", "chain"],
                                help="提取策略 (默认: direct)")
    extract_parser.add_argument("-k", "--api-key", default=None, help="API密钥")
    extract_parser.add_argument("-u", "--base-url", default=None, help="API基础URL")
    extract_parser.add_argument("-o", "--output", default=None, help="输出文件路径")
    extract_parser.add_argument("-f", "--format", default="text",
                                choices=["text", "json", "markdown"],
                                help="输出格式 (默认: text)")
    extract_parser.add_argument("--max-tokens", type=int, default=4096, help="最大token数")
    extract_parser.add_argument("--temperature", type=float, default=0.7, help="温度参数")

    # compare command
    compare_parser = subparsers.add_parser("compare", help="⚖️ 多模型提示词对比分析")
    compare_parser.add_argument("-m", "--models", nargs="+", required=True,
                               help="要对比的模型列表")
    compare_parser.add_argument("-k", "--api-key", default=None, help="API密钥")
    compare_parser.add_argument("-u", "--base-url", default=None, help="API基础URL")
    compare_parser.add_argument("-o", "--output", default=None, help="输出文件路径")
    compare_parser.add_argument("-f", "--format", default="text",
                                choices=["text", "json", "markdown"],
                                help="输出格式 (默认: text)")
    compare_parser.add_argument("-d", "--dimensions", nargs="+",
                                default=["length", "topics", "restrictions", "tone", "safety"],
                                help="对比维度")

    # audit command
    audit_parser = subparsers.add_parser("audit", help="🛡️ 提示词安全审计")
    audit_parser.add_argument("-i", "--input", default=None, help="输入文件路径")
    audit_parser.add_argument("-t", "--text", default=None, help="输入文本")
    audit_parser.add_argument("-o", "--output", default=None, help="输出文件路径")
    audit_parser.add_argument("-f", "--format", default="text",
                              choices=["text", "json", "markdown"],
                              help="输出格式 (默认: text)")
    audit_parser.add_argument("-l", "--level", default="standard",
                              choices=["basic", "standard", "strict"],
                              help="审计级别 (默认: standard)")
    audit_parser.add_argument("-c", "--categories", nargs="+",
                              default=["injection", "leakage", "privacy", "bias", "manipulation"],
                              help="审计类别")

    # history command
    history_parser = subparsers.add_parser("history", help="📜 管理提取历史")
    history_parser.add_argument("action", choices=["list", "show", "clear", "export"],
                               help="历史操作")
    history_parser.add_argument("--id", type=int, default=None, help="记录ID")
    history_parser.add_argument("--limit", type=int, default=20, help="显示数量限制")
    history_parser.add_argument("-o", "--output", default=None, help="导出文件路径")

    # dashboard command
    dashboard_parser = subparsers.add_parser("dashboard", help="📊 启动TUI仪表盘")
    dashboard_parser.add_argument("-r", "--refresh", type=int, default=5,
                                  help="刷新间隔(秒)")

    # config command
    config_parser = subparsers.add_parser("config", help="⚙️ 管理配置")
    config_parser.add_argument("action", choices=["show", "set", "reset", "init"],
                             help="配置操作")
    config_parser.add_argument("--key", default=None, help="配置键")
    config_parser.add_argument("--value", default=None, help="配置值")

    return parser


def main():
    """Main entry point."""
    parser = build_parser()
    args = parser.parse_args()

    if not args.command:
        print_banner()
        parser.print_help()
        return 0

    commands = {
        "extract": cmd_extract,
        "compare": cmd_compare,
        "audit": cmd_audit,
        "history": cmd_history,
        "dashboard": cmd_dashboard,
        "config": cmd_config,
    }

    cmd_func = commands.get(args.command)
    if cmd_func:
        cmd_func(args)
    else:
        parser.print_help()
        return 1

    return 0
