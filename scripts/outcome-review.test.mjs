import test from 'node:test';
import assert from 'node:assert/strict';
import { planOutcomeReview, workflowSource } from './outcome-review.mjs';
const cases = [
  [
    "all-quiet",
    {
      "contract": "greenonion.outcome-review.v1",
      "reviews": [
        {
          "role": "vertrieb",
          "runId": "fixture-vertrieb",
          "skillVersion": "fixture.v1",
          "kind": "none",
          "state": "completed"
        },
        {
          "role": "delivery",
          "runId": "fixture-delivery",
          "skillVersion": "fixture.v1",
          "kind": "none",
          "state": "completed"
        },
        {
          "role": "marketing",
          "runId": "fixture-marketing",
          "skillVersion": "fixture.v1",
          "kind": "none",
          "state": "completed"
        },
        {
          "role": "produkt-entwicklung",
          "runId": "fixture-produkt-entwicklung",
          "skillVersion": "fixture.v1",
          "kind": "none",
          "state": "completed"
        },
        {
          "role": "finanzen-admin",
          "runId": "fixture-finanzen-admin",
          "skillVersion": "fixture.v1",
          "kind": "none",
          "state": "completed"
        },
        {
          "role": "willi",
          "runId": "fixture-willi",
          "skillVersion": "fixture.v1",
          "kind": "none",
          "state": "completed"
        }
      ],
      "knownKeys": []
    },
    [
      0,
      0,
      0,
      6
    ]
  ],
  [
    "incident-vertrieb",
    {
      "contract": "greenonion.outcome-review.v1",
      "reviews": [
        {
          "role": "vertrieb",
          "runId": "fixture-vertrieb",
          "skillVersion": "fixture.v1",
          "kind": "incident",
          "state": "blocked",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        }
      ],
      "knownKeys": []
    },
    [
      1,
      0,
      0,
      0
    ]
  ],
  [
    "incident-delivery",
    {
      "contract": "greenonion.outcome-review.v1",
      "reviews": [
        {
          "role": "delivery",
          "runId": "fixture-delivery",
          "skillVersion": "fixture.v1",
          "kind": "incident",
          "state": "blocked",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        }
      ],
      "knownKeys": []
    },
    [
      1,
      0,
      0,
      0
    ]
  ],
  [
    "incident-marketing",
    {
      "contract": "greenonion.outcome-review.v1",
      "reviews": [
        {
          "role": "marketing",
          "runId": "fixture-marketing",
          "skillVersion": "fixture.v1",
          "kind": "incident",
          "state": "blocked",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        }
      ],
      "knownKeys": []
    },
    [
      1,
      0,
      0,
      0
    ]
  ],
  [
    "incident-produkt-entwicklung",
    {
      "contract": "greenonion.outcome-review.v1",
      "reviews": [
        {
          "role": "produkt-entwicklung",
          "runId": "fixture-produkt-entwicklung",
          "skillVersion": "fixture.v1",
          "kind": "incident",
          "state": "blocked",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        }
      ],
      "knownKeys": []
    },
    [
      1,
      0,
      0,
      0
    ]
  ],
  [
    "incident-finanzen-admin",
    {
      "contract": "greenonion.outcome-review.v1",
      "reviews": [
        {
          "role": "finanzen-admin",
          "runId": "fixture-finanzen-admin",
          "skillVersion": "fixture.v1",
          "kind": "incident",
          "state": "blocked",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        }
      ],
      "knownKeys": []
    },
    [
      1,
      0,
      0,
      0
    ]
  ],
  [
    "incident-willi",
    {
      "contract": "greenonion.outcome-review.v1",
      "reviews": [
        {
          "role": "willi",
          "runId": "fixture-willi",
          "skillVersion": "fixture.v1",
          "kind": "incident",
          "state": "blocked",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        }
      ],
      "knownKeys": []
    },
    [
      1,
      0,
      0,
      0
    ]
  ],
  [
    "same-cause-two-roles",
    {
      "contract": "greenonion.outcome-review.v1",
      "reviews": [
        {
          "role": "vertrieb",
          "runId": "fixture-vertrieb",
          "skillVersion": "fixture.v1",
          "kind": "improvement",
          "state": "completed",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        },
        {
          "role": "delivery",
          "runId": "fixture-delivery",
          "skillVersion": "fixture.v1",
          "kind": "improvement",
          "state": "completed",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        }
      ],
      "knownKeys": []
    },
    [
      0,
      1,
      0,
      0
    ]
  ],
  [
    "prior-delivery",
    {
      "contract": "greenonion.outcome-review.v1",
      "reviews": [
        {
          "role": "vertrieb",
          "runId": "fixture-vertrieb",
          "skillVersion": "fixture.v1",
          "kind": "improvement",
          "state": "completed",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        },
        {
          "role": "delivery",
          "runId": "fixture-delivery",
          "skillVersion": "fixture.v1",
          "kind": "improvement",
          "state": "completed",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        }
      ],
      "knownKeys": [
        "[\"improvement\",\"fixture:case\",\"v1\"]"
      ]
    },
    [
      0,
      0,
      0,
      0
    ]
  ],
  [
    "revision-is-new",
    {
      "contract": "greenonion.outcome-review.v1",
      "reviews": [
        {
          "role": "delivery",
          "runId": "fixture-delivery",
          "skillVersion": "fixture.v1",
          "kind": "improvement",
          "state": "completed",
          "findingId": "fixture:case",
          "revision": "v2",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        }
      ],
      "knownKeys": [
        "[\"improvement\",\"fixture:case\",\"v1\"]"
      ]
    },
    [
      0,
      1,
      0,
      0
    ]
  ],
  [
    "mixed",
    {
      "contract": "greenonion.outcome-review.v1",
      "reviews": [
        {
          "role": "vertrieb",
          "runId": "fixture-vertrieb",
          "skillVersion": "fixture.v1",
          "kind": "incident",
          "state": "blocked",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        },
        {
          "role": "marketing",
          "runId": "fixture-marketing",
          "skillVersion": "fixture.v1",
          "kind": "improvement",
          "state": "completed",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        }
      ],
      "knownKeys": []
    },
    [
      1,
      1,
      0,
      0
    ]
  ],
  [
    "conflict",
    {
      "contract": "greenonion.outcome-review.v1",
      "reviews": [
        {
          "role": "vertrieb",
          "runId": "fixture-vertrieb",
          "skillVersion": "fixture.v1",
          "kind": "improvement",
          "state": "completed",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        },
        {
          "role": "delivery",
          "runId": "fixture-delivery",
          "skillVersion": "fixture.v1",
          "kind": "improvement",
          "state": "completed",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Anderer Schritt"
        },
        {
          "role": "vertrieb",
          "runId": "fixture-vertrieb",
          "skillVersion": "fixture.v1",
          "kind": "improvement",
          "state": "completed",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        }
      ],
      "knownKeys": []
    },
    [
      0,
      0,
      1,
      0
    ]
  ],
  [
    "raw-text-not-forwarded",
    {
      "contract": "greenonion.outcome-review.v1",
      "reviews": [
        {
          "role": "delivery",
          "runId": "fixture-delivery",
          "skillVersion": "fixture.v1",
          "kind": "incident",
          "state": "blocked",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "kontakt@example.test",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen",
          "transcript": "never forward"
        }
      ],
      "knownKeys": []
    },
    [
      0,
      0,
      1,
      0
    ]
  ],
  [
    "blocked-cannot-be-none",
    {
      "contract": "greenonion.outcome-review.v1",
      "reviews": [
        {
          "role": "delivery",
          "runId": "fixture-delivery",
          "skillVersion": "fixture.v1",
          "kind": "none",
          "state": "blocked"
        }
      ],
      "knownKeys": []
    },
    [
      0,
      0,
      1,
      0
    ]
  ],
  [
    "bad-version",
    {
      "contract": "v0",
      "reviews": [
        {
          "role": "vertrieb",
          "runId": "fixture-vertrieb",
          "skillVersion": "fixture.v1",
          "kind": "improvement",
          "state": "completed",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        },
        {
          "role": "delivery",
          "runId": "fixture-delivery",
          "skillVersion": "fixture.v1",
          "kind": "improvement",
          "state": "completed",
          "findingId": "fixture:case",
          "revision": "v1",
          "evidenceRef": "fixture:check",
          "summary": "Fiktiver Fehler",
          "expected": "Ein Ergebnis",
          "observed": "Kein geprüftes Ergebnis",
          "impact": "Abschluss noch offen",
          "nextStep": "Beleg prüfen"
        }
      ],
      "knownKeys": []
    },
    [
      0,
      0,
      1,
      0
    ]
  ]
];
for (const [label, input, expected] of cases) {
  test(label, () => {
    const out = planOutcomeReview(input);
    assert.deepEqual([out.incidents.length,out.improvements.length,out.rejected.length,out.noFinding], expected);
  });
}
test('routing does not accept a receiver or a write action from a report', () => {
  const input = structuredClone(cases[1][1]);
  Object.assign(input.reviews[0], {recipient:'#public', action:'write', transcript:'raw'});
  const out = planOutcomeReview(input);
  assert.equal(out.incidents.length, 1);
  assert.ok(!JSON.stringify(out).match(/#public|transcript|recipient|action/));
});
test('workflow generator embeds the same planner without sending nodes', () => {
  const code = workflowSource(planOutcomeReview);
  assert.ok(code.includes(JSON.stringify(planOutcomeReview.toString()).slice(1,-1)));
  assert.doesNotMatch(code, /n8n-nodes-base\.(slack|airtable|webhook|httpRequest)/);
});
