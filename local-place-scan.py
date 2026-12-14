#!/usr/bin/env python3
"""지도 장소 검색 리스트 — 키워드로 지도 장소를 검색해 이름·주소·평점·전화 목록을 만듭니다. 상권·경쟁사 조사용입니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
