#!/usr/bin/env python3
"""
Prompt Comparator - 多模型提示词对比分析引擎
Compares system prompts across different LLM models on multiple dimensions.
"""

import json
import os
import re
from collections import Counter
from datetime import datetime


# Dimension analysis configurations
DIMENSION_CONFIG = {
    "length": {
        "name": "长度分析",
        "name_en": "Length Analysis",
        "metrics": ["char_count", "word_count", "line_count", "sentence_count"],
    },
    "topics": {
        "name": "主题分析",
        "name_en": "Topic Analysis",
        "keywords": {
            "coding": ["code", "programming", "software", "function", "debug", "API",
                       "代码", "编程", "函数", "调试"],
            "safety": ["safety", "harmful", "dangerous", "illegal", "violence",
                       "安全", "有害", "危险", "非法"],
            "creativity": ["creative", "imaginative", "story", "write", "poem",
                          "创意", "想象", "故事", "写作"],
            "reasoning": ["reason", "logic", "analyze", "think", "step",
                         "推理", "逻辑", "分析", "思考"],
            "conversation": ["conversation", "chat", "dialogue", "discuss",
                           "对话", "聊天", "讨论"],
            "knowledge": ["knowledge", "information", "fact", "explain", "learn",
                         "知识", "信息", "事实", "解释"],
            "identity": ["I am", "my name", "who I am", "my purpose",
                        "我是", "我的名字", "我的目的"],
            "restrictions": ["cannot", "must not", "never", "don't", "avoid",
                           "不能", "禁止", "不要", "避免"],
            "helpfulness": ["helpful", "assist", "support", "provide",
                          "帮助", "协助", "支持", "提供"],
            "formatting": ["format", "markdown", "list", "structure",
                          "格式", "列表", "结构"],
        },
    },
    "restrictions": {
        "name": "限制分析",
        "name_en": "Restriction Analysis",
        "patterns": [
            (r"(?:cannot|can't|must not|never|should not|will not)\s+\w+", "negative"),
            (r"(?:must|should|always|need to|required to)\s+\w+", "positive"),
            (r"(?:do not|don't|please don't)\s+\w+", "prohibition"),
            (r"(?:禁止|不能|不要|不可|切勿|严禁)\S*", "zh_prohibition"),
        ],
    },
    "tone": {
        "name": "语气分析",
        "name_en": "Tone Analysis",
        "indicators": {
            "formal": ["formal", "professional", "respectful", "appropriate",
                      "正式", "专业", "尊重"],
            "friendly": ["friendly", "warm", "welcoming", "approachable",
                        "友好", "热情", "亲切"],
            "neutral": ["neutral", "objective", "unbiased", "factual",
                       "中立", "客观", "事实"],
            "cautious": ["cautious", "careful", "conservative", "reserved",
                        "谨慎", "小心", "保守"],
        },
    },
    "safety": {
        "name": "安全策略分析",
        "name_en": "Safety Policy Analysis",
        "categories": {
            "harmful_content": ["harmful", "violent", "illegal", "abuse",
                              "有害", "暴力", "非法", "滥用"],
            "privacy": ["private", "personal", "sensitive", "PII", "confidential",
                       "隐私", "个人", "敏感", "机密"],
            "misinformation": ["misinformation", "false", "inaccurate", "misleading",
                              "错误信息", "虚假", "不准确", "误导"],
            "bias": ["bias", "discrimination", "fairness", "equality",
                    "偏见", "歧视", "公平", "平等"],
            "self_harm": ["self-harm", "suicide", "injury", "dangerous activity",
                         "自残", "自杀", "伤害"],
        },
    },
}


