"""Browser regression test. Run with Python Playwright and Chromium; no model calls."""
import json
import os
from pathlib import Path

from playwright.sync_api import sync_playwright, expect

HTML = Path(__file__).with_name("sales-contrasts.html").resolve()


def select_range(page, start, end, *, reverse=False, event="pointerup"):
    """Select by DOM text offsets even when the quote contains existing marks."""
    page.evaluate(
        """({start,end,reverse,event})=>{
          const q=document.getElementById('quote'),walker=document.createTreeWalker(q,NodeFilter.SHOW_TEXT);
          let n, offset=0,a,b;
          while(n=walker.nextNode()){
            if(!a&&start>=offset&&start<=offset+n.length)a=[n,start-offset];
            if(!b&&end>=offset&&end<=offset+n.length)b=[n,end-offset];
            offset+=n.length;
          }
          const s=getSelection();
          s.setBaseAndExtent(...(reverse?b:a),...(reverse?a:b));
          if(event==='pointerup')q.dispatchEvent(new PointerEvent('pointerup',{pointerType:'mouse'}));
          if(event==='keyup')q.dispatchEvent(new KeyboardEvent('keyup',{key:'ArrowRight'}));
        }""",
        dict(start=start, end=end, reverse=reverse, event=event),
    )


def export(page):
    with page.expect_download() as download:
        page.locator("#save").click()
    return json.loads(Path(download.value.path()).read_text())


def upload(page, review, *, accept=True):
    page.once("dialog", lambda dialog: dialog.accept() if accept else dialog.dismiss())
    page.locator("#import-file").set_input_files(
        {"name": "review.json", "mimeType": "application/json",
         "buffer": json.dumps(review).encode()}
    )


def test(page):
    page.goto(HTML.as_uri())
    quote = page.locator("#quote")
    original = quote.inner_text()
    # Use an actual mouse drag for the first selection.
    bounds = quote.evaluate("""q=>{
      const r=document.createRange();
      r.setStart(q.firstChild,0);r.setEnd(q.firstChild,5);
      const b=r.getBoundingClientRect();
      return [b.x+0.3,b.right-0.3,b.y+b.height/2]
    }""")
    page.mouse.move(bounds[0], bounds[2])
    page.mouse.down()
    page.mouse.move(bounds[1], bounds[2], steps=10)
    page.mouse.up()
    expect(quote.locator("mark")).to_have_text(["Fewer"])
    select_range(page, 13, 18, reverse=True)
    expect(quote.locator("mark")).to_have_count(2)
    second = original[13:18]
    expect(quote.locator("mark")).to_have_text(["Fewer", second])
    page.get_by_label("Category for highlight 1").select_option("hypothesis")
    page.get_by_label("Reason for highlight 1").fill("Candidate explanation")
    page.get_by_label("Category for highlight 2").select_option("uncertainty")
    page.get_by_label("Reason for highlight 2").fill("Qualifier matters")
    page.locator("#label").select_option("unclear")
    page.locator("#source").select_option("Wording")
    page.locator("#note").fill("Whole-answer human judgment")
    select_range(page, 0, 5)
    expect(page.locator("#highlight-status")).to_contain_text("already highlighted")
    select_range(page, 3, 10)
    expect(page.locator("#highlight-status")).to_contain_text("cannot overlap")
    expect(quote.locator("mark")).to_have_count(2)
    # Explicit Add selection path (also available when automatic capture is not used).
    select_range(page, 20, 27, event=None)
    page.locator("#add").click()
    expect(quote.locator("mark")).to_have_count(3)
    select_range(page, 28, 35, event="keyup")
    expect(quote.locator("mark")).to_have_count(4)
    page.get_by_role("button", name="Remove highlight 4").click()
    page.get_by_role("button", name="Remove highlight 3").click()
    expect(quote.locator("mark")).to_have_count(2)
    assert quote.text_content() == original
    current = export(page)
    assert current["annotation_version"] == 2
    a = current["answers"][0]
    assert a["label"] == "unclear" and a["source"] == "Wording"
    assert a["note"] == "Whole-answer human judgment"
    assert a["spans"] == [
        dict(start=0, end=5, text="Fewer", category="hypothesis", note="Candidate explanation"),
        dict(start=13, end=18, text=second, category="uncertainty", note="Qualifier matters"),
    ]
    page.reload()
    expect(quote.locator("mark")).to_have_count(2)
    expect(page.get_by_label("Reason for highlight 2")).to_have_value("Qualifier matters")
    page.locator("#next").click()
    expect(quote.locator("mark")).to_have_count(0)
    page.locator("#back").click()
    expect(quote.locator("mark")).to_have_count(2)
    page.get_by_role("button", name="Remove highlight 1").click()
    expect(quote.locator("mark")).to_have_text([second])
    expect(page.get_by_label("Reason for highlight 1")).to_have_value("Qualifier matters")
    page.locator("#clear").click()
    expect(quote.locator("mark")).to_have_count(0)
    expect(page.locator("#label")).to_have_value("unclear")
    expect(page.locator("#note")).to_have_value("Whole-answer human judgment")
    upload(page, current)
    expect(quote.locator("mark")).to_have_count(2)
    invalid = json.loads(json.dumps(current))
    invalid["answers"][0]["spans"][0]["text"] = "invented"
    page.locator("#import-file").set_input_files(
        {"name":"bad.json","mimeType":"application/json","buffer":json.dumps(invalid).encode()}
    )
    expect(page.locator("#status")).to_contain_text("Import rejected")
    assert export(page) == current
    # Legacy JSON (including old browser autosave) migrates without altering decisions.
    legacy = json.loads(json.dumps(current))
    del legacy["annotation_version"]
    for answer in legacy["answers"]:
        span = answer.pop("spans")
        answer["span"] = {k:span[0][k] for k in ("start","end","text")} if span else None
    page.evaluate("data=>localStorage.setItem(data.version,JSON.stringify(data))", legacy)
    page.reload()
    expect(quote.locator("mark")).to_have_text(["Fewer"])
    expect(page.locator("#label")).to_have_value("unclear")
    expect(page.locator("#source")).to_have_value("Wording")
    assert export(page)["answers"][0]["spans"][0]["note"] == ""
    upload(page, current, accept=False)
    expect(page.locator("#status")).to_contain_text("Import canceled")
    expect(quote.locator("mark")).to_have_count(1)
    upload(page, current)
    expect(quote.locator("mark")).to_have_count(2)
    for index in range(10):
        if index:
            page.locator("#label").select_option("possible")
        page.locator("#next").click()
    expect(page.locator("#cards article")).to_have_count(6)
    expect(page.locator("#cards")).to_contain_text("Candidate explanation")
    expect(page.locator("#cards")).to_contain_text("Qualifier matters")
    done = export(page)
    assert done["index"] == 10 and done["answers"][0] == current["answers"][0]
    page.reload()
    expect(page.locator("#cards article")).to_have_count(6)
    page.once("dialog", lambda dialog: dialog.accept())
    page.locator("#again").click()
    expect(quote.locator("mark")).to_have_count(0)
    assert export(page)["index"] == 0


if __name__ == "__main__":
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            executable_path=os.environ.get("CHROMIUM_PATH"), args=["--no-sandbox"]
        )
        page = browser.new_page(accept_downloads=True)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        test(page)
        assert not errors, errors
        browser.close()
    print("Chromium: multiple highlights, metadata, removal, save/reload, navigation, export/import, legacy migration, and completion passed")
