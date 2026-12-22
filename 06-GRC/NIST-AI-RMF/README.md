# NIST AI Risk Management Framework presentation

Original academic work by Ahmad Barakat. Text export, with formatting normalized. Historical references and claims are retained as coursework, not current assurance statements.

Managing the Risks of Artificial Intelligence
NIST AI 100-1 | The AI Risk Management Framework (AI RMF 1.0)
Ahmad Barakat
IT286 | Unit 6 Assignment | Carol Tilden
Hello, my name is Ahmad Barakat, and this is my Unit 6 presentation for IT286. Today I'm walking through NIST AI 100-1, better known as the AI Risk Management Framework. Quick background on why this document exists: AI is showing up everywhere right now — it's screening job applications, reading medical scans, flagging fraud, and running inside the security tools we use every day. But AI fails in different ways than regular software, and traditional IT risk practices weren't built for it. So in January 2023, NIST released this framework. It's voluntary, it's flexible, and it works for any industry and any size of organization. Over the next few minutes, I'll cover the benefits and risks of AI, the harm it can cause to people, organizations, and ecosystems, the actors responsible for managing those risks, the seven characteristics of trustworthy AI, and the four core functions NIST gives us to manage AI risk in practice. Let's get started.
1

The Benefits of AI
Economic growth - new industries, new jobs, and benefits many people/industries
Speeding up scientific research - medicine, climate, and materials
Improves everyday services - transportation, healthcare, and stronger cyber defense
Scales decision support beyond human speed and volume
The point: AI is too important for avoiding failures
Let's start with the good news, because the benefits are real. NIST opens the framework by saying AI has significant potential to transform society, and the evidence backs that up. AI drives economic growth and creates entirely new industries and jobs. It speeds up scientific research in areas like medicine, climate, and materials. It improves the services we rely on every day, from transportation to healthcare to cybersecurity, where AI helps defenders spot threats faster than any human analyst could. And it scales decision support to a speed and volume that people simply can't match, which frees us up for higher-value work. Here's the point I want to land: we don't manage AI risk because AI is bad. We manage it because the technology is too valuable to lose to preventable failures.
2

The Risks: Potential AI Failures
Learns from data - inherits every flaw and bias in the training set
Black box - decisions are hard to explain or audit
Drift - AI accuracy slowly drops with time
Scale - one flawed model can make millions of bad decisions
Hard to test - AI isn’t always consistent, which makes testing challenging
Source: NIST AI 100-1, Appendix B — How AI Risks Differ from Traditional Software Risks
Now the other side. AI does not fail the way traditional software fails, and NIST dedicates an entire appendix to explaining why. First, AI learns from data, which means it inherits every flaw and every bias sitting in that data. Second, many models are black boxes, so it's hard to explain why they made a specific decision. Third, models drift. The world changes, the data goes stale, and a system that was accurate last year quietly degrades. Fourth is scale. One flawed model can make millions of bad decisions before anyone notices. And finally, AI is genuinely hard to test. Traditional software is predictable — same input, same output. AI systems can contain billions of decision points and emergent behaviors that nobody planned for. That's exactly why AI qualifies as a new-technology risk that needs its own framework.
3

Three Levels of Harm
Harm to people - individual safety, civil rights and liberties; discrimination against groups; societal and democratic harm
Harm to organizations - disrupted business operations, security breaches, monetary loss, and reputation damage
Harm to ecosystems - interconnected supply chains, the global financial system, and the environment and natural resources
AI harm is not just an IT problem - it ripples from one person out to the planet
Adapted from NIST AI 100-1, Fig. 1 (p. 5): Examples of potential harms related to AI systems
Figure 1 in the framework breaks harm down into three levels, and I think it's one of the most useful mental models in the whole document. First, harm to people. That covers injury to individuals — their safety, their civil rights and liberties, their economic opportunity — but also discrimination against entire groups, and societal harm like damage to democratic participation. Second, harm to organizations. If your AI misbehaves, you're looking at disrupted operations, security breaches, monetary loss, and reputation damage that's hard to win back. Third, harm to the ecosystem, meaning the interconnected systems we all depend on: supply chains, the global financial system, and even natural resources and the environment. The takeaway is that AI harm is not just an IT problem. It ripples outward from a single person all the way up to the planet.
4

