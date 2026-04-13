"""
================================================================================
FAANG BEHAVIORAL INTERVIEW - AI/ML ROLES
================================================================================

Behavioral questions specific to AI/ML engineering roles at top tech companies.
Uses STAR format (Situation, Task, Action, Result).
"""

print("=" * 70)
print("FAANG BEHAVIORAL INTERVIEW - AI/ML ROLES")
print("=" * 70)


# =============================================================================
# SECTION 1: AI/ML SPECIFIC BEHAVIORAL QUESTIONS
# =============================================================================

AI_ML_BEHAVIORAL = """
================================================================================
AI/ML SPECIFIC BEHAVIORAL QUESTIONS
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1: Tell me about a time you deployed an ML model to production.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

WHAT THEY'RE LOOKING FOR:
- End-to-end ownership
- Understanding of production challenges
- Monitoring and iteration mindset

SAMPLE ANSWER (STAR):
SITUATION: At my previous company, we had a customer churn prediction model
that data scientists had developed, but it wasn't being used in production.

TASK: I was asked to deploy it as a real-time service that could score
customers during their support interactions.

ACTION:
- Converted the Jupyter notebook to a FastAPI service
- Optimized the model using ONNX (reduced latency from 200ms to 30ms)
- Set up feature store integration for real-time features
- Implemented A/B testing framework
- Added monitoring: prediction distribution, feature drift, latency
- Created rollback mechanism

RESULT:
- Deployed with 99.9% uptime
- Churn prediction helped save 15% of at-risk customers
- Reduced false positive rate by 20% through continuous monitoring


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q2: Describe a situation where your model's performance degraded in production.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

WHAT THEY'RE LOOKING FOR:
- Debugging skills
- Understanding of data drift
- Proactive monitoring

SAMPLE ANSWER:
SITUATION: Our recommendation model's click-through rate dropped 30% over
two weeks after a product update.

TASK: Identify the root cause and fix the degradation quickly.

ACTION:
- Analyzed monitoring dashboards - found feature distribution shift
- Discovered new product category wasn't in training data
- Implemented feature drift detection alerts
- Retrained model with new data, validated on holdout set
- Deployed with canary release (5% → 25% → 100%)

RESULT:
- Identified issue within 24 hours
- Restored performance in 3 days
- Built automated retraining pipeline for future


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q3: How do you handle a situation where stakeholders want a quick solution
    but you know it won't scale?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

WHAT THEY'RE LOOKING FOR:
- Communication skills
- Trade-off analysis
- Business awareness

SAMPLE ANSWER:
SITUATION: Product team wanted a chatbot deployed in 2 weeks for a demo.
The proposed architecture wouldn't handle production load.

TASK: Balance immediate needs with long-term viability.

ACTION:
- Met with stakeholders to understand the real constraints
- Proposed phased approach:
  - Phase 1: Demo-ready in 2 weeks (limited users, basic features)
  - Phase 2: Production-ready in 6 weeks (scalable architecture)
- Created technical document showing scaling limitations of quick approach
- Got alignment on phased plan with clear milestones

RESULT:
- Delivered demo on time, impressed stakeholders
- Production launch was successful with no rework
- Established pattern for future projects


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q4: Tell me about a time you had to learn a new technology quickly.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

RELEVANT FOR AI/ML: Rapid evolution of LLMs, new frameworks

SAMPLE ANSWER:
SITUATION: When ChatGPT launched, our company wanted to integrate LLMs
into our product within 3 months. I had no prior LLM experience.

TASK: Learn LLM APIs, prompt engineering, and RAG from scratch.

ACTION:
- Dedicated 2 hours daily to structured learning
- Built small POCs to validate understanding
- Joined AI communities (Discord, Twitter) to learn from practitioners
- Read papers on RAG, prompt engineering
- Created internal knowledge base for the team

RESULT:
- Delivered working RAG chatbot in 10 weeks
- Became the team's LLM expert
- Conducted knowledge transfer sessions
- Now leading GenAI initiatives


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q5: Describe a situation where you disagreed with a technical decision.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SAMPLE ANSWER:
SITUATION: Team wanted to use a complex multi-agent system for a task
that I believed could be solved with simple prompt chaining.

TASK: Voice my concerns while remaining collaborative.

ACTION:
- Built both approaches as POCs
- Created comparison matrix (latency, cost, accuracy, complexity)
- Presented data to the team
- Proposed starting simple, adding complexity if needed
- Offered to own the implementation either way

RESULT:
- Team agreed to try simple approach first
- Simple approach worked with 95% of complex system's accuracy
- Saved 3 weeks of development time
- Established "start simple" as team principle
"""
print(AI_ML_BEHAVIORAL)


