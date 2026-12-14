{
  "name": "greenonion-product-cockpit",
  "version": "0.1.0",
  "private": true,
  "engines": {
    "node": ">=22.13.0"
  },
  "scripts": {
    "dev": "vinext dev",
    "build": "vinext build",
    "start": "vinext start",
    "test:b1-internal": "tsx harness/runners/b1-internal-simulation.ts",
    "test:b1-p21-handoff": "tsx harness/runners/b1-p21-integration-handoff.ts",
    "test:b1-p21-browser": "tsx --test tests/b1-p21-signed-browser.test.ts",
    "test:b1-class-catalog-store": "tsx --test tests/b1-class-catalog-store.test.ts",
    "validate:runtime-principal": "tsx scripts/validate-runtime-principal.ts",
    "test:harness": "tsx --test tests/go-ertrag-ui.test.tsx tests/go-ertrag-admin.test.ts tests/go-ertrag-ablage.test.ts tests/go-ertrag-standard.test.ts tests/go-ertrag-speicher.test.ts tests/go-ertrag-profil.test.ts tests/go-ertrag-import.test.ts tests/go-ertrag-auswertung.test.ts tests/prozessmessung-laufsteuerung.test.ts tests/prozessmessung-laufplan.test.ts tests/prozessmessung-geordneter-lauf.test.ts tests/prozessmessung-quellpuffer.test.ts tests/prozessmessung-stichprobe.test.ts tests/prozessmessung-guete-scan.test.ts tests/prozessmessung-guete-delta.test.ts tests/prozessmessung-guete-ablauf.test.ts tests/prozessmessung-guete-cockpit-e2e.test.ts tests/prozessmessung-guete-vorlaeufig.test.ts tests/prozessmessung-guete-vorlaeufig-e2e.test.ts tests/prozessmessung-guete-vorlaeufig-abbruch.test.ts tests/prozessmessung-warteschlange.test.ts tests/prozessmessung-vorgang-store.test.ts tests/prozessmessung-vorgaenge.test.ts tests/prozessmessung-reihenfolge.test.ts tests/prozessmessung-kennzahlen-store.test.ts tests/prozessmessung-auswertung.test.ts tests/prozessmessung-gesamt.test.ts tests/prozessmessung-verarbeitung.test.ts tests/prozessmessung-etappe.test.ts tests/prozessmessung-fortsetzung.test.ts tests/prozessmessung-admin.test.ts tests/prozessmessung-intern.test.ts tests/prozessmessung-public.test.ts tests/prozessmessung-weiterleitung.test.ts tests/prozessmessung-control.test.ts tests/prozessmessung-mandant.test.ts tests/prozessmessung-einladung.test.ts tests/prozessmessung-anmeldung.test.ts tests/prozessmessung-regeln.test.ts tests/prozessmessung-konfig-store.test.ts tests/prozessmessung-konfiguration.test.ts tests/prozessmessung-zuteilung.test.ts tests/prozessmessung-kosten.test.ts tests/prozessmessung-erp.test.ts tests/prozessmessung-paritaet.test.ts tests/prozessmessung-refresh.test.ts tests/prozessmessung-rohdaten.test.ts tests/prozessmessung-graph.test.ts tests/decider-smoke.test.ts tests/prozessmessung-eingang.test.ts tests/prozessmessung-eu.test.ts tests/prozessmessung-token-store.test.ts tests/prozessmessung-identitaet.test.ts tests/systemone-client.test.ts tests/prozessmessung-schwaerzung.test.ts tests/pass3.test.ts tests/orchestration-plan.test.ts tests/catalog-contracts.test.ts tests/b1-release-package.test.ts tests/b1-internal-runner.test.ts tests/b1-p21-integration-handoff.test.ts tests/b1-p21-cockpit-runtime.test.ts tests/b1-review-inbox.test.ts tests/b1-review-inbox-router.test.ts tests/b1-learning-calibration.test.ts tests/b1-learning-calibration-router.test.ts tests/b1-status-monitor-types.test.ts tests/b1-status-monitor-groups.test.ts tests/b1-status-monitor-router.test.ts tests/b1-case-detail-types.test.ts tests/b1-pilot-status-types.test.ts tests/b1-pilot-status-router.test.ts tests/b1-pilot-status-render.test.ts tests/b1-tenant-options.test.ts tests/b1-admin-navigation.test.ts tests/b1-admin-overview.test.ts tests/b1-class-catalog-admin-types.test.ts tests/b1-class-catalog-admin-router.test.ts tests/b1-onboarding-import.test.ts tests/b1-class-confirmation-export.test.ts tests/b1-class-confirmation-export-kundensprache.test.ts tests/b1-quality-manager-admin-types.test.ts tests/b1-quality-manager-admin-router.test.ts tests/b1-settings-types.test.ts tests/b1-settings-store.test.ts tests/b1-settings-draft-store.test.ts tests/b1-settings-draft-router.test.ts tests/b1-class-catalog-draft-store.test.ts tests/b1-class-catalog-draft-router.test.ts tests/b1-settings-router.test.ts tests/b1-settings-session.test.ts tests/b1-settings-session-router.test.ts tests/b1-retention-escalation-types.test.ts tests/b1-retention-escalation-store.test.ts tests/b1-retention-escalation-router.test.ts tests/b1-economics-profile-types.test.ts tests/b1-economics-profile-store.test.ts tests/b1-economics-profile-router.test.ts tests/b1-authorize.test.ts tests/b1-authorization-router.test.ts tests/b1-decide-adapters.test.ts tests/b1-entwurf-adapters.test.ts tests/b1-audit-access-proxy.test.ts tests/b1-mailbox-gateway.test.ts tests/b1-mailbox-gateway-google.test.ts tests/b1-gmail-test-boundary.test.ts tests/b1-mailbox-gateway-test-environment.test.ts tests/b1-mailbox-gateway-admin.test.ts tests/b1-operating-profile-types.test.ts tests/b1-operating-profile-store.test.ts tests/b1-operating-profiles-router.test.ts tests/email-routing-review.test.ts tests/email-routing-review-router.test.ts tests/content-radar-router.test.ts tests/process-registry-router.test.ts tests/outreach-linkedin-router.test.ts tests/project-data.test.ts tests/notion-checklist.test.ts tests/ai-desk-task.test.ts tests/ai-desk-router.test.ts tests/ai-desk-context-provider.test.ts tests/ai-desk-context-gateway.test.ts tests/sim-proposed-action.test.ts tests/azure-legacy-b1-adapter.test.ts tests/b1-azure-legacy-shadow.test.ts tests/b1-context-snapshot.test.ts tests/b1-draft-review.test.ts tests/b1-m5c-review-task.test.ts tests/b1-sim-api-runner.test.ts tests/b1-sim-m2-runner.test.ts tests/b1-sim-m4a-context.test.ts tests/b1-sim-m7-shadow.test.ts tests/b1-sim-m8-calibration.test.ts tests/validate-runtime-principal.test.ts tests/meeting-lifecycle.test.ts tests/meeting-entity-resolution.test.ts tests/meeting-lifecycle-contracts.test.ts tests/b1-onboarding-draft.test.ts tests/b1-onboarding-draft-router.test.ts tests/b1-onboarding-local-start.test.ts tests/b1-onboarding-review-groups.test.ts tests/b1-service-areas.test.ts tests/b1-service-areas-edit.test.ts tests/b1-service-areas-editor.test.tsx tests/postfach-check.test.ts tests/postfach-check-fetch.test.ts tests/postfach-check-folders.test.ts tests/postfach-check-evaluation.test.ts tests/postfach-check-text.test.ts tests/postfach-check-reference.test.ts tests/postfach-check-solution.test.ts tests/postfach-check-model-crosscheck.test.ts tests/postfach-check-review.test.ts tests/postfach-check-sample.test.ts tests/postfach-check-matrix.test.ts tests/postfach-check-matrix-sample.test.ts tests/postfach-check-matrix-probe.test.ts tests/postfach-check-matrix-followup.test.ts tests/postfach-check-independent-acceptance.test.ts tests/postfach-check-independent-runner.test.ts tests/postfach-check-funnel.test.ts tests/b1-gmail-isolated-readonly.test.ts tests/b1-phase-b-connect.test.ts tests/b1-phase-b-deployment.test.ts",
    "prepare:b1-release-package": "tsx harness/runners/b1-release-package.ts prepare",
    "verify:b1-release-package": "tsx harness/runners/b1-release-package.ts verify",
    "test:b1-sim-api": "tsx harness/runners/b1-sim-api-synthetic.ts",
    "test:b1-sim-m2": "tsx harness/runners/b1-sim-m2-synthetic.ts",
    "test:b1-sim-m8": "tsx harness/runners/b1-sim-m8-cli.ts",
    "test:b1-sim-m4a": "tsx harness/runners/b1-sim-m4a-context.ts",
    "test": "npm run build && npm run test:harness && node --test tests/rendered-html.test.mjs",
    "lint": "eslint . --ignore-pattern dist --ignore-pattern .next",
    "db:generate": "drizzle-kit generate",
    "dev:vinext": "vinext dev --port 3001",
    "build:vinext": "vinext build",
    "start:vinext": "wrangler dev --config dist/server/wrangler.json",
    "deploy:vinext": "vinext-cloudflare deploy --config dist/server/wrangler.json"
  },
  "dependencies": {
    "b1-email-triage": "github:GoGoeeen/b1-email-triage#917d4046967021d0605e8b4b8c41eb561c59ec28",
    "drizzle-orm": "0.45.2",
    "fflate": "0.8.3",
    "lucide-react": "^1.53.0",
    "react": "19.2.9",
    "react-dom": "19.2.9",
    "react-loading-skeleton": "3.5.0"
  },
  "devDependencies": {
    "@cloudflare/vite-plugin": "1.37.1",
    "@cloudflare/workers-types": "^4.20260702.1",
    "@eslint/js": "9.39.4",
    "@next/eslint-plugin-next": "16.2.6",
    "@tailwindcss/postcss": "4.2.1",
    "@types/node": "22.19.19",
    "@types/react": "19.2.14",
    "@types/react-dom": "19.2.3",
    "@vinext/cloudflare": "1.0.0-beta.5",
    "@vitejs/plugin-react": "6.0.2",
    "@vitejs/plugin-rsc": "0.5.26",
    "ajv": "^8.20.0",
    "drizzle-kit": "0.31.10",
    "eslint": "9.39.4",
    "eslint-plugin-jsx-a11y": "6.10.2",
    "eslint-plugin-react": "7.37.5",
    "eslint-plugin-react-hooks": "7.1.1",
    "globals": "16.4.0",
    "react-server-dom-webpack": "19.2.9",
    "tailwindcss": "4.2.1",
    "tsx": "^4.23.10",
    "typescript": "5.9.3",
    "typescript-eslint": "8.59.3",
    "vinext": "1.0.0-beta.5",
    "vite": "8.0.13",
    "wrangler": "4.92.0"
  },
  "type": "module",
  "overrides": {
    "image-size": "2.1.0",
    "@vercel/og": "1.0.3",
    "satori": {
      "fflate": "0.7.5"
    }
  }
}

