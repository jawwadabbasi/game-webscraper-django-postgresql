from django.core.management.base import BaseCommand
from catalog.scripts.scraper_steam import Scraper

class Command(BaseCommand):
    help = "Scrapes Steam top-selling games and stores them in the database"

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("🚀 Starting Steam scraper..."))
        Scraper.Steam()  # 👈 this runs your Selenium scraper
        self.stdout.write(self.style.SUCCESS("✅ Steam scraping completed successfully!"))