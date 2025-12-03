from apscheduler.schedulers.background import BackgroundScheduler
from scraper.crawler import main_scrape_function

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(main_scrape_function, 'interval', hours=1)  # Adjust the interval as needed
    scheduler.start()

if __name__ == "__main__":
    start_scheduler()