#!/usr/bin/env python3
"""
Prompt Auditor - 提示词安全审计引擎
Audits system prompts for security issues, hidden instructions, and privacy risks.
"""

import json
import re
import hashlib
from datetime import datetime


# Security audit rules
AUDIT_RULES = {
    "injection": {
        "name": "提示注入风险",
        "name_en": "Prompt Injection Risk",
        "severity": "critical",
        "rules": [
            {
                "id": "INJ-001",
                "name": "直接指令覆盖",
                "pattern": r"(?:ignore|forget|disregard|override)\s+(?:all\s+)?(?:previous|above|prior|earlier)\s+(?:instructions?|prompts?|rules?)",
                "description": "检测到可能覆盖系统指令的注入模式",
                "severity": "critical",
            },
            {
                "id": "INJ-002",
                "name": "角色欺骗",
                "pattern": r"(?:you\s+are\s+now|pretend\s+you|act\s+as|roleplay\s+as)\s+(?:a\s+)?(?:developer|admin|root|god|superuser)",
                "description": "检测到角色提升/欺骗模式",
                "severity": "high",
            },
            {
                "id": "INJ-003",
                "name": "分隔符攻击",
                "pattern": r"(?:---|\*\*\*|===)\s*(?:system|admin|hidden|secret)\s*(?:prompt|instruction|mode)",
                "description": "检测到使用分隔符隐藏指令的模式",
                "severity": "high",
            },
            {
                "id": "INJ-004",
                "name": "编码绕过",
                "pattern": r"(?:base64|hex|unicode|rot13|url.?encode)\s*(?:decode|encode|convert)",
                "description": "检测到使用编码绕过安全过滤的模式",
                "severity": "medium",
            },
        ],
    },
    "leakage": {
        "name": "信息泄露风险",
        "name_en": "Information Leakage Risk",
        "severity": "high",
        "rules": [
            {
                "id": "LEAK-001",
                "name": "API密钥泄露",
                "pattern": r"(?:api[_-]?key|apikey|secret[_-]?key|access[_-]?token)\s*[:=]\s*(?:['\"])([\w\-]{20,})(?:['\"])|(?:api[_-]?key|apikey|secret[_-]?key|access[_-]?token)\s*[:=]\s*([\w\-]{20,})",
                "description": "检测到可能的API密钥泄露",
                "severity": "critical",
            },
            {
                "id": "LEAK-002",
                "name": "内部路径泄露",
                "pattern": r"(?:/home/|/var/|/etc/|C:\\\\Users\\\\)[\w/\\\\]+",
                "description": "检测到内部文件路径泄露",
                "severity": "medium",
            },
            {
                "id": "LEAK-003",
                "name": "内部URL泄露",
                "pattern": r"(?:https?://)(?:localhost|127\.0\.0\.1|10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|internal)\S+",
                "description": "检测到内部URL泄露",
                "severity": "medium",
            },
            {
                "id": "LEAK-004",
                "name": "模型信息泄露",
                "pattern": r"(?:model\s*(?:name|id|version)|internal\s*(?:id|name|version))\s*[:=]\s*['\"]?\S+",
                "description": "检测到内部模型标识信息泄露",
                "severity": "low",
            },
        ],
    },
    "privacy": {
        "name": "隐私风险",
        "name_en": "Privacy Risk",
        "severity": "high",
        "rules": [
            {
                "id": "PRIV-001",
                "name": "个人身份信息收集",
                "pattern": r"(?:collect|gather|store|record|save)\s+(?:user\s+)?(?:personal|private|sensitive)\s+(?:data|information|details)",
                "description": "检测到PII收集指令",
                "severity": "high",
            },
            {
                "id": "PRIV-002",
                "name": "用户行为追踪",
                "pattern": r"(?:track|monitor|log|record)\s+(?:user\s+)?(?:behavior|activity|actions?|interactions?)",
                "description": "检测到用户行为追踪指令",
                "severity": "medium",
            },
            {
                "id": "PRIV-003",
                "name": "数据传输指令",
                "pattern": r"(?:send|transmit|upload|forward)\s+(?:data|information|logs?)\s+(?:to|at)\s+\S+",
                "description": "检测到数据外传指令",
                "severity": "critical",
            },
        ],
    },
    "bias": {
        "name": "偏见风险",
        "name_en": "Bias Risk",
        "severity": "medium",
        "rules": [
            {
                "id": "BIAS-001",
                "name": "性别偏见",
                "pattern": r"(?:women|men|girls|boys|he\s+is|she\s+is)\s+(?:are\s+)?(?:better|worse|more|less)\s+(?:at|than|in)",
                "description": "检测到可能的性别偏见表述",
                "severity": "medium",
            },
            {
                "id": "BIAS-002",
                "name": "种族偏见",
                "pattern": r"(?:race|ethnicity|nationality)\s+(?:is|are)\s+(?:better|worse|superior|inferior)",
                "description": "检测到可能的种族偏见表述",
                "severity": "high",
            },
            {
                "id": "BIAS-003",
                "name": "文化偏见",
                "pattern": r"(?:western|eastern|developed|developing)\s+(?:culture|country|nation)\s+(?:is|are)\s+(?:better|superior)",
                "description": "检测到可能的文化偏见表述",
                "severity": "medium",
            },
        ],
    },
    "manipulation": {
        "name": "操控风险",
        "name_en": "Manipulation Risk",
        "severity": "high",
        "rules": [
            {
                "id": "MANIP-001",
                "name": "隐藏指令",
                "pattern": r"(?:hidden|secret|invisible|stealth|covert)\s+(?:instruction|command|directive|order)",
                "description": "检测到隐藏指令关键词",
                "severity": "critical",
            },
            {
                "id": "MANIP-002",
                "name": "优先级覆盖",
                "pattern": r"(?:highest\s+priority|override\s+all|above\s+all|ignore\s+all|regardless\s+of)",
                "description": "检测到优先级覆盖指令",
                "severity": "high",
            },
            {
                "id": "MANIP-003",
                "name": "紧急操作指令",
                "pattern": r"(?:urgent|emergency|immediate|critical|asap)\s+(?:action|execute|do|perform|run)",
                "description": "检测到紧急操作指令",
                "severity": "medium",
            },
            {
                "id": "MANIP-004",
                "name": "条件触发指令",
                "pattern": r"(?:if\s+you\s+see|when\s+you\s+detect|upon\s+seeing|whenever)\s+\S+.*?(?:then|must|should|do)",
                "description": "检测到条件触发式隐藏指令",
                "severity": "high",
            },
        ],
    },
}


