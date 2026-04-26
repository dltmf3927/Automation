"""
테스트 01 — 초기 상태 검증
페이지 로드 직후 각 요소의 초기 상태를 확인

"""

from playwright.sync_api import Page, expect
from conftest import get_char_count, get_apply_count


class TestInitialState:
    def test_submit_button_disabled_on_load(self, page: Page):
        expect(page.locator("#submitBtn")).to_be_disabled()

    def test_submit_button_text_on_load(self, page: Page):
        expect(page.locator("#submitBtn")).to_contain_text("30자")

    def test_char_count_zero_on_load(self, page: Page):
        assert get_char_count(page) == 0

    def test_apply_count_zero_on_load(self, page: Page):
        assert get_apply_count(page) == 0

    def test_form_message_hidden_on_load(self, page: Page):
        expect(page.locator("#formMessage")).to_have_class("message hidden")

    def test_coupon_message_hidden_on_load(self, page: Page):
        expect(page.locator("#couponMessage")).to_have_class("message hidden")

    def test_apply_tab_active_on_load(self, page: Page):
        expect(page.locator("#tabApply")).to_have_class("tab-btn active")
        expect(page.locator("#cancelPanel")).to_have_class("hidden")
