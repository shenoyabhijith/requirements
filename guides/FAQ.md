# FAQ

## Do I have to use an LLM?

No. The repository supports LLM-assisted drafting and review, but you are still
responsible for the final requirement quality.

## Can I copy wording from vendor documents?

No. Use vendor material to understand capabilities and design patterns, then rewrite
them as vendor-neutral requirements.

## What if I do not know which category a requirement belongs in?

Start with the primary evaluation lens:

- topology and scale shape -> `01-network-topology` or `03-spine-leaf-architecture`
- forwarding and port capability -> `04-switching-fabric`
- control plane behavior -> `05-routing-protocols`
- traffic treatment -> `06-load-balancing`, `07-quality-of-service`, `08-congestion-management`
- acceptance methods -> `20-performance-testing`

If it still spans multiple categories, pick the primary home and list dependencies.

## What if two categories overlap?

That is normal. Put the requirement in the category where the vendor would most
naturally answer it, then reference the related requirement in `Dependencies`.

## Should I write “Both” under applicability?

Use `Both` only when the requirement truly applies to inferencing and training
without material changes to thresholds, rationale, or evaluation.

## How many requirements should I write?

The working target is 3-5 requirements per category. With 20 categories across 2
teams, that yields roughly 120-200 total requirements.

## What counts as a weak requirement?

Common signs:

- vague terms like “high performance” or “low latency”
- no measurement conditions
- no quantitative thresholds
- multiple requirements combined in one statement
- product or vendor names in the requirement statement

## Can I leave Dependencies empty?

Yes, if the requirement is truly independent. Write `- None` instead of leaving the
section blank.

## Can I change someone else’s requirement file to fix wording?

Not without coordinating first. This repository relies on directory ownership to keep
work from colliding.

## What if `git push` is rejected?

Run:

```bash
git pull --rebase
git push
```

If you hit a merge conflict, resolve it before pushing.

## What if the validator passes but the requirement still feels weak?

That means the automated checks caught structure, not judgment. Run the quality gate
prompt and get peer review before calling the requirement final.
