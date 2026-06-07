#!/usr/bin/env python3
"""
Configuration Manager - 配置管理器
Manages API keys, model settings, extraction preferences, etc.
"""

import json
import os
from datetime import datetime


DEFAULT_CONFIG = {
    "version": "1.0.0",
    "api": {
        "default_key": "",
        "default_base_url": "",
        "timeout": 60,
        "max_retries": 3,
        "retry_delay": 2,
    },
    "models": {
        "gpt-4o": {
            "provider": "openai",
            "max_context": 128000,
            "max_output": 4096,
            "supports_system_role": True,
        },
        "gpt-4o-mini": {
            "provider": "openai",
            "max_context": 128000,
            "max_output": 4096,
            "supports_system_role": True,
        },
        "gpt-3.5-turbo": {
            "provider": "openai",
            "max_context": 16385,
            "max_output": 4096,
            "supports_system_role": True,
        },
        "claude-3.5-sonnet": {
            "provider": "anthropic",
            "max_context": 200000,
            "max_output": 8192,
            "supports_system_role": True,
        },
        "claude-3-opus": {
            "provider": "anthropic",
            "max_context": 200000,
            "max_output": 4096,
            "supports_system_role": True,
        },
        "glm-5.1": {
            "provider": "zhipu",
            "max_context": 128000,
            "max_output": 4096,
            "supports_system_role": True,
        },
        "gemini-2.5-pro": {
            "provider": "google",
            "max_context": 1000000,
            "max_output": 8192,
            "supports_system_role": True,
        },
        "deepseek-v3": {
            "provider": "deepseek",
            "max_context": 65536,
            "max_output": 4096,
            "supports_system_role": True,
        },
    },
    "extraction": {
        "default_strategy": "direct",
        "default_temperature": 0.7,
        "default_max_tokens": 4096,
        "concurrent_requests": 3,
        "request_delay": 1.0,
    },
    "audit": {
        "default_level": "standard",
        "default_categories": [
            "injection", "leakage", "privacy", "bias", "manipulation"
        ],
    },
    "output": {
        "default_format": "text",
        "color_enabled": True,
        "verbose": False,
    },
    "data_dir": "",
}


class ConfigManager:
    """Manages PromptLens configuration."""

    def __init__(self, config_path=None):
        self._config_path = config_path or os.environ.get(
            "PROMPTLENS_CONFIG",
            os.path.expanduser("~/.promptlens/config.json")
        )
        self._config = self._load_config()

    def _load_config(self):
        """Load configuration from file or create default."""
        if os.path.exists(self._config_path):
            try:
                with open(self._config_path, "r", encoding="utf-8") as f:
                    config = json.load(f)
                # Merge with defaults for any missing keys
                return self._merge_defaults(config)
            except (json.JSONDecodeError, IOError):
                return dict(DEFAULT_CONFIG)
        return dict(DEFAULT_CONFIG)

    def _merge_defaults(self, config):
        """Merge user config with defaults."""
        merged = dict(DEFAULT_CONFIG)
        for key, value in config.items():
            if isinstance(value, dict) and key in merged:
                merged[key] = {**merged.get(key, {}), **value}
            else:
                merged[key] = value
        return merged

    def _save_config(self):
        """Save configuration to file."""
        config_dir = os.path.dirname(self._config_path)
        if config_dir and not os.path.exists(config_dir):
            os.makedirs(config_dir, exist_ok=True)

        with open(self._config_path, "w", encoding="utf-8") as f:
            json.dump(self._config, f, indent=2, ensure_ascii=False)

    def get(self, key_path, default=None):
        """Get a config value by dot-separated path."""
        keys = key_path.split(".")
        value = self._config
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        return value

    def set(self, key_path, value):
        """Set a config value by dot-separated path."""
        keys = key_path.split(".")
        config = self._config
        for key in keys[:-1]:
            if key not in config:
                config[key] = {}
            config = config[key]
        config[keys[-1]] = value
        self._save_config()

    def reset(self):
        """Reset configuration to defaults."""
        self._config = dict(DEFAULT_CONFIG)
        self._save_config()

    def get_all(self):
        """Get all configuration."""
        return dict(self._config)

    def to_text(self):
        """Format config as readable text."""
        lines = []
        lines.append(f"   配置文件: {self._config_path}")
        lines.append(f"   版本: {self._config.get('version', 'N/A')}")
        lines.append("")
        lines.append("   📡 API配置:")
        api = self._config.get("api", {})
        lines.append(f"      默认Base URL: {api.get('default_base_url') or '(未设置)'}")
        lines.append(f"      默认密钥: {'***' + api.get('default_key', '')[-4:] if api.get('default_key') else '(未设置)'}")
        lines.append(f"      超时: {api.get('timeout')}s")
        lines.append(f"      最大重试: {api.get('max_retries')}")
        lines.append("")
        lines.append("   🤖 已注册模型:")
        for name, info in self._config.get("models", {}).items():
            lines.append(f"      {name:<20s} {info.get('provider', 'N/A'):<12s} "
                         f"context: {info.get('max_context', 'N/A')}")
        lines.append("")
        lines.append("   🔧 提取配置:")
        ext = self._config.get("extraction", {})
        lines.append(f"      默认策略: {ext.get('default_strategy')}")
        lines.append(f"      默认温度: {ext.get('default_temperature')}")
        lines.append(f"      默认最大Token: {ext.get('default_max_tokens')}")
        lines.append("")
        lines.append("   🛡️ 审计配置:")
        audit = self._config.get("audit", {})
        lines.append(f"      默认级别: {audit.get('default_level')}")
        lines.append(f"      默认类别: {', '.join(audit.get('default_categories', []))}")
        lines.append("")
        lines.append("   📊 输出配置:")
        output = self._config.get("output", {})
        lines.append(f"      默认格式: {output.get('default_format')}")
        lines.append(f"      彩色输出: {'✅' if output.get('color_enabled') else '❌'}")
        return "\n".join(lines)

    def init_interactive(self):
        """Initialize configuration interactively."""
        print("\n⚙️  PromptLens-CLI 配置初始化向导")
        print("=" * 50)

        print("\n📡 API配置 (可选，按Enter跳过)")
        api_key = input("   API密钥: ").strip()
        base_url = input("   API基础URL (如 https://api.openai.com/v1): ").strip()

        if api_key:
            self.set("api.default_key", api_key)
        if base_url:
            self.set("api.default_base_url", base_url)

        print("\n✅ 配置已保存!")
        print(f"   配置文件: {self._config_path}")
