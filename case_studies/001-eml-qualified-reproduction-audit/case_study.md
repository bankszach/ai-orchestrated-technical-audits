# Case Study: EML Qualified Reproduction Audit

## Summary

This case documents an AI-orchestrated reproduction/proof-audit of a symbolic-computation paper involving EML, a proposed single binary operator plus the constant 1 for generating a scientific-calculator basis.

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

Broad reproduction succeeded. The audit identified an inverse-function branch-semantics issue in the discovery/verification chain.

## External Engagement

The paper author acknowledged the branch issue in private correspondence. This is external validation of the technical finding, not approval of the entire repository. Private correspondence is not quoted publicly without permission.

## Final Framing

This is a qualified reproduction and expert-acknowledged technical audit. It is not a claim of broad domain authority, paper refutation, complete proof closure, or unrestricted proof.

## Transferable Skill Demonstrated

The case demonstrates AI-operator skill: scoping an unfamiliar technical claim, using AI systems to accelerate source review and test design, running local checks, documenting uncertainty, and communicating a narrow finding for expert review.
