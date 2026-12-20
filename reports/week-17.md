# Week 17 — Final Evaluation and Submission

## Completed Work

This week, I completed the final evaluation of my
AlmaTrip AI travel planning assistant.

I tested the project with different budgets, evaluated
multi-turn conversations, verified route calculations,
and saved the results in JSON format.

## Important Commits

The final implementation includes the evaluation,
travel planning interface and project documentation.

## Current Functionality

The system supports:
- Attraction search
- Route optimization
- Trip cost calculation
- Budget checking
- Automatic replanning
- AI tool calling
- Conversation context
- Guardrails and human approval
- Multilingual travel planning interface

## Evaluation Results

| Metric | Result |
|---|---|
| Dataset format | JSON |
| Attractions | 20 |
| Registered tools | 5 |
| Passed tests | 36/36 |
| Test success rate | 100% |
| Test execution time | 5.07 seconds |
| Verified budget | 2000 KZT |
| Verified activity cost | 2000 KZT |
| Verified route distance | 14.173 km |

## Problems Encountered

The AI model returned the correct total cost but
incorrectly assigned individual prices to two attractions.

## Solutions

I verified the attraction prices directly from the
JSON dataset using deterministic Python functions.

The verified plan included:

- Botanical Garden: 2000 KZT
- First President Park: 0 KZT
- Sairan Lake: 0 KZT

The total cost was 2000 KZT, which was within the budget.

## What I Learned

I learned that an AI agent should not rely only on
language model responses. Deterministic verification,
tool execution logs and testing are important for
building reliable AI systems.

## Next Week

Final project submission and defense.
