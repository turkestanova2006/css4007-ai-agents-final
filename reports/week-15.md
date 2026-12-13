# Semester Week 15 Progress Report

## Completed Work

- Implemented the `guardrails.py` module.
- Created a reliable agent execution workflow in `reliable_agent.py`.
- Added tool permission policies for five authorized tools.
- Improved input and tool argument validation.
- Implemented execution limits and safe stopping conditions.
- Added model and tool failure handling.
- Implemented human approval before saving travel plans.
- Added verification of saved JSON plans.
- Implemented execution state tracking and detailed logs.
- Created ten new guardrail tests.
- Successfully passed all 32 tests.
- Saved Week 15 evaluation results in JSON format.

## Important Commits

- **Commit hash:** 4283f66
- **Description:** Implement Week 15 reliability guardrails and human approval
- **Link:** https://github.com/turkestanova2006/css4007-ai-agents-final/commit/4283f66

## Current Functionality

The AI Travel Route Optimization Agent can select and execute five authorized tools. It validates tool arguments, blocks unauthorized actions, handles failures, and stops when execution limits are reached.

The application requires user approval before saving the final travel plan.

### Execution Limits

| Parameter | Limit |
|---|---:|
| Maximum execution steps | 8 |
| Maximum tool calls | 12 |
| Maximum tool failures | 2 |

### Test Results

| Indicator | Result |
|---|---:|
| Total tests | 32 |
| Passed tests | 32 |
| Failed tests | 0 |
| Success rate | 100% |
| Execution time | 5.70 seconds |

All four mandatory guardrail scenarios passed simulated tests: prompt injection, repeated tool failure, unauthorized actions, and execution limits.

### Automatic Replanning Result

The agent generated an alternative route:

Kok Tobe → Botanical Garden → Terrenkur → Kok Tobe

- Activity budget: 15,000 KZT
- Estimated activity cost: 7,000 KZT
- Remaining budget: 8,000 KZT
- Geographical route distance: 9.963 km

The plan was successfully saved and verified after user approval.

## Problems Encountered

- The agent needed stronger protection against unauthorized tool calls.
- Repeated failures could affect execution reliability.
- Travel plans needed validation before saving.
- During the live test, the model introduced expense estimates that were not provided by the user.

## Solutions

- Created a tool permission allowlist.
- Added input validation and execution limits.
- Implemented human approval and saved plan verification.
- Added automated tests for unsafe and invalid actions.
- Identified unsupported expense estimates as an area for further improvement.

## What I Learned

I learned how to improve AI agent reliability using guardrails, tool permissions, execution limits, and human approval.

I also learned how to simulate model failures and unauthorized actions using mock objects and automated tests.

I understood the importance of verifying agent results before reporting successful task completion.

## Next Week

- Improve the accuracy of AI-generated travel information.
- Develop an interactive Streamlit web application.
- Connect the web interface to the existing AI agent.
- Add route visualization and budget analytics.
- Evaluate the complete application.
- Update project documentation.
