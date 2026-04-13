"""
================================================================================
EVALUATION & HUMAN-IN-THE-LOOP - Complete Guide
================================================================================

From the Agentic AI Roadmap:
- Phase 6: Evaluator & Optimizer (LLM as Judge)
- Phase 7: Human in the Loop (HITL)

"This is where 90% people stop. You must NOT."
"""

print("=" * 70)
print("EVALUATION & HUMAN-IN-THE-LOOP - Complete Guide")
print("=" * 70)

import json
from dataclasses import dataclass
from typing import List, Dict, Optional, Any, Callable
from enum import Enum
import time


# =============================================================================
# SECTION 1: LLM AS JUDGE
# =============================================================================

LLM_JUDGE = """
================================================================================
SECTION 1: LLM AS JUDGE
================================================================================

WHAT IS IT?
━━━━━━━━━━━
Use an LLM to evaluate outputs from another LLM.
"Grade outputs, score quality, detect issues"

SCORING TYPES:
━━━━━━━━━━━━━━
1. BINARY: Pass/Fail (yes/no)
2. LIKERT: 1-5 scale
3. RUBRIC: Multiple criteria scores
4. COMPARATIVE: A vs B ranking

USE CASES:
- Quality assurance
- A/B testing prompts
- Hallucination detection
- Response grading
"""
print(LLM_JUDGE)

print(">>> LLM as Judge Example")
print("-" * 40)


@dataclass
class EvalResult:
    """Result from evaluation."""
    score: float
    passed: bool
    reasoning: str
    criteria_scores: Dict[str, float]


class LLMJudge:
    """Evaluate LLM outputs using another LLM."""
    
    def __init__(self, criteria: List[str]):
        self.criteria = criteria
    
    def _call_judge_llm(self, prompt: str) -> Dict:
        """Mock LLM judge call."""
        # In production: Call evaluator LLM (often GPT-4)
        # Parse structured JSON response
        return {
            "relevance": 4,
            "accuracy": 3,
            "helpfulness": 5,
            "overall": 4,
            "reasoning": "Response is helpful but could be more accurate."
        }
    
    def evaluate(self, query: str, response: str, 
                 context: Optional[str] = None) -> EvalResult:
        """Evaluate a response."""
        
        prompt = f"""Evaluate this response on a scale of 1-5 for each criterion.

Query: {query}
Response: {response}
{"Context: " + context if context else ""}

Criteria: {', '.join(self.criteria)}

Return JSON with scores (1-5) for each criterion, overall score, and reasoning."""
        
        scores = self._call_judge_llm(prompt)
        
        criteria_scores = {
            c: scores.get(c, 3) 
            for c in self.criteria
        }
        overall = scores.get("overall", 3)
        
        return EvalResult(
            score=overall,
            passed=overall >= 3,
            reasoning=scores.get("reasoning", ""),
            criteria_scores=criteria_scores
        )


# Create judge
judge = LLMJudge(["relevance", "accuracy", "helpfulness"])

# Evaluate response
result = judge.evaluate(
    query="What is RAG?",
    response="RAG stands for Retrieval-Augmented Generation..."
)

print(f"Score: {result.score}/5")
print(f"Passed: {result.passed}")
print(f"Criteria scores: {result.criteria_scores}")
print(f"Reasoning: {result.reasoning}")


# =============================================================================
# SECTION 2: HALLUCINATION DETECTION
# =============================================================================

HALLUCINATION = """
================================================================================
SECTION 2: HALLUCINATION DETECTION
================================================================================

TYPES OF HALLUCINATION:
━━━━━━━━━━━━━━━━━━━━━━━
1. FACTUAL: Wrong facts
2. FABRICATION: Made-up information
3. CONTRADICTION: Conflicts with context
4. IRRELEVANCE: Off-topic responses

DETECTION METHODS:
━━━━━━━━━━━━━━━━━━
1. FAITHFULNESS: Does response match context?
2. GROUNDEDNESS: Are claims supported?
3. CONSISTENCY: Multiple generations agree?
4. FACT-CHECKING: Verify against sources
"""
print(HALLUCINATION)

