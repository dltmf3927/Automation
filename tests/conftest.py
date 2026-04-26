"""
공통 fixture 및 헬퍼 함수
모든 테스트 파일에서 자동 로드

"""

import pytest
from pathlib import Path
from playwright.sync_api import Page


PAGE_PATH = (Path(__file__).parent.parent / "project.html").resolve().as_uri()

MIN_LEN = 30
MAX_LEN = 100

TEXT_29           = "가" * 29
TEXT_30           = "가" * 30
TEXT_31           = "가" * 31
TEXT_100          = "가" * 100
TEXT_SPACES_ONLY  = "   " * 20
TEXT_SPACES_THEN_30 = "   " + "가" * 30


@pytest.fixture()
def page(page: Page):
    page.goto(PAGE_PATH)
    page.wait_for_load_state("domcontentloaded")
    return page


# 헬퍼 함수

def fill_reason(page: Page, text: str):
    ta = page.locator("#reason")
    ta.fill(text)
    ta.dispatch_event("input")


def get_char_count(page: Page) -> int:
    raw = page.locator("#charCount").inner_text()   # "N / 100"
    return int(raw.split("/")[0].strip())


def get_apply_count(page: Page) -> int:
    return int(page.locator("#applyCount").inner_text())
