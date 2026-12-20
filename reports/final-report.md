# Final Project Report

## Student Information

Student: Aida Turkestanova

Course: CSS-4007 Artificial Intelligence

Project: AlmaTrip AI — Travel Planning Assistant

Target Level: A

## 1. Fork URL and Final Commit Hash

Repository:
https://github.com/turkestanova2006/css4007-ai-agents-final

Tested source commit: [insert actual commit hash]

## 2. Demonstrated Level and Functionality

AlmaTrip AI is an intelligent travel planning assistant
designed to help users explore Almaty.

The system recommends attractions, calculates travel
distances, estimates activity costs and creates routes
within a specified budget.

The project targets Level A through AI tool calling,
multi-turn interaction, memory, guardrails,
automatic replanning and human approval.

## 3. Setup and Execution

Install the project requirements:

python -m pip install -r requirements.txt

Run the project tests:

python -m pytest tests -v

The project can be demonstrated using the Python agent
and Jupyter Notebook.

## 4. Architecture and Decisions

The project uses a JSON dataset containing
20 attractions in Almaty.

Each attraction includes its name, category,
estimated cost and geographical coordinates.

The system contains five registered tools:

1. find_attractions
2. plan_route
3. calculate_trip_cost
4. check_budget
5. replan_budget

The language model selects the appropriate tools.
Python performs deterministic calculations using
the JSON dataset.

## 5. Evaluation Results and Limitations

| Metric | Result |
|---|---|
| Attractions | 20 |
| AI tools | 5 |
| Passed tests | 36/36 |
| Test success rate | 100% |
| Test execution time | 5.07 seconds |
| Budget scenarios evaluated | 5 |
| Verified budget | 2000 KZT |
| Verified cost | 2000 KZT |
| Route distance | 14.173 km |

Three deprecation warnings appeared during testing,
but all 36 tests passed.

Evaluation evidence is stored in:

outputs/week17_evaluation.json

## 6. Tool Selection Evidence

During the multi-turn evaluation, the user first
requested three nature attractions in Almaty
with a budget of 15000 KZT.

The user then reduced the budget to 2000 KZT.

The agent successfully called the replan_budget tool
with the destination, interests, count and budget.

The resulting route included:

Botanical Garden → First President Park →
Sairan Lake → Botanical Garden

The total verified activity cost was 2000 KZT.

The optimized distance was 14.173 km.

The tool execution finished without failures.

## 7. State, Multi-step Trace and Guardrails

The conversation context allowed the agent to keep
the destination, number of attractions and interests
when the user changed the budget.

The project includes memory, reliability controls,
guardrails and human approval components.

During evaluation, the model incorrectly assigned
individual attraction prices in its textual answer.

However, the deterministic tool returned the correct
total cost.

The final plan was verified directly using the
JSON dataset. All cost and budget checks passed.

## 8. Website Interface

AlmaTrip provides a multilingual HTML interface
in Kazakh, Russian and English.

The website includes attraction recommendations,
budget planning, maps, favorites and an AI chat interface.

The HTML interface is a separate prototype.
The main Python agent was evaluated independently.

## 9. Research Paper and Presentation

Title:
ToolTurns: Benchmarking LLM Agents in Multi-Turn Dialogue

Authors:
Milad Gholami, Brendan King and Jeffrey Flanigan

Publication date: November 11, 2026

Source:
https://arxiv.org/abs/2611.14925

The paper investigates how AI agents use tools and
maintain context during multi-turn conversations.

This research is directly connected to the automatic
replanning and multi-turn evaluation in AlmaTrip AI.

## 10. AI Assistance Disclosure

ChatGPT was used to assist with coding,
troubleshooting, documentation and evaluation design.

The project was executed and tested locally.

## 11. Conclusion

AlmaTrip AI combines language models, structured
JSON data, deterministic Python tools and
budget-based route optimization.

The project demonstrates the importance of
testing, reliability and verification when
developing practical AI agents.
