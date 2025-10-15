import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from catalog.models import Game
from django.utils import timezone


class Scraper:
    @staticmethod
    def Steam():
        """Scrape Steam Top Sellers and save them to the database"""

        # --- Setup Selenium (headless Chrome) ---
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        driver = webdriver.Chrome(options=options)
        driver.get("https://store.steampowered.com/search/?filter=topsellers")

        # --- Scroll to load more games ---
        prev_height = 0
        scroll_pause_time = 2
        max_scrolls = 10

        for _ in range(max_scrolls):
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(scroll_pause_time)
            new_height = driver.execute_script("return document.body.scrollHeight")
            if new_height == prev_height:
                break
            prev_height = new_height

        games = driver.find_elements(By.CLASS_NAME, "search_result_row")
        print(f"🎮 Found {len(games)} games after scrolling.\n")

        for g in games[:100]:  # scrape top 100 for now
            try:
                link = g.get_attribute("href")
                title = g.find_element(By.CLASS_NAME, "title").text.strip()
            except Exception:
                continue

            # --- Platforms ---
            try:
                platforms = g.find_elements(By.CSS_SELECTOR, ".search_platforms span")
                platform_list = []
                for p in platforms:
                    classes = p.get_attribute("class").split()
                    for c in classes:
                        if c != "platform_img":
                            platform_list.append(c)
            except Exception:
                platform_list = []

            # --- Release date ---
            try:
                release_date = g.find_element(By.CLASS_NAME, "search_released").text.strip()
            except Exception:
                release_date = "Unknown"

            # --- Rating ---
            try:
                review_elem = g.find_element(By.CLASS_NAME, "search_review_summary")
                rating = review_elem.get_attribute("data-tooltip-html").split("<br>")[0]
            except Exception:
                rating = "No reviews"

            # --- Prices ---
            def parse_price(elem):
                if not elem:
                    return 0.0
                if "Free" in elem:
                    return 0.0
                return float(elem.replace("C$", "").replace("$", "").strip())

            try:
                original_price_elem = g.find_element(By.CLASS_NAME, "discount_original_price").text.strip()
            except Exception:
                original_price_elem = None

            try:
                final_price_elem = g.find_element(By.CLASS_NAME, "discount_final_price").text.strip()
            except Exception:
                final_price_elem = None

            original_price = parse_price(original_price_elem)
            selling_price = parse_price(final_price_elem)

            try:
                discount_elem = g.find_element(By.CLASS_NAME, "discount_pct").text.strip().replace("%", "").replace("-", "")
                discount = float(discount_elem)
            except Exception:
                discount = 0.0

            # --- Save or update ---
            game, created = Game.objects.update_or_create(
                link=link,
                defaults={
                    "title": title,
                    "vendor": "Steam",
                    "platforms": platform_list,
                    "rating": rating,
                    "original_price": original_price,
                    "selling_price": selling_price,
                    "discount": discount,
                    "release_date": release_date,
                    "updated_at": timezone.now(),
                },
            )

            print(f"{'🆕 Added' if created else '♻️ Updated'}: {title}")

        driver.quit()
        print("\n✅ Steam scraping complete.")