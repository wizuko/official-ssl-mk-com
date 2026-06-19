from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

@dataclass
class KeywordNote:
    """Represents a single keyword note with metadata."""
    keyword: str
    description: str
    tags: List[str] = field(default_factory=list)
    url: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.now)

    def formatted_output(self, include_timestamp: bool = False) -> str:
        parts = [
            f"Keyword: {self.keyword}",
            f"Description: {self.description}",
        ]
        if self.tags:
            parts.append(f"Tags: {', '.join(self.tags)}")
        if self.url:
            parts.append(f"URL: {self.url}")
        if include_timestamp:
            parts.append(f"Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
        return "\n".join(parts) + "\n" + "-" * 40


@dataclass
class KeywordNotesCollection:
    """Collection of keyword notes with organizational utilities."""
    notes: List[KeywordNote] = field(default_factory=list)
    source_url: str = ""

    def add_note(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def find_by_keyword(self, keyword: str) -> Optional[KeywordNote]:
        for note in self.notes:
            if note.keyword.lower() == keyword.lower():
                return note
        return None

    def find_by_tag(self, tag: str) -> List[KeywordNote]:
        return [note for note in self.notes if tag.lower() in (t.lower() for t in note.tags)]

    def export_all_formatted(self, include_timestamp: bool = False) -> str:
        if not self.notes:
            return "No notes in collection."

        blocks = [note.formatted_output(include_timestamp) for note in self.notes]
        header = f"Keyword Notes Collection (source: {self.source_url})\n" + "=" * 50 + "\n"
        return header + "\n".join(blocks)

    def summary(self) -> str:
        total = len(self.notes)
        all_tags = set()
        for note in self.notes:
            all_tags.update(tag.lower() for tag in note.tags)
        return f"Total notes: {total} | Unique tags: {len(all_tags)} | Tags: {', '.join(sorted(all_tags))}"


# Example usage with demo data
def create_demo_collection() -> KeywordNotesCollection:
    collection = KeywordNotesCollection(source_url="https://official-ssl-mk.com")

    note1 = KeywordNote(
        keyword="mk体育",
        description="A sports platform offering real-time updates and match analysis.",
        tags=["sports", "live", "updates"],
        url="https://official-ssl-mk.com/sports"
    )

    note2 = KeywordNote(
        keyword="mk体育直播",
        description="Live streaming of various sports events with commentary.",
        tags=["streaming", "live", "sports"],
        url="https://official-ssl-mk.com/live"
    )

    note3 = KeywordNote(
        keyword="mk体育新闻",
        description="Latest sports news, transfers, and team updates.",
        tags=["news", "transfers", "sports"],
        url="https://official-ssl-mk.com/news"
    )

    collection.add_note(note1)
    collection.add_note(note2)
    collection.add_note(note3)

    return collection


if __name__ == "__main__":
    collection = create_demo_collection()

    print(collection.export_all_formatted(include_timestamp=True))
    print("\nCollection summary:")
    print(collection.summary())

    print("\nSearching for tag 'live':")
    live_notes = collection.find_by_tag("live")
    for note in live_notes:
        print(note.formatted_output())

    print("\nSearching for keyword 'mk体育':")
    found = collection.find_by_keyword("mk体育")
    if found:
        print(found.formatted_output())
    else:
        print("Keyword not found.")