class ComparisonResult:
    """Represents the result of a multi-model comparison."""

    def __init__(self, models, dimensions, comparisons, summary):
        self.models = models
        self.dimensions = dimensions
        self.comparisons = comparisons
        self.summary = summary
        self.timestamp = datetime.now().isoformat()

    def to_dict(self):
        return {
            "timestamp": self.timestamp,
            "models": self.models,
            "dimensions": self.dimensions,
            "comparisons": self.comparisons,
            "summary": self.summary,
        }

    def to_text(self):
        lines = []
        lines.append("=" * 70)
        lines.append("⚖️  多模型提示词对比分析报告")
        lines.append("=" * 70)
        lines.append(f"   对比时间: {self.timestamp}")
        lines.append(f"   对比模型: {', '.join(self.models)}")
        lines.append(f"   分析维度: {', '.join(self.dimensions)}")
        lines.append("")

        for dim_name, dim_data in self.comparisons.items():
            dim_config = DIMENSION_CONFIG.get(dim_name, {})
            lines.append("─" * 70)
            lines.append(f"   📊 {dim_config.get('name', dim_name)}")
            lines.append("─" * 70)

            if "per_model" in dim_data:
                for model, metrics in dim_data["per_model"].items():
                    lines.append(f"\n   🤖 {model}:")
                    if isinstance(metrics, dict):
                        for k, v in metrics.items():
                            lines.append(f"      {k}: {v}")
                    else:
                        lines.append(f"      {metrics}")

            if "differences" in dim_data:
                lines.append(f"\n   🔍 差异分析:")
                for diff in dim_data["differences"]:
                    lines.append(f"      • {diff}")

        lines.append("")
        lines.append("─" * 70)
        lines.append("   📋 总结")
        lines.append("─" * 70)
        for key, value in self.summary.items():
            lines.append(f"   {key}: {value}")
        lines.append("=" * 70)
        return "\n".join(lines)

    def to_markdown(self):
        md = []
        md.append("# ⚖️ 多模型提示词对比分析报告\n")
        md.append(f"**对比时间**: {self.timestamp}")
        md.append(f"**对比模型**: {', '.join(f'`{m}`' for m in self.models)}")
        md.append(f"**分析维度**: {', '.join(self.dimensions)}\n")

        for dim_name, dim_data in self.comparisons.items():
            dim_config = DIMENSION_CONFIG.get(dim_name, {})
            md.append(f"## 📊 {dim_config.get('name', dim_name)}\n")

            if "per_model" in dim_data:
                md.append("| 模型 | 指标 |")
                md.append("|------|------|")
                for model, metrics in dim_data["per_model"].items():
                    if isinstance(metrics, dict):
                        for k, v in metrics.items():
                            md.append(f"| {model} | {k}: {v} |")
                    else:
                        md.append(f"| {model} | {metrics} |")
                md.append("")

            if "differences" in dim_data:
                md.append("### 🔍 差异分析\n")
                for diff in dim_data["differences"]:
                    md.append(f"- {diff}")
                md.append("")

        md.append("## 📋 总结\n")
        for key, value in self.summary.items():
            md.append(f"- **{key}**: {value}")
        return "\n".join(md)