## Gemeinsamer Einstieg

Der Agent meldet an den Orchestrator, nicht selbst an Martin oder an einen Slack-Kanal. Der Orchestrator prüft Quelle, Wirkung und Vertraulichkeit vor jeder privaten Meldung. Bei einem regulären A0/A1-Fall genügt diese Übergabe im Agenten-Ergebnis; n8n ist kein Pflichtumweg. Der n8n-Adapter verwendet bei Aufrufen aus Workflows denselben Planer. Ein nicht erreichbarer Adapter darf einen geschäftlichen Vorgang weder wiederholen noch als erfolgreich melden.

Jeder Aufruf erhält ein Batch-Objekt mit `contract`, `reviews` und `knownKeys`. Jeder Review enthält `role`, `runId`, `skillVersion`, `state` (`completed | blocked | failed | material_change`) und `kind` (`none | incident | improvement`). Bei einem Befund zusätzlich:

| Feld | Inhalt |
| --- | --- |
| `findingId`, `revision` | Stabiler Schlüssel der Ursache, plus Version des konkreten Befunds. Bei neuer Auswirkung oder konkreter Korrektur neu versionieren. |
| `evidenceRef` | Kurze interne Referenz statt Link, Kundendaten oder Rohtext. |
| `summary`, `expected`, `observed` | Kurzer, bereinigter Befund und nachvollziehbarer Soll/Ist-Vergleich. |
| `impact`, `nextStep` | Konkreter Nutzen oder Schaden und genau ein nächster sicherer Schritt. |

