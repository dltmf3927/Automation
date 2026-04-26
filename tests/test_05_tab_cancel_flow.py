"""
테스트 05 — 탭 전환 및 신청 취소 흐름
신청 탭·취소 탭 전환, 취소 처리, 폼 초기화, 재신청을 검증

"""

from playwright.sync_api import Page, expect
from conftest import TEXT_30, fill_reason, get_apply_count, get_char_count


class TestTabAndCancelFlow:
    def test_cancel_tab_shows_info_without_apply(self, page: Page):
        page.locator("#tabCancel").click()
        msg = page.locator("#cancelMessage")
        expect(msg).not_to_have_class("hidden")
        expect(msg).to_contain_text("신청된 내역이 없습니다")

    def test_cancel_tab_cancel_button_disabled_without_apply(self, page: Page):
        page.locator("#tabCancel").click()
        expect(page.locator("#cancelApplyBtn")).to_be_disabled()

    def test_cancel_tab_shows_submitted_reason(self, page: Page):
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        page.locator("#tabCancel").click()
        expect(page.locator("#submittedReason")).to_have_text(TEXT_30)

    def test_cancel_apply_decrements_count(self, page: Page):
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        assert get_apply_count(page) == 1
        page.locator("#tabCancel").click()
        page.locator("#cancelApplyBtn").click()
        assert get_apply_count(page) == 0

    def test_cancel_apply_shows_success_message(self, page: Page):
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        page.locator("#tabCancel").click()
        page.locator("#cancelApplyBtn").click()
        expect(page.locator("#cancelMessage")).to_contain_text("신청이 취소되었습니다")

    def test_cancel_resets_form(self, page: Page):
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        page.locator("#tabCancel").click()
        page.locator("#cancelApplyBtn").click()
        page.locator("#tabApply").click()
        expect(page.locator("#reason")).to_have_value("")
        expect(page.locator("#submitBtn")).to_be_disabled()
        assert get_char_count(page) == 0

    def test_reapply_after_cancel(self, page: Page):
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        page.locator("#tabCancel").click()
        page.locator("#cancelApplyBtn").click()
        page.locator("#tabApply").click()
        fill_reason(page, TEXT_30)
        expect(page.locator("#submitBtn")).to_be_enabled()
        page.locator("#submitBtn").click()
        assert get_apply_count(page) == 1
