__ALL__ = ['get_input']


from pathlib import Path
import requests
import inspect


CACHE_DIR = Path(__file__).parent / 'input_cache'

BASE_URL = 'https://adventofcode.com/2026/day/{}/input'

SESSION_FILE = Path(__file__).with_name('.aoc-session')


def _fetch_input(day: int) -> str:
    token = SESSION_FILE.read_text().strip()
    rep = requests.get(BASE_URL.format(day), headers={'Cookie': f'session={token}'})
    assert rep.status_code == 200
    return rep.text.rstrip('\r\n')


def get_input(day: int | None = None) -> str:
    """Magic: tries to detect day# from the calling scope's module name."""

    CACHE_DIR.mkdir(exist_ok=True)
    if day is None:
        _parent_frame = inspect.stack()[1]
        _file = Path(_parent_frame.filename)
        day = int(_file.name.partition('.')[0].partition('_')[0])

    if not (cached := CACHE_DIR / f'day_{day}.txt').exists():
        cached.write_text(_fetch_input(day))
    return cached.read_text()
