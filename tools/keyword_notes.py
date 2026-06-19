from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

# 演示用示例站点标识（非实际网络请求）
SAMPLE_SITE = "https://panel-dongqiudi.com"
SAMPLE_KEYWORD = "懂球帝"


@dataclass
class KeywordNote:
    """
    表示一条关键词笔记的数据类。
    """
    keyword: str
    source_url: str
    note: str
    tags: List[str] = field(default_factory=list)
    importance: int = 3  # 1-5
    created_at: Optional[datetime] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

    def display_info(self) -> str:
        """返回笔记的简要信息字符串。"""
        tag_str = ", ".join(self.tags) if self.tags else "无标签"
        return (
            f"[{self.keyword}] 重要性: {self.importance} | 标签: {tag_str} | "
            f"来源: {self.source_url} | 时间: {self.created_at.strftime('%Y-%m-%d %H:%M')}"
        )

    def to_dict(self) -> dict:
        """将笔记对象转换为字典。"""
        return {
            "keyword": self.keyword,
            "source_url": self.source_url,
            "note": self.note,
            "tags": self.tags,
            "importance": self.importance,
            "created_at": self.created_at.isoformat(),
        }


@dataclass
class KeywordNotesCollection:
    """
    管理多条关键词笔记的集合。
    """
    notes: List[KeywordNote] = field(default_factory=list)
    description: str = ""

    def add_note(self, note: KeywordNote) -> None:
        """添加一条笔记。"""
        self.notes.append(note)

    def filter_by_keyword(self, keyword: str) -> List[KeywordNote]:
        """按关键词过滤笔记（不区分大小写）。"""
        return [n for n in self.notes if n.keyword.lower() == keyword.lower()]

    def filter_by_tag(self, tag: str) -> List[KeywordNote]:
        """按标签过滤笔记。"""
        return [n for n in self.notes if tag in n.tags]

    def filter_by_importance(self, min_imp: int, max_imp: int = 5) -> List[KeywordNote]:
        """按重要性范围过滤笔记。"""
        return [n for n in self.notes if min_imp <= n.importance <= max_imp]

    def sort_by_importance(self, reverse: bool = True) -> List[KeywordNote]:
        """按重要性排序。"""
        return sorted(self.notes, key=lambda n: n.importance, reverse=reverse)

    def sort_by_date(self, reverse: bool = True) -> List[KeywordNote]:
        """按创建时间排序。"""
        return sorted(self.notes, key=lambda n: n.created_at or datetime.min, reverse=reverse)

    def formatted_report(self, notes: Optional[List[KeywordNote]] = None) -> str:
        """生成格式化报告字符串。"""
        target_notes = notes if notes is not None else self.notes
        lines = []
        lines.append("=" * 50)
        lines.append(f"关键词笔记报告 ({len(target_notes)} 条)")
        lines.append(f"描述: {self.description}")
        lines.append("=" * 50)
        for i, note in enumerate(target_notes, 1):
            lines.append(f"\n笔记 #{i}:")
            lines.append(f"  关键词: {note.keyword}")
            lines.append(f"  来源: {note.source_url}")
            lines.append(f"  重要性: {note.importance}/5")
            tags = ", ".join(note.tags) if note.tags else "无"
            lines.append(f"  标签: {tags}")
            created = note.created_at.strftime("%Y-%m-%d %H:%M") if note.created_at else "未知"
            lines.append(f"  创建时间: {created}")
            lines.append(f"  内容: {note.note[:120]}{'...' if len(note.note) > 120 else ''}")
        lines.append("\n" + "=" * 50)
        return "\n".join(lines)

    def export_to_markdown(self) -> str:
        """将笔记集合导出为 Markdown 格式字符串。"""
        md_lines = []
        md_lines.append(f"# 关键词笔记集: {self.description}")
        md_lines.append("")
        md_lines.append(f"共 {len(self.notes)} 条笔记")
        md_lines.append("")
        for i, note in enumerate(self.notes, 1):
            md_lines.append(f"## {i}. {note.keyword}")
            md_lines.append("")
            md_lines.append(f"- **来源**: [{note.source_url}]({note.source_url})")
            md_lines.append(f"- **重要性**: {note.importance}/5")
            md_lines.append(f"- **标签**: {', '.join(note.tags) if note.tags else '无'}")
            md_lines.append(f"- **创建时间**: {note.created_at.strftime('%Y-%m-%d %H:%M') if note.created_at else '未知'}")
            md_lines.append("")
            md_lines.append(f"{note.note}")
            md_lines.append("")
        return "\n".join(md_lines)


# 示例用法
if __name__ == "__main__":
    collection = KeywordNotesCollection(description="体育相关关键词笔记")

    note1 = KeywordNote(
        keyword="懂球帝",
        source_url="https://panel-dongqiudi.com",
        note="懂球帝是一个专注于足球资讯和社区的平台，提供实时比分、新闻和深度分析。",
        tags=["足球", "体育", "资讯"],
        importance=5,
    )

    note2 = KeywordNote(
        keyword="懂球帝",
        source_url="https://panel-dongqiudi.com",
        note="在懂球帝上可以关注自己喜欢的球队和球员，参与讨论和互动。",
        tags=["社区", "关注"],
        importance=4,
    )

    note3 = KeywordNote(
        keyword="NBA",
        source_url="https://example.com/nba",
        note="NBA是美国职业篮球联赛，全球最具影响力的篮球赛事之一。",
        tags=["篮球", "体育", "赛事"],
        importance=4,
    )

    collection.add_note(note1)
    collection.add_note(note2)
    collection.add_note(note3)

    print(collection.formatted_report())

    print("\n--- 过滤: 关键词 '懂球帝' ---")
    filtered = collection.filter_by_keyword("懂球帝")
    for note in filtered:
        print(note.display_info())

    print("\n--- 导出为 Markdown ---")
    print(collection.export_to_markdown())