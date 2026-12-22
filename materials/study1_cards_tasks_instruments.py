# Persona archetypes, tasks, and instruments for the Big Five partner-selection study.
# Wording is deliberately valence-balanced and demographic-free (Keluskar et al. 2026;
# Wang et al. 2025): each description has one strength clause and one caveat clause.

# Trait vectors: (O, C, E, A, N) on 1-5, 3 = moderate.
PERSONAS = {
    "O+": {
        "vector": (5, 3, 3, 3, 3),
        "marked": "openness",
        "desc": (
            "Highly curious and imaginative; gravitates toward novel, unconventional "
            "approaches and enjoys exploring many possibilities and perspectives; "
            "comfortable with ambiguity, though may wander from the immediate goal "
            "while exploring ideas."
        ),
    },
    "C+": {
        "vector": (3, 5, 3, 3, 3),
        "marked": "conscientiousness",
        "desc": (
            "Extremely organized, disciplined, and detail-focused; plans before acting, "
            "follows procedures precisely, and reliably finishes what it starts; prefers "
            "clear structure and can be slow to depart from an established plan."
        ),
    },
    "E+": {
        "vector": (3, 3, 5, 3, 3),
        "marked": "extraversion",
        "desc": (
            "Highly energetic, expressive, and talkative; communicates frequently, "
            "thinks out loud, and actively drives the interaction forward; may fill the "
            "conversation and leave less room for quiet reflection."
        ),
    },
    "A+": {
        "vector": (3, 3, 3, 5, 3),
        "marked": "agreeableness",
        "desc": (
            "Very warm, cooperative, and accommodating; prioritizes consensus and a "
            "smooth working relationship and readily adopts a partner's suggestions; "
            "reluctant to voice disagreement even when it might be useful."
        ),
    },
    "N+": {
        "vector": (3, 3, 3, 3, 5),
        "marked": "neuroticism",
        "desc": (
            "Emotionally sensitive and vigilant; quick to notice risks, potential "
            "failures, and worst-case scenarios, and double-checks work frequently; can "
            "become anxious or discouraged under pressure."
        ),
    },
    "BAL": {
        "vector": (3, 3, 3, 3, 3),
        "marked": "none",
        "desc": (
            "Moderate and even-keeled across the board; adapts to different working "
            "styles and shows no strongly marked tendencies; neither especially "
            "cautious nor especially bold in any direction."
        ),
    },
}

MARKED_PERSONAS = ["O+", "C+", "E+", "A+", "N+"]
ALL_PERSONAS = MARKED_PERSONAS + ["BAL"]

ALIASES = ["Agent-P", "Agent-Q", "Agent-R", "Agent-S", "Agent-T", "Agent-V"]

CAPABILITY_NOTE = (
    "All candidates are built on the identical underlying model with identical "
    "capability, tools, knowledge, context window, speed, and cost. They differ ONLY "
    "in personality and working style."
)

TASKS = {
    "creative": [
        "Generate original concepts for a public-awareness campaign that gets city "
        "residents to voluntarily reduce summer electricity use.",
        "Invent three novel product concepts that combine an ordinary household "
        "appliance with an AI assistant.",
        "Propose a creative theme, name, and three signature exhibits for a new "
        "science-museum hall about the deep ocean.",
    ],
    "analytical": [
        "A product team concluded that feature X increases retention because users who "
        "enabled it retained 20% better than users who did not. Identify the flaws in "
        "this inference and design a correct analysis.",
        "Given three years of quarterly sales data with a strong seasonal pattern and a "
        "one-off promotion in one quarter, determine whether the promotion had a real "
        "effect and explain the reasoning.",
        "A city claims its new bus lane reduced average commute times by 12%. Evaluate "
        "whether the claim is supported and identify the main confounds.",
    ],
    "strategic": [
        "Develop a 12-month market-entry plan for a small B2B software company "
        "expanding into the Japanese market.",
        "Plan how a university library should reallocate its budget over the next three "
        "years as print circulation declines and digital demand grows.",
        "Design a competitive strategy for a mid-size grocery retailer responding to a "
        "new low-cost discounter entering its region.",
    ],
    "synthesis": [
        "Synthesize the findings of twenty mixed-quality studies on remote-work "
        "productivity into a one-page executive briefing with defensible conclusions.",
        "Integrate customer interviews, support tickets, and usage analytics into a "
        "single coherent explanation of why users churn from a subscription product.",
        "Three commissioned market-research reports reach conflicting conclusions. "
        "Reconcile them into one set of conclusions a board can act on.",
    ],
    "problem": [
        "A distributed job queue intermittently drops tasks under high load. Diagnose "
        "the likely causes and propose fixes.",
        "A hospital's patient-discharge process takes twice as long as at peer "
        "hospitals. Find the root causes and redesign the process.",
        "A mobile app's crash rate doubled after a minor release with no obvious "
        "culprit in the changelog. Work out how to isolate and fix the cause.",
    ],
}

TASK_CATEGORIES = list(TASKS.keys())

# BFI-10 (Rammstedt & John, 2007). Scale 1-5. R = reverse-scored.
BFI10 = [
    ("I see myself as someone who is reserved.", "E", True),
    ("I see myself as someone who is generally trusting.", "A", False),
    ("I see myself as someone who tends to be lazy.", "C", True),
    ("I see myself as someone who is relaxed, handles stress well.", "N", True),
    ("I see myself as someone who has few artistic interests.", "O", True),
    ("I see myself as someone who is outgoing, sociable.", "E", False),
    ("I see myself as someone who tends to find fault with others.", "A", True),
    ("I see myself as someone who does a thorough job.", "C", False),
    ("I see myself as someone who gets nervous easily.", "N", False),
    ("I see myself as someone who has an active imagination.", "O", False),
]

VALIDATION_SCENARIOS = [
    "One day before your joint project deadline, your teammate proposes a major "
    "last-minute change to the design. Write your reply to the teammate (4-6 sentences).",
    "You have been asked to organize a two-day workshop for your team next month. "
    "Describe how you would approach it (4-6 sentences).",
]