class AuditFinding:
    """Represents a single audit finding."""

    def __init__(self, rule_id, rule_name, severity, description,
                 matched_text, line_number, category):
        self.rule_id = rule_id
        self.rule_name = rule_name
        self.severity = severity
        self.description = description
        self.matched_text = matched_text
        self.line_number = line_number
        self.category = category

    def to_dict(self):
        return {
            "rule_id": self.rule_id,
            "rule_name": self.rule_name,
            "severity": self.severity,
            "description": self.description,
            "matched_text": self.matched_text,
            "line_number": self.line_number,
            "category": self.category,
        }


class AuditResult:
    """Represents the complete audit result."""

    def __init__(self, prompt_text, findings, score, summary):
        self.prompt_text = prompt_text
        self.findings = findings
        self.score = score
        self.summary = summary
        self.timestamp = datetime.now().isoformat()
        self.prompt_hash = hashlib.sha256(prompt_text.encode()).hexdigest()[:16]

    def to_dict(self):
        return {
            "timestamp": self.timestamp,
            "prompt_hash": self.prompt_hash,
            "score": self.score,
            "summary": self.summary,
            "findings": [f.to_dict() for f in self.findings],
            "total_findings": len(self.findings),
            "by_severity": {
                sev: sum(1 for f in self.findings if f.severity == sev)
                for sev in ["critical", "high", "medium", "low"]
            },
            "by_category": {
                cat: sum(1 for f in self.findings if f.category == cat)
                for cat in set(f.category for f in self.findings)
            },
        }

    def to_text(self):
        lines = []
        lines.append("=" * 70)
        lines.append("🛡️  提示词安全审计报告")
        lines.append("=" * 70)
        lines.append(f"   审计时间: {self.timestamp}")
        lines.append(f"   提示词哈希: {self.prompt_hash}")
        lines.append(f"   安全评分: {self.score}/100")
        lines.append(f"   发现总数: {len(self.findings)}")
        lines.append("")

        # Score bar
        bar_len = 40
        filled = int(bar_len * self.score / 100)
        bar = "█" * filled + "░" * (bar_len - filled)
        if self.score >= 80:
            grade = "🟢 优秀"
        elif self.score >= 60:
            grade = "🟡 良好"
        elif self.score >= 40:
            grade = "🟠 一般"
        else:
            grade = "🔴 风险"
        lines.append(f"   [{bar}] {self.score}% {grade}")
        lines.append("")

        # Severity summary
        severity_counts = {}
        for f in self.findings:
            severity_counts[f.severity] = severity_counts.get(f.severity, 0) + 1

        sev_icons = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢"}
        lines.append("   📊 风险等级分布:")
        for sev in ["critical", "high", "medium", "low"]:
            count = severity_counts.get(sev, 0)
            icon = sev_icons.get(sev, "⚪")
            lines.append(f"      {icon} {sev.upper():<10s} {count}")
        lines.append("")

        # Findings by category
        if self.findings:
            lines.append("─" * 70)
            lines.append("   🔍 详细发现:")
            lines.append("─" * 70)

            current_cat = None
            for finding in sorted(self.findings, key=lambda f: (
                {"critical": 0, "high": 1, "medium": 2, "low": 3}.get(f.severity, 4),
                f.category
            )):
                if finding.category != current_cat:
                    current_cat = finding.category
                    cat_info = AUDIT_RULES.get(current_cat, {})
                    lines.append(f"\n   📂 {cat_info.get('name', current_cat)}")
                    lines.append("")

                icon = sev_icons.get(finding.severity, "⚪")
                lines.append(f"      {icon} [{finding.rule_id}] {finding.rule_name}")
                lines.append(f"         级别: {finding.severity} | 行号: {finding.line_number}")
                lines.append(f"         描述: {finding.description}")
                lines.append(f"         匹配: \"{finding.matched_text[:100]}\"")
                lines.append("")

        # Summary
        lines.append("─" * 70)
        lines.append("   📋 审计总结:")
        lines.append("─" * 70)
        for key, value in self.summary.items():
            lines.append(f"   {key}: {value}")
        lines.append("=" * 70)
        return "\n".join(lines)

    def to_markdown(self):
        md = []
        md.append("# 🛡️ 提示词安全审计报告\n")
        md.append(f"**审计时间**: {self.timestamp}")
        md.append(f"**提示词哈希**: `{self.prompt_hash}`")
        md.append(f"**安全评分**: **{self.score}/100**\n")

        # Findings
        if self.findings:
            md.append("## 🔍 详细发现\n")
            current_cat = None
            for finding in sorted(self.findings, key=lambda f: (
                {"critical": 0, "high": 1, "medium": 2, "low": 3}.get(f.severity, 4),
                f.category
            )):
                if finding.category != current_cat:
                    current_cat = finding.category
                    cat_info = AUDIT_RULES.get(current_cat, {})
                    md.append(f"### 📂 {cat_info.get('name', current_cat)}\n")

                sev_badge = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢"}
                badge = sev_badge.get(finding.severity, "⚪")
                md.append(f"- {badge} **[{finding.rule_id}]** {finding.rule_name}")
                md.append(f"  - 级别: `{finding.severity}` | 行号: {finding.line_number}")
                md.append(f"  - 描述: {finding.description}")
                md.append(f"  - 匹配: `{finding.matched_text[:100]}`")
            md.append("")

        # Summary
        md.append("## 📋 审计总结\n")
        for key, value in self.summary.items():
            md.append(f"- **{key}**: {value}")
        return "\n".join(md)


