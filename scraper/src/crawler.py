from playwright.sync_api import sync_playwright
import time
import json
import os

class JobCrawler:
    def __init__(self, base_url, output_file):
        self.base_url = base_url
        self.output_file = output_file

    def scrape_jobs(self):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(self.base_url)

            # Example: Scraping job postings
            job_elements = page.query_selector_all('.job-listing')  # Adjust selector as needed
            jobs = []

            for job_element in job_elements:
                title = job_element.query_selector('.job-title').inner_text()  # Adjust selector as needed
                company = job_element.query_selector('.company-name').inner_text()  # Adjust selector as needed
                location = job_element.query_selector('.job-location').inner_text()  # Adjust selector as needed
                description = job_element.query_selector('.job-description').inner_text()  # Adjust selector as needed

                jobs.append({
                    'title': title,
                    'company': company,
                    'location': location,
                    'description': description,
                    'posted_at': time.strftime('%Y-%m-%d %H:%M:%S')
                })

            browser.close()

            self.save_jobs(jobs)

    def save_jobs(self, jobs):
        if os.path.exists(self.output_file):
            with open(self.output_file, 'r') as f:
                existing_jobs = json.load(f)
        else:
            existing_jobs = []

        existing_jobs.extend(jobs)

        with open(self.output_file, 'w') as f:
            json.dump(existing_jobs, f, indent=4)

if __name__ == "__main__":
    crawler = JobCrawler(base_url='https://example.com/jobs', output_file='jobs.json')
    crawler.scrape_jobs()