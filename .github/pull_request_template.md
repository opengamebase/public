## What changed

<!-- One paragraph. Link the issue or specification section this implements. -->

## Contract impact

- [ ] No contract change
- [ ] Specification revised in this PR (section: §__)
- [ ] Error code added/changed (code: ____) and the registry check still passes
- [ ] Endpoint added/changed and the alignment report stays aligned

## Verification

Paste the commands you ran and their result:

```text
python tools/verify_spec.py
python scripts/check_agent_layer.py --snapshot
```

## Screenshots

<!-- Site or web UI changes only. Before / after, desktop and 390px mobile with ?lang=zh. -->

## Checklist

- [ ] Follows the specification (or the specification change is included)
- [ ] Regression test added for a fixed behavior; test added for new behavior
- [ ] No secrets, credentials, or personal data in the diff
- [ ] Public copy does not claim an unimplemented capability
- [ ] Documentation updated if user-facing behavior changed
