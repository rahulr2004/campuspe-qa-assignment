"""
CampusPe pre-prod automation suite (Playwright + pytest).

Scope: public, non-destructive checks only. No login credentials, no job
applications, no data submission beyond clicking buttons with empty fields.

NOTE: locators are role/text based. Open the site once, confirm the visible
button/link names, and adjust the NAME constants below if they differ.
Tests marked xfail document defects from the Bug Report sheet; remove the
marker once a defect is fixed.
"""
import re
import pytest
from playwright.sync_api import Page, expect

SIGN_IN_NAME = re.compile(r"sign in", re.I)
COLLEGES_NAME = re.compile(r"explore colleges", re.I)


def open_home(page: Page):
    page.goto("/")
    page.wait_for_load_state("domcontentloaded")


# 1. Homepage smoke
def test_homepage_smoke(page: Page):
    response = page.goto("/")
    assert response is not None and response.status < 400
    assert "campuspe" in page.title().lower(), f"Unexpected title: {page.title()!r}"
    assert page.locator("body").inner_text().strip() != ""


# 2. Sign In modal opens and empty submit shows validation (BUG-01)
@pytest.mark.xfail(reason="BUG-01: no visible validation on empty login submit (verify manually)", strict=False)
def test_signin_modal_empty_submit_shows_validation(page: Page):
    open_home(page)
    page.get_by_role("button", name=SIGN_IN_NAME).first.click()
    # Modal should be visible (agent saw the text 'Welcome Back')
    expect(page.get_by_text(re.compile("welcome back", re.I)).first).to_be_visible()

    api_calls = []
    page.on("request", lambda r: api_calls.append(r.url) if r.resource_type in ("fetch", "xhr") else None)

    start_url = page.url
    page.get_by_role("button", name=SIGN_IN_NAME).last.click()  # submit button inside modal
    page.wait_for_timeout(1000)

    assert page.url == start_url, "Empty submit must not navigate"
    validation = page.get_by_text(re.compile(r"required|enter (your )?(email|password)|invalid", re.I))
    assert validation.count() > 0, f"No validation message shown. API calls fired: {api_calls}"


# 3. Footer placeholder-link audit (BUG-02)
@pytest.mark.xfail(reason="BUG-02: footer contains '#' placeholder links", strict=False)
def test_footer_has_no_placeholder_links(page: Page):
    open_home(page)
    hrefs = page.eval_on_selector_all("footer a", "els => els.map(e => e.getAttribute('href'))")
    assert hrefs, "No footer links found (adjust selector if footer uses a different tag)"
    placeholders = [h for h in hrefs if h in (None, "", "#")]
    print(f"Footer links: {len(hrefs)}, placeholders: {len(placeholders)}")
    assert not placeholders, f"{len(placeholders)} of {len(hrefs)} footer links are placeholders"


# 4. Explore Colleges navigation (BUG-03 documents current behaviour)
def test_explore_colleges_route(page: Page):
    open_home(page)
    target = page.get_by_text(COLLEGES_NAME).first
    target.click()
    page.wait_for_load_state("domcontentloaded")
    # Documents the observed behaviour: currently a coming-soon placeholder.
    assert "/coming-soon/college" in page.url or "/college" in page.url, f"Unexpected URL: {page.url}"
    print("Final URL:", page.url)


# 5. Mobile 375x812: no horizontal overflow
def test_mobile_no_horizontal_overflow(browser, base_url):
    context = browser.new_context(viewport={"width": 375, "height": 812})
    page = context.new_page()
    page.goto(base_url + "/")
    page.wait_for_load_state("networkidle")
    scroll_w = page.evaluate("document.documentElement.scrollWidth")
    inner_w = page.evaluate("window.innerWidth")
    context.close()
    assert scroll_w <= inner_w + 1, f"Horizontal overflow: scrollWidth={scroll_w} > innerWidth={inner_w}"