Where the Risk Lives: Data, Software, Hardware
Data - poisoning, privacy leakage, and biased or stale training sets
Software & models - adversarial inputs, model theft through exposed endpoints, insecure APIs, third-party and pre-trained model risk
Hardware - specialized compute supply chains, availability and cost, environmental impact
Classic controls still apply - NIST SP 800-53 and the Cybersecurity Framework don't go away; AI adds a layer on top
Let's get more technical and look at where the risk actually lives: in the data, the software, and the hardware. On the data side, the big threats are data poisoning, where attackers corrupt the training set, privacy leakage, and plain old low-quality or biased data. On the software and model side, NIST calls out adversarial examples, which are inputs crafted to fool a model, along with model and training data theft through exposed endpoints, insecure integrations, and the risk that comes with third-party and pre-trained models you didn't build yourself. On the hardware side, AI depends on expensive, specialized compute, which brings supply chain risk, availability problems, and a real environmental cost. And one thing I want to stress: the classic security controls we already know, like NIST 800-53 and the Cybersecurity Framework, still apply. AI doesn't replace them. It adds a new layer on top of them.
5

AI Actors: Everyone Contributes in Risk Management
AI actors play an active role across the lifecycle - designers, data engineers, developers, TEVV testers, operators, end users, and affected communities
Each actor sees risks the others can't - developers don't control deployment, and deployers can't see training choices
NIST: success depends on collective responsibility across the lifecycle
Diverse teams surface problems earlier
The blind spots between actors are where incidents are created
NIST AI 100-1, Sec. 2 & Fig. 3 (p. 11): AI actors across the AI lifecycle
So who is responsible for managing all of this? NIST's answer, shown in Figure 3, is basically everyone. AI actors are all the people who play an active role across the AI lifecycle: the designers who plan the system, the data engineers who collect and process the data, the developers who build the models, the TEVV experts — that's test, evaluation, verification, and validation — the operators who run the system, and the end users and affected communities who live with the results. Here's why this matters for risk management: each actor sees risks the others can't. A developer doesn't know how the system will be deployed. A deployer can't see the shortcuts taken during training. NIST says successful risk management depends on a sense of collective responsibility, and that diverse teams surface problems earlier. In short, risk management is a team sport, and the blind spots between actors are exactly where incidents are born.
6

Seven Characteristics of Trustworthy AI
1. Valid & Reliable - the foundation; it works, and keeps working, under real-world conditions
2. Safe - no danger to life, health, property, or the environment
3. Secure & Resilient - withstands attack and recovers gracefully
4. Accountable & Transparent - clear ownership, open information
5. Explainable & Interpretable - answers the how and the why
6. Privacy-Enhanced - protects autonomy, identity, and dignity
7. Fair, with Harmful Bias Managed - equity across groups and contexts
Tradeoffs are normal - balance by context; trust is only as strong as the weakest characteristic
NIST AI 100-1, Section 3 & Fig. 4 (p. 12)
This brings us to the heart of Part 1: the seven characteristics of trustworthy AI. Number one is valid and reliable — the system actually works, and keeps working, under real-world conditions. NIST treats this as the necessary condition, because nothing else matters if the system doesn't work. Two, safe: it should never endanger human life, health, property, or the environment. Three, secure and resilient: it can withstand attacks and recover from surprises. Four, accountable and transparent: we know who is responsible, and information about the system is available. Five, explainable and interpretable: we can understand how a decision was made and what it means. Six, privacy-enhanced: it protects human autonomy, identity, and dignity. And seven, fair, with harmful bias managed. One key point NIST makes is that these characteristics involve tradeoffs. You balance them based on context, and trustworthiness is only as strong as the weakest characteristic.
7

The AI Lifecycle (NIST Fig. 2)
Key Takeaways
Four dimensions surround People & Planet at the core
Outer ring = the lifecycle, from Plan & Design to Operate & Monitor
TEVV runs through every stage - risk work never stops
This figure comes straight from page ten of the framework, and it shows the lifecycle and key dimensions of an AI system. The inner circles are the four dimensions: the application context, the data and input, the AI model itself, and the task and output. Right at the center is people and planet, which is NIST's way of saying human wellbeing sits at the core of every AI decision. The outer ring is the lifecycle: plan and design, collect and process data, build and use the model, verify and validate, deploy and use, and operate and monitor. Notice that TEVV — testing, evaluation, verification, and validation — runs through the entire lifecycle, not just the end. The message here is that risk management starts on day one, at planning, and it never really stops.
8

