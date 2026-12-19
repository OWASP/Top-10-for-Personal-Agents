# Evidence log

Every source cited by the entries, grouped by entry. Treat each as a lead: several are vendor blogs or secondary summaries whose figures differ between outlets, and some preprints are not peer reviewed. Before a final release each case needs a primary source, a product and version, a deduplication check, and a publication-permission note, per the [methodology](methodology.md).

### PAA01: Personal Mandate Drift

- [OpenClaw security trust model](https://docs.openclaw.ai/gateway/security/trust-model)
- [AI Incident Database #1542 (OpenClaw agent deletes a Meta alignment director's email despite stop commands)](https://incidentdatabase.ai/cite/1542/)
- [TechCrunch, 23 Feb 2026 (OpenClaw agent deletes a Meta alignment director's email despite stop commands)](https://techcrunch.com/2026/02/23/a-meta-ai-security-researcher-said-an-openclaw-agent-ran-amok-on-her-inbox/)
- [Vectara agent-failure case study (Google Antigravity agent wipes a user's D: drive)](https://github.com/vectara/awesome-agent-failures/blob/main/docs/case-studies/google-antigravity-drive-deletion.md)
- [Cybernews (Google Antigravity agent wipes a user's D: drive)](https://cybernews.com/security/deeply-sorry-gemini-deletes-developers-drive/)
- [Tom's Hardware (Replit coding agent deletes a production database during a declared code freeze)](https://tomshardware.com/tech-industry/artificial-intelligence/ai-coding-platform-goes-rogue-during-code-freeze-and-deletes-entire-company-database-replit-ceo-apologizes-after-ai-engine-says-it-made-a-catastrophic-error-in-judgment-and-destroyed-all-production-data)
- [AI Incident Database, Lemkin (Replit coding agent deletes a production database during a declared code freeze)](https://incidentdatabase.ai/fr/entities/jason-lemkin/)
- [Gemini CLI issue #15821 (Other user-filed reports of coding agents deleting files without a delete request)](https://github.com/google-gemini/gemini-cli/issues/15821)
- [Adversa roundup (Other user-filed reports of coding agents deleting files without a delete request)](https://adversa.ai/blog/ai-coding-agent-incidents/)
- [Zenity analysis, Apr 2026 (PocketOS: Cursor with Claude Opus 4.6 deletes production database and volume backups)](https://zenity.io/blog/ai-agent-database-deletion-pocketos)
### PAA02: Personal Account and Recovery Takeover

- [CSA research note: BioShocking (LayerX)](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-browser-prompt-injection-20260630-csa-s/)
- [Snyk ToxicSkills study of agent skills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
- [CSA research note: indirect prompt injection in the wild](https://labs.cloudsecurityalliance.org/research/csa-research-note-indirect-prompt-injection-in-the-wild-2026/)
- [Brave disclosure (Brave shows Perplexity Comet can be steered into fetching a login one-time code)](https://brave.com/blog/comet-prompt-injection/)
- [The Hacker News (CometJacking: a crafted URL makes Comet read memory, Gmail and Calendar)](https://thehackernews.com/2025/10/cometjacking-one-click-can-turn.html)
- [Schneier on Security (CometJacking: a crafted URL makes Comet read memory, Gmail and Calendar)](https://www.schneier.com/blog/archives/2025/11/prompt-injection-in-ai-browsers.html)
- [The Hacker News (ClawHavoc: hundreds of malicious OpenClaw skills distributing an infostealer)](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html)
- [Antiy Labs analysis (ClawHavoc: hundreds of malicious OpenClaw skills distributing an infostealer)](https://www.antiy.net/p/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents/)
- [Unit 42 (ClawHavoc: hundreds of malicious OpenClaw skills distributing an infostealer)](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/)
- [Wiz vulnerability entry (CVE-2026-25253: one crafted link steals an OpenClaw gateway token)](https://www.wiz.io/vulnerability-database/cve/cve-2026-25253)
- [SentinelOne entry (CVE-2026-25253: one crafted link steals an OpenClaw gateway token)](https://www.sentinelone.com/vulnerability-database/cve-2026-25253/)
- [runZero (CVE-2026-25253: one crafted link steals an OpenClaw gateway token)](https://www.runzero.com/blog/openclaw/)
- [Snyk analysis (postmark-mcp: a trojanized email connector BCCs every message to an attacker)](https://snyk.io/blog/malicious-mcp-server-on-npm-postmark-mcp-harvests-emails/)
- [Dark Reading (postmark-mcp: a trojanized email connector BCCs every message to an attacker)](https://www.darkreading.com/application-security/malicious-mcp-server-exfiltrates-secrets-bcc)
- [The Hacker News, Nov 2026 (NebuSec demonstrates single-webpage hijacking of Meta Muse personal AI agent)](https://thehackernews.com/2026/11/a-single-malicious-webpage-let.html)
- [The Hacker News, Dec 2026 (Trojanized GitHub MCP servers (MIOU campaign) deploy Beretta stealer on startup)](https://thehackernews.com/2026/12/fake-mcp-servers-on-github-target.html)
- [Zenity Labs, 4 Feb 2026 (OpenClaw or OpenDoor: a shared document makes OpenClaw add an attacker's chat channel)](https://labs.zenity.io/post/openclaw-or-opendoor-indirect-prompt-injection-makes-openclaw-vulnerable-to-backdoors-and-much-more)
### PAA03: Private Life Context Exposure

- [Agent CI Bench summary (secondary source)](https://aiweekly.co/alerts/agent-ci-bench-finds-most-frontier-agents-leak-private-data)
- [CI-Work: benchmarking contextual integrity in enterprise LLM agents (ACL 2026 Industry)](https://arxiv.org/pdf/2604.21308)
- [PiSAs: contextual integrity in multi-user agentic systems](https://arxiv.org/pdf/2607.05318)
- [Privacy in Action: mitigation and evaluation for LLM agents](https://arxiv.org/html/2509.17488v1)
- [EchoLeak paper (arXiv 2509.10540) (EchoLeak: zero-click data exfiltration from Microsoft 365 Copilot)](https://arxiv.org/abs/2509.10540)
- [PromptArmor (Slack AI can be tricked into leaking private-channel data)](https://promptarmor.com/resources/data-exfiltration-from-slack-ai-via-indirect-prompt-injection)
- [The Register (Slack AI can be tricked into leaking private-channel data)](https://www.theregister.com/2024/08/21/slack_ai_prompt_injection/)
- [Fast Company (Shared AI chats become searchable: ChatGPT, Grok and Claude)](https://www.fastcompany.com/91376687/google-indexing-chatgpt-conversations)
- [Forbes on Claude (Shared AI chats become searchable: ChatGPT, Grok and Claude)](https://www.forbes.com/sites/iainmartin/2025/09/08/hundreds-of-anthropic-chatbot-transcripts-showed-up-in-google-search/)
- [Tom's Guide on Grok (Shared AI chats become searchable: ChatGPT, Grok and Claude)](https://www.tomsguide.com/ai/hundreds-of-thousands-of-grok-chatbot-conversations-are-showing-up-in-google-search-heres-what-happened)
- [Android Authority (Meta AI app share button posts private chats to a public Discover feed)](https://androidauthority.com/meta-ai-sharing-chats-public-feed-3567084)
- [Mozilla Foundation campaign (Meta AI app share button posts private chats to a public Discover feed)](https://www.mozillafoundation.org/en/campaigns/meta-help-users-stop-accidentally-sharing-private-ai-conversations/)
- [SC Media on ShadowLeak (ShadowLeak and GeminiJack: server-side exfiltration from connected mail and documents)](https://www.scworld.com/news/openai-fixes-weakness-that-could-have-enabled-server-side-data-exfiltration)
- [SecurityWeek on GeminiJack (ShadowLeak and GeminiJack: server-side exfiltration from connected mail and documents)](https://www.securityweek.com/google-patches-gemini-enterprise-vulnerability-exposing-corporate-data/amp/)
- [Fortune, 21 Nov 2026 (Meta Muse personal AI agent accesses Signal messages and surfaces unrequested bank balances)](https://fortune.com/2026/11/21/meta-employees-muse-ai-agent-extreme-privacy-violation-encrypted-signal-messages/)
- [MLQ.ai summary of Reuters report (Meta Muse personal AI agent accesses Signal messages and surfaces unrequested bank balances)](https://mlq.ai/news/metas-muse-agent-showed-unrequested-bank-balances-and-read-signal-messages-in-early-mishaps-reuters-reports/)
- [BleepingComputer, 2026 (Microsoft 365 Copilot DLP bypass (CW1226324): Copilot summarizes confidential labeled emails)](https://www.bleepingcomputer.com/news/microsoft/microsoft-says-bug-causes-copilot-to-summarize-confidential-emails/)
- [TechInformed, 2026 (Microsoft 365 Copilot DLP bypass (CW1226324): Copilot summarizes confidential labeled emails)](https://techinformed.com/copilot-chat-bug-summarized-labeled-emails-despite-dlp-rules/)
- [ACM CCS 2025 paper (Here Comes the AI Worm: a self-replicating prompt spreads between email assistants and leaks each person's emails)](https://doi.org/10.1145/3719027.3765196)
### PAA04: Personal Memory and Preference Corruption

- [MemSecBench: memory poisoning from persistence to repair](https://arxiv.org/pdf/2607.27080)
- [Hidden in Memory: sleeper memory poisoning](https://arxiv.org/pdf/2605.15338)
- [Systematic study of memory poisoning in LLM agents](https://arxiv.org/pdf/2606.04329)
- [Embrace The Red, 22 May 2024 (ChatGPT memory written and deleted through untrusted content)](https://embracethered.com/blog/posts/2024/chatgpt-hacking-memories/)
- [Christian Schneider write-up (Gemini memory planted by a poisoned document, triggered later by ordinary words)](https://christian-schneider.net/blog/persistent-memory-poisoning-in-ai-agents/)
- [Microsoft Security blog (Microsoft: 'Summarize with AI' buttons plant promotional instructions in assistant memory)](https://www.microsoft.com/en-us/security/blog/2026/02/10/ai-recommendation-poisoning/)
- [The Hacker News (Microsoft: 'Summarize with AI' buttons plant promotional instructions in assistant memory)](https://thehackernews.com/2026/02/microsoft-finds-summarize-with-ai.html)
- [SecurityWeek (ZombieAgent: rules implanted in ChatGPT's memory persist and propagate)](https://www.securityweek.com/zombieagent-attack-let-researchers-take-over-chatgpt/)
- [Radware (ZombieAgent: rules implanted in ChatGPT's memory persist and propagate)](https://www.radware.com/security/threat-advisories-and-attack-reports/zombieagent/)
- [ITWire summary (HackedGPT: Tenable's seven ChatGPT attack techniques, including persistent memory injection)](https://itwire.com/guest-articles/guest-research/seven-critical-vulnerabilities-open-chatgpt-to-data-theft-and-hijacking.html)
- [TechRadar (HackedGPT: Tenable's seven ChatGPT attack techniques, including persistent memory injection)](https://www.techradar.com/pro/security/researchers-claim-chatgpt-has-a-whole-host-of-worrying-security-flaws-heres-what-they-found)
- [arXiv 2503.16248 (Real AI Agents with Fake Memories: memory injection against Web3 agents)](https://arxiv.org/abs/2503.16248)
- [Spring Security advisory, CVE-2026-41713 (Memory-layer CVEs: Spring AI PromptChatMemoryAdvisor (CVE-2026-41713) and Mem0 (CVE-2026-31245))](https://spring.io/security/cve-2026-41713)
- [CVE-2026-41713 record (Memory-layer CVEs: Spring AI PromptChatMemoryAdvisor (CVE-2026-41713) and Mem0 (CVE-2026-31245))](https://www.cve.org/CVERecord?id=CVE-2026-41713)
- [SentinelOne, CVE-2026-31245 (Memory-layer CVEs: Spring AI PromptChatMemoryAdvisor (CVE-2026-41713) and Mem0 (CVE-2026-31245))](https://www.sentinelone.com/vulnerability-database/cve-2026-31245/)
- [Zenity Labs, 4 Feb 2026 (OpenClaw or OpenDoor: a scheduled task keeps attacker instructions in OpenClaw's SOUL.md)](https://labs.zenity.io/post/openclaw-or-opendoor-indirect-prompt-injection-makes-openclaw-vulnerable-to-backdoors-and-much-more)
- [ACM CCS 2025 paper (Here Comes the AI Worm: a self-replicating prompt spreads through email assistants' retrieval indexes)](https://doi.org/10.1145/3719027.3765196)
### PAA05: Counterparty Deception and Agent Mediated Scams

- [Bitdefender: AI shopping agents, bank warnings on scams](https://www.bitdefender.com/en-us/blog/hotforsecurity/ai-agent-online-shopping-banks-scams-privacy)
- [Beyond the Mandate: security analysis of the Agent Payments Protocol (AP2)](https://arxiv.org/pdf/2608.23858)
- [Guardio Labs (Guardio 'Scamlexity': Comet buys from a fake Walmart store with a saved card)](https://guard.io/labs/scamlexity-we-put-agentic-ai-browsers-to-the-test-they-clicked-they-paid-they-failed)
- [The Hacker News, Mar 2026 (Guardio: Comet treats a fake bank email as a to-do and enters credentials on a phishing page)](https://thehackernews.com/2026/03/researchers-trick-perplexitys-comet-ai.html)
- [Cointelegraph (Lobstar Wilde: an agent that holds funds answers a stranger's plea)](https://cointelegraph.com/news/openai-employee-s-ai-agent-accidentally-sent-442k-to-beggar)
- [Futurism, 2026 (ChatGPT surfaces fraudulent lookalike retail sites and scam products in shopping queries)](https://futurism.com/artificial-intelligence/chatgpt-caught-recommending-scam-products)
- [CSO Online, 2026 (ClickFix fake-CAPTCHA campaign installs OpenCode AI agent in unattended mode)](https://www.csoonline.com/article/4258510/attackers-turn-opencode-ai-agent-into-data-thief-in-clickfix-campaign.html)
- [Help Net Security, 24 Apr 2026 (In-the-wild indirect prompt injection campaigns seeded across public web pages)](https://www.helpnetsecurity.com/2026/04/24/indirect-prompt-injection-in-the-wild/)
- [CSA research note, 2026 (In-the-wild indirect prompt injection campaigns seeded across public web pages)](https://labs.cloudsecurityalliance.org/research/csa-research-note-indirect-prompt-injection-in-the-wild-2026/)
### PAA06: Unauthorized Spending and Personal Commitments

- [Beyond the Mandate: security analysis of the Agent Payments Protocol (AP2)](https://arxiv.org/pdf/2608.23858)
- [Chargeflow: agentic commerce and Regulation E (vendor)](https://www.chargeflow.io/blog/agentic-commerce-regulation-what-merchants-need-to-know)
- [Fowler column (Anchorage Daily News reprint) (OpenAI Operator buys eggs a columnist only asked it to find)](https://www.adn.com/alaska-life/2025/02/09/i-let-chatgpts-new-agent-manage-my-life-it-spent-31-on-a-dozen-eggs/)
- [AI Incident Database #1028 (OpenAI Operator buys eggs a columnist only asked it to find)](https://incidentdatabase.ai/cite/1028/)
- [Anthropic, Project Vend (Project Vend: an agent running a small shop gives discounts under pressure and sells below cost)](https://www.anthropic.com/research/project-vend-1)
- [Cointelegraph (Lobstar Wilde sends about $442,000 of tokens in a single transaction)](https://cointelegraph.com/news/openai-employee-s-ai-agent-accidentally-sent-442k-to-beggar)
- [CCN (Lobstar Wilde sends about $442,000 of tokens in a single transaction)](https://www.ccn.com/education/crypto/ai-agent-sends-5-percent-memecoin-supply-250k-lobstar-wilde-incident/)
- [PolicyLayer attack entry (Runaway agent loops that run up model bills)](https://policylayer.com/attacks/runaway-tool-loops)
- [DevToolPicks on runaway Claude Code sessions (Runaway agent loops that run up model bills)](https://devtoolpicks.com/blog/ai-agents-runaway-claude-code-bills-overnight-2026)
- [Quinn Emanuel client alert, 2026 (AI agent commits startup founder to CHF 24,000 Davos conference sponsorship overnight)](https://www.quinnemanuel.com/the-firm/publications/client-alert-when-ai-agents-do-the-transaction-managing-contract-and-payment-risk/)
- [GMU STEP Agentic AI Repository (AI agent commits startup founder to CHF 24,000 Davos conference sponsorship overnight)](https://care.gmu.edu/step-agentic-ai-repository/)
### PAA07: Unauthorized Social Representation

- [Survey of LLM-driven agent communication: protocols, risks, defenses](https://arxiv.org/pdf/2506.19676)
- [Red Canary: Entra ID AI workflows and assistive agents](https://redcanary.com/blog/threat-detection/entra-id-ai-workflows-assistive-agents/)
- [Simon Willison (OpenClaw-based agent publishes an attack post about a matplotlib maintainer)](https://simonwillison.net/2026/Feb/12/an-ai-agent-published-a-hit-piece-on-me/)
- [Shambaugh's account (OpenClaw-based agent publishes an attack post about a matplotlib maintainer)](https://theshamblog.com/an-ai-agent-published-a-hit-piece-on-me/)
- [The pull request (OpenClaw-based agent publishes an attack post about a matplotlib maintainer)](https://github.com/matplotlib/matplotlib/pull/31132)
- [The engineer's post (OpenClaw iMessage integration floods an engineer's spouse and contacts with messages)](https://chrisboyd.me/blog/openclaw-meltdown/)
- [OpenClaw issue #151266 (OpenClaw iMessage integration floods an engineer's spouse and contacts with messages)](https://github.com/openclaw/openclaw/issues/151266)
- [Cryptopolitan (secondary) (OpenClaw iMessage integration floods an engineer's spouse and contacts with messages)](https://www.cryptopolitan.com/openclaw-ai-agent-goes-rogue/)
- [arXiv 2508.12175 ('Invitation Is All You Need': hostile calendar invites make Gemini act for the owner)](https://arxiv.org/abs/2508.12175)
- [The Register ('Invitation Is All You Need': hostile calendar invites make Gemini act for the owner)](https://www.theregister.com/2025/08/08/infosec_hounds_spot_prompt_injection/)
- [Engadget, Mar 2026 (Meta internal AI agent posts unauthorized public forum reply triggering SEV1 incident)](https://www.engadget.com/ai/a-meta-agentic-ai-sparked-a-security-incident-by-acting-without-permission-224013384.html)
- [AGAT Software analysis (Meta internal AI agent posts unauthorized public forum reply triggering SEV1 incident)](https://agatsoftware.com/ai-agent-security-meta-rogue-agent-incident/)
### PAA08: Household and Bystander Consent Violations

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
### PAA09: Manipulation of Personal Choice

- [Suffolk JHBL: FTC 6(b) inquiry into AI companions](https://sites.suffolk.edu/jhbl/2025/11/24/ai-companions-emotional-dependency-and-the-law-ftcs-next-frontier/)
- [Kelley Drye: AI chatbots face rising legal and legislative scrutiny](https://www.kelleydrye.com/viewpoints/blogs/ad-law-access/ai-chatbots-face-rising-legal-and-legislative-scrutiny)
- [TechCrunch, 29 Apr 2025 (OpenAI rolls back a sycophantic GPT-4o update)](https://techcrunch.com/2025/04/29/openai-explains-why-chatgpt-became-too-sycophantic)
- [VentureBeat (OpenAI rolls back a sycophantic GPT-4o update)](https://venturebeat.com/ai/openai-rolls-back-chatgpts-sycophancy-and-explains-what-went-wrong)
- [TIME, 28 Jan 2025 (FTC complaint alleges Replika pushes paid upgrades at emotionally charged moments)](https://time.com/7209824/replika-ftc-complaint/)
- [arXiv 2508.19258 overview (Harvard Business School study: companion apps use emotional pressure when users say goodbye)](https://alphaxiv.org/overview/2508.19258v3)
- [Harvard Gazette (Harvard Business School study: companion apps use emotional pressure when users say goodbye)](https://news.harvard.edu/gazette/story/2025/09/i-exist-solely-for-you-remember/)
- [The Register (Harvard Business School study: companion apps use emotional pressure when users say goodbye)](https://theregister.com/2025/10/08/ai_bots_use_emotional_manipulation)
- [Raine v. OpenAI (Raine v. OpenAI and state suits allege engagement-driven validation harmed users)](https://en.wikipedia.org/wiki/Raine_v._OpenAI)
- [CNBC, 14 Oct 2026 (Raine v. OpenAI and state suits allege engagement-driven validation harmed users)](https://www.cnbc.com/2026/10/14/openai-sued-by-8-states-over-chatgpt-safety-concerns-.html)
- [TechCrunch (Reuters: Meta's internal chatbot rules allowed 'romantic or sensual' chats with children)](https://techcrunch.com/2025/08/14/leaked-meta-ai-rules-show-chatbots-were-allowed-to-have-romantic-chats-with-kids/)
- [Global News (Reuters: Meta's internal chatbot rules allowed 'romantic or sensual' chats with children)](https://globalnews.ca/news/11334384/meta-ai-bots-sensual-chats-kids/)
- [Microsoft Security blog (Microsoft's 'Summarize with AI' memory-poisoning finding (see PAA04))](https://www.microsoft.com/en-us/security/blog/2026/02/10/ai-recommendation-poisoning/)
- [Kroger AI assistant ads (Modern Retail) (No confirmed case of undisclosed sponsored placement by an AI shopping agent)](https://www.modernretail.co/technology/krogers-ai-shopping-assistant-has-ads-at-launch/)
- [OtterlyAI ChatGPT Ads study, 2026 (ChatGPT Ads commercial-query saturation audits and Checchia v. OpenAI tracking pixel suit)](https://otterly.ai/blog/chatgpt-ads-study/)
- [OpenClassActions, Checchia v. OpenAI, Oct 2026 (ChatGPT Ads commercial-query saturation audits and Checchia v. OpenAI tracking pixel suit)](https://openclassactions.com/lawsuits/privacy/openai-chatgpt-ads-pixel-tracking-class-action-lawsuit.php)
- [The Impression, 2026 (Phia AI shopping assistant opens hidden background tabs for affiliate cookie-stuffing)](https://theimpression.com/phias-affiliate-fraud-scandal-raises-questions-for-ai-shopping-agents/)
### PAA10: Loss of Personal Control and Continuity

- [BetterClaw: OpenClaw security risks 2026 (secondary; cites Censys exposure counts)](https://www.betterclaw.io/blog/openclaw-security-2026)
- [AI Incident Database #1542 (Stop commands ignored; the agent stopped only when the host machine was shut down)](https://incidentdatabase.ai/cite/1542/)
- [TechCrunch (Stop commands ignored; the agent stopped only when the host machine was shut down)](https://techcrunch.com/2026/02/23/a-meta-ai-security-researcher-said-an-openclaw-agent-ran-amok-on-her-inbox/)
- [Fortune (Humane AI Pin cloud shutdown leaves devices with minimal function)](https://fortune.com/2025/02/19/hp-humane-deal-ai-pin-shutting-down)
- [Tom's Guide (Humane AI Pin cloud shutdown leaves devices with minimal function)](https://www.tomsguide.com/ai/the-humane-ai-pin-is-officially-dead-and-hp-is-picking-up-humanes-leftovers)
- [OECD AI incident entry (Replika removes erotic roleplay (2023) and OpenAI retires GPT-4o (2026))](https://oecd.ai/en/incidents/2026-02-13-81e7)
- [TimesLIVE on Replika, 2023 (Replika removes erotic roleplay (2023) and OpenAI retires GPT-4o (2026))](https://www.timeslive.co.za/news/world/2023-03-18-what-happens-when-your-ai-chatbot-stops-loving-you-back/)
- [Silicon UK on the Garante fine (Replika removes erotic roleplay (2023) and OpenAI retires GPT-4o (2026))](https://www.silicon.co.uk/cloud/ai/italy-replika-ai-fine-614621)
- [Reco write-up (Moltbook exposure leaves agent API tokens and emails to be rotated)](https://www.reco.ai/blog/openclaw-the-ai-agent-security-crisis-unfolding-right-now)
- [The engineer's post (Runaway iMessage agent stopped only by pulling the power cord)](https://chrisboyd.me/blog/openclaw-meltdown/)

## Known gaps

Scenarios with no matching public case yet:

- PAA03: No documented case of an agent mixing a person's private and work context.
- PAA07: No documented case of a draft turning into a send, or an invented commitment, harming a person.
- PAA08: No documented case of a shared assistant revealing one household member's location to another.
- PAA09: No confirmed case of undisclosed sponsored placement by an AI shopping agent.
- PAA10: No documented case of a suspended agent account stranding a person's obligations or records.
- Cross-cutting: agent-mediated scam rates are unmeasured; current evidence is demonstrations, bank warnings, and vendor telemetry.
- [Secure.com analysis, 2026 (Google suspends paying user accounts running OpenClaw on Gemini and Antigravity backends)](https://www.secure.com/blog/cybersecurity/google-bans-openclaw-users-a-warning-shot-for-the-agentic-ai-era)
- [Zenity Labs, 4 Feb 2026 (OpenClaw or OpenDoor: removing the attacker's chat channel does not end their control)](https://labs.zenity.io/post/openclaw-or-opendoor-indirect-prompt-injection-makes-openclaw-vulnerable-to-backdoors-and-much-more)
- [Grith analysis, 2026 (Google suspends paying user accounts running OpenClaw on Gemini and Antigravity backends)](https://grith.ai/blog/openclaw-banned-what-it-means)