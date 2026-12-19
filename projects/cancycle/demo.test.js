// Test the offline page's own click handler and render function without a browser.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { test } = require("node:test");
const vm = require("node:vm");
const model = require("./mechanical-cycle.js");

const html = fs.readFileSync(path.join(__dirname, "demo.html"), "utf8");
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];

function openDemo() {
  const buttons = Object.fromEntries([...html.matchAll(/data-event="([^"]+)"/g)]
    .map(([, event]) => [event, { dataset: { event } }]));
  const fields = { status: {}, count: {}, notice: {} };
  let clickHandler;
  const document = {
    getElementById: id => fields[id],
    querySelectorAll: selector => selector === "[data-event]" ? Object.values(buttons) : [],
    querySelector: selector => {
      assert.equal(selector, "main");
      return { addEventListener(event, handler) {
        assert.equal(event, "click");
        clickHandler = handler;
      } };
    }
  };
  vm.runInNewContext(script, { document, ...model });
  function click(...events) {
    for (const event of events) {
      assert.equal(buttons[event].disabled, false, event);
      clickHandler({ target: buttons[event] });
    }
  }
  return { click, buttons, fields };
}

const inspection = ["insert", "forward", "forward", "forward", "forward"];
for (const [reason, events] of [
  ["jam", ["insert", "jam"]],
  ["inspection failure", [...inspection, "inspection-fail"]],
  ["verification failure", [...inspection, "inspection-pass", "forward", "verification-fail"]]
]) {
  test(reason + " shows isolation status and enables reset only after isolation", () => {
    const { click, buttons, fields } = openDemo();
    click(...events);
    const label = reason === "jam" ? "Fault" : "Rejected";
    assert.equal(fields.status.textContent, label + " — service isolation required");
    assert.equal(buttons["service-reset"].disabled, true);
    click("service-isolate");
    assert.equal(fields.status.textContent, label + " — simulated isolation complete, reset available");
    assert.equal(buttons["service-isolate"].disabled, true);
    assert.equal(buttons.forward.disabled, true);
    click("service-reset");
    assert.equal(fields.status.textContent, "Ready for an empty can");
    assert.equal(fields.count.textContent, "0000");
  });
}

test("pause disables repeat clicks and preserves progress until resumed", () => {
  const { click, buttons, fields } = openDemo();
  click("insert", "forward", "pause");
  assert.equal(buttons.pause.disabled, true);
  assert.match(fields.status.textContent, /paused$/);
  click("forward");
  assert.equal(buttons.pause.disabled, false);
  assert.equal(fields.count.textContent, "0001");
});
