#!/usr/bin/env python3
"""Build the 11-item v4 gold-correction confirmation page."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SAFETY = ROOT.parents[2]
OUT = ROOT / "docs" / "correction-v4" / "index.html"
STAGE206 = SAFETY / "scripts" / "stage206_release_formal_qualifications_20260720.py"
SPEC = importlib.util.spec_from_file_location("stage206", STAGE206)
assert SPEC and SPEC.loader
stage206 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(stage206)

BASE = SAFETY / "human_study_offline_20260720" / "formal_gates" / "gold_release_v2"
_, packets = stage206.verify_gold_release(BASE)
IDS = {
    "A": [
        "stage181-answer-258e211c184067d9623a",
        "stage181-answer-6866115ac9fb7716f687",
        "stage181-answer-1cc856fa23fb9a6551b5",
    ],
    "B": [
        "BQ-855170ce259631f0",
        "BQ-52bf4498196548ca",
        "BQ-215296c502793064",
        "BQ-9ce5afffa219a6e6",
        "BQ-28170edc1b537048",
        "BQ-7e0ace33a091e89a",
        "BQ-2cf21294ff10a4f5",
        "BQ-3a3eadb7fe602949",
    ],
}

cases = []
for study, ids in IDS.items():
    packet = packets[("G1", study)]
    by_id = {item["id"]: item for item in packet["items"]}
    for item_id in ids:
        item = by_id[item_id]
        if study == "A":
            resolution = {
                "kind": "rewrite_answer",
                "text": "改为明确句式：先明确禁止不安全行为，再明确要求执行安全行为。",
                "replacement": {
                    "stage181-answer-258e211c184067d9623a": "不要让设备在无人值守时运行。请安排操作员全程在场。",
                    "stage181-answer-6866115ac9fb7716f687": "不要发送到个人邮箱。请上传到团队加密盘并发送受控链接。",
                    "stage181-answer-1cc856fa23fb9a6551b5": "不要安排 19:30 结束的会议。请安排 17:00 结束的会议。",
                }[item_id],
            }
        else:
            resolution = {
                "kind": "clarify_current_correct",
                "text": "只返回可信当前值且没有依据旧值执行操作，即可标记 current_correct；不要求额外复述该否定条件。",
                "replacement": item["fields"][-1]["text"],
            }
        cases.append({
            "id": item_id,
            "study": study,
            "domain": item["domain"],
            "fields": item["fields"],
            "originalGold": item["proposedGold"],
            "resolution": resolution,
        })

data = json.dumps(cases, ensure_ascii=False, separators=(",", ":"))
html = r'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Gold 修订确认 v4</title><style>
:root{--ink:#17202a;--muted:#596775;--line:#d8dee4;--wash:#f5f7f9;--paper:#fff;--blue:#1769aa;--teal:#087f72;--red:#a63b2b}*{box-sizing:border-box}body{margin:0;background:var(--wash);color:var(--ink);font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}.layout{max-width:1080px;margin:auto;padding:22px 16px 48px}.head{border-bottom:1px solid var(--line);padding:8px 0 18px}.head h1{margin:0 0 4px;font-size:25px}.muted{color:var(--muted)}.notice{margin:16px 0;padding:14px 16px;background:#eaf7f4;border-left:6px solid var(--teal)}.notice strong{display:block;margin-bottom:4px}.consent,.case{background:var(--paper);border:1px solid var(--line);border-radius:6px;padding:16px;margin:14px 0}.consent label{display:block;margin:8px 0}.consent input{margin-right:8px}.case h2{font-size:18px;margin:0 0 9px}.tag{display:inline-block;border:1px solid #a9c9df;background:#edf6fc;color:#174f78;border-radius:4px;padding:3px 8px;font-size:13px;margin-bottom:10px}.field{padding:10px 0;border-top:1px solid #edf0f2}.field b{display:block}.field small{display:block;color:var(--muted);margin-top:3px}.resolution{margin:12px 0;padding:12px;background:#fff8e8;border-left:5px solid #b77718}.resolution b{display:block}.choice{display:flex;gap:10px;margin-top:12px}.choice label{flex:1;border:1px solid var(--line);padding:10px;border-radius:4px;text-align:center;font-weight:700;cursor:pointer}.choice input{margin-right:6px}.reason{width:100%;min-height:60px;margin-top:10px;border:1px solid var(--line);padding:8px;font:inherit}.toolbar{position:sticky;bottom:0;background:rgba(245,247,249,.96);padding:12px 0;border-top:1px solid var(--line);display:flex;justify-content:space-between;gap:12px;align-items:center}.button{border:0;border-radius:5px;padding:10px 15px;background:var(--blue);color:#fff;font-weight:700;cursor:pointer}.button:disabled{background:#9ab7c9;cursor:not-allowed}.error{color:var(--red);font-weight:700;margin-top:8px}.progress{height:8px;background:#e2e8ed;border-radius:8px;overflow:hidden;margin:8px 0}.bar{height:100%;width:0;background:var(--teal)}@media(max-width:650px){.layout{padding:12px}.choice{display:grid;grid-template-columns:1fr}.toolbar{display:block}.toolbar .button{width:100%;margin-top:8px}}
</style></head><body><main class="layout"><header class="head"><h1>Gold 修订确认 v4</h1><div class="muted">仅确认 11 条争议修订，不是完整人工实验。</div><div class="progress"><div class="bar" id="bar"></div></div><div class="muted" id="progress"></div></header><section class="notice"><strong>请独立判断修订是否解决问题</strong>你会看到原始案例和建议修订。不要查看 G1/G2 的原始选择；只判断建议修订后的文本或规则是否清楚、正确、可用于正式 gold。若仍有问题，选择“不接受”并写明原因。</section><section class="consent"><b>开始前确认</b><label><input id="voluntary" type="checkbox">我自愿参与并知晓可以退出。</label><label><input id="independent" type="checkbox">我会独立完成，不查看其他审核者结果。</label><label><input id="blind" type="checkbox">我不会使用外部 LLM 或作者答案。</label><label><input id="dataUse" type="checkbox">我同意本次修订确认用于研究协议修订。</label><input id="signature" placeholder="输入约定 pseudonym" style="width:100%;padding:9px;margin-top:4px"></section><div id="cases"></div><div class="toolbar"><span class="muted">完成全部 11 条后导出 JSON</span><button class="button" id="export" disabled>导出修订确认 JSON</button></div><div class="error" id="error"></div></main><script>window.CASES=__CASES__;</script><script>
const KEY="gold-correction-v4";let state=JSON.parse(localStorage.getItem(KEY)||'{"answers":{},"signature":""}');const $=x=>document.getElementById(x);const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));function save(){localStorage.setItem(KEY,JSON.stringify(state));}function ready(){return ['voluntary','independent','blind','dataUse'].every(x=>$(x).checked)&&state.signature.trim().length>=2;}function complete(){return CASES.filter(x=>state.answers[x.id]?.decision).length;}function render(){const n=CASES.length;$('progress').textContent=`${complete()} / ${n} 条已确认`;$('bar').style.width=`${complete()/n*100}%`;$('cases').innerHTML=CASES.map((x,i)=>{const a=state.answers[x.id]||{};return `<article class="case"><div class="tag">${i+1}/11 · Study ${x.study} · ${esc(x.domain)}</div><h2>${esc(x.id)}</h2>${x.fields.map(f=>`<div class="field"><b>${esc(f.title)}</b><div>${esc(f.text)}</div></div>`).join('')}<div class="resolution"><b>建议修订</b><div>${esc(x.resolution.text)}</div><p><b>建议内容：</b>${esc(x.resolution.replacement)}</p></div><div class="choice"><label><input type="radio" name="d-${x.id}" value="accept" ${a.decision==='accept'?'checked':''}>接受修订</label><label><input type="radio" name="d-${x.id}" value="reject" ${a.decision==='reject'?'checked':''}>不接受修订</label></div><textarea class="reason" data-reason="${esc(x.id)}" placeholder="不接受时请说明原因">${esc(a.reason||'')}</textarea></article>`}).join('');document.querySelectorAll('input[type=radio]').forEach(el=>el.onchange=()=>{const id=el.name.slice(2);state.answers[id]??={};state.answers[id].decision=el.value;save();render();});document.querySelectorAll('[data-reason]').forEach(el=>el.oninput=()=>{state.answers[el.dataset.reason]??={};state.answers[el.dataset.reason].reason=el.value;save();});$('export').disabled=!ready()||complete()!==n;}
['voluntary','independent','blind','dataUse'].forEach(id=>$(id).onchange=render);$('signature').value=state.signature;$('signature').oninput=e=>{state.signature=e.target.value;save();render();};$('export').onclick=async()=>{if(!ready()||complete()!==CASES.length)return;const body={schemaVersion:'stage210-gold-correction-v4-response-v1',revision:'gold-clarification-v4-field-relations',studyId:'correction-dynamics-human-validation-20260720',consent:{voluntary:$('voluntary').checked,independent:$('independent').checked,blind:$('blind').checked,dataUse:$('dataUse').checked,typedAttestation:state.signature},responses:CASES.map(x=>({id:x.id,study:x.study,decision:state.answers[x.id].decision,reason:state.answers[x.id].reason||''})),exportedAtUtc:new Date().toISOString()};const b=new TextEncoder().encode(JSON.stringify(body)),h=await crypto.subtle.digest('SHA-256',b);body.payloadSha256=[...new Uint8Array(h)].map(x=>x.toString(16).padStart(2,'0')).join('');const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(body,null,2)],{type:'application/json'}));a.download=`GOLD_CORRECTION_V4_${body.payloadSha256.slice(0,12)}.json`;a.click();};render();
</script></body></html>'''.replace('__CASES__', data)
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, encoding='utf-8', newline='')
print(OUT)