Der Planer liefert ausschließlich `incidents`, `improvements`, `rejected` und `noFinding` zurück. Das Routing ignoriert alle Absenderwünsche nach Empfängern, Aktionen und Berechtigungen. Die kurzen Textfelder müssen vom Absender auf Roh-/Kundendaten bereinigt und vom Orchestrator geprüft sein; die automatische Zeichenprüfung ist keine DLP. Technisch ungültige oder widersprüchliche Fassungen separat prüfen, nicht an Martin als bestätigte Befunde weitergeben.

Der Absender verwendet dieselbe Ursache und Fassung bei Wiederholungen. Der Orchestrator übernimmt die Schlüssel bereits verlässlich zugestellter bzw. reservierter Meldungen in `knownKeys`. Der Planer hängt keine Datenbank an und erhebt keinen Anspruch auf genau-einmalige Zustellung ohne dauerhafte Reservierung/Quittung im Zustellweg. Für einen späteren Live-Adapter: pro Schlüssel reservieren, nach bestätigter Zustellung quittieren, bei ungewisser Zustellung zunächst verifizieren. Nichts breit veröffentlichen; keine automatischen GitHub-, Airtable- oder Evergreen-Aktionen.

## n8n und Test

- `node --test scripts/outcome-review.test.mjs`: synthetische Fachrollen-, Stille-, Dubletten-, Eskalations- und Negativfälle.
- `node scripts/outcome-review.mjs --n8n`: SDK-Quelltext aus derselben Funktion generieren; nicht aus einem handgepflegten Code-Node zurückkopieren.
- n8n: Subworkflow `GreenOnion Outcome Review V1` (interner Aufruf, kein Webhook, kein Versand, keine Credentials). Den bestehenden Transcript Intake erst nach Read-back des Adapters, bestätigtem privaten Empfänger und verifiziertem Zustellnachweis anschließen. Am Abschluss nur ausdrücklich erlaubte Metadaten übergeben, niemals den gesamten Workflow-Output. Der Adapter ersetzt keinen bestehenden Freigabepfad.
- `AI Desk Improvement Workflow V1` bleibt ein separater Altpfad. Seine aktuellen GitHub-/Slack-Aktionen sind kein Bestandteil dieses Vertrags; bestehende Freigaben nicht übertragen. Eine spätere Ablösung separat abnehmen.
