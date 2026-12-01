"""Optional narrative openings, rendered outside the teaching article."""
import json
from html import escape

from site_paths import SITE

STORIES = json.loads((SITE / "lesson-stories.json").read_text(encoding="utf-8"))


def remove_legacy_story(article):
    """Migrate Lesson 1's old scene; retain its technical explanation verbatim."""
    heading = next((node for node in article.select("h2")
                    if node.get_text().startswith("Optional story â€”")), None)
    if heading is None:
        return
    for sibling in list(heading.next_siblings):
        if getattr(sibling, "name", None) == "h2":
            break
        if getattr(sibling, "name", None) in ("p", "blockquote"):
            if sibling.get_text().startswith("The machine can generate language."):
                continue
            sibling.decompose()
    heading.decompose()


def opening(lesson):
    story = STORIES.get(str(lesson))
    if story is None:
        return None
    return f'''<details class="lesson-story" id="story-opening" open data-temporal-component>
      <summary><span>Optional workshop story</span><strong id="story-title">{escape(story["title"])}</strong></summary>
      <p>{escape(story["scene"])}</p></details>'''
