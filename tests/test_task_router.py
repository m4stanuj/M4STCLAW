from m4stclaw.core.router import classify_task


def test_classify_speed_task():
    """Tasks requesting quick answers should route to speed chain."""
    speed_queries = [
        'what time is it',
        'convert 5km to miles',
        'who is the president of France',
        'give me a brief tldr'
    ]
    for q in speed_queries:
        assert classify_task(q) == "speed"

def test_classify_code_task():
    """Code-related queries should route to code chain."""
    code_queries = [
        'write a python function to sort a list',
        'fix this bug in my React component',
        'refactor this class to use async',
        'how to write an SQL query to join tables'
    ]
    for q in code_queries:
        assert classify_task(q) == "code"

def test_classify_research_task():
    """Research queries should route to research chain."""
    research_queries = [
        'deep dive into modern history',
        'latest developments in quantum computing',
        'market trends for AI startups',
        'research new cybersecurity threats'
    ]
    for q in research_queries:
        assert classify_task(q) == "research"


def test_tie_break_prefers_artifact_chain_over_write():
    """A prompt that is both a code task and a writing task must land on `code`."""
    # 'write' -> write(+1), 'sql' -> code(+1), 'database' -> code(+1)
    assert classify_task('write an SQL query against the database') == "code"


def test_tie_break_priority_is_deterministic_not_dict_order():
    """Tie-breaking must follow TASK_PRIORITY, not VALID_TASKS insertion order."""
    # 'fast' -> speed(+1) and 'scan' -> pentest(+1): an exact 1:1 tie.
    # VALID_TASKS lists `speed` first, so dict-order tie-breaking would return
    # `speed`. TASK_PRIORITY puts `pentest` above `speed`, so the artifact chain wins.
    assert classify_task('fast scan') == "pentest"

    # 'code' (+1) vs 'offline' (+1): code outranks offline in TASK_PRIORITY
    assert classify_task('run local code') == "code"


def test_priority_covers_every_valid_task():
    """Every routable chain must appear exactly once in TASK_PRIORITY."""
    from m4stclaw.core.router import TASK_PRIORITY, VALID_TASKS

    assert sorted(TASK_PRIORITY) == sorted(VALID_TASKS)
    assert len(set(TASK_PRIORITY)) == len(TASK_PRIORITY)


def test_keyword_boundaries():
    for prompt, task in [
        ("Use (C++), please.", "code"),
        ("C+++ is a label", "speed"),
        ("The file is named widgetc++", "speed"),
        ("SQL, please!", "code"),
        ("This shell has a pythonista theme", "speed"),
        ("Can we DEEP DIVE into gardening?", "research"),
        ("", "speed"),
    ]:
        assert classify_task(prompt) == task, prompt
