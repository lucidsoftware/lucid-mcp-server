---
name: lucid-audit-artifacts
description: 'Create evidence-based Lucid diagrams and supporting views for an audit or compliance documentation request: scope boundaries, protected-data flows, network topology, controls, ownership, or remediation. Use for an explicitly audit-related artifact, not routine architecture work.'
---

# Evidence-based audit artifacts

Read `lucid://skills/readme` and `lucid://skills/evidence-handling` with `get_mcp_resource`. This workflow selects and builds contextual documentation; a diagram does not prove control operation, certify compliance, or predict an audit outcome.

## Select the smallest useful view

Read the actual request and sources. Identify the audit question, audience, supplied framework/version, environment, protected information, scope, and time basis. Missing optional metadata can remain unresolved; ask when missing evidence prevents a meaningful artifact.

| Question                                        | View                                                                                              |
| ----------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| What is in scope and who interacts with it?     | System context and scope boundaries; a useful default for an unspecified audit diagram.           |
| Where does protected information travel?        | Data lifecycle/flow with labeled sources, processes, stores, recipients, and boundary crossings.  |
| What is connected or segmented?                 | Network topology and security zones; keep distinct from claims about actual data traffic.         |
| Which controls and owners relate to the system? | Control/responsibility overlay or a separate matrix when callouts would obscure the architecture. |
| How do access, monitoring, or recovery work?    | A focused identity, telemetry, or resilience view, with supported claims only.                    |
| What changed or still needs remediation?        | Verified before/after or current/proposed views, with unresolved validation visible.              |

Prefer a small set of purpose-specific views over one crowded diagram. Use the supplied assessor instructions or organizational template for a prescribed package. Do not invent framework requirements or control identifiers.

## Ground and construct

Use the evidence resource to build a claim/source/status ledger. Keep observed implementation, user assertions, inferences, proposed controls, and missing information distinct. Grouping by account, region, or shared tags never proves data flow or trust. Network connectivity alone does not establish protected-data movement.

Discover available APIs and coordinate the appropriate native diagram tools. Read `lucid://skills/diagram-layout` when placing content through RunScript and the creator's required specification when importing. Use supported provider shapes for cloud views, but do not assume access to internal semantic cloud queries, bindings, or refresh workflows.

Label boundaries and meaningful connector directions; include protocol, encryption, retention, access control, logging, or recovery targets only when supported. Show source references, scope, and as-of basis near the artifact. Keep secrets and personal records out of the canvas; include sensitive infrastructure details only when necessary and authorized for the requested artifact.

## Review and deliver

Check each connector and control assertion against its source, along with scope coverage and third-party responsibilities. Verify that proposed behavior is visibly distinct from current state. Validate changed canvas items and inspect the rendered views for legibility.

Return the document link, artifact types, evidence coverage, unresolved claims, and the specific review needed from system owners or the assessor. Treat framework interpretation as dependent on the supplied engagement criteria; do not label the artifact compliant, certified, or auditor-approved.
