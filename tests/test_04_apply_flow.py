"""
테스트 04 — 체험단 신청 흐름
정상 신청(Happy Path) 및 중복 신청 예외 처리를 검증

"""

from playwright.sync_api import Page, expect
from conftest import TEXT_30, fill_reason, get_apply_count


class TestApplyFlow:
    def test_successful_apply_shows_success_message(self, page: Page):
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        msg = page.locator("#formMessage")
        expect(msg).not_to_have_class("hidden")
        expect(msg).to_contain_text("정상적으로 접수")

    def test_successful_apply_increments_count(self, page: Page):
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        assert get_apply_count(page) == 1

    def test_successful_apply_disables_button(self, page: Page):
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        expect(page.locator("#submitBtn")).to_be_disabled()

    def test_successful_apply_changes_button_text(self, page: Page):
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        expect(page.locator("#submitBtn")).to_have_text("신청 완료")

    def test_duplicate_apply_shows_error(self, page: Page):
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        # disabled 버튼을 JS로 강제 재클릭하여 내부 상태 검증
        page.evaluate("""
            const btn = document.getElementById('submitBtn');
            btn.disabled = false;
            btn.click();
        """)
        expect(page.locator("#formMessage")).to_contain_text("이미 신청이 완료된 상태")