# =============================================================================
# SECTION 2: AMAZON LEADERSHIP PRINCIPLES
# =============================================================================

AMAZON_LP = """
================================================================================
AMAZON LEADERSHIP PRINCIPLES - AI/ML EXAMPLES
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. CUSTOMER OBSESSION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Question: Tell me about a time you went above and beyond for a customer.

AI/ML EXAMPLE:
"Customer support was overwhelmed with repetitive questions. Rather than just
building a basic FAQ bot, I spent time shadowing support agents, understanding
the nuances of their conversations. I built a RAG system that could handle
complex queries by referencing past successful resolutions. Customer satisfaction
improved by 25%, and support ticket volume decreased by 40%."


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
2. OWNERSHIP
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Question: Tell me about a time you took ownership beyond your job description.

AI/ML EXAMPLE:
"Our ML models were silently failing in production with no alerts. Even though
infrastructure wasn't my responsibility, I built a monitoring dashboard that
tracked model performance, feature drift, and prediction distribution. I then
documented the monitoring best practices and trained the team. This became
the standard for all our ML deployments."


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
3. DIVE DEEP
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Question: Tell me about a time you had to dive deep to solve a problem.

AI/ML EXAMPLE:
"Our embedding model was producing inconsistent results - similar queries
were getting very different embeddings. I traced through the entire pipeline:
tokenizer, model weights, batching logic. Found that our batch normalization
was behaving differently at inference due to batch size changes. Fixed by
using layer normalization, wrote detailed postmortem for the team."


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
4. BIAS FOR ACTION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Question: Tell me about a time you made a decision with limited information.

AI/ML EXAMPLE:
"A customer reported our chatbot was giving incorrect medical information.
Instead of waiting for a full investigation, I immediately added guardrails
to filter medical queries to human agents. Then conducted thorough analysis.
Quick action prevented potential liability while we fixed the root cause."


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
5. INVENT AND SIMPLIFY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Question: Tell me about something you invented or simplified.

AI/ML EXAMPLE:
"Our RAG pipeline required 7 separate services and was hard to debug. I 
consolidated it into a single LangGraph-based workflow with clear state
management. Reduced deployment complexity from 2 days to 2 hours, and made
debugging straightforward by adding state inspection at each node."
"""
print(AMAZON_LP)


# =============================================================================
# SECTION 3: GOOGLE/META STYLE QUESTIONS
# =============================================================================

GOOGLE_META = """
================================================================================
GOOGLE/META STYLE BEHAVIORAL QUESTIONS
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1: GOOGLEYNESS - How do you handle ambiguity?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

"I was asked to 'add AI' to our product with no specific requirements. I:
1. Interviewed 10 users to understand pain points
2. Identified 3 potential AI applications
3. Built quick prototypes for each
4. Gathered feedback and iterated
5. Presented data-driven recommendation to leadership

This approach turned ambiguous 'add AI' into concrete RAG search feature."


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q2: How do you prioritize multiple competing projects?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

"I use impact-effort matrix:
1. High impact, low effort → Do first
2. High impact, high effort → Plan carefully
3. Low impact, low effort → Quick wins when available
4. Low impact, high effort → Deprioritize

For AI projects specifically, I also consider:
- Data availability
- Model complexity
- Integration effort
- Maintenance burden"


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q3: Tell me about a time you mentored someone.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

"A junior developer was struggling with async Python for our LLM service. I:
1. Created learning resources specific to our use cases
2. Paired programming sessions twice a week
3. Gave them ownership of a small service
4. Provided code reviews with detailed explanations
5. Gradually increased complexity of assignments

After 3 months, they were independently designing async pipelines."


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q4: How do you ensure the AI systems you build are fair and unbiased?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

"I follow a multi-step approach:
1. DATASET AUDIT: Check for demographic representation
2. METRICS: Track performance across different groups
3. RED TEAMING: Adversarial testing for bias
4. GUARDRAILS: Content filtering for harmful outputs
5. MONITORING: Ongoing fairness metrics in production
6. FEEDBACK LOOPS: Easy way for users to report issues

Example: Found our resume screening model was biased against certain names.
Added name-blind processing and retrained with balanced dataset."


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q5: Tell me about a project that failed. What did you learn?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

"We built a complex multi-agent system for document processing. After 3 months,
we realized:
1. Latency was 10x too high
2. Error handling was nearly impossible
3. Costs were prohibitive

LESSONS LEARNED:
- Start simple, prove value, then add complexity
- Set success metrics BEFORE building
- Prototype with real data early
- Consider operational costs from day 1

Now I always build MVP first and iterate based on metrics."
"""
print(GOOGLE_META)


