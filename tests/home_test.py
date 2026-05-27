import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from playwright.sync_api import sync_playwright
from pages.home_page import HomePage


def run():

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)

        page = browser.new_page()

        home = HomePage(page)

        # Navegar al sitio usando el método del Page Object
        home.navigate()

        # Esperar que cargue el contenido principal
        page.wait_for_load_state("domcontentloaded")

        # Validar que el título exista
        title = home.get_title()

        assert title is not None and title != "", "Title is empty"

        print(f"Page title: {title}")

        # Validar URL
        assert "testdino" in page.url.lower()

        print("TEST PASSED")

        browser.close()


if __name__ == "__main__":
    run()