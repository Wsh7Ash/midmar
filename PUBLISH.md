# Publishing

If publication is blocked, run:

```bash
cd "F:\prjs\Projects\projects9\Wsh7Ash-labs\midmar"
git add .
git commit -m "feat: initialize Midmar heritage sports analytics MVP"
gh repo create "Wsh7Ash/midmar" --public --source=. --remote=origin --push --description "Camel racing and Arabian horse registry, pedigree, and analytics platform."
./scripts/create-roadmap-issues.sh
```
