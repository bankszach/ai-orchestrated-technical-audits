# 001 - EML Qualified Reproduction Audit

## Summary

An AI-orchestrated reproduction/proof-audit of a current symbolic-computation paper claiming that a single binary operator, EML, plus the constant 1 can generate a scientific-calculator basis.

Public audit repository: https://github.com/bankszach/eml-qualified-reproduction-audit

## Domain

Symbolic computation / complex elementary functions.

## Target Paper / Repo / Claim

The target was a current paper and associated constructive claim about EML expressivity over a scientific-calculator basis.

## Audit Goal

The audit goal was to reproduce the constructive witness chain where possible, identify unsupported or ambiguous steps, and document whether failures were test failures, source gaps, or branch-semantics limitations.

## My Role

Zach's role was AI operator and audit coordinator: framing the audit, directing AI-assisted source review, building local tests, preserving uncertainty, and preparing artifacts that could be evaluated by the paper author.

## AI-Orchestrated Workflow

The workflow combined paper review, source acquisition, local test scaffolding, witness registry construction, branch-aware numerical checks, report generation, and author contact.

## Local Tests / Reproduction Harness

The final audit reported 92 passing tests. The experimental follow-up currently reports 106 passing tests while preserving the inherited audit counts and treating the branch candidate as promising but still source-ambiguous and not verified.

## What Was Reproduced

The audit broadly reproduced the primitive-generation chain and preserved the inherited status counts across verified, numerically reproduced, partially reproduced, and branch-blocked cases.

## Result

Broad reproduction succeeded. The audit registered all 36 Table 1 primitives, found no missing source witnesses, retired all untested rows, and identified a branch-semantics limitation in the inverse-function discovery/verification chain.

## External Engagement

The paper author responded in private correspondence and acknowledged the specific branch-semantics issue. The correspondence is not quoted publicly. This is evidence of a substantive expert response to a specific technical finding, not approval of the full repository or portfolio.

## Public / Private Evidence

Public evidence: GitHub audit repository, tests, reports, status matrix, and documented methodology.

Private-held evidence: author correspondence acknowledging the specific branch issue; not quoted without permission.

## Final Framing

This is a qualified reproduction and expert-acknowledged technical audit. It is not a claim of broad domain authority, paper refutation, complete proof closure, or unrestricted proof.

## Transferable Skill Demonstrated

This case demonstrates AI-orchestrated technical audit skill: source acquisition, literature triage, local testing, witness registry design, branch diagnostics, uncertainty management, report writing, and expert-facing communication in an unfamiliar domain.

## Representation Policy

This case follows the portfolio [responsible representation policy](../../../docs/representation_policy.md).
