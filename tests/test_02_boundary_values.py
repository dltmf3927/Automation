"""
테스트 02 — 경계값 분석(BVA)
입력 글자 수에 따른 버튼 활성화 조건을 검증
  MIN-1 = 29자 (비활성화)
  MIN   = 30자 (활성화 경계)
  MIN+1 = 31자 (활성화)
  MAX   = 100자 (활성화 경계)
  
"""

from playwright.sync_api import Page, expect
from conftest import TEXT_29, TEXT_30, TEXT_31, TEXT_100, fill_reason, get_char_count


class TestBoundaryValues:
    def test_29_chars_button_disabled(self, page: Page):
        fill_reason(page, TEXT_29)
        expect(page.locator("#submitBtn")).to_be_disabled()

    def test_29_chars_counter(self, page: Page):
        fill_reason(page, TEXT_29)
        assert get_char_count(page) == 29

    def test_29_chars_button_text(self, page: Page):
        fill_reason(page, TEXT_29)
        expect(page.locator("#submitBtn")).to_contain_text("1자")

    def test_30_chars_button_enabled(self, page: Page):
        fill_reason(page, TEXT_30)
        expect(page.locator("#submitBtn")).to_be_enabled()

    def test_30_chars_button_text(self, page: Page):
        fill_reason(page, TEXT_30)
        expect(page.locator("#submitBtn")).to_have_text("체험단 신청하기")

    def test_31_chars_button_enabled(self, page: Page):
        fill_reason(page, TEXT_31)
        expect(page.locator("#submitBtn")).to_be_enabled()

    def test_100_chars_button_enabled(self, page: Page):
        fill_reason(page, TEXT_100)
        expect(page.locator("#submitBtn")).to_be_enabled()

    def test_100_chars_counter(self, page: Page):
        fill_reason(page, TEXT_100)
        assert get_char_count(page) == 100
