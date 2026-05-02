import asyncio
from playwright.async_api import async_playwright

#This script uses Playwright + asyncio to open the same YouTube video 
#Concurrently in multiple isolated browser contexts and attempts to 
#Play each instance for 60 seconds.

async def play_youtube_video(browser, url, video_id):
    context = await browser.new_context()
    page = await context.new_page()
        
    try:
        print(f"Instance {video_id}: Opening video...")
        await page.goto(url)
        await page.wait_for_selector("video")
        
        print(f"show video...")
        # Start playback
        await page.keyboard.press("k")
        await page.evaluate("document.querySelector('video').play()")

        # Watch for desired duration
        await asyncio.sleep(60)  # Watch for 60 seconds (you can adjust this duration as needed) 
        print(f"Instance {video_id}: Finished watch time.")
    except Exception as e:
        print(f"Instance {video_id}: Error: {e}")
    finally:
        await context.close()

async def main():
    video_url = "https://youtu.be/DWcYU7618oM" #replace with your desired YouTube video URL
    instances = 5 #you can configure the number of concurrent instances here

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        
        # Create 5 concurrent tasks
        tasks = [play_youtube_video(browser, video_url, i) for i in range(instances)]
        
        # Run all tasks simultaneously
        await asyncio.gather(*tasks)
        
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
