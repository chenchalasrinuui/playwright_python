import re

import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://writetest.in"


@pytest.mark.smoke
def test_landing_page_loads_successfully(page: Page) -> None:
    response = page.goto(BASE_URL, wait_until="domcontentloaded")

    assert response is not None
    assert response.status == 200
    assert page.url.startswith(BASE_URL)


def test_landing_page_title_contains_writetest(page: Page) -> None:
    page.goto(BASE_URL, wait_until="domcontentloaded")

    expect(page).to_have_title(re.compile(r"writetest", re.IGNORECASE))


def test_landing_page_has_visible_content(page: Page) -> None:
    page.goto(BASE_URL, wait_until="domcontentloaded")

    body_text = page.locator("body").inner_text().strip()

    assert body_text, "The landing page should contain visible text"
    assert len(body_text) > 20, "The landing page should have meaningful content"


def test_landing_page_has_navigation_or_cta_elements(page: Page) -> None:
    page.goto(BASE_URL, wait_until="domcontentloaded")

    links_or_buttons = page.locator("a, button")
    assert links_or_buttons.count() > 0, "The landing page should expose navigation or CTA links"
