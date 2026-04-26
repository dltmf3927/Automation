"""
테스트 03 — 공백 입력 유효성 검증
공백을 제외한 글자 수 기준으로 동작 확인

"""

from playwright.sync_api import Page, expect
from conftest import (
    MAX_LEN,
    TEXT_SPACES_ONLY,
    TEXT_SPACES_THEN_30,
    fill_reason,
    get_char_count,
)


class TestWhitespaceValidation:
    def test_spaces_only_button_disabled(self, page: Page):
        fill_reason(page, TEXT_SPACES_ONLY)
        expect(page.locator("#submitBtn")).to_be_disabled()

    def test_spaces_only_counter_zero(self, page: Page):
        fill_reason(page, TEXT_SPACES_ONLY)
        assert get_char_count(page) == 0

    def test_leading_spaces_valid_30_chars(self, page: Page):
        fill_reason(page, TEXT_SPACES_THEN_30)
        expect(page.locator("#submitBtn")).to_be_enabled()

    def test_max_length_attribute_exists(self, page: Page):
        max_len = page.locator("#reason").get_attribute("maxlength")
        assert max_len == str(MAX_LEN)
