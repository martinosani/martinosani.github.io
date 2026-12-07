---
published: true
title: "Revisiting TIBER-EU: Insights and Shared Resources"
description: "A practical review of the TIBER-EU framework and its role in DORA threat-led penetration testing, with the official resources for each phase."
tags: [tiber-eu, dora, tlpt, red-teaming, threat-intelligence]
image: /assets/img/revisiting-tiber-eu/cover.png
---

*Originally published on [LinkedIn](https://www.linkedin.com/pulse/revisiting-tiber-eu-insights-shared-resources-martino-sani-c7kxf/) on Month DD, YYYY.*

![The three phases of a TIBER-EU test: preparation, testing (targeted threat intelligence and red team test) and closure](/assets/img/revisiting-tiber-eu/cover.png)

> **Note:** in February 2025 the ECB published an updated TIBER-EU framework, aligned with the DORA TLPT RTS. The links below point to the current versions of the documents; some have been renamed (for example, the White Team Guidance is now the Control Team Guidance).
{: .note}

The TIBER-EU framework has become increasingly important in today's cybersecurity landscape, particularly due to its alignment with regulatory initiatives like the Digital Operational Resilience Act (DORA). It plays a critical role in helping financial entities meet stringent testing requirements and bolster their defenses against sophisticated cyber threats. As the field continues to evolve, I've taken the opportunity to revisit and review the TIBER-EU framework. This article provides an overview of my findings and reflections, exploring its application, its role in advancing Threat-Led Penetration Testing (TLPT) practices, and its contribution to fostering organizational resilience.

* TOC
{:toc}

## What is DORA?

The Digital Operational Resilience Act (DORA) is an EU regulatory framework designed to ensure the operational resilience of financial entities (and, in certain cases, their ICT service providers) in the face of digital risks. It establishes uniform requirements for managing and mitigating cybersecurity risks, focusing on key pillars such as ICT Risk Management, Incident Reporting, Digital Operational Resilience Testing, ICT Third-Party Risk Management, and Information Sharing.

DORA seeks to harmonize cybersecurity practices across the financial sector, ensuring consistency and robustness in managing digital threats.

As part of its focus on resilience testing, Chapter IV, Article 26 of DORA requires financial entities to conduct Threat-Led Penetration Testing (TLPT) for their critical systems and processes. This ensures they can withstand sophisticated cyberattacks and maintain operational continuity.

#### Useful resources

- [Digital Operational Resilience Act (DORA)][dora]
- [DORA, Chapter IV, Article 26][dora-art26]: full text outlining DORA's requirements for TLPT implementation.

## What is Threat-Led Penetration Testing (TLPT)?

Threat-Led Penetration Testing (TLPT) is a specialized security assessment that simulates real-world cyberattacks on an organization's critical systems and processes. By mimicking the tactics, techniques, and procedures (TTPs) of advanced threat actors, TLPT provides actionable insights into vulnerabilities, helping organizations prioritize and address security gaps effectively.

Under the Digital Operational Resilience Act (DORA), financial entities are required to conduct TLPT to evaluate their resilience against sophisticated cyber threats. While DORA allows flexibility in implementing TLPT methodologies, the Regulatory Technical Standards (RTS) for TLPT, adopted under DORA, have been explicitly drafted in alignment with the TIBER-EU framework. As stated in Recital 1 of the RTS, the Regulation:

> "has been drafted in accordance with the TIBER-EU framework and mirrors the methodology, process, and structure of TLPT as described in TIBER-EU."

This alignment makes TIBER-EU a central reference point for financial entities seeking compliance with DORA's TLPT requirements.

Globally, other frameworks complement TIBER-EU in supporting TLPT exercises, offering region-specific methodologies:

- **CBEST Framework (UK):** designed by the Bank of England, CBEST focuses on threat-led testing for the UK financial sector. It offers a structured approach similar to TIBER-EU but is tailored to the UK's regulatory environment.
- **Adversarial Attack Simulation Exercises (AASE, Singapore):** developed for Singapore's financial institutions, AASE provides a framework for conducting red team exercises that align with the country's specific regulatory requirements and cyber threat landscape.

These frameworks reflect a global trend toward adopting structured TLPT methodologies, each tailored to regional regulatory and operational contexts. In Europe, TIBER-EU continues to serve as the foundational framework for TLPT due to its strong alignment with DORA's objectives and its incorporation into the RTS.

#### Useful resources

- [RTS on TLPT (dora-info.eu)][rts-tlpt]: the full text of the Regulatory Technical Standards (RTS) on TLPT, adopted under DORA.
- [TLPT: Threat-Led Penetration Testing (Yogosha)][yogosha]: an insightful article that delves into the specifics of TLPT within the context of DORA, offering practical guidance and analysis.

## What is TIBER-EU?

The TIBER-EU framework offers a structured methodology for Threat-Led Penetration Testing (TLPT). By helping organizations identify vulnerabilities and strengthen their resilience, the framework provides valuable guidance for improving cybersecurity defenses. Developed by the European Central Bank, it aligns closely with DORA's requirements for operational resilience testing.

#### Useful resources

To explore the foundational materials for TIBER-EU, here are some authoritative resources:

- [TIBER-EU Framework Overview (ECB)][tiber-overview]: introduction to TIBER-EU, including its objectives and key components.
- [TIBER-EU Framework Documentation (PDF)][tiber-framework]: the full document outlining the methodology for implementing TIBER-EU.
- [TIBER-EU Services Procurement Guidelines][tiber-procurement]: guidance on selecting and engaging service providers for TIBER-EU tests.
- [TIBER-EU Purple Teaming Best Practices][tiber-purple]: best practices for integrating purple teaming into the TIBER-EU testing phases, enhancing collaboration between red and blue teams.
- [TIBER-EU White Team Guidance][tiber-white-team]: details the responsibilities of the white team managing the TLPT exercise.
- [RTS on TLPT (dora-info.eu)][rts-tlpt]: the full text of the Regulatory Technical Standards (RTS) on TLPT, adopted under DORA.

These resources provide the foundational knowledge needed to understand TIBER-EU and its role in cybersecurity resilience.

## Critical topics in TIBER-EU

### Scope specification: defining the right targets for TLPT

The Scope Specification process under TIBER-EU involves several key steps to ensure the TLPT exercise is focused on the most critical areas:

- **Identification of critical functions:** determine the business-critical functions whose compromise could significantly impact the organization's operations, reputation, or regulatory obligations.
- **Determination of key systems and services:** identify the systems, applications, and services that underpin these critical functions.
- **Setting flags:** define specific objectives or scenarios (referred to as "flags") that the red team must achieve during the exercise, ensuring the tests align with the organization's resilience goals.

#### Important considerations for scope specification

In an ideal scenario, organizations already have these critical functions and key systems clearly documented and formalized within risk management frameworks or business continuity plans. However, in mid-sized organizations or those without extensive resources, this information may not exist in a structured or formalized manner. This creates several challenges:

- **Critical functions may be unclear:** smaller organizations may lack the processes to define or regularly update their critical business functions, relying instead on institutional knowledge scattered across teams.
- **Key systems and services are often undocumented:** IT assets, dependencies, and their importance to business operations may not be centrally documented, making it harder to identify critical systems for TLPT.

#### Practical steps to address these challenges

For organizations that lack formalized documentation, the following strategies can help:

- **Leveraging existing resources for scope identification:** organizations can streamline the process of identifying critical systems, functions, and processes by using existing internal documentation and analyses, such as the Data Processing Registry (DPR) under GDPR and the Business Impact Analysis (BIA).
- **Workshops with stakeholders:** conduct cross-departmental workshops to identify critical business processes and systems. Engage key teams like operations, IT, and risk management to collaboratively define what's most critical.
- **Top-down and bottom-up analysis:** identify functions that are critical to achieving the organization's primary goals and map the supporting systems, or analyze IT inventories and dependencies to pinpoint systems that underpin multiple critical processes.
- **Interim prioritization:** for organizations with limited time or resources, focus initially on systems and services where failure would have the most immediate or severe impact (e.g., customer-facing systems or financial reporting tools).
- **Iterative improvement:** recognize that the process is a starting point. Even if initial scope identification is imperfect, insights from TLPT exercises can help refine and formalize critical functions and system mappings over time.

#### Balancing practicality and effectiveness

Organizations must strike a balance between being thorough and realistic. While TIBER-EU aims for structured and comprehensive scope identification, resource-constrained entities can still gain value.

For guidance on how to define the scope, the [TIBER-EU Scope Specification Template][tiber-scope] provides a structured format to outline the systems, processes, and objectives included in the exercise.

### Threat intelligence requirements: building realistic scenarios

Threat intelligence is a vital component of the TIBER-EU framework, forming the foundation for crafting realistic and impactful TLPT scenarios. The threat intelligence phase typically involves the following key steps:

1. Identifying relevant threat actors and their tactics, techniques, and procedures (TTPs).
2. Developing threat scenarios tailored to the organization's critical systems and processes.
3. Delivering actionable intelligence to the red team to simulate realistic attack paths.

The success of the TLPT exercise depends heavily on the ability to craft scenarios that reflect real-world threats and test the organization's defenses effectively. While the process may seem straightforward in theory, several challenges often arise during its practical implementation.

#### Potential challenges in the threat intelligence phase

**Challenge 1: relevance of intelligence.** Ensuring threat intelligence aligns with the organization's industry, geography, and operational context.

*Potential solutions:*

- Use industry-specific threat reports and advisories (e.g., ENISA or ISACs) to focus on relevant threats.
- Conduct sessions with key business and IT teams to understand operational dependencies and geographic exposures.
- Leverage internal incident logs to identify past patterns of attacks that may be indicative of future threats.

**Challenge 2: resource limitations.** Smaller organizations may lack the internal expertise or tools to collect and analyze high-quality threat intelligence.

*Potential solutions:*

- Partner with reputable threat intelligence providers experienced in the TIBER-EU framework to fill capability gaps.
- Prioritize intelligence for critical assets rather than attempting exhaustive coverage.
- Rely on freely available intelligence from trusted sources (e.g., CERTs, government advisories) to supplement internal efforts.

**Challenge 3: scenario realism.** Translating intelligence into scenarios that accurately reflect the complexity of real-world adversaries.

*Potential solutions:*

- Build scenarios based on adversary profiles, detailing their motivations (financial, espionage), capabilities (tools, TTPs), and preferred attack methods.
- Engage red team providers with experience in crafting realistic scenarios aligned with the TIBER-EU framework.
- Review scenarios collaboratively with the white team and adjust them to ensure realism without over-complicating the exercise.

**Challenge 4: timeliness of intelligence.** Threat landscapes evolve quickly, making it difficult to ensure intelligence remains current throughout the TLPT process.

*Potential solutions:*

- Schedule periodic updates to the intelligence used for scenario development, especially if the TLPT process spans several months.
- Allow flexibility to refine scenarios as new threats emerge during the testing phase.
- Work with intelligence providers offering real-time threat feeds to maintain relevance.

**Challenge 5: stakeholder coordination.** Aligning internal teams, threat intelligence providers, and the red team to agree on threat profiles and objectives.

*Potential solutions:*

- Use the [TIBER-EU White Team Guidance][tiber-white-team] to establish clear roles for the white team in managing coordination.
- Host a kickoff meeting with all stakeholders to align on the scope, objectives, and timelines for the intelligence phase.
- Maintain a shared document outlining agreed threat profiles, scenarios, and objectives to prevent misalignment during execution.

Building realistic scenarios for TLPT under TIBER-EU is challenging but achievable with a structured approach. Organizations must ensure their threat intelligence is relevant, actionable, and up-to-date while addressing practical challenges like limited resources or expertise. For further guidance, refer to the official [TIBER-EU Guidance for Targeted Threat Intelligence][tiber-tti], which provides comprehensive recommendations for crafting threat scenarios that align with organizational resilience goals.

### Red teaming: simulating real-world threats

The red teaming phase in TIBER-EU is where the actual simulation of adversarial attacks takes place, targeting the critical systems and processes defined during the scope specification. This phase tests the organization's ability to detect, respond to, and recover from sophisticated cyberattacks, mimicking the tactics, techniques, and procedures (TTPs) of real-world adversaries.

#### Key objectives of the red teaming phase

- **Realistic simulation of threats:** emulate the behavior of advanced threat actors using tailored scenarios developed during the threat intelligence phase.
- **Testing detection and response:** evaluate the effectiveness of the organization's monitoring and incident response capabilities without prior warning to defenders (blue team).
- **Identifying gaps in defenses:** highlight weaknesses in both technical controls (e.g., endpoint security, firewalls) and organizational processes (e.g., incident escalation procedures).

#### Practical challenges in the red teaming phase

- **Maintaining operational integrity:** ensuring the red team does not disrupt live operations while simulating attacks.
- **Realism vs. scope control:** balancing realistic attack scenarios with the predefined scope to prevent the exercise from becoming too broad or unfocused.
- **Avoiding blue team awareness:** keeping the blue team unaware of the test to ensure authentic responses.

For further guidance on planning and executing the red teaming phase, refer to the following official TIBER-EU documents:

- [TIBER-EU Guidance for the Red Team Test Plan][tiber-rt-plan]
- [TIBER-EU Guidance for the Red Team Test Report][tiber-rt-report]

These resources provide detailed methodologies and best practices to ensure a successful red teaming exercise under the TIBER-EU framework.

### Lessons learned: extracting value from TLPT exercises

A TLPT exercise is only as valuable as the insights and actions it generates. Post-exercise analysis and implementation of lessons learned are critical for strengthening an organization's cybersecurity posture. To maximize the value of the exercise, focus on the following key points:

- **Documenting results effectively:** capture findings in a clear and actionable report, emphasizing critical vulnerabilities, attack paths, and remediation recommendations.
- **Prioritizing remediation efforts:** classify vulnerabilities by impact and likelihood, and address high-risk areas first.
- **Addressing root causes:** identify systemic issues such as process weaknesses or insufficient training, and implement long-term fixes.
- **Validating and testing fixes:** retest resolved vulnerabilities and integrate regular testing cycles to ensure ongoing improvements.
- **Sharing insights across the organization:** communicate findings to leadership, technical teams, and staff to enhance awareness and drive coordinated action.
- **Continuous improvement:** incorporate lessons learned into your broader security strategy and plan follow-up exercises to benchmark progress.

### Formalizing results: the final test report and attestation

The conclusion of the TIBER-EU assessment requires the formalization of results through a Final Test Report and an Attestation. These documents provide a structured and transparent overview of the exercise, ensuring that insights are actionable and aligned with the framework's objectives.

For detailed guidance on structuring and preparing these documents, refer to the official TIBER-EU documentation:

- [TIBER-EU Guidance for the Test Summary Report][tiber-tsr]
- [TIBER-EU Attestation Template][tiber-attestation]

<!-- Link targets (reference-style links used above) -->
[dora]: https://eur-lex.europa.eu/eli/reg/2022/2554/oj/eng
[dora-art26]: https://www.digital-operational-resilience-act.com/Article_26.html
[rts-tlpt]: https://www.dora-info.eu/rts-tlpt/
[yogosha]: https://yogosha.com/blog/tlpt-threat-led-penetration-testing
[tiber-overview]: https://www.ecb.europa.eu/paym/cyber-resilience/tiber-eu/html/index.en.html
[tiber-framework]: https://www.ecb.europa.eu/pub/pdf/other/ecb.tiber_eu_framework_2025~b32eff9a10.en.pdf
[tiber-procurement]: https://www.ecb.europa.eu/pub/pdf/annex/ecb.tiber_eu_service_provider_procurement_2025.en.pdf
[tiber-purple]: https://www.ecb.europa.eu/pub/pdf/annex/ecb.tiber_eu_purple_best_practices_2025.en.pdf
[tiber-white-team]: https://www.ecb.europa.eu/pub/pdf/annex/ecb.tiber_control_team_2025.en.pdf
[tiber-scope]: https://www.ecb.europa.eu/pub/pdf/annex/ecb.tiber_scope_specification_document_guidance_2025.en.pdf
[tiber-tti]: https://www.ecb.europa.eu/pub/pdf/annex/ecb.tiber_targeted_threat_intelligence_report_guidance_2025.en.pdf
[tiber-rt-plan]: https://www.ecb.europa.eu/pub/pdf/annex/ecb.tiber_red_team_test_plan_guidance_2025.en.pdf
[tiber-rt-report]: https://www.ecb.europa.eu/pub/pdf/annex/ecb.tiber_red_team_test_report_guidance_2025.en.pdf
[tiber-tsr]: https://www.ecb.europa.eu/pub/pdf/annex/ecb.tiber_test_summary_report_guidance_2025.en.pdf
[tiber-attestation]: https://www.ecb.europa.eu/pub/pdf/annex/ecb.tiber_attestation_guidance_2025.en.pdf
