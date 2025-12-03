from bs4 import BeautifulSoup

class JobParser:
    def __init__(self, html_content):
        self.soup = BeautifulSoup(html_content, 'html.parser')

    def parse_job_title(self):
        title = self.soup.find('h1', class_='job-title')
        return title.get_text(strip=True) if title else None

    def parse_company_name(self):
        company = self.soup.find('div', class_='company-name')
        return company.get_text(strip=True) if company else None

    def parse_location(self):
        location = self.soup.find('div', class_='job-location')
        return location.get_text(strip=True) if location else None

    def parse_job_description(self):
        description = self.soup.find('div', class_='job-description')
        return description.get_text(strip=True) if description else None

    def parse_job_posting(self):
        return {
            'title': self.parse_job_title(),
            'company': self.parse_company_name(),
            'location': self.parse_location(),
            'description': self.parse_job_description(),
        }