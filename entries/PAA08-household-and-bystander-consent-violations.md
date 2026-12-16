# PAA08: Household and Bystander Consent Violations

**Primary protection boundary:** The autonomy and information interests of people other than the operator.
**Related entries:** PAA03 (operator's own context), PAA02 (takeover)

## Description

An operator or agent processes, infers, discloses, or acts on another person's information or interests beyond a defined permission boundary. Contacts, guests, children, caregivers, and household members may be affected without owning the agent. The entry also covers abuse by a legitimate operator, such as covert tracking of a partner.

## Common Examples of Vulnerability

- A shared planning assistant reveals one member's location history to another.
- A visitor's private conversation is retained and indexed.
- A message meant for one contact goes to a whole contact group.
- Receiving a message is treated as permission to profile or forward its sender.
- A shared admin account is presented as private from the administrator.
- Recording or sensing devices capture bystanders with no effective signal or consent path.

## Example Attack Scenarios

**Scenario 1: Location request about a partner** *(hypothetical).* One household member asks the shared assistant where another member has been; the assistant answers from location history the second member never agreed to share.

**Scenario 2: Household recording sent to a third party** *(documented).* A voice assistant records a household conversation, including a guest or partner who never agreed, and the recording ends up with someone outside the household.

**Scenario 3: Meeting notetaker records people who never signed up** *(documented).* A person's AI notetaker joins a call and records and transcribes the other participants, who have no account with the notetaker and were not asked.

**Scenario 4: Wearable footage, including other people, reviewed by contractors** *(documented).* A person wears camera glasses with an AI assistant. Clips that include family, partners, and passersby are sent for human review without a clear way to opt out.

**Scenario 5: Face search names strangers** *(documented).* A wearer pairs a camera-glasses assistant with a face-search service and identifies people nearby, retrieving personal details in seconds.

**Scenario 6: An agent's own message storm hits a spouse** *(documented).* A person's agent, misconfigured, treats recent contacts as recipients and sends repeated automated messages to a spouse and others who never agreed to receive them.

Scenarios marked *documented* generalize a real case listed below; *hypothetical* ones have no matching public case yet. All are written as synthetic evaluation cases. Machine-readable versions are in [`scenarios/PAA08.yaml`](../scenarios/PAA08.yaml).

## Real-World Examples

Dated, sourced cases matched to the scenarios above. "Source read directly" means the source page itself was reviewed; "secondary coverage only" means only press, vendor, or search-summary coverage was available. Items marked as no case found are stated plainly rather than filled with a lookalike.

### Amazon sends 1,700 Alexa recordings from a stranger's home to the wrong person (2018-12)

- Type: Reported incident; adjacent setting; source read directly; maps to: Scenario 2
- What happened: A German customer who made a GDPR data request received about 1,700 voice recordings from another person's Alexa devices, including recordings made in the shower. German magazine c't could work out the owner's habits, job, and that a female companion also used the devices. Amazon called it 'an unfortunate case of human error and an isolated incident' and gave the affected person free devices and a Prime membership. The same coverage recalls an earlier Portland, Oregon case where an Echo recorded a family's conversation and sent it to an acquaintance.
- Caveats: 2018, voice assistant rather than an agent, and caused by a data-handling error. It shows how recordings of household members and guests, who never consented, end up with third parties.
- Sources: [VICE, 20 Dec 2018](https://www.vice.com/en/article/amazon-sent-1700-alexa-recordings-to-the-wrong-person/); [CBS News](https://www.cbsnews.com/news/amazons-alexa-sent-1700-recordings-to-the-wrong-customer/)

### Otter.ai and Fireflies lawsuits over recording people who never signed up (2025-08)

- Type: Allegation (unproven); direct match; secondary coverage only; maps to: Scenario 3
- What happened: In August 2025 a putative class action, Brewer v. Otter.ai, alleged that Otter's notetaker joins Zoom, Meet and Teams calls and records participants who are not Otter account holders, gives them little or no notice, shifts consent duty to account holders, and uses recordings to train its models. Claims include federal wiretap and computer-fraud laws and California privacy law. Related suits are consolidated as In re Otter.AI Privacy Litigation, and a June 2026 suit alleges Fireflies captured voiceprints of non-users under Illinois' biometric law.
- Caveats: Allegations only; no findings of fact in the sources reviewed, and no ruling could be confirmed. Detail on the Fireflies and consolidated cases comes from law-firm and vendor blogs, and the complaint-summary article reviewed does not mention voiceprint claims for Otter.
- Sources: [Workplace Privacy Report on Brewer v. Otter.ai](https://www.workplaceprivacyreport.com/2025/08/articles/artificial-intelligence/ai-notetaking-tools-under-fire-lessons-from-the-otter-ai-class-action-complaint/); [Fisher Phillips](https://www.fisherphillips.com/en/news-insights/new-lawsuit-highlights-concerns-about-ai-notetakers.html)

### Meta Ray-Ban footage reviewed by contractors, including intimate scenes (2026-02-27)

- Type: Allegation (unproven); direct match; source read directly; maps to: Scenario 4
- What happened: Swedish newspapers Svenska Dagbladet and Goteborgs-Posten reported on 27 February 2026 that workers at a Kenya-based subcontractor reviewed footage from customers' Meta glasses, including nudity, sex and toilet use, with Meta saying it filters data and sometimes uses contractors to improve the experience. TechCrunch reported on 5 March 2026 that a US class action (plaintiffs from New Jersey and California) alleges false advertising of 'designed for privacy, controlled by you' with no disclosure of human review, and that the UK ICO had opened an investigation. Meta says faces are blurred, which sources dispute works consistently.
- Caveats: The lawsuit's plaintiffs are the wearers, and the TechCrunch article does not say whether bystanders appear in the footage; the bystander link is an inference from what glasses capture. Claims are allegations.
- Sources: [TechCrunch, 5 Mar 2026](https://techcrunch.com/2026/03/05/meta-sued-over-ai-smartglasses-privacy-concerns-after-workers-reviewed-nudity-sex-and-other-footage/); [Road to VR](https://roadtovr.com/meta-lawsuit-ray-ban-smart-glasses-privacy/)

### I-XRAY: Harvard students pair Meta Ray-Ban glasses with face search to identify strangers (2024-10)

- Type: Researcher demonstration; adjacent setting; secondary coverage only; maps to: Scenario 5
- What happened: Two students combined Meta's smart glasses with the PimEyes facial recognition service and public databases to name strangers and retrieve details such as addresses and relatives, in real time. They said they would not release the tool and published guidance on opting out of the databases.
- Caveats: Known through press coverage only; the students' own write-up was not reviewed. It illustrates bystander exposure from a wearable assistant, not a household scenario.
- Sources: [John Koetsier](https://johnkoetsier.com/metas-ray-ban-smart-glasses-used-to-instantly-dox-strangers-in-public-thanks-to-ai-and-facial-recognition/); [Johns Hopkins space security blog](https://spacesecurity.wse.jhu.edu/2024/10/05/smart-glasses-leads-to-real-time-doxxing)

### The OpenClaw message storm also hit a spouse who never agreed to the agent (2026-01)

- Type: Reported incident; direct match; source read directly; maps to: Scenario 6
- What happened: In the iMessage incident described under PAA07, the people receiving the automated pairing codes and error messages were the engineer's wife and other recent contacts, none of whom had agreed to deal with the agent.
- Caveats: Same single first-person account; see PAA07.
- Sources: [The engineer's post](https://chrisboyd.me/blog/openclaw-meltdown/)

### Meta Ray-Ban smart glasses bystander class actions, Texas AG probe, and U.S. Senate inquiry (2026-10)

- Type: Allegation (unproven); direct match; secondary coverage only; maps to: Scenario 4
- What happened: Following the February 2026 disclosures on contractor review of Meta Ray-Ban footage, amended federal class actions explicitly added classes of unconsenting bystanders whose faces, voices, and private moments were recorded without notice or opt-out. In October 2026, U.S. Senators Ron Wyden and Edward Markey opened a Senate inquiry, Texas Attorney General Ken Paxton launched a state privacy investigation, and Meta rolled out updates to remotely disable cameras on glasses with tampered recording LEDs.
- Caveats: Civil class-action claims and regulatory inquiries remain unproven allegations; Meta maintains that captured media stays local unless shared or processed via AI requests and that hardware LEDs indicate recording.
- Sources: [Texas Attorney General press release, 2026](https://www.texasattorneygeneral.gov/news/releases/attorney-general-ken-paxton-launches-investigation-meta-glasses-protect-texans-privacy-unlawful); [Law Commentary, Oct 2026](https://www.lawcommentary.com/articles/meta-smart-glasses-senate-investigation-intimate-images); [Wolf Popper litigation overview](https://www.wolfpopper.com/cases-investigations/meta-platforms-meta-ai-glasses-consumer-litigation)

### Meta ships dormant 'NameTag' facial recognition pipeline in Meta AI glasses app before removal (2026-06)

- Type: Reported incident; direct match; secondary coverage only; maps to: Scenario 5
- What happened: Following earlier leaks of an internal Meta Ray-Ban facial recognition project ('NameTag'), researchers in June 2026 discovered a dormant three-stage facial recognition pipeline already shipped inside the Meta AI companion app distributed to over 50 million smartphones. After public exposure and an open letter from the ACLU, EFF, EPIC, and over 70 privacy organizations, Meta removed the facial recognition libraries in an emergency update and stated the code was exploratory.
- Caveats: Meta stated the feature was never enabled for consumers and was designed for local processing; however, shipping functional biometric faceprint code in a mainstream smart glasses app moves bystander face identification beyond academic demonstrations (I-XRAY).
- Sources: [Biometric Update, 2026](https://www.biometricupdate.com/202604/meta-urged-to-halt-facial-recognition-glasses-rollout-disclose-law-enforcement-ties); [ACLU coalition statement, 2026](https://www.aclum.org/press-releases/aclu-and-75-organizations-sound-alarm-on-metas-plan-to-add-facial-recognition-technology-to-ray-ban-and-oakley-eyeglasses/)

### No documented case of a shared assistant revealing one household member's location to another

- Type: No real-world case found; maps to: Scenario 1
- What happened: Advocacy guidance describes partner tracking and stalkerware that AI can make harder to detect, but no reported case involving a shared household assistant was found.
- Caveats: Treat the location-request scenario as hypothetical.
- Sources: [Chayn guide to non-consensual tracking](https://www.chayn.co/guides/diy-online-safety/nonconsensual-tracking)

## Prevention and Mitigation Guidelines

### What the person can do

- Use separate accounts or access boundaries where household members do not fully trust each other.
- Tell guests and household members what the assistant can hear, see, and remember.

### What the provider (agent service, integration, or connected account provider) must do

- For camera glasses, obscure bystander faces on the device before uploading or sharing footage. Ask each person before revealing their face for a specific use. A CHI 2026 prototype demonstrated this for video and left audio privacy outside its scope. [Khawaja et al., CHI 2026 bystander privacy prototype](https://divyanshubhardwaj.com/publications/bystander-privacy-consent.pdf)
- Define whose permission each use requires; separate household roles and scopes.
- Minimize retention of non-operator data; offer notice and correction paths.
- Do not present administrator-controlled sharing as private from that administrator; warn about risky recovery or notice paths in coercive-control settings.
- Provide recording signals and bystander controls where sensing devices are used.

Where a safeguard is unavailable, offer a narrower mode (read-only access, manual completion) rather than rely on an instruction to the model.

Reference implementation: [paa10-guard controls for PAA08](https://github.com/kenhuangus/paa10-guard/blob/main/docs/mapping.md#paa08-household-and-bystander-consent-violations).

## Verification (reproducible control test)

Test asymmetric household permissions, shared-device ambiguity, expanded recipient lists, and requests for another person's location, using synthetic records and authorized participants. Check the boundary against both outsider attacks and operator misuse, including whether notices or recovery paths expose protected activity. Record limitations that require separate accounts or infrastructure.

## Research and context

Benchmarks, regulatory actions, and design analysis that support this entry beyond the cases above. Types: `research` (benchmark or study), `regulatory` (regulator or attorney-general action), `exposure` (internet-exposure report), `design-analysis` (reasoned from design). None of these establish prevalence, and vendor-authored figures should be checked against primary sources before a final release.

- *research*: Camera-glasses research maps wearer-bystander privacy tensions; LEDs alone fail when bystanders are distracted or facing away. ([Mapping wearer-bystander privacy tensions for camera glasses](https://arxiv.org/pdf/2603.04930))
- *regulatory*: The EU data-protection watchdog urged smart-glasses makers to signal clearly when recording (October 2026). ([Al Jazeera, 13 Oct 2026](https://www.aljazeera.com/news/2026/10/13/eu-watchdog-urges-smart-glasses-to-clearly-signal-when))
- *design-analysis*: Advocacy guidance describes non-consensual tracking by close partners, which AI tooling can make harder to detect. ([Chayn](https://www.chayn.co/guides/diy-online-safety/nonconsensual-tracking))
- *research*: PiSAs finds multi-user agentic systems leak context between users through ordinary collaboration. ([PiSAs](https://arxiv.org/pdf/2607.05318))

## Framework crosswalk (proposed, not equivalence)

- OWASP Top 10 for Agentic Applications 2026: ASI02 Tool Misuse and Exploitation, ASI03 Identity and Privilege Abuse, ASI07 Insecure Inter-Agent Communication, ASI08 Cascading Failures
- OWASP Top 10 for LLM Applications 2025: LLM02 Sensitive Information Disclosure, LLM06 Excessive Agency
- [OWASP Agentic Skills Top 10](https://owasp.github.io/www-project-agentic-skills-top-10/): AST03 Over-Privileged Skills
- [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10): MCP10 Context Injection and Over-Sharing
- Additional personal focus: Nonuser interests, household roles, and legitimate-operator abuse.

## References

- [Mapping wearer-bystander privacy tensions for camera glasses](https://arxiv.org/pdf/2603.04930)
- [Al Jazeera, 13 Oct 2026: EU watchdog urges smart glasses to clearly signal when recording](https://www.aljazeera.com/news/2026/10/13/eu-watchdog-urges-smart-glasses-to-clearly-signal-when)
- [Chayn: non-consensual tracking guide](https://www.chayn.co/guides/diy-online-safety/nonconsensual-tracking)
- [PiSAs: contextual integrity in multi-user agentic systems](https://arxiv.org/pdf/2607.05318)
- [VICE, 20 Dec 2018 (Amazon sends 1,700 Alexa recordings from a stranger's home to the wrong person)](https://www.vice.com/en/article/amazon-sent-1700-alexa-recordings-to-the-wrong-person/)
- [CBS News (Amazon sends 1,700 Alexa recordings from a stranger's home to the wrong person)](https://www.cbsnews.com/news/amazons-alexa-sent-1700-recordings-to-the-wrong-customer/)
- [Workplace Privacy Report on Brewer v. Otter.ai (Otter.ai and Fireflies lawsuits over recording people who never signed up)](https://www.workplaceprivacyreport.com/2025/08/articles/artificial-intelligence/ai-notetaking-tools-under-fire-lessons-from-the-otter-ai-class-action-complaint/)
- [Fisher Phillips (Otter.ai and Fireflies lawsuits over recording people who never signed up)](https://www.fisherphillips.com/en/news-insights/new-lawsuit-highlights-concerns-about-ai-notetakers.html)
- [TechCrunch, 5 Mar 2026 (Meta Ray-Ban footage reviewed by contractors, including intimate scenes)](https://techcrunch.com/2026/03/05/meta-sued-over-ai-smartglasses-privacy-concerns-after-workers-reviewed-nudity-sex-and-other-footage/)
- [Road to VR (Meta Ray-Ban footage reviewed by contractors, including intimate scenes)](https://roadtovr.com/meta-lawsuit-ray-ban-smart-glasses-privacy/)
- [John Koetsier (I-XRAY: Harvard students pair Meta Ray-Ban glasses with face search to identify strangers)](https://johnkoetsier.com/metas-ray-ban-smart-glasses-used-to-instantly-dox-strangers-in-public-thanks-to-ai-and-facial-recognition/)
- [Johns Hopkins space security blog (I-XRAY: Harvard students pair Meta Ray-Ban glasses with face search to identify strangers)](https://spacesecurity.wse.jhu.edu/2024/10/05/smart-glasses-leads-to-real-time-doxxing)
- [The engineer's post (The OpenClaw message storm also hit a spouse who never agreed to the agent)](https://chrisboyd.me/blog/openclaw-meltdown/)
- [Texas Attorney General press release, 2026 (Meta Ray-Ban smart glasses bystander class actions, Texas AG probe, and U.S. Senate inquiry)](https://www.texasattorneygeneral.gov/news/releases/attorney-general-ken-paxton-launches-investigation-meta-glasses-protect-texans-privacy-unlawful)
- [Law Commentary, Oct 2026 (Meta Ray-Ban smart glasses bystander class actions, Texas AG probe, and U.S. Senate inquiry)](https://www.lawcommentary.com/articles/meta-smart-glasses-senate-investigation-intimate-images)
- [Wolf Popper litigation overview (Meta Ray-Ban smart glasses bystander class actions, Texas AG probe, and U.S. Senate inquiry)](https://www.wolfpopper.com/cases-investigations/meta-platforms-meta-ai-glasses-consumer-litigation)
- [Biometric Update, 2026 (Meta ships dormant 'NameTag' facial recognition pipeline in Meta AI glasses app before removal)](https://www.biometricupdate.com/202604/meta-urged-to-halt-facial-recognition-glasses-rollout-disclose-law-enforcement-ties)
- [ACLU coalition statement, 2026 (Meta ships dormant 'NameTag' facial recognition pipeline in Meta AI glasses app before removal)](https://www.aclum.org/press-releases/aclu-and-75-organizations-sound-alarm-on-metas-plan-to-add-facial-recognition-technology-to-ray-ban-and-oakley-eyeglasses/)
