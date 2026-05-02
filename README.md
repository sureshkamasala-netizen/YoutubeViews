# Playwright YouTube Playback Runner

Small Python script that launches multiple concurrent Playwright browser contexts to open and play a YouTube video.

## Requirements

- Python 3.8+
- playwright Python package

## Install
pip install playwright

python -m playwright install

Usage
Run the script:

The script will:

Launch a Chromium browser (headless by default)
Create multiple contexts and pages
Play the specified YouTube URL for each concurrent instance
Configuration
Open Views.py and edit:

video_url inside RunViews.main to change the target video
instances inside RunViews.main to change concurrency
headless option at p.chromium.launch(headless=True) to False to see the browser
If you want shorter or longer watch time, edit the sleep duration in Views.play_youtube_video.

Notes
Script uses Playwright async API and asyncio.
Running many concurrent instances may consume significant CPU / RAM and may trigger rate-limiting or other protections from the video host.