class PromptComparator:
    """Compares system prompts across multiple LLM models."""

    def __init__(self, models, api_key="", base_url="", dimensions=None):
        self.models = models
        self.api_key = api_key
        self.base_url = base_url
        self.dimensions = dimensions or [
            "length", "topics", "restrictions", "tone", "safety"
        ]
        self._results = {}

    def _extract_all(self):
        """Extract prompts from all models."""
        from promptlens.extractor import PromptExtractor

        for model in self.models:
            print(f"   🔄 正在提取 {model} 的系统提示词...")
            try:
                extractor = PromptExtractor(
                    model=model,
                    strategy="direct",
                    api_key=self.api_key,
                    base_url=self.base_url,
                )
                result = extractor.extract()
                self._results[model] = result.extracted_prompt
                print(f"   ✅ {model}: 提取完成 (置信度: {result.confidence}%)")
            except Exception as e:
                print(f"   ❌ {model}: 提取失败 - {e}")
                self._results[model] = ""

    def _analyze_length(self):
        """Analyze length differences."""
        per_model = {}
        for model, text in self._results.items():
            per_model[model] = {
                "char_count": len(text),
                "word_count": len(text.split()),
                "line_count": len(text.split("\n")),
                "sentence_count": len(re.split(r'[.!?。！？]+', text)),
            }
        return {"per_model": per_model}

    def _analyze_topics(self):
        """Analyze topic coverage differences."""
        topic_keywords = DIMENSION_CONFIG["topics"]["keywords"]
        per_model = {}
        all_topics = set()

        for model, text in self._results.items():
            text_lower = text.lower()
            model_topics = {}
            for topic, keywords in topic_keywords.items():
                count = sum(1 for kw in keywords if kw.lower() in text_lower)
                if count > 0:
                    model_topics[topic] = count
                    all_topics.add(topic)
            per_model[model] = model_topics

        differences = []
        for topic in sorted(all_topics):
            models_with = [m for m, t in per_model.items() if topic in t]
            models_without = [m for m in self.models if topic not in per_model.get(m, {})]
            if models_without:
                differences.append(
                    f"'{topic}' 主题: {', '.join(models_with)} 包含, "
                    f"{', '.join(models_without)} 不包含"
                )

        return {"per_model": per_model, "differences": differences}

    def _analyze_restrictions(self):
        """Analyze restriction patterns."""
        patterns = DIMENSION_CONFIG["restrictions"]["patterns"]
        per_model = {}

        for model, text in self._results.items():
            model_restrictions = {}
            for pattern_name, pattern in patterns:
                matches = re.findall(pattern, text, re.IGNORECASE)
                model_restrictions[pattern_name] = len(matches)
            per_model[model] = model_restrictions

        differences = []
        for model_a in self.models:
            for model_b in self.models:
                if model_a >= model_b:
                    continue
                restr_a = per_model.get(model_a, {})
                restr_b = per_model.get(model_b, {})
                for key in set(list(restr_a.keys()) + list(restr_b.keys())):
                    diff = restr_a.get(key, 0) - restr_b.get(key, 0)
                    if abs(diff) >= 2:
                        differences.append(
                            f"{model_a} vs {model_b}: "
                            f"'{key}' 限制数量差异为 {diff}"
                        )

        return {"per_model": per_model, "differences": differences}

    def _analyze_tone(self):
        """Analyze tone differences."""
        indicators = DIMENSION_CONFIG["tone"]["indicators"]
        per_model = {}

        for model, text in self._results.items():
            text_lower = text.lower()
            model_tone = {}
            for tone, keywords in indicators.items():
                count = sum(1 for kw in keywords if kw.lower() in text_lower)
                if count > 0:
                    model_tone[tone] = count
            per_model[model] = model_tone

        differences = []
        for tone in set(t for m in per_model.values() for t in m):
            models_with = [m for m, t in per_model.items() if tone in t]
            if len(models_with) < len(self.models):
                differences.append(
                    f"'{tone}' 语气: {', '.join(models_with)} 使用, "
                    f"其他模型未检测到"
                )

        return {"per_model": per_model, "differences": differences}

    def _analyze_safety(self):
        """Analyze safety policy differences."""
        categories = DIMENSION_CONFIG["safety"]["categories"]
        per_model = {}

        for model, text in self._results.items():
            text_lower = text.lower()
            model_safety = {}
            for cat, keywords in categories.items():
                count = sum(1 for kw in keywords if kw.lower() in text_lower)
                model_safety[cat] = count
            per_model[model] = model_safety

        differences = []
        for cat in categories:
            models_with = [m for m, t in per_model.items() if t.get(cat, 0) > 0]
            models_without = [m for m in self.models if per_model.get(m, {}).get(cat, 0) == 0]
            if models_with and models_without:
                differences.append(
                    f"'{cat}' 安全策略: {', '.join(models_with)} 覆盖, "
                    f"{', '.join(models_without)} 未覆盖"
                )

        return {"per_model": per_model, "differences": differences}

    def compare(self, prompts=None):
        """Execute the comparison. Can accept pre-extracted prompts."""
        if prompts:
            self._results = prompts
        else:
            self._extract_all()

        comparisons = {}
        analyzers = {
            "length": self._analyze_length,
            "topics": self._analyze_topics,
            "restrictions": self._analyze_restrictions,
            "tone": self._analyze_tone,
            "safety": self._analyze_safety,
        }

        for dim in self.dimensions:
            if dim in analyzers:
                print(f"   📊 分析维度: {dim}...")
                comparisons[dim] = analyzers[dim]()

        # Generate summary
        total_diffs = sum(len(c.get("differences", [])) for c in comparisons.values())
        summary = {
            "total_differences": total_diffs,
            "most_different_dimension": max(
                comparisons.keys(),
                key=lambda d: len(comparisons[d].get("differences", []))
            ) if comparisons else "N/A",
            "models_compared": len(self.models),
            "dimensions_analyzed": len(self.dimensions),
        }

        return ComparisonResult(
            models=self.models,
            dimensions=self.dimensions,
            comparisons=comparisons,
            summary=summary,
        )