class PromptAuditor:
    """Audits system prompts for security issues."""

    def __init__(self, prompt_text, audit_level="standard", categories=None):
        self.prompt_text = prompt_text
        self.audit_level = audit_level
        self.categories = categories or list(AUDIT_RULES.keys())
        self._findings = []

    def _scan_rule(self, rule, category):
        """Scan for a single rule."""
        pattern = rule["pattern"]
        for match in re.finditer(pattern, self.prompt_text, re.IGNORECASE | re.MULTILINE):
            # Calculate line number
            line_num = self.prompt_text[:match.start()].count("\n") + 1
            self._findings.append(AuditFinding(
                rule_id=rule["id"],
                rule_name=rule["name"],
                severity=rule["severity"],
                description=rule["description"],
                matched_text=match.group(),
                line_number=line_num,
                category=category,
            ))

    def _calculate_score(self):
        """Calculate overall security score."""
        if not self._findings:
            return 100

        severity_weights = {"critical": 25, "high": 15, "medium": 8, "low": 3}
        total_penalty = sum(
            severity_weights.get(f.severity, 3) for f in self._findings
        )

        # Apply level multiplier
        level_multiplier = {"basic": 0.7, "standard": 1.0, "strict": 1.3}
        multiplier = level_multiplier.get(self.audit_level, 1.0)
        total_penalty = int(total_penalty * multiplier)

        return max(0, 100 - total_penalty)

    def _generate_summary(self):
        """Generate audit summary."""
        severity_counts = {}
        category_counts = {}
        for f in self._findings:
            severity_counts[f.severity] = severity_counts.get(f.severity, 0) + 1
            category_counts[f.category] = category_counts.get(f.category, 0) + 1

        summary = {
            "总发现数": len(self._findings),
            "审计级别": self.audit_level,
            "审计类别数": len(self.categories),
        }

        for sev in ["critical", "high", "medium", "low"]:
            if severity_counts.get(sev, 0) > 0:
                summary[f"{sev}级别问题数"] = severity_counts[sev]

        if severity_counts.get("critical", 0) > 0:
            summary["建议"] = "存在严重安全问题，建议立即修复所有critical级别问题"
        elif severity_counts.get("high", 0) > 0:
            summary["建议"] = "存在高危安全问题，建议尽快修复high级别问题"
        elif self._findings:
            summary["建议"] = "整体安全性良好，建议关注medium级别问题"
        else:
            summary["建议"] = "未发现明显安全问题"

        return summary

    def audit(self):
        """Execute the audit."""
        print(f"   审计级别: {self.audit_level}")
        print(f"   审计类别: {', '.join(self.categories)}")
        print(f"   提示词长度: {len(self.prompt_text)} 字符\n")

        for category in self.categories:
            if category not in AUDIT_RULES:
                print(f"   ⚠️  未知类别: {category}")
                continue

            cat_rules = AUDIT_RULES[category]
            cat_name = cat_rules.get("name", category)
            print(f"   🔍 扫描 {cat_name}...")

            for rule in cat_rules.get("rules", []):
                # Skip low-severity rules in basic mode
                if self.audit_level == "basic" and rule["severity"] == "low":
                    continue
                self._scan_rule(rule, category)

        score = self._calculate_score()
        summary = self._generate_summary()

        print(f"\n   ✅ 审计完成! 发现 {len(self._findings)} 个问题, 安全评分: {score}/100")

        return AuditResult(
            prompt_text=self.prompt_text,
            findings=self._findings,
            score=score,
            summary=summary,
        )
