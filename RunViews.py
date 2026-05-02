import asyncio
from playwright.async_api import async_playwright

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
        print(f"press k video...")

        # Watch for desired duration
        await asyncio.sleep(60 * 10) 
        print(f"Instance {video_id}: Finished watch time.")
    except Exception as e:
        print(f"Instance {video_id}: Error: {e}")
    finally:
        await context.close()

async def main():
    video_url = "https://youtu.be/DWcYU7618oM"
    instances = 5

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        
        # Create 10 concurrent tasks
        tasks = [play_youtube_video(browser, video_url, i) for i in range(instances)]
        
        # Run all tasks simultaneously
        await asyncio.gather(*tasks)
        
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
