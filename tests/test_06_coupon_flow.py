"""
테스트 06 — 쿠폰 기능 상태 전이
쿠폰 최초 발급, 발급 후 버튼 상태, 중복 발급 방지를 검증

"""

from playwright.sync_api import Page, expect


class TestCouponFlow:
    def test_first_coupon_click_shows_info(self, page: Page):
        page.locator("#couponBtn").click()
        msg = page.locator("#couponMessage")
        expect(msg).not_to_have_class("hidden")
        expect(msg).to_contain_text("쿠폰이 발급되었습니다")

    def test_coupon_button_disabled_after_issue(self, page: Page):
        page.locator("#couponBtn").click()
        expect(page.locator("#couponBtn")).to_be_disabled()

    def test_coupon_button_text_after_issue(self, page: Page):
        page.locator("#couponBtn").click()
        expect(page.locator("#couponBtn")).to_have_text("발급 완료")

    def test_duplicate_coupon_shows_error(self, page: Page):
        page.locator("#couponBtn").click()
        # disabled 버튼을 JS로 강제 재클릭하여 내부 상태 검증
        page.evaluate("""
            const btn = document.getElementById('couponBtn');
            btn.disabled = false;
            btn.click();
        """)
        expect(page.locator("#couponMessage")).to_contain_text("이미 발급된 쿠폰")
