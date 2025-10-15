# Job Automation Script (Perplexity + Notion)

This project automatically fetches software engineer job postings across the USA daily using the Perplexity API and pushes them into a Notion database.

## Setup Instructions

1. Clone this repo or unzip the project.
2. Create a `.env` file in the `config` folder and add your credentials:

```
NOTION_TOKEN=your_notion_token_here
NOTION_DATABASE_ID=your_database_id_here
PERPLEXITY_API_KEY=your_perplexity_api_key_here
```

3. Install dependencies:
```
pip install -r requirements.txt
```

4. Run the script manually:
```
python scripts/main.py
```

5. To schedule it daily, use cron (Mac/Linux) or Task Scheduler (Windows).

Example cron setup:
```
0 9 * * * python /path/to/scripts/main.py
```

This runs every day at 9 AM.
