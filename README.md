# Job Hunt Agent

An AI agent that searches job listings, compares them with a resume and keeps a shortlist, in a Streamlit chat page. It's built with LangChain's `create_agent`, Python tools and conversation memory, on a local Ollama model or on Gemini's free tier.

![The Job Hunt Agent's chat page](screenshot.png)

## What it can do

- Search the listings by keyword, city or remote work
- Compare a job's skills with the resume, with a match score
- Save jobs to a shortlist file
- Count the days to an application deadline
- Remember the conversation, so follow-ups such as "shortlist the second one" work

## Run it

1. Install [uv](https://docs.astral.sh/uv/) and [Ollama](https://ollama.com), then pull the model named in `.env.example`.
2. Copy `.env.example` to `.env`. For Gemini, add a key from Google AI Studio.
3. Run `uv run streamlit run app.py`.

The job listings in `jobs.json` and the resume in `resume.txt` are made up.
