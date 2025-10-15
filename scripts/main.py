import os
import json
import requests
from datetime import datetime, timedelta
from notion_client import Client
from dotenv import load_dotenv

load_dotenv()

NOTION_TOKEN = os.getenv("NOTION_TOKEN")
DATABASE_ID = os.getenv("NOTION_DATABASE_ID")
PERPLEXITY_API_KEY = os.getenv("PERPLEXITY_API_KEY")

notion = Client(auth=NOTION_TOKEN)

def fetch_jobs():
    headers = {"Authorization": f"Bearer {PERPLEXITY_API_KEY}"}
    query = "Software Engineer jobs across USA (latest 24 hours) with job title, company, description, location, and job posting link"
    url = "https://api.perplexity.ai/search"
    response = requests.post(url, headers=headers, json={"q": query})
    if response.status_code == 200:
        data = response.json()
        return data.get("results", [])
    else:
        print("Error fetching jobs:", response.text)
        return []

def send_to_notion(jobs):
    for job in jobs:
        notion.pages.create(
            parent={"database_id": DATABASE_ID},
            properties={
                "Job Title": {"title": [{"text": {"content": job.get("title", "N/A")}}]},
                "Company": {"rich_text": [{"text": {"content": job.get("company", "N/A")}}]},
                "Location": {"rich_text": [{"text": {"content": job.get("location", "N/A")}}]},
                "Link": {"url": job.get("url", "")},
                "Posted On": {"date": {"start": datetime.now().isoformat()}}
            }
        )

def main():
    print("Fetching latest job postings...")
    jobs = fetch_jobs()
    if jobs:
        send_to_notion(jobs)
        print(f"Added {len(jobs)} jobs to Notion.")
    else:
        print("No jobs found.")

if __name__ == "__main__":
    main()
