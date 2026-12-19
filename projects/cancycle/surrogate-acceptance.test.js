// R0.2 acceptance matrix for the OFFLINE interaction model only.
// Run: node --test projects/cancycle/surrogate-acceptance.test.js
// All values are symbolic states / illustrative input counts, not physical measurements.
// No hardware interfaces, fabrication details or safety qualification.
const assert = require("node:assert/strict");
const { test } = require("node:test");
const { initialCycle, cycleStep } = require("./mechanical-cycle.js");

const S = (stage, turns, paused = false, isolated = false) =>
  ({ stage, turns, paused, isolated });
const events = [
  "insert", "forward", "reverse", "pause", "jam", "inspection-pass",
  "inspection-fail", "verification-pass", "verification-fail", "collect",
  "service-isolate", "service-reset", "unknown-event"
];
const rows = [];
const add = (state, witness, allowed) => rows.push({ state, witness, allowed });
const prefix = [
  "insert", "forward", "forward", "forward", "forward",
  "inspection-pass", "forward", "verification-pass", "forward"
];
const idle = S("idle", 0);
const complete = S("complete", 6);
add(idle, [], { insert: S("captured", 0) });

// Independent acceptance table: each stage lists its progress/evidence transitions.
// Every unlisted event must be a no-op, including wrong-stage approvals.
const active = [
  ["captured",      0, 1, { forward: S("opening", 1) }],
  ["opening",       1, 2, { forward: S("decoating", 2) }],
  ["decoating",     2, 3, { forward: S("segregating", 3) }],
  ["segregating",   3, 4, { forward: S("inspection", 4) }],
  ["inspection",    4, 5, {
    "inspection-pass": S("consolidating", 4),
    "inspection-fail": S("rejected", 4)
  }],
  ["consolidating", 4, 6, { forward: S("verification", 5) }],
  ["verification",  5, 7, {
    "verification-pass": S("dispensing", 5),
    "verification-fail": S("rejected", 5)
  }],
  ["dispensing",    5, 8, { forward: complete }]
];
for (const [stage, turns, n, allowed] of active) {
  const state = S(stage, turns);
  const paused = S(stage, turns, true);
  const fault = S("fault", turns);
  const witness = prefix.slice(0, n);
  add(state, witness, { ...allowed, pause: paused, jam: fault });
  // Resuming preserves the stage and count; it is not an extra advance.
  add(paused, [...witness, "pause"], { forward: state, jam: fault });
}
add(complete, prefix, { collect: idle });

// A fault can occur at each active count. Evidence failures quarantine the
// inspection/verification stages. Neither public input nor unisolated service
// reset may move them. Isolation is a simulated external authorization only.
const quarantine = [
  ...[0, 1, 2, 3, 4, 5].map(turns => [
    S("fault", turns), [...prefix.slice(0, active.find(a => a[1] === turns)[2]), "jam"]
  ]),
  [S("rejected", 4), [...prefix.slice(0, 5), "inspection-fail"]],
  [S("rejected", 5), [...prefix.slice(0, 7), "verification-fail"]]
];
for (const [state, witness] of quarantine) {
  const isolated = S(state.stage, state.turns, false, true);
  add(state, witness, { "service-isolate": isolated });
  add(isolated, [...witness, "service-isolate"], { "service-reset": idle });
}

const key = state => JSON.stringify([state.stage, state.turns, state.paused, state.isolated]);
const rowKeys = new Set(rows.map(r => key(r.state)));
const run = witness => witness.reduce(cycleStep, initialCycle());

test("acceptance table covers 34 distinct states and is closed over the 13-event alphabet", () => {
  assert.equal(rows.length, 34);
  assert.equal(rowKeys.size, rows.length);
  assert.equal(events.length, 13);
  for (const { allowed } of rows) {
    for (const [event, destination] of Object.entries(allowed)) {
      assert.ok(events.includes(event), event);
      assert.ok(rowKeys.has(key(destination)), key(destination));
    }
  }
});

// Exercise each state using a real model input sequence, then check every event
// against the independent table. Freeze input so attempted mutation fails visibly
// or is detected by comparison; compare full state (not just stage).
for (const { state, witness, allowed } of rows) {
  const label = key(state);
  test(`reachable ${label}`, () => {
    assert.deepEqual(run(witness), state);
  });
  for (const event of events) {
    test(`${label} + ${event}`, () => {
      const before = run(witness);
      assert.deepEqual(before, state);
      const input = Object.freeze({ ...before });
      const expected = Object.hasOwn(allowed, event) ? allowed[event] : state;
      const actual = cycleStep(input, event);
      assert.deepEqual(actual, expected);
      assert.deepEqual(input, state, "input must remain unchanged");
      assert.ok(rowKeys.has(key(actual)), "no unlisted reachable state");
    });
  }
}

// Not assessed by this symbolic matrix: actual guarded intake, foreign/wet or
// closed-object detection, forced reverse and overspeed, stored energy, debris
// containment, physical service access control, usability on an inert mockup,
// real cleanliness or bonding, and independent engineering/public-use review.
