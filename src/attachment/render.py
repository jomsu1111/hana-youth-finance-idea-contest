import os, sys, asyncio
from playwright.async_api import async_playwright
async def main(html, out_png, out_pdf=None):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or None)
        pg = await b.new_page(viewport={"width":1123,"height":794}, device_scale_factor=2)
        await pg.goto("file://"+html)
        await pg.emulate_media(media="print")
        await pg.wait_for_timeout(500)
        els = await pg.query_selector_all("section.page")
        for i,e in enumerate(els):
            await e.screenshot(path=out_png.replace(".png",f"_{i+1}.png"))
        if out_pdf:
            await pg.pdf(path=out_pdf, width="297mm", height="210mm", print_background=True, prefer_css_page_size=True)
        await b.close()
asyncio.run(main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv)>3 else None))