print(">>> Hallucination Detection Example")
print("-" * 40)


class HallucinationDetector:
    """Detect hallucinations in LLM responses."""
    
    def check_faithfulness(self, response: str, context: str) -> Dict:
        """Check if response is faithful to context."""
        
        prompt = f"""Check if the response is supported by the context.

Context: {context}

Response: {response}

For each claim in the response, determine if it is:
- SUPPORTED: Directly stated in context
- INFERRED: Reasonably inferred from context
- UNSUPPORTED: Not in context (potential hallucination)

Return JSON with claims and their status."""
        
        # Mock result
        return {
            "claims": [
                {"text": "RAG uses retrieval", "status": "SUPPORTED"},
                {"text": "Invented in 2020", "status": "UNSUPPORTED"}
            ],
            "faithfulness_score": 0.7,
            "has_hallucination": True
        }
    
    def check_groundedness(self, response: str, sources: List[str]) -> Dict:
        """Check if response is grounded in sources."""
        
        # Mock implementation
        return {
            "grounded_percentage": 0.8,
            "ungrounded_claims": ["Specific detail not in sources"],
            "sources_used": [0, 2]
        }


detector = HallucinationDetector()

result = detector.check_faithfulness(
    response="RAG was invented in 2020 and uses retrieval for generation.",
    context="RAG (Retrieval-Augmented Generation) combines retrieval with generation."
)

print(f"Faithfulness score: {result['faithfulness_score']}")
print(f"Has hallucination: {result['has_hallucination']}")
for claim in result["claims"]:
    print(f"  - {claim['text']}: {claim['status']}")


# =============================================================================
# SECTION 3: RETRIEVAL GRADING (RAG Evaluation)
# =============================================================================

RETRIEVAL_GRADING = """
================================================================================
SECTION 3: RETRIEVAL GRADING
================================================================================

Evaluate RAG retrieval quality before generation.

METRICS:
━━━━━━━━
1. RELEVANCE: Are retrieved docs relevant to query?
2. COVERAGE: Do docs cover all aspects of query?
3. REDUNDANCY: Are docs duplicative?
4. RECENCY: Are docs up-to-date?

GRADING DECISION:
- Grade each document
- If too many irrelevant → retry retrieval
- If all relevant → proceed to generation
"""
print(RETRIEVAL_GRADING)

print(">>> Retrieval Grading Example")
print("-" * 40)


class RetrievalGrader:
    """Grade retrieved documents for relevance."""
    
    def grade_document(self, query: str, document: str) -> Dict:
        """Grade a single document's relevance."""
        
        # In production: Use LLM to grade
        # Mock scoring
        relevance = 0.8 if "relevant" in document.lower() else 0.3
        
        return {
            "relevant": relevance > 0.5,
            "score": relevance,
            "reasoning": "Document discusses relevant topics"
        }
    
    def grade_retrieval(self, query: str, documents: List[str], 
                        threshold: float = 0.5) -> Dict:
        """Grade entire retrieval result."""
        
        grades = [
            self.grade_document(query, doc) 
            for doc in documents
        ]
        
        relevant_docs = [
            doc for doc, grade in zip(documents, grades) 
            if grade["relevant"]
        ]
        
        return {
            "total_documents": len(documents),
            "relevant_count": len(relevant_docs),
            "relevance_ratio": len(relevant_docs) / len(documents) if documents else 0,
            "should_retry": len(relevant_docs) < 2,
            "relevant_documents": relevant_docs,
            "grades": grades
        }


grader = RetrievalGrader()

documents = [
    "This is a relevant document about the query topic",
    "This document is not related at all",
    "Another relevant document with useful information"
]

