# Code generation report

- **0 verified**, 6 implemented but not executed, 0 still stubs, 0 not started (of 6 ids of the design); verified share 0%
- flows: 0 of 0 verified
- drift: 0 difference(s) between the code and the design (0 high)
- open: 1 assumption(s) of medium or high severity, 0 failed unit(s)

## Coverage

| category | total | verified | implemented, not executed | stub | not started |
|---|---|---|---|---|---|
| classes | 3 | 0 | 3 | 0 | 0 |
| methods | 3 | 0 | 3 | 0 | 0 |
| functions | 0 | 0 | 0 | 0 | 0 |
| endpoints | 0 | 0 | 0 | 0 | 0 |
| screens | 0 | 0 | 0 | 0 | 0 |
| screen_items | 0 | 0 | 0 | 0 | 0 |
| screen_events | 0 | 0 | 0 | 0 | 0 |

## Assembly (final unit)

- status: done
- files added: `start.sh`
- files removed: none
- stubs implemented: none
- verification: not run (no sandbox)

## Acceptance criteria that were not met

- `unit_01`: The tests that were written from the design pass.
- `final`: The project installs with `SETUP_ONLY=1 bash setup.sh`.

## Assumptions that are open

- `ASM-001` (high) The three run() methods only specify that they return a string; their purpose, inputs, processing, and required result are not defined. A programmer cannot determine what Testing, Debugging, or MockTest should execute or what string each method must return. Assumed: Specify the behavior and expected

## Implemented, not executed

`CLS-001`, `CLS-002`, `CLS-003`, `CLS-001.MTH-01`, `CLS-002.MTH-01`, `CLS-003.MTH-01`
