"""
테스트 07 — 회귀 테스트
각 기능 간 독립성, 예상치 못한 side-effect, 전체 시나리오 흐름을 검증

"""

from playwright.sync_api import Page, expect
from conftest import TEXT_30, fill_reason, get_apply_count, get_char_count


class TestRegression:
    def test_coupon_state_independent_from_apply(self, page: Page):
        page.locator("#couponBtn").click()
        fill_reason(page, TEXT_30)
        expect(page.locator("#submitBtn")).to_be_enabled()

    def test_apply_state_independent_from_coupon(self, page: Page):
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        page.locator("#couponBtn").click()
        expect(page.locator("#couponMessage")).to_contain_text("쿠폰이 발급되었습니다")

    def test_tab_switch_preserves_applied_state(self, page: Page):
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        page.locator("#tabCancel").click()
        page.locator("#tabApply").click()
        expect(page.locator("#submitBtn")).to_be_disabled()
        expect(page.locator("#submitBtn")).to_have_text("신청 완료")

    def test_counter_not_negative_after_forced_double_cancel(self, page: Page):
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        page.locator("#tabCancel").click()
        page.locator("#cancelApplyBtn").click()
        # disabled 버튼 강제 재클릭
        page.evaluate("""
            const btn = document.getElementById('cancelApplyBtn');
            btn.disabled = false;
            btn.click();
        """)
        assert get_apply_count(page) >= 0

    def test_apply_tab_panel_visible_after_cancel_tab(self, page: Page):
        page.locator("#tabCancel").click()
        page.locator("#tabApply").click()
        expect(page.locator("#applyPanel")).not_to_have_class("hidden")
        expect(page.locator("#cancelPanel")).to_have_class("hidden")

    def test_full_flow_apply_cancel_reapply(self, page: Page):
        # 1차 신청
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        assert get_apply_count(page) == 1

        # 취소
        page.locator("#tabCancel").click()
        page.locator("#cancelApplyBtn").click()
        assert get_apply_count(page) == 0

        # 재신청
        page.locator("#tabApply").click()
        fill_reason(page, TEXT_30)
        page.locator("#submitBtn").click()
        assert get_apply_count(page) == 1
        expect(page.locator("#formMessage")).to_contain_text("정상적으로 접수")
