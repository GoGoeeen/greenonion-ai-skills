// Shared, side-effect-free feedback planner. No notification or modification APIs.
import { pathToFileURL } from 'node:url';
export function planOutcomeReview(input) {
  const roleNames = ['willi','vertrieb','delivery','marketing','produkt-entwicklung','finanzen-admin'];
  const version = 'greenonion.outcome-review.v1';
  const empty = { contract: version, incidents: [], improvements: [], rejected: [], noFinding: 0 };
  const id = (v) => typeof v === 'string' && /^[a-zA-Z0-9][a-zA-Z0-9._:-]{0,95}$/.test(v);
  const note = (v) => typeof v === 'string' && v.trim().length > 0 && v.length <= 280 && !/[\u0000-\u001f<>]|@|https?:\/\/|(?:bearer|token|password|kennwort)\s*[:=]/i.test(v);
  if (!input || input.contract !== version || !Array.isArray(input.reviews) || input.reviews.length > 50 ||
      !Array.isArray(input.knownKeys) || input.knownKeys.length > 5000 || !input.knownKeys.every(k => typeof k === 'string' && k.length <= 300)) {
    return { ...empty, rejected: [{index: null, reason: 'invalid_batch'}] };
  }
  const known = new Set(input.knownKeys);
  const incidents = new Map(), improvements = new Map(), rejected = [], conflicts = new Set();
  let noFinding = 0;
  for (const [index, r] of input.reviews.entries()) {
    if (!r || !roleNames.includes(r.role) || !id(r.runId) || !id(r.skillVersion) ||
        !['none','incident','improvement'].includes(r.kind) ||
        !['completed','blocked','failed','material_change'].includes(r.state) ||
        (r.kind === 'none' && ['failed','blocked'].includes(r.state))) {
      rejected.push({index, reason:'invalid_review'}); continue;
    }
    if (r.kind === 'none') { noFinding++; continue; }
    if (![r.findingId,r.revision,r.evidenceRef].every(id) ||
        ![r.summary,r.expected,r.observed,r.impact,r.nextStep].every(note)) {
      rejected.push({index, reason:'missing_or_unsafe_finding'}); continue;
    }
    const key = JSON.stringify([r.kind,r.findingId,r.revision]);
    if (known.has(key) || conflicts.has(key)) continue;
    const queue = r.kind === 'incident' ? incidents : improvements;
    const finding = {key, findingId:r.findingId, revision:r.revision, role:r.role, runId:r.runId,
      skillVersion:r.skillVersion, state:r.state, summary:r.summary.trim(), evidenceRef:r.evidenceRef,
      expected:r.expected.trim(), observed:r.observed.trim(), impact:r.impact.trim(), nextStep:r.nextStep.trim()};
    if (queue.has(key)) {
      const first=queue.get(key);
      if (['summary','expected','observed','impact','nextStep'].some(f=>first[f]!==finding[f])) {
        queue.delete(key);
        conflicts.add(key);
        rejected.push({index, reason:'conflicting_revision'});
      }
      continue;
    }
    queue.set(key,finding);
  }
  return {contract:version, incidents:[...incidents.values()], improvements:[...improvements.values()], rejected, noFinding};
}
export function workflowSource(plan) {
  const js = plan.toString() + '\nreturn $input.all().map(item => ({json: planOutcomeReview(item.json)}));';
  return `import { workflow, trigger, node } from '@n8n/workflow-sdk';
const intake = trigger({
  type: 'n8n-nodes-base.executeWorkflowTrigger', version: 1.1,
  config: { name: 'Outcome Review Input', parameters: { inputSource: 'passthrough' } }
});
const plan = node({
  type: 'n8n-nodes-base.code', version: 2,
  config: { name: 'Private Feedback Plan', parameters: {
    mode: 'runOnceForAllItems', language: 'javaScript', jsCode: ${JSON.stringify(js)}
  } }
});
export default workflow('greenonion-outcome-review-v1', 'GreenOnion Outcome Review V1').add(intake).to(plan);
`;
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href && process.argv[2] === '--n8n') {
  process.stdout.write(workflowSource(planOutcomeReview));
}
