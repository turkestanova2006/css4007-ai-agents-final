# Semester Week 14 Progress Report

## Completed Work

- Implemented automatic budget-based route replanning.
- Used mathematical combinations and permutations to find affordable travel routes.
- Added the `replan_budget()` function as the fifth AI tool.
- Improved the agent's instructions for handling budget limitations.
- Created the `memory.py` module to manage user preferences and session state.
- Implemented travel plan updates when the user's budget changes.
- Created the `main.py` module for running the application outside Jupyter Notebook.
- Implemented conversation history and basic execution status tracking.
- Added six new functional tests.
- Successfully passed all 22 unit tests.
- Saved Week 14 evaluation results in JSON format.

## Important Commits

- **Commit hash:** b30bc45
- **Description:** Implement Week 14 agent workflow memory and automatic replanning
- **Link:** https://github.com/turkestanova2006/css4007-ai-agents-final/commit/b30bc45

## Current Functionality

The AI Travel Route Optimization Agent now has five registered tools. It can search for attractions, optimize routes, calculate travel costs, check budgets, and find alternative routes within the available activity budget.

The application can store user preferences and conversation history during a session. When the user changes the budget, the replanning function can calculate a new travel route.

The application also has a command-line interface.

| Indicator | Result |
|---|---:|
| Tourist attractions | 20 |
| Registered AI tools | 5 |
| Total unit tests | 22 |
| Passed tests | 22 |
| Failed tests | 0 |
| Test execution time | 4.29 seconds |
| Test success rate | 100% |

## Problems Encountered

- The original agent could detect an exceeded budget but did not automatically find an alternative route.
- The application needed to remember previous travel preferences.
- The route selection needed to consider both distance and budget.

## Solutions

- Implemented a budget-constrained route replanning function.
- Used combinations and permutations to evaluate possible routes.
- Created a separate memory module.
- Added session state and conversation history.
- Tested affordable routes, invalid budgets, unavailable solutions, and memory updates.

## What I Learned

I learned how to combine mathematical optimization with budget constraints.

I also learned how to extend an AI agent with additional tools, manage session memory, and create a command-line application.

I improved my understanding of multi-step workflows and automated testing.

## Next Week

- Improve agent reliability and error handling.
- Implement stronger tool permissions and validation.
- Add execution limits and safe stopping conditions.
- Implement user approval before saving travel plans.
- Add guardrail tests.
- Prepare the backend for a Streamlit web application.
