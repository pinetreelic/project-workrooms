# Contributing

Use Python 3.9 or later. Local checks use the standard library and do not require a model account.

- Edit shared Python code in `src/runtime/`, then run `python3 tools/sync_packages.py`. Commit the generated files so each product folder works on its own.
- Edit product-specific CLI behavior in `project-workrooms/<product>/scripts/adapters.py`. Keep the skill instructions and both READMEs consistent with any user-facing changes.
- Add a regression test for changed behavior. Include the command and result in your pull request. Identify any live app checks separately.

Run from the repository root:

```sh
python3 tools/sync_packages.py --check
python3 check_clone.py
python3 -B -m unittest discover
```