# =============================================================================
# SECTION 4: SITUATIONAL QUESTIONS
# =============================================================================

SITUATIONAL = """
================================================================================
SITUATIONAL QUESTIONS
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q1: Your LLM is generating harmful content. What do you do?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

IMMEDIATE (Minutes):
1. Enable/tighten content filters
2. Alert on-call team
3. Consider rollback to safe version

SHORT-TERM (Hours-Days):
1. Analyze failure cases
2. Add specific guardrails
3. Improve system prompt
4. Red team test

LONG-TERM (Weeks):
1. Implement robust moderation pipeline
2. Add human-in-the-loop for edge cases
3. Build comprehensive test suite
4. Regular safety audits


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q2: Stakeholders want a feature you believe is technically infeasible.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. UNDERSTAND: What's the underlying need?
2. EXPLAIN: Why it's challenging (with data/examples)
3. ALTERNATIVES: What CAN we do that addresses the need?
4. PROTOTYPE: Quick POC to demonstrate limitations
5. ALIGN: Agree on realistic scope and timeline


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Q3: Your model works great in testing but fails in production.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

DEBUGGING CHECKLIST:
1. DATA DRIFT: Compare test vs production data distributions
2. PREPROCESSING: Same preprocessing pipeline?
3. FEATURES: All features available at inference?
4. INFRASTRUCTURE: Same hardware, libraries, versions?
5. EDGE CASES: Test data representative of edge cases?
6. VOLUME: Performance under load?

PREVENTION:
- Shadow mode testing
- Canary releases
- Comprehensive monitoring
- Representative test data
"""
print(SITUATIONAL)


# =============================================================================
# SECTION 5: QUESTIONS TO ASK INTERVIEWER
# =============================================================================

QUESTIONS_TO_ASK = """
================================================================================
QUESTIONS TO ASK THE INTERVIEWER
================================================================================

ABOUT THE TEAM:
━━━━━━━━━━━━━━━
- How does the team balance research vs production work?
- What's the ML infrastructure like?
- How do you measure success for AI projects?
- What's the process for deploying models to production?

ABOUT THE ROLE:
━━━━━━━━━━━━━━━
- What would success look like in the first 6 months?
- What are the biggest technical challenges right now?
- How much ownership will I have over projects?
- What's the ratio of greenfield vs maintenance work?

ABOUT AI/ML SPECIFICALLY:
━━━━━━━━━━━━━━━━━━━━━━━━━
- What LLM providers do you use?
- Do you self-host models or use APIs?
- How do you handle model evaluation and monitoring?
- What's your approach to AI safety and ethics?

ABOUT GROWTH:
━━━━━━━━━━━━━
- How do engineers grow in this role?
- Are there opportunities to work on research?
- How does the team stay current with AI developments?
"""
print(QUESTIONS_TO_ASK)


# =============================================================================
# SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("✅ FAANG BEHAVIORAL INTERVIEW COMPLETE!")
print("=" * 70)
print("""
COVERED:
━━━━━━━━
✓ AI/ML Specific Behavioral Questions (5)
✓ Amazon Leadership Principles (5)
✓ Google/Meta Style Questions (5)
✓ Situational Questions (3)
✓ Questions to Ask Interviewer
✓ STAR Format Examples

REMEMBER:
- Use SPECIFIC examples from YOUR experience
- Quantify results whenever possible
- Show learning and iteration
- Demonstrate technical depth + business awareness
""")
