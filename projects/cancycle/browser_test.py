"""Run the shipped demo in a real Chrome browser using only the standard library."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import shutil
import subprocess
import tempfile
from threading import Thread


PAGE = Path(__file__).resolve().parent
HARNESS = """<!doctype html>
<title>Browser regression</title>
<output id="verdict">pending</output>
<iframe title="demo" height="800"></iframe>
<script>
const frame = document.querySelector("iframe");
frame.width = location.search.slice(1);
const verdict = document.querySelector("#verdict");
frame.onload = () => {
  try {
    const doc = frame.contentDocument;
    const status = () => doc.getElementById("status").textContent;
    const count = () => doc.getElementById("count").textContent;
    const button = event => doc.querySelector('[data-event="' + event + '"]');
    const expect = (ok, label) => { if (!ok) throw Error(label); };
    const click = (...events) => {
      for (const event of events) {
        const b = button(event);
        expect(b && !b.disabled && b.getClientRects().length, event + " unavailable");
        b.click();
      }
    };
    expect(frame.contentWindow.innerWidth === Number(frame.width), "viewport");
    expect(status() === "Ready for an empty can", "startup");
    doc.querySelector("summary").click();
    expect(doc.documentElement.scrollWidth <= doc.documentElement.clientWidth, "horizontal overflow");
    const inspect = ["forward", "forward", "forward", "forward"];
    for (const path of [["jam"], [...inspect, "inspection-fail"],
                        [...inspect, "inspection-pass", "forward", "verification-fail"]]) {
      click("insert", ...path);
      expect(status().endsWith("isolation required") && button("service-reset").disabled, "fault");
      click("service-isolate");
      expect(status().includes("isolation complete") && button("service-isolate").disabled, "isolate");
      click("service-reset");
      expect(count() === "0000" && status() === "Ready for an empty can", "reset");
    }
    click("insert", "forward", "pause");
    expect(button("pause").disabled && status().endsWith("paused"), "pause");
    click("forward");
    expect(count() === "0001" && !button("pause").disabled, "resume");
    click("reverse");
    expect(count() === "0001", "reverse");
    click("forward", "forward", "forward", "inspection-pass", "forward", "verification-pass", "forward");
    expect(status() === "Virtual output ready", "full cycle");
    click("collect");
    expect(count() === "0000" && status() === "Ready for an empty can", "collection");
    verdict.textContent = "PASS";
  } catch (error) { verdict.textContent = "FAIL " + error.message; }
};
frame.src = "/demo.html";
</script>"""


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    if not chrome:
        raise SystemExit("Install Chrome or Chromium to run the real-browser checks.")
    subprocess.run([chrome, "--version"], check=True)
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp) / "site"
        root.mkdir()
        for name in ("demo.html", "mechanical-cycle.js"):
            shutil.copyfile(PAGE / name, root / name)
        (root / "test.html").write_text(HARNESS, encoding="utf-8")
        with ThreadingHTTPServer(("127.0.0.1", 0), lambda *a: Handler(*a, directory=root)) as http:
            thread = Thread(target=http.serve_forever, daemon=True)
            thread.start()
            try:
                for width in (390, 1280):
                    result = subprocess.run([
                        chrome, "--headless", "--disable-background-networking", "--no-first-run",
                        f"--user-data-dir={temp}/profile-{width}", "--window-size=1400,950",
                        "--virtual-time-budget=5000", "--dump-dom",
                        f"http://127.0.0.1:{http.server_port}/test.html?{width}",
                    ], capture_output=True, text=True, check=True, timeout=40)
                    verdict = result.stdout.partition('<output id="verdict">')[2].partition("</output>")[0]
                    if verdict != "PASS":
                        raise SystemExit(f"Chrome width {width}: {verdict[:150] or 'missing result'}")
                    print(f"PASS Chrome width {width}: layout, pause, resume, reverse, "
                          "three failures, reset, full cycle and collection")
            finally:
                http.shutdown()
                thread.join()


if __name__ == "__main__":
    main()
