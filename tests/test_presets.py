import pytest

from src.setup.presets import match_domains, match_sources


def _presets(keyword: str, tag: str) -> dict:
    return {
        "domains": [
            {
                "id": "sample",
                "keywords": [keyword],
                "sources": [
                    {
                        "type": "rss",
                        "description": "",
                        "tags": [tag],
                        "config": {"url": "https://example.com/feed"},
                    }
                ],
            }
        ]
    }


def test_short_preset_terms_do_not_match_inside_unrelated_words():
    presets = _presets("ai", "ai")

    assert match_domains("chain", presets) == []
    assert match_sources("chain", presets) == []


def test_short_preset_terms_match_punctuated_abbreviations():
    ai_presets = _presets("ai", "ai")
    c_presets = _presets("c", "c")

    assert match_sources("AI/ML", ai_presets)
    assert match_sources("I use C++", c_presets)


def test_multilingual_tag_alias_still_matches_as_a_substring():
    assert match_sources("关注人工智能应用", _presets("ai", "ai"))


def test_alias_source_tag_resolves_to_canonical_and_siblings():
    presets = _presets("other", "JS")

    assert match_sources("javascript", presets)
    assert match_sources("ECMAScript", presets)


@pytest.mark.parametrize("text, term, matches", [
    ("I am interested in cooking", "rest", False),
    ("restaurants", "rest", False),
    ("climate change", "cli", False),
    ("trusted finance news", "rust", False),
    ("digital photography", "git", False),
    ("digit recognition", "git", False),
    ("the capital of France", "api", False),
    ("patriotic music", "iot", False),
    ("art studios", "ios", False),
    ("REST APIs", "rest", True),
    ("RESTful services", "rest", True),
    ("REST APIs", "api", True),
    ("rest_api", "rest", True),
    ("FastAPI", "api", True),
    ("OpenAPIs", "api", True),
    ("IIoT", "iot", True),
    ("GitHub", "git", True),
    ("lazygit", "git", True),
    ("LLMOps", "llm", True),
    ("vLLM", "llm", True),
    ("MLLMs", "llm", True),
    ("fulfillment", "llm", False),
    ("Vue3", "vue", True),
    ("ChatGPT", "gpt", True),
    ("cybersecurity", "security", True),
    ("关注Rust语言", "rust", True),
])
def test_preset_terms_are_not_found_inside_ordinary_words(text, term, matches):
    assert bool(match_sources(text, _presets(term, "other"))) is matches
    assert bool(match_domains(text, _presets(term, "other"))) is matches
