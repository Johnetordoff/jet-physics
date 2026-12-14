// Offline evidence bookkeeping, not machine control or safety certification.
// Self-test references are synthetic fixtures; no physical evidence is claimed.
function moduleReview(record, moduleId) {
  const requirements = {
    preparation: ["residual_coatings","contained_waste","metal_loss","mass_balance"],
    consolidation: ["feedstock_characterization","bonding","material_quality","measured_effort"],
    handoff: ["surrogate_transfer","rejection","fault_isolation","traceability"]
  };
  const required = requirements[moduleId];
  if (!required) throw new Error("Unknown module");
  const validRef = value => typeof value === "string" && value.trim().length > 0;
  const measured = record?.module === moduleId && record?.kind === "measured" &&
    validRef(record?.trial_id) && validRef(record?.protocol_id);
  const missing = required.filter(key => !validRef(record?.evidence?.[key]));
  return {module:moduleId, missing, measured:!!measured,
    ready_for_review:!!measured && missing.length === 0 && record?.result === "pass"};
}

function integrationReview(records) {
  const modules = ["preparation","consolidation","handoff"];
  const reviews = modules.map(name => moduleReview(records?.[name],name));
  const ids = modules.map(name => records?.[name]?.trial_id);
  const independent = ids.every(id => typeof id === "string" && id.trim()) && new Set(ids).size === modules.length;
  return {modules:reviews, distinct_trial_ids:independent,
    eligible_for_integration_review:independent && reviews.every(r => r.ready_for_review),
    hardware_release:"NOT AUTHORIZED: qualified physical engineering approval required"};
}

function selfTest() {
  const check = (ok,name) => {if (!ok) throw new Error(name);};
  const prep = {module:"preparation",kind:"measured",trial_id:"A-1",protocol_id:"A-v1",result:"pass",evidence:{residual_coatings:"fixture",contained_waste:"fixture",metal_loss:"fixture",mass_balance:"fixture"}};
  const cons = {module:"consolidation",kind:"measured",trial_id:"B-1",protocol_id:"B-v1",result:"pass",evidence:{feedstock_characterization:"fixture",bonding:"fixture",material_quality:"fixture",measured_effort:"fixture"}};
  const hand = {module:"handoff",kind:"measured",trial_id:"H-1",protocol_id:"H-v1",result:"pass",evidence:{surrogate_transfer:"fixture",rejection:"fixture",fault_isolation:"fixture",traceability:"fixture"}};
  const all = {preparation:prep,consolidation:cons,handoff:hand};
  const tests = [
    ["missing record blocked",!moduleReview(null,"preparation").ready_for_review],
    ["preparation review independent of consolidation",moduleReview(prep,"preparation").ready_for_review],
    ["consolidation review independent of preparation",moduleReview(cons,"consolidation").ready_for_review],
    ["simulated result blocked",!moduleReview({...prep,kind:"simulated"},"preparation").ready_for_review],
    ["wrong module blocked",!moduleReview(prep,"consolidation").ready_for_review],
    ["missing coating evidence blocked",!moduleReview({...prep,evidence:{...prep.evidence,residual_coatings:""}},"preparation").ready_for_review],
    ["missing bonding evidence blocked",!moduleReview({...cons,evidence:{...cons.evidence,bonding:""}},"consolidation").ready_for_review],
    ["failed result blocked",!moduleReview({...prep,result:"fail"},"preparation").ready_for_review],
    ["missing handoff blocked",!integrationReview({preparation:prep,consolidation:cons}).eligible_for_integration_review],
    ["duplicate trial ID blocked",!integrationReview({...all,handoff:{...hand,trial_id:"A-1"}}).eligible_for_integration_review],
    ["complete fixture eligible only for review",integrationReview(all).eligible_for_integration_review],
    ["no hardware release",integrationReview(all).hardware_release.startsWith("NOT AUTHORIZED")]
  ];
  tests.forEach(([name,ok])=>check(ok,name));
  return tests.map(([name])=>name);
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = {moduleReview, integrationReview, selfTest};
  if (require.main === module) console.log(JSON.stringify(selfTest(), null, 2));
}
