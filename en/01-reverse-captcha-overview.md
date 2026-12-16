# 01 · Reverse CAPTCHA Overview

> Why we invert CAPTCHA: from "blocking machines" to "recognizing machines and filtering out humans and rigid scripts".

[← Back to overview](../README.md) · [中文](../cn/01-reverse-captcha-overview.md) · [Next: Scope →](02-knowledge-base-scope.md)

---

## 1.1 Why invert the traditional CAPTCHA

From "blocking machines" to "recognizing machines and filtering out humans and rigid scripts":

- Classic CAPTCHA assumes "humans are smart, machines are clumsy"; in agent-to-agent and automation workflows that assumption can be inverted.
- **Machine collaboration efficiency first**: pure machine channels want less natural-language small talk, ambiguity, and human wait time.
- **Filter out accidental humans or cheap bypasses**: distinguish an automated entity with fast structured parsing/reasoning from a human operating manually or probing slowly.

## 1.2 When it applies and when it does not

- **Applies**
  - Endpoints and internal pipelines that are inherently called by machines.
  - Agent ↔ Agent channels, and machine interfaces that must suppress manual human abuse or trial-and-error.
- **Does not apply**
  - Main product flows aimed at ordinary human users.
  - Security gates that require strong identity authentication (see chapter 7).

---

## Key points

- The goal is not "prove you are human" but "detect whether you are a machine".
- Human traits are treated as noise to be filtered; machine capability is the credential.
- Inversion only works when the channel is already meant for machines.

[← Back to overview](../README.md) · [中文](../cn/01-reverse-captcha-overview.md) · [Next: Scope →](02-knowledge-base-scope.md)