result = grader.grade_retrieval("What is RAG?", documents)

print(f"Relevant: {result['relevant_count']}/{result['total_documents']}")
print(f"Should retry retrieval: {result['should_retry']}")


# =============================================================================
# SECTION 4: SELF-REFLECTION & AUTO-IMPROVEMENT
# =============================================================================

SELF_REFLECTION = """
================================================================================
SECTION 4: SELF-REFLECTION & AUTO-IMPROVEMENT
================================================================================

SELF-REFLECTION LOOP:
━━━━━━━━━━━━━━━━━━━━━
1. Generate response
2. Evaluate response
3. If score < threshold → reflect and regenerate
4. Repeat until satisfactory

"Retry on low score, self-improving RAG"
"""
print(SELF_REFLECTION)

print(">>> Self-Reflection Example")
print("-" * 40)


class SelfReflectingAgent:
    """Agent that reflects and improves its responses."""
    
    def __init__(self, max_iterations: int = 3, threshold: float = 4.0):
        self.max_iterations = max_iterations
        self.threshold = threshold
        self.history = []
    
    def _generate(self, query: str, feedback: Optional[str] = None) -> str:
        """Generate response (mock)."""
        # In production: Call LLM
        iteration = len(self.history) + 1
        return f"[Response v{iteration}] Answer to: {query}"
    
    def _evaluate(self, query: str, response: str) -> float:
        """Evaluate response (mock)."""
        # In production: Use LLM judge
        # Mock: Score improves with each iteration
        return 3.0 + len(self.history) * 0.5
    
    def _reflect(self, query: str, response: str, score: float) -> str:
        """Generate reflection/feedback (mock)."""
        # In production: Ask LLM to identify weaknesses
        return f"Score was {score}. Should add more detail and examples."
    
    def run(self, query: str) -> Dict:
        """Run self-reflection loop."""
        self.history = []
        
        for i in range(self.max_iterations):
            print(f"  Iteration {i + 1}/{self.max_iterations}")
            
            # Generate
            feedback = self.history[-1]["feedback"] if self.history else None
            response = self._generate(query, feedback)
            
            # Evaluate
            score = self._evaluate(query, response)
            
            # Store
            self.history.append({
                "response": response,
                "score": score,
                "feedback": None
            })
            
            print(f"    Score: {score}/5")
            
            # Check if good enough
            if score >= self.threshold:
                print("    ✓ Meets threshold!")
                break
            
            # Reflect for next iteration
            feedback = self._reflect(query, response, score)
            self.history[-1]["feedback"] = feedback
            print(f"    Reflecting: {feedback[:50]}...")
        
        return {
            "final_response": self.history[-1]["response"],
            "final_score": self.history[-1]["score"],
            "iterations": len(self.history)
        }


agent = SelfReflectingAgent(max_iterations=3, threshold=4.0)
result = agent.run("Explain RAG in detail")

print(f"\nFinal score: {result['final_score']}")
print(f"Iterations needed: {result['iterations']}")


# =============================================================================
# SECTION 5: HUMAN IN THE LOOP (HITL)
# =============================================================================

HITL = """
================================================================================
SECTION 5: HUMAN IN THE LOOP (HITL)
================================================================================

From Phase 7: "Very important for enterprise AI"

PATTERNS:
━━━━━━━━━
1. APPROVAL: Human approves before action
2. INTERRUPT: Pause for human input
3. EDIT: Human can modify output
4. REVIEW: Human validates before sending

IMPLEMENTATION:
- Manual approval nodes
- State checkpointing
- Interrupt and resume
- Editable outputs

USE CASES:
- High-stakes decisions
- Sensitive operations
- Quality control
- Learning from human feedback
"""
print(HITL)

print(">>> HITL Example")
print("-" * 40)