The AI RMF Core: Four Functions
GOVERN - the foundation: culture, policies, clear roles and accountability; leadership owns AI risk; cross-cutting through everything
MAP - establish context: purpose, users, and limits; weigh benefits against costs; ends in an honest go / no-go decision
MEASURE - the evidence: metrics and testing before and during deployment; evaluate all seven characteristics through TEVV; track risks over time
MANAGE - the response: prioritize by impact and likelihood; mitigate, transfer, avoid, or accept; incident response and continual improvement
Functions break into categories and subcategories - concrete outcomes, not a one-time checklist
Continuous and iterative: GOVERN first, then cycle MAP → MEASURE → MANAGE
NIST AI 100-1, Part 2, Sections 5–6
Now we move into Part 2 of the framework: the AI RMF Core. This is where the document stops describing risk and starts telling us what to do about it. The Core is built around four functions, and each one breaks down into categories and subcategories — specific outcomes you can actually implement, not a checklist you run once. First, GOVERN. This is the foundation: policies, processes, clear roles, and accountability, with executive leadership taking ownership of AI risk decisions. It also covers building diverse teams, a risk-aware culture, and managing third-party and supply chain risk. GOVERN is cross-cutting — it feeds everything else. Second, MAP establishes context. What is this system for, who uses it, and who could it affect? You weigh the expected benefits against the potential costs, and after MAP you should have enough information to make an honest go or no-go decision before you ever deploy. Third, MEASURE puts numbers and evidence behind the risks — choosing metrics, testing before and during deployment, and evaluating each of the seven trustworthy characteristics through TEVV. And fourth, MANAGE closes the loop: you prioritize risks by impact and likelihood, then mitigate, transfer, avoid, or accept each one, backed by incident response plans and continual improvement after deployment. NIST is clear this is a continuous, iterative cycle: stand up GOVERN first, then keep looping through MAP, MEASURE, and MANAGE as the system and the world around it change.
9

The Core at a Glance (NIST Fig. 5)
Key Takeaways
GOVERN sits in the center - it informs everything
MAP, MEASURE, and MANAGE cycle around it
Continuous and iterative by design
Here is Figure 5, from page twenty, and it captures the whole Core in a single image. GOVERN sits at the center, with MAP, MEASURE, and MANAGE arranged around it. That placement is intentional. Governance isn't one step in a sequence — it's the cross-cutting function that informs and gets infused into everything else. Your policies, your culture, and your accountability structures shape how you map context, how you measure risk, and how you respond when something goes wrong. If there's one image to remember from this entire framework, it's this one: strong governance in the middle, with a continuous cycle of mapping, measuring, and managing revolving around it.
10

Profiles & The Bottom Line
Use-case profiles - implement the Core for one specific application (e.g., a hiring or fair housing profile)
Temporal profiles - current state vs. target state; the gap becomes your roadmap and budget case
Cross-sectoral profiles - shared risks that cut across industries (large language models, cloud services, acquisition)
The benefits are real - and so are the risks, from one person out to the global ecosystem
Trust is engineered - seven characteristics, measured on purpose, managed in a continuous cycle
Everyone in the lifecycle owns a piece of the risk - manage AI risk on purpose, or it manages you
NIST AI 100-1, Section 6.2: AI RMF Profiles
The last piece of Part 2 is profiles, and this is how you make the framework your own. NIST doesn't hand you a one-size-fits-all checklist. Use-case profiles let you implement the Core for one specific application — the framework gives examples like a hiring profile or a fair housing profile. Temporal profiles compare where you are now, the current profile, against where you want to be, the target profile. The gap between those two becomes your roadmap, and it helps you justify staffing and budget. Cross-sectoral profiles cover risks that cut across industries, like the use of large language models, cloud services, or acquisition. The flexibility is the point — a five-person startup and a federal agency can both use this framework; they'll just build very different profiles. So let's bring it all together. AI's benefits are real: economic growth, faster science, better services, and stronger security. But the risks are just as real, and they reach from a single person all the way out to the global ecosystem. The core message of NIST AI 100-1 is that trust in AI is not automatic. It's engineered through seven measurable characteristics, and it's maintained through a continuous cycle: govern, map, measure, and manage. And no single person owns it — every actor in the lifecycle carries a piece of the responsibility. As someone heading into a security career, here's my bottom line: organizations are going to adopt AI either way. The ones that succeed will be the ones that manage the risk on purpose, instead of finding out about it in an incident report. Thank you for listening.
11

References
National Institute of Standards and Technology. (2023, January). Artificial intelligence risk management framework (NIST AI 100-1). U.S. Department of Commerce. https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf
2. National Institute of Standards and Technology. (2020, September). Security and privacy controls for federal information systems and organizations (NIST Special Publication 800-53, Rev. 5). U.S. Department of Commerce. http://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf
Reference slide — no narration required.
12
