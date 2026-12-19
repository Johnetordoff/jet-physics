// Offline interaction model only. Never connects to, controls, or certifies machinery.
function initialCycle(){return {stage:"idle",turns:0,paused:false,isolated:false};}

function cycleStep(s,event){
  const advance={captured:"opening",opening:"decoating",decoating:"segregating",segregating:"inspection",consolidating:"verification",dispensing:"complete"};
  const active=["captured","opening","decoating","segregating","inspection","consolidating","verification","dispensing"].includes(s.stage);
  if(event==="reverse")return s;
  if(event==="insert"&&s.stage==="idle")return {...initialCycle(),stage:"captured"};
  if(event==="jam"&&active)return {...s,stage:"fault",paused:false,isolated:false};
  if(event==="pause"&&active&&!s.paused)return {...s,paused:true};
  if(event==="forward"&&active){
    if(s.paused)return {...s,paused:false};
    if(!advance[s.stage])return s;
    return {...s,stage:advance[s.stage],turns:s.turns+1};
  }
  if(event==="inspection-pass"&&s.stage==="inspection"&&!s.paused)return {...s,stage:"consolidating"};
  if(event==="verification-pass"&&s.stage==="verification"&&!s.paused)return {...s,stage:"dispensing"};
  if((event==="inspection-fail"&&s.stage==="inspection"||event==="verification-fail"&&s.stage==="verification")&&!s.paused)return {...s,stage:"rejected",isolated:false};
  if(event==="collect"&&s.stage==="complete")return initialCycle();
  if(event==="service-isolate"&&!s.isolated&&["fault","rejected"].includes(s.stage))return {...s,isolated:true};
  if(event==="service-reset"&&s.isolated&&["fault","rejected"].includes(s.stage))return initialCycle();
  return s;
}

function cycleSelfTest(){
  const go=(s,...events)=>events.reduce(cycleStep,s);
  const assert=(condition,label)=>{if(!condition)throw Error(label);};
  const initial=initialCycle(), loaded=go(initial,"insert"),
  inspected=go(loaded,"forward","forward","forward","forward"),
  verification=go(inspected,"inspection-pass","forward"),
  complete=go(verification,"verification-pass","forward"),
  fault=go(loaded,"jam"), reject=go(inspected,"inspection-fail");
  const tests=[
    ["idle cannot turn",go(initial,"forward")===initial],
    ["forward-only",go(loaded,"reverse")===loaded],
    ["double intake blocked",go(loaded,"insert")===loaded],
    ["pause retains progress",go(loaded,"pause","reverse").turns===0],
    ["resume does not skip stage",go(loaded,"pause","forward").stage==="captured"],
    ["inspection reached",inspected.stage==="inspection"],
    ["count cannot bypass inspection",go(inspected,"forward","forward")===inspected],
    ["out of order approval blocked",go(inspected,"verification-pass")===inspected],
    ["inspection failure quarantines",reject.stage==="rejected"],
    ["verification reached",verification.stage==="verification"],
    ["count cannot bypass verification",go(verification,"forward")===verification],
    ["verification failure quarantines",go(verification,"verification-fail").stage==="rejected"],
    ["completion and collection reset",complete.stage==="complete"&&go(complete,"collect").stage==="idle"],
    ["fault stops all public motion",go(fault,"forward","reverse","insert","collect","service-reset")===fault],
    ["fault requires service isolation",go(fault,"service-isolate","service-reset").stage==="idle"],
    ["reject requires service isolation",go(reject,"service-reset")===reject],
    ["paused evidence cannot advance",go(inspected,"pause","inspection-pass").stage==="inspection"]
  ];tests.forEach(([label,ok])=>assert(ok,label));return tests.map(([label])=>label);
}

if(typeof module!=="undefined"&&module.exports){module.exports={initialCycle,cycleStep,cycleSelfTest};if(require.main===module)console.log(JSON.stringify(cycleSelfTest(),null,2));}