class ApprovalStatus(Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    EDITED = "edited"


@dataclass
class HumanReviewTask:
    """Task awaiting human review."""
    id: str
    content: str
    proposed_action: str
    status: ApprovalStatus = ApprovalStatus.PENDING
    human_feedback: Optional[str] = None
    edited_content: Optional[str] = None


class HITLWorkflow:
    """Workflow with human-in-the-loop checkpoints."""
    
    def __init__(self):
        self.pending_reviews: Dict[str, HumanReviewTask] = {}
        self.state_checkpoints: Dict[str, Dict] = {}
    
    def request_approval(self, task_id: str, content: str, 
                         action: str) -> HumanReviewTask:
        """Create approval request."""
        task = HumanReviewTask(
            id=task_id,
            content=content,
            proposed_action=action
        )
        self.pending_reviews[task_id] = task
        print(f"  [HITL] Approval requested for: {task_id}")
        return task
    
    def get_pending_reviews(self) -> List[HumanReviewTask]:
        """Get all pending reviews."""
        return [
            t for t in self.pending_reviews.values() 
            if t.status == ApprovalStatus.PENDING
        ]
    
    def submit_review(self, task_id: str, approved: bool, 
                      feedback: Optional[str] = None,
                      edited_content: Optional[str] = None) -> bool:
        """Submit human review."""
        if task_id not in self.pending_reviews:
            return False
        
        task = self.pending_reviews[task_id]
        
        if edited_content:
            task.status = ApprovalStatus.EDITED
            task.edited_content = edited_content
        elif approved:
            task.status = ApprovalStatus.APPROVED
        else:
            task.status = ApprovalStatus.REJECTED
        
        task.human_feedback = feedback
        print(f"  [HITL] Review submitted: {task.status.value}")
        return True
    
    def checkpoint_state(self, checkpoint_id: str, state: Dict):
        """Save state for potential resume."""
        self.state_checkpoints[checkpoint_id] = {
            "state": state.copy(),
            "timestamp": time.time()
        }
        print(f"  [HITL] State checkpointed: {checkpoint_id}")
    
    def resume_from_checkpoint(self, checkpoint_id: str) -> Optional[Dict]:
        """Resume from a checkpoint."""
        if checkpoint_id in self.state_checkpoints:
            return self.state_checkpoints[checkpoint_id]["state"]
        return None


# Demo HITL workflow
workflow = HITLWorkflow()

# Step 1: Agent generates response
response = "I recommend canceling the customer's subscription."
action = "send_email_to_customer"

# Step 2: Request approval
task = workflow.request_approval(
    "task_001", 
    response, 
    action
)

# Step 3: Checkpoint state
workflow.checkpoint_state("before_approval", {"response": response})

# Step 4: Human reviews (simulated)
print("\n[Simulating human review...]")
workflow.submit_review(
    "task_001", 
    approved=True,
    feedback="Looks good, proceed"
)

# Step 5: Check result
print(f"\nTask status: {task.status.value}")
print(f"Feedback: {task.human_feedback}")


# =============================================================================
# SECTION 6: CONFIDENCE-BASED ESCALATION
# =============================================================================

ESCALATION = """
================================================================================
SECTION 6: CONFIDENCE-BASED ESCALATION
================================================================================

Route to human based on confidence/risk level.

LOW CONFIDENCE → Human review
HIGH RISK → Human approval
UNCERTAIN → Ask for clarification

IMPLEMENTATION:
- Confidence scoring
- Risk assessment
- Automatic escalation rules
"""
print(ESCALATION)

print(">>> Confidence-Based Escalation Example")
print("-" * 40)


class ConfidenceEscalator:
    """Escalate to human based on confidence."""
    
    def __init__(self, confidence_threshold: float = 0.7,
                 risk_threshold: float = 0.5):
        self.confidence_threshold = confidence_threshold
        self.risk_threshold = risk_threshold
    
    def assess(self, response: str, confidence: float, 
               risk_level: float) -> Dict:
        """Assess if escalation needed."""
        
        needs_review = False
        reason = None
        
        if confidence < self.confidence_threshold:
            needs_review = True
            reason = f"Low confidence: {confidence:.2f}"
        elif risk_level > self.risk_threshold:
            needs_review = True
            reason = f"High risk: {risk_level:.2f}"
        
        return {
            "needs_human_review": needs_review,
            "reason": reason,
            "confidence": confidence,
            "risk_level": risk_level,
            "auto_proceed": not needs_review
        }


escalator = ConfidenceEscalator()

# Test cases
cases = [
    ("Simple greeting", 0.95, 0.1),
    ("Account deletion request", 0.8, 0.9),
    ("Uncertain medical question", 0.4, 0.6)
]

for response, conf, risk in cases:
    result = escalator.assess(response, conf, risk)
    print(f"\n{response}:")
    print(f"  Confidence: {conf}, Risk: {risk}")
    print(f"  Needs review: {result['needs_human_review']}")
    if result['reason']:
        print(f"  Reason: {result['reason']}")


# =============================================================================
# INTERVIEW QUESTIONS
# =============================================================================

INTERVIEW_QA = """
================================================================================
EVALUATION & HITL INTERVIEW QUESTIONS
================================================================================

Q1: How do you evaluate LLM outputs?
A: Use LLM-as-judge with criteria like relevance, accuracy, helpfulness.
   Score on scale (1-5) or binary (pass/fail). Use rubric for consistency.

Q2: What are hallucination types and how to detect?
A: Types: Factual errors, fabrication, contradiction, irrelevance.
   Detect: Faithfulness check against context, consistency across generations,
   fact verification against sources.

Q3: How do you evaluate RAG systems?
A: Retrieval: Precision@K, Recall@K, MRR (Mean Reciprocal Rank)
   Generation: Faithfulness, relevancy, groundedness
   End-to-end: Answer correctness, RAGAS framework

Q4: What is the self-reflection pattern?
A: Generate → Evaluate → If low score, reflect and regenerate.
   Loop until threshold met or max iterations. Improves quality iteratively.

Q5: When should you use Human-in-the-Loop?
A: High-stakes decisions (financial, medical)
   Sensitive operations (delete, send)
   Quality control requirements
   Learning from human feedback (RLHF)

Q6: How do you implement HITL in LangGraph?
A: Use interrupt_before/interrupt_after on nodes.
   Checkpoint state before human input.
   Resume after human provides feedback.

Q7: What is confidence-based escalation?
A: Route to human when model confidence is low or risk is high.
   Set thresholds, assess each response, escalate automatically.

Q8: How do you handle rejected responses in HITL?
A: Log rejection reason, regenerate with feedback, checkpoint for analysis,
   potentially retrain or improve prompts based on patterns.

Q9: What is comparative evaluation (A/B)?
A: Compare two outputs side-by-side. LLM or human picks better one.
   Useful for prompt optimization, model selection.

Q10: How do you build a self-improving RAG?
A: 1. Evaluate retrieval quality (grade documents)
   2. Re-retrieve if poor quality
   3. Evaluate response faithfulness
   4. Regenerate if hallucination detected
   5. Log and learn from failures
"""
print(INTERVIEW_QA)


# =============================================================================
# SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("✅ EVALUATION & HITL COMPLETE!")
print("=" * 70)
print("""
COVERED FROM ROADMAP:
✓ Phase 6 - Evaluator & Optimizer
  ✓ LLM as judge
  ✓ Grading outputs (binary, scale, rubric)
  ✓ Confidence scoring
  ✓ Self-reflection loop
  ✓ Hallucination detection
  ✓ Retrieval grading
  ✓ Response grading
  
✓ Phase 7 - Human in the Loop (HITL)
  ✓ Manual approval nodes
  ✓ Interrupt and resume
  ✓ State checkpointing
  ✓ Editable outputs
  ✓ Confidence-based escalation
""")
