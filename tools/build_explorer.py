#!/usr/bin/env python3
"""Generate an offline, read-only portfolio explorer from reviewed specifications.
The output is a new retrospective presentation, not the original application.
Use only after verifying the source archive or manifest. No network access.
"""
from __future__ import annotations
import argparse
import base64
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load():
    def read(name):
        return json.loads((ROOT / 'data' / name).read_text(encoding='utf-8'))
    requirements = read('requirements.json')['requirements']
    scenarios = read('acceptance-cases.json')['scenarios']
    risks = read('risk-scenarios.json')['cases']
    edges = read('diagram-edges.json')['edges_by_diagram']
    if len(requirements) != 18 or len(scenarios) != 18 or sum(len(s['assertions']) for s in scenarios) != 51 or len(risks) != 4:
        raise ValueError('Unexpected canonical specification inventory')
    overview = base64.b64encode((ROOT / 'diagrams/system-overview.svg').read_bytes()).decode('ascii')
    return dict(requirements=requirements, scenarios=scenarios, risks=risks, edges=edges, overview=overview)


def payload(data):
    # JSON script raw-text context: escape all markup delimiters and line separators.
    return (json.dumps(data, ensure_ascii=True, separators=(',', ':'))
            .replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026'))


HTML = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'none'; img-src data:; object-src 'none'; base-uri 'none'; form-action 'none'">
<title>AI Classroom Assistant | Architecture Explorer</title>
<style>
:root{color-scheme:light;--ink:#10263c;--muted:#516378;--line:#c8d6e4;--paper:#fff;--accent:#125b75;--pale:#e8f4f6;--navy:#10263c}*{box-sizing:border-box}body{margin:0;background:#f1f5f9;color:var(--ink);font:16px/1.55 system-ui,-apple-system,Segoe UI,sans-serif;overflow-wrap:anywhere}button,input,select{font:inherit;color:inherit}button{cursor:pointer}button:focus-visible,input:focus-visible,select:focus-visible,a:focus-visible,summary:focus-visible{outline:3px solid #007a91;outline-offset:3px}button:hover{background:#e4eef5}a{color:#0b5771}.skip{position:absolute;left:1rem;top:-10rem;background:white;padding:12px;z-index:10}.skip:focus{top:1rem}.shell{max-width:1320px;margin:auto;padding:28px 32px 56px}header{background:var(--navy);color:#fff;padding:28px 32px;border-radius:18px}h1,h2,h3,p{margin:0 0 .75rem}h1{font-size:clamp(1.8rem,4vw,3rem);letter-spacing:-.035em;line-height:1.13}h2{font-size:1.55rem;letter-spacing:-.025em}h3{font-size:1.1rem}.eyebrow{text-transform:uppercase;letter-spacing:.12em;font-size:.72rem;font-weight:750;color:#a9e3e8}.subtitle{max-width:75ch;color:#d6e5f2}.metrics{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:18px 0}.metric{background:#203b53;border:1px solid #416079;border-radius:10px;padding:12px 15px;color:#e2edf7;font-size:.8rem}.metric strong{font-size:1.55rem;display:block;color:white;line-height:1.2}.notice{font-size:.83rem;color:#d6e5f2;margin:0}nav{display:flex;gap:8px;flex-wrap:wrap;margin:20px 0}nav button,.pill{border:1px solid var(--line);background:white;border-radius:8px;padding:9px 14px;min-height:44px;font-weight:650}nav button[aria-current=page],.pill[aria-pressed=true]{background:var(--accent);color:white;border-color:var(--accent)}main{min-width:0}.grid{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:18px;align-items:start}.panel{background:white;border:1px solid var(--line);border-radius:14px;padding:22px;min-width:0}.kicker{font-size:.73rem;color:#3b6075;letter-spacing:.08em;text-transform:uppercase;font-weight:750}.muted{color:var(--muted);font-size:.9rem}.overview{display:block;width:100%;max-width:520px;margin:16px auto 20px;height:auto;border-radius:9px}.nodes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px;margin:16px 0}.node{background:#f3f7fb;border:1px solid #b6c9da;border-radius:9px;padding:12px;text-align:left;min-height:64px}.node strong,.node span{display:block}.node span{font-size:.76rem;color:var(--muted)}.node[aria-pressed=true]{background:#dceff0;border:2px solid #125b75;padding:11px}.flow{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0}.flow span{background:var(--pale);border:1px solid #a9ced5;border-radius:6px;padding:6px 9px;font-size:.86rem}.flow b{color:#516378}.tags{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}.tag{display:inline-block;background:#e9f0f7;color:#29475d;border-radius:5px;padding:3px 7px;font-size:.75rem;font-weight:650}.record{border-top:1px solid var(--line);padding:14px 0}.record:first-child{border:0}.record p{margin-bottom:.45rem}.controls{display:flex;gap:12px;flex-wrap:wrap;align-items:end;margin:12px 0 18px}.controls label{display:block;flex:1;min-width:150px;font-weight:650;font-size:.88rem}input,select{display:block;width:100%;background:#fff;border:1px solid #a9bbce;border-radius:7px;min-height:44px;padding:8px;margin-top:4px}details{border-top:1px solid var(--line);padding:12px 0}summary{font-weight:650;cursor:pointer;min-height:32px}dl{margin:0}dt{font-weight:700;margin-top:9px}dd{margin:0 0 6px}.empty{padding:16px;background:#f2f6fa;border-radius:8px}.steps{display:grid;gap:9px}.steps button{text-align:left;width:100%}.step-active{border-left:4px solid #125b75;background:#e8f4f6;padding:14px;border-radius:6px}.footer{font-size:.83rem;color:var(--muted);margin-top:24px}ul{padding-left:1.2rem}li{margin-bottom:6px}code{font-size:.83em}#status{min-height:1.4em}.bar{height:5px;background:#125b75;border-radius:4px;margin-bottom:14px;width:56px}@media(max-width:760px){.shell{padding:12px 12px 32px}header{padding:20px 16px;border-radius:12px}.metrics{grid-template-columns:repeat(2,minmax(0,1fr))}.metric{padding:10px}.grid{grid-template-columns:minmax(0,1fr)}.panel{padding:15px}.nodes{grid-template-columns:minmax(0,1fr)}nav{gap:6px}nav button{flex:1 1 42%;padding:7px}.controls label{min-width:0;flex-basis:100%}.flow b{font-size:.7rem}}
</style></head><body><a class="skip" href="#main">Skip to content</a><div class="shell">
<header><div class="eyebrow">Engineering case study / Architecture explorer</div><h1>AI Classroom Assistant</h1><p class="subtitle">Explore the professor-to-student learning loop, source-backed requirements, and prospective verification design. At Anvillent, I led product definition, architecture direction and coordination of the four-engineer implementation team (first-hand account).</p><div class="metrics" id="metrics"></div><p class="notice">Retrospective portfolio reconstruction • No historical application code, live AI, deployment or executed historical acceptance tests are represented.</p></header>
<nav aria-label="Explorer sections" id="nav"></nav><main id="main" tabindex="-1"><div id="status" role="status" aria-live="polite" class="muted"></div><div id="content"></div></main><footer class="footer">Evidence: original PRD and six-week plan, project-lead account, reviewed public structured specifications. Reported stack: React, Flask/Python, GPT-4, S3, EC2. Original company documents and implementation are not redistributed. All interactions are local and read-only.</footer></div>
<script id="source" type="application/json">__DATA__</script><script>
'use strict';
const data=JSON.parse(document.getElementById('source').textContent);const content=document.getElementById('content'),status=document.getElementById('status');
const el=(tag,text,cls)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n};
const add=(parent,tag,text,cls)=>{const n=el(tag,text,cls);parent.append(n);return n};
const button=(parent,text,fn,cls='pill')=>{const n=add(parent,'button',text,cls);n.type='button';n.addEventListener('click',fn);return n};
const reqs=data.requirements, cases=data.scenarios, risks=data.risks;
const count=cases.reduce((a,s)=>a+s.assertions.length,0);
for(const [n,t] of [[reqs.length,'Traceable requirements'],[cases.length,'Prospective scenarios'],[count,'Proposed assertions'],[risks.length,'Risk designs']]){const m=add(document.getElementById('metrics'),'div',undefined,'metric');add(m,'strong',String(n));add(m,'span',t)}
const components=[
 ['Professor','Professor experience','Create/open a class; manage materials and optionally issue a code.','R02 R03 R06 R07 R08 R09 R10 R11 R18'],
 ['Student','Student experience','Authenticate, enroll and choose a class-scoped tutoring mode.','R01 R04 R05 R12 R13'],
 ['ProfUI','Professor interface','Role-specific entry to classroom administration.','R02 R18 R06 R07 R08 R09 R10 R11 R03'],
 ['StudentUI','Student interface','Class enrollment, question interaction and formative practice.','R01 R04 R05 R12 R13 R15 R16 R17'],
 ['Auth','Identity / role gate','Proposed server-side checks; actual authentication implementation unknown.','R01 R02'],
 ['Class','Class & enrollment','Class identity, code lookup, membership and ownership. Code issuance is independent of resource management.','R03 R04 R05 R10 R18'],
 ['Resources','Course resources','Authorized class materials and context; retrieval mechanism unverified.','R06 R07 R08 R09 R11 R14'],
 ['Tutor','Tutor orchestration','Class scope, Q&A and concept-practice coordination; actual prompts unknown.','R12 R13 R14 R15 R16 R17'],
 ['Metadata','Class/member state','Unspecified persistence capability; no database vendor inferred.','R03 R05 R18'],
 ['Objects','Course file storage','AWS S3 reported, exact storage and access configuration unknown.','R06 R11 R14'],
 ['Model','AI service boundary','GPT-4 reported; model output and failure paths are conceptual.','R15 R16 R17']];
const names=Object.fromEntries(components.map(c=>[c[0],c[1]]));
let active='Architecture',selected='Tutor',journey='Professor: create & manage',step=0,initialSearch='';
const sections=['Architecture','Journeys','Requirements','Validation','Delivery'];const nav=document.getElementById('nav');
for(const s of sections){const b=button(nav,s,()=>switchView(s));b.dataset.section=s;}
function switchView(s,query=''){active=s;initialSearch=query;for(const b of nav.children){if(b.dataset.section===s)b.setAttribute('aria-current','page');else b.removeAttribute('aria-current')}status.textContent=s+' view';content.replaceChildren();({Architecture:architecture,Journeys:journeys,Requirements:requirements,Validation:validation,Delivery:delivery}[s])()}
const panel=(p,title,sub)=>{const n=add(p,'section',undefined,'panel');add(n,'div',undefined,'bar');add(n,'h2',title);if(sub)add(n,'p',sub,'muted');return n};
const pairs=(parent,obj,keys)=>{const d=add(parent,'dl');for(const [key,label] of keys){add(d,'dt',label);let v=obj[key];add(d,'dd',Array.isArray(v)?v.join(', ')||'None':String(v??'Not specified'))}return d};
const tags=(parent,values)=>{const p=add(parent,'div',undefined,'tags');for(const v of values)add(p,'span',v,'tag')};
function architecture(){const g=add(content,'div',undefined,'grid');const p=panel(g,'Logical system map','Choose a component to inspect its responsibilities, source locators and exact reviewed directional connections.');const img=add(p,'img',undefined,'overview');img.alt='Conceptual system overview: professor and student connect to the classroom platform, which accesses course materials and the AI learning service.';img.src='data:image/svg+xml;base64,'+data.overview;const list=add(p,'div',undefined,'nodes');const detail=panel(g,'Component evidence','Conceptual architecture, not a deployed service inventory.');const choices=[];for(const c of components){const b=button(list,c[1],()=>{selected=c[0];draw()},'node');b.dataset.id=c[0];add(b,'span',c[0]);choices.push(b)}function draw(){for(const b of choices)b.setAttribute('aria-pressed',String(b.dataset.id===selected));detail.replaceChildren();const c=components.find(x=>x[0]===selected);add(detail,'div','E5 · reconstructed component','kicker');add(detail,'h2',c[1]);add(detail,'p',c[2]);add(detail,'h3','Reviewed data-flow connections');const edges=data.edges['system-context.svg'].filter(e=>e.split('->').includes(selected));for(const e of edges){const [a,b]=e.split('->');const f=add(detail,'div',undefined,'flow');add(f,'span',names[a]||a);add(f,'b','→');add(f,'span',names[b]||b)}add(detail,'h3','Source-backed requirements');for(const r of reqs.filter(r=>c[3].split(' ').includes(r.id))){const d=add(detail,'div',undefined,'record');add(d,'h3',r.id+' · '+r.capability);add(d,'p',r.source,'muted');button(d,'Inspect '+r.id,()=>{switchView('Requirements',r.id);content.querySelector('input').focus()})} }draw()}
const journeysData={
'Professor: create & manage':[['Authenticate','R02','Role gate'],['Create or reopen owned class','R18','Single class creation; existing class may be reopened.'],['Add resources or skip initial upload','R06 R07 R08 R09 R10','Independent optional content setup.'],['Issue code if enrollment needed','R03','Code issuance is optional, not a content prerequisite.'],['Download available resources','R11','Generation is ambiguous in the sources.']],
'Professor: empty class':[['Authenticate','R02','Professor role required.'],['Create an owned class','R18','One class record.'],['Choose skip upload','R10','Zero initial files; alternate creation path.'],['Issue code if needed','R03','Optional action after creation.']],
'Student: enrollment':[['Authenticate','R01','Student workspace.'],['Validate code','R04','Invalid code: correct and retry, no resource disclosure.'],['Join intended classroom','R05','Membership is class scoped.'],['Initialize tutoring','R12','Select permitted class context.'],['Choose mode','R13','Q&A or concept learning.']],
'AI: course Q&A':[['Select enrolled class','R05 R12','Membership prerequisite.'],['Choose Q&A','R13','Alternative to concept learning.'],['Obtain authorized subject data','R14','Missing/unreadable context is a separate outcome.'],['Answer or disclose uncertainty','R15','Provider error is not a healthy response.']],
'AI: concept practice':[['Select class and concept mode','R12 R13','Uploaded files are not a mandatory concept prerequisite in the proposed fixture.'],['Explain topic and provide three practice problems','R16','Three problems explicit in original student flowchart.'],['Evaluate attempt','R17','Formative feedback; actual algorithm unknown.'],['Retry or advance','R17','Incorrect: review and retry; correct: progress.']]};
function journeys(){const g=add(content,'div',undefined,'grid');const p=panel(g,'Source-derived journeys','Step through conceptual paths; these are not original application screens.');const l=add(p,'div',undefined,'steps');const d=panel(g,'Journey step');function draw(){l.replaceChildren();for(const [i,key] of Object.keys(journeysData).entries()){const b=button(l,key,()=>{journey=key;step=0;draw();l.children[i].focus()});b.setAttribute('aria-pressed',String(key===journey))}const steps=journeysData[journey];d.replaceChildren();add(d,'div',journey,'kicker');add(d,'h2','Step '+(step+1)+' of '+steps.length);const row=add(d,'div',undefined,'step-active');add(row,'h3',steps[step][0]);add(row,'p',steps[step][2]);tags(row,steps[step][1].split(' '));for(const r of reqs.filter(r=>steps[step][1].split(' ').includes(r.id)))add(row,'p',r.source,'muted');const c=add(d,'div',undefined,'flow');const prev=button(c,'Previous',()=>{step--;draw();d.querySelectorAll('button')[step===0?1:0].focus()});prev.disabled=step===0;const next=button(c,'Next',()=>{step++;draw();d.querySelectorAll('button')[step===steps.length-1?0:1].focus()});next.disabled=step===steps.length-1;add(d,'h3','All steps');const ol=add(d,'ol');for(const s of steps)add(ol,'li',s[0]);}draw()}
function filterPanel(title,description,options,render){const p=panel(content,title,description);const c=add(p,'div',undefined,'controls');const lab=add(c,'label','Search');const input=add(lab,'input');input.type='search';input.placeholder='ID, keyword or source';input.value=initialSearch;const sl=add(c,'label','Filter');const select=add(sl,'select');for(const x of options){const o=add(select,'option',x);o.value=x}const list=add(p,'div');const update=()=>{list.replaceChildren();render(list,input.value.trim().toLowerCase(),select.value)};input.addEventListener('input',update);select.addEventListener('change',update);update()}
function requirements(){filterPanel('Requirements traceability','Original PRD/timeline locators with reconstructed dependencies and acceptance criteria.',['All',...new Set(reqs.map(r=>r.actor))],(list,q,f)=>{const rows=reqs.filter(r=>(f==='All'||r.actor===f)&&(/^r[0-9]{2}$/.test(q)?r.id.toLowerCase()===q:JSON.stringify(r).toLowerCase().includes(q)));status.textContent=rows.length+' of '+reqs.length+' requirements';if(!rows.length)add(list,'p','No matching requirements.','empty');for(const r of rows){const d=add(list,'details');add(d,'summary',r.id+' · '+r.capability);pairs(d,r,[['actor','Actor'],['component','Conceptual component'],['source','Original source locator'],['dependencies','Dependencies'],['acceptance','Prospective acceptance'],['status','Evidence status'],['test_status','Historical test status']]);const ss=cases.filter(s=>s.requirements.includes(r.id));add(d,'h3','Related acceptance scenarios');const links=add(d,'div',undefined,'flow');for(const s of ss)button(links,s.id,()=>{switchView('Validation',s.id);content.querySelector('input').focus()});}})}
function validation(){filterPanel('Acceptance and risk design','Inspect every canonical scenario, assertion and proposed risk test. These are not historical test results.',['All','Acceptance scenarios','Risk scenarios'],(list,q,f)=>{const ss=cases.filter(s=>(f!=='Risk scenarios')&&(/^(?:s|rk)[0-9]{2}$/.test(q)?s.id.toLowerCase()===q:JSON.stringify(s).toLowerCase().includes(q)));const rr=risks.filter(s=>(f!=='Acceptance scenarios')&&(/^(?:s|rk)[0-9]{2}$/.test(q)?s.id.toLowerCase()===q:JSON.stringify(s).toLowerCase().includes(q)));status.textContent=ss.length+' acceptance scenarios · '+rr.length+' risk scenarios';if(!ss.length&&!rr.length)add(list,'p','No matching scenarios.','empty');for(const s of ss){const d=add(list,'details');add(d,'summary',s.id+' · '+s.title);add(d,'p','Prospective — not executed against historical app.','muted');tags(d,s.requirements);pairs(d,s,[['given','Given'],['when','When'],['then','Then'],['must_not','Must not'],['evidence','Evidence to collect']]);for(const a of s.assertions){const x=add(d,'div',undefined,'record');add(x,'h3',a.id+' · '+a.kind);tags(x,a.requirements);pairs(x,a,[['oracle','Expected outcome'],['evidence','Evidence to collect']])}}for(const s of rr){const d=add(list,'details');add(d,'summary',s.id+' · '+s.title);pairs(d,s,[['risk_id','Risk'],['fixture','Fixture'],['action','Action'],['oracle','Proposed oracle'],['evidence','Evidence to collect'],['status','Status']])}})}
function delivery(){const g=add(content,'div',undefined,'grid');const p=panel(g,'Six-week planned roadmap','E2 · original engineering plan; not an execution log.');for(const [i,t] of ['Requirements, alignment and UI/UX','Application foundation and authentication','Class codes and professor resources','Professor dashboard and student interface','AI Q&A integration','Concept learning, integration and QA'].entries()){const d=add(p,'div',undefined,'record');add(d,'div','WEEK '+(i+1),'kicker');add(d,'h3',t)}const d=panel(g,'Architecture decisions','Retrospective analysis of documented direction, not contemporaneous ADRs.');for(const [i,t] of ['Scope the first release to a learning loop','Separate professor administration from student learning','Use class codes for enrollment','Treat resources as course context','Separate Q&A and concept learning','Store exam resources; defer on-platform assessment','Prioritize integrated QA before release'].entries()){const x=add(d,'div',undefined,'record');add(x,'h3','D'+(i+1)+' · '+t)}add(d,'p','First-hand account: the four-engineer team completed a functional MVP. Actual effort, deployment, performance and adoption are unverified.','muted')}
switchView('Architecture');
</script></body></html>'''


def render(data=None):
    return HTML.replace('__DATA__', payload(load() if data is None else data))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    output = args.output.resolve()
    if output.is_relative_to(ROOT):
        parser.error('write the generated HTML outside the reviewed source tree')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render(), encoding='utf-8')
    print('Generated offline explorer:', output)


if __name__ == '__main__':
    main()
