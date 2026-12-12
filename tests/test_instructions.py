from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SHARED = (
    "Communication", "Claims and evidence", "Prose", "Comments",
    "Project conventions", "Plan documents", "Branches and pull requests",
)


def sections(path):
    text = (ROOT / path).read_text()
    if path == "claude/CLAUDE.md":
        text = text.replace("Omit agent signatures and agent co-author trailers from commit messages.\n", "")
    parts = re.split(r"^#{1,2} (.+)$", text, flags=re.MULTILINE)
    return dict(zip(parts[1::2], parts[2::2]))


class InstructionTests(unittest.TestCase):
    def test_shared_sections_match(self):
        codex = sections("codex/AGENTS.md")
        for path in ("claude/CLAUDE.md", "pi/AGENTS.md"):
            other = sections(path)
            for heading in SHARED:
                with self.subTest(path=path, heading=heading):
                    self.assertEqual(codex[heading].strip(), other[heading].strip())
