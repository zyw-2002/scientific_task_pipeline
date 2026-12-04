# Iteration 018: preparation budgets, script argv and Docker lifecycle

The previous cohort exposed S005's 600-second acquisition timeout, S058's
unsupported `--data-dir` argument and S016's Docker address pool exhaustion.
This candidate changes generic pipeline infrastructure, without editing cases,
scientific metrics, Q/D/T rubrics, or immutable prior evidence.

## Changes

- Acquisition commands get a 7200-second minimum; validators retain declared
  budgets. The default outer preparation deadline covers every command and
  validation budget plus 300 seconds. An explicit CLI timeout remains honored.
  Failed partial attempts stay archived. This does not implement automatic
  HTTP range resume for arbitrary task-authored downloaders.
- Stage2 parses simple package-local Python argparse declarations without
  imports or execution. It identifies unsupported long options and missing
  scripts. Dynamic parsers/subcommands are left for runtime checks rather than
  rejected speculatively. The new checker identifies S058's actual invalid argv.
- Harbor trial outcomes are read before requiring score exports, so Docker
  startup failures are not hidden by a zero CLI exit code. Address pool
  exhaustion is recorded as `infrastructure_fail`.
- Generated local networks have pipeline scope and owner UID labels. Before
  launch and after completion, cleanup inspects only matching networks and
  removes only empty networks with a completed-run marker. Docker still
  rejects removal if another endpoint appeared after inspection. No global
  prune, container stop, image removal, cross-task network reuse, or Docker
  daemon modification is performed. Independent private evaluator networks
  remain isolated. Inventory alone cannot prove address-pool availability;
  the actual startup result remains authoritative.

## Validation

80 unit checks ran: 78 passed, two opt-in Docker checks skipped. Both Docker
checks then passed against the existing trajectory image. A read-only check
of the actual S058 package reports unsupported `--data-dir` in three resource
recipes. Scoped live network cleanup inspected zero owned networks and removed
zero. Tests cover endpoint-attached and unfinished networks being preserved,
trial startup failures without score exports, parser extensions being allowed,
and acquisition/validation budgets.

The candidate remains on the iteration branch; no main promotion is justified.
