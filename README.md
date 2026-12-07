# qa-skills

A collection of [Claude Code](https://claude.com/claude-code) skills for Quality Assurance
work, organized by the **ISTQB** (International Software Testing Qualifications Board)
syllabus instead of ad hoc categories. The folder structure mirrors ISTQB CTFL (Certified
Tester Foundation Level): fundamentals, static testing, test techniques, test management, and
test tools, plus specialist modules for automation, agile, performance, security, usability,
mobile, and AI-based testing.

This is a personal, public repository. Content is generic and project-agnostic: no company-
specific tooling, internal links, or proprietary workflows.

## Why ISTQB instead of generic categories

A skill named "test-case-generator" with a generic description undertriggers and overtriggers
unpredictably, because "test case" covers techniques with genuinely different inputs, outputs,
and failure modes (an equivalence-partitioned input test is not the same shape of work as a
state-transition test or a use-case-derived test). Structuring around ISTQB's own taxonomy of
test techniques keeps each skill's scope precise, which is what makes Claude's own
triggering precise.

## Structure

```
qa-skills/
├── .claude-plugin/
│   └── marketplace.json              # Claude Code plugin marketplace manifest
├── fundamentals/                      # ISTQB CTFL ch.1 — principles, test process
├── static-testing/                    # ISTQB CTFL ch.3 — reviews, static analysis
├── test-techniques/                   # ISTQB CTFL ch.4
│   ├── black-box/                     #   equivalence partitioning, boundary value,
│   │                                   #   decision table, state transition, use case
│   ├── white-box/                     #   statement/branch coverage
│   └── experience-based/              #   exploratory testing, error guessing
├── test-management/                   # ISTQB CTFL ch.5 — plan, estimate, monitor, close
├── test-tools/                        # ISTQB CTFL ch.6 — tool selection, environment readiness
├── defect-management/                 # Bug reporting, triage, root cause
├── test-automation/                    # ISTQB CTAL-TAE — GTAA architecture, API/E2E generation
├── agile-testing/                      # ISTQB CTFL-AT — acceptance criteria, sprint planning
├── performance-testing/                # ISTQB specialist — load/stress/soak/spike
├── security-testing/                   # ISTQB specialist — OWASP-scoped test cases, STRIDE
├── usability-testing/                  # ISTQB specialist — moderated test scripts
├── mobile-testing/                     # ISTQB specialist — device/OS/network matrix
├── ai-based-testing/                   # ISTQB AI Testing / model-based testing
├── templates/
│   └── SKILL_TEMPLATE.md
├── scripts/
│   └── validate_skill.py              # Lints SKILL.md frontmatter + structure
└── CONTRIBUTING.md
```

Each skill folder is self-contained:

```
<skill-name>/
├── SKILL.md            # required: frontmatter (name, description) + instructions
├── scripts/            # optional: deterministic helper scripts
├── references/         # optional: checklists, templates, domain docs loaded on demand
└── evals/               # optional: test cases in the claude plugin eval format
```

## Skills in this repo (36)

### Fundamentals
| Skill | What it does |
|---|---|
| `testing-principles-advisor` | Audits a test approach against the seven ISTQB testing principles |
| `test-process-mapper` | Maps a team's workflow onto the ISTQB fundamental test process, finds gaps |

### Static testing
| Skill | What it does |
|---|---|
| `requirements-review-facilitator` | Runs a structured review (informal/walkthrough/technical/inspection) of a spec |
| `static-analysis-report-interpreter` | Triages raw lint/SAST output into a prioritized action list |

### Test techniques — black-box
| Skill | What it does |
|---|---|
| `equivalence-partitioning-designer` | Derives equivalence partitions and representative values |
| `boundary-value-analysis-designer` | Derives boundary values around partition edges |
| `decision-table-test-designer` | Builds a decision table, derives one test per distinct rule |
| `state-transition-test-designer` | Models states/transitions, derives valid and invalid transition tests |
| `use-case-test-designer` | Derives tests from a use case's main, alternate, and exception flows |

### Test techniques — white-box
| Skill | What it does |
|---|---|
| `statement-branch-coverage-analyzer` | Finds uncovered statements/branches, derives the tests to close them |

### Test techniques — experience-based
| Skill | What it does |
|---|---|
| `exploratory-charter-generator` | Generates session-based exploratory testing charters |
| `error-guessing-assistant` | Generates error-guessing test ideas from common defect taxonomies |

### Test management
| Skill | What it does |
|---|---|
| `test-plan-generator` | Drafts scope, strategy, risk areas, entry/exit criteria |
| `risk-based-test-strategist` | Prioritizes test effort by product risk (likelihood x impact) |
| `test-estimation-advisor` | Estimates testing effort (metrics-based and expert-based) |
| `test-progress-reporter` | Turns execution data into a status report with a ship/no-ship verdict |
| `test-closure-report-generator` | Produces a closure report: exit criteria, open defects, lessons learned |

### Test tools
| Skill | What it does |
|---|---|
| `test-tool-selection-advisor` | Evaluates tools against fit, cost, viability, integration |
| `test-environment-readiness-checker` | Validates environment readiness before execution starts |

### Defect management
| Skill | What it does |
|---|---|
| `bug-report-writer` | Converts a raw repro description or log dump into a structured bug report |
| `defect-triage-assistant` | Triages a defect backlog by severity and priority |
| `root-cause-classifier` | Classifies defects by root cause to target prevention effort |

### Test automation
| Skill | What it does |
|---|---|
| `api-test-generator` | Generates API test suites from an OpenAPI spec or capture |
| `e2e-test-scaffolder` | Scaffolds Playwright E2E specs from a written test case |
| `test-automation-framework-advisor` | Reviews/recommends automation architecture (GTAA layers) |
| `test-data-generator` | Generates synthetic test data/fixtures sized to a specific test's needs |

### Agile testing
| Skill | What it does |
|---|---|
| `acceptance-criteria-test-mapper` | Maps acceptance criteria to tests, flags coverage gaps |
| `sprint-test-planner` | Plans testing activity across a sprint, flags at-risk stories |

### Performance testing
| Skill | What it does |
|---|---|
| `performance-test-scenario-generator` | Designs load/stress/soak/spike scenarios from NFRs |
| `performance-results-analyzer` | Interprets load test results, identifies the likely bottleneck |
| `requirement-intake-normalizer` | Validates a performance test requirement is complete before scenario design |
| `istqb-threshold-gate` | Validates workload phases and thresholds against ISTQB CTFL-PT rules before script generation |

### Security testing
| Skill | What it does |
|---|---|
| `security-test-case-generator` | Generates defensive security test cases scoped to relevant OWASP categories |
| `threat-model-lite-generator` | Produces a lightweight STRIDE threat model to scope security testing |

### Usability testing
| Skill | What it does |
|---|---|
| `usability-test-script-generator` | Generates a moderated usability test script from a user flow |

### Mobile testing
| Skill | What it does |
|---|---|
| `mobile-test-matrix-generator` | Generates a risk-weighted device/OS/network test matrix |

### AI-based testing
| Skill | What it does |
|---|---|
| `llm-feature-test-case-generator` | Test cases for LLM-powered features: injection, hallucination, consistency |
| `model-based-test-generator` | Builds a behavioral model, derives tests to a defined coverage criterion |

## Installing

As a Claude Code plugin marketplace:

```
/plugin marketplace add fransmarbun/qa-skills
/plugin install equivalence-partitioning-designer@qa-skills
```

Or copy an individual skill folder into your project's `.claude/skills/` (or your user-level
skills directory) to use it standalone, without the marketplace.

## Contributing

See `CONTRIBUTING.md`. New skills start from `templates/SKILL_TEMPLATE.md`, should map to a
real ISTQB concept (not a generic category), and need `evals/` test cases before merging.
