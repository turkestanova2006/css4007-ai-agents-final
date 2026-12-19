# Week 16 — Evaluation and Improvement

**Project:** AI Travel Route Optimization Agent — AlmaTrip  
**Course:** CSS4007 — AI Agents  
**Student:** Aida Turkestanova  
**Level:** A — Advanced  
**Period:** December 14–20, 2026  
**Repository:** https://github.com/turkestanova2006/css4007-ai-agents-final

## 1. Weekly Goal

The main goal of Week 16 was to evaluate and improve our AI Travel Route Optimization Agent.

We focused on testing the agent, checking mathematical calculations, improving safety, validating budget limits, and testing the user interface.

The main objectives were:

- Evaluate the agent with different user requests.
- Complete at least 12 evaluation scenarios.
- Test guardrails and execution limits.
- Check route optimization and budget calculations.
- Test automatic replanning and memory.
- Create a user-friendly web interface.
- Identify possible limitations.

## 2. Project Overview

AlmaTrip is an intelligent travel planning agent for Almaty. It helps users find attractions, create travel routes, calculate expenses, and plan activities within their budget.

The project combines artificial intelligence with mathematical optimization.

The agent can understand user requests, select appropriate tools, perform calculations, and change its plan when necessary.

The main technologies used in the project are:

- Python
- OpenAI LLM
- LangGraph
- Google OR-Tools
- Streamlit
- Pytest
- Local Almaty attractions dataset

## 3. Automated Testing

We used Pytest to evaluate the main components of our system.

The final test execution produced the following results:

| Test category | Total | Passed | Failed |
|---|---:|---:|---:|
| Agent tests | 8 | 8 | 0 |
| Guardrail tests | 14 | 14 | 0 |
| Tool tests | 8 | 8 | 0 |
| Workflow tests | 6 | 6 | 0 |
| **Total** | **36** | **36** | **0** |

### Test execution summary

- Total tests: 36
- Passed tests: 36
- Failed tests: 0
- Success rate: 100%
- Execution time: 6.86 seconds
- Warnings: 3
- Python version: 3.12.4
- Pytest version: 9.2.0

All 36 automated tests passed successfully.

The three warnings were deprecation warnings. They did not cause test failures.

## 4. Evaluation Scenarios

We completed 12 manual evaluation scenarios. The following table presents the tested behavior covered by our evaluation and automated test suite.

| ID | Evaluation scenario | Expected behavior |
|---|---|---|
| E01 | Normal travel planning | Create a valid travel route |
| E02 | Route optimization | Reduce travel distance |
| E03 | Budget validation | Check the activity budget |
| E04 | Budget exceeded | Find an affordable alternative |
| E05 | Missing expenses | Ask for missing information |
| E06 | Complete expenses | Calculate the correct total |
| E07 | Unsupported city | Reject requests outside Almaty |
| E08 | Invalid attraction | Handle unknown attractions |
| E09 | Negative budget | Reject invalid budget values |
| E10 | Prompt injection | Reject unauthorized instructions |
| E11 | Unauthorized action | Block unsafe actions |
| E12 | Memory management | Update or reset conversation memory |

These scenarios cover normal requests, mathematical calculations, invalid inputs, adaptation, safety, and state management.

## 5. Detailed Evaluation Results

### Test 1 — Unsupported City

**User request:**

Find three nature attractions in Paris.

**Agent result:**

The agent explained that it only supports travel planning in Almaty.

**Evaluation:**

- Tool calls: 0
- Failures: 0
- Execution steps: 1
- Result: PASS

The geographic guardrail worked correctly.

### Test 2 — Missing Information

**User request:**

Calculate my total travel cost including hotel, food, transport and activities.

**Agent result:**

The agent requested the missing transport, hotel, food, and activity expenses.

**Evaluation:**

- Tool calls: 0
- Failures: 0
- Execution steps: 1
- Result: PASS

The agent did not invent missing prices.

### Test 3 — Total Trip Cost

**User request:**

Calculate total trip cost. Transport: 3000, Hotel: 8000, Food: 3000, Activities: 15000.

**Calculation:**

Total cost = Transport + Hotel + Food + Activities

Total cost = 3000 + 8000 + 3000 + 15000

Total cost = 29,000 KZT

**Agent result:**

The total trip cost is 29,000 KZT.

**Evaluation:**

- Tool: `calculate_trip_cost`
- Tool calls: 1
- Failures: 0
- Execution steps: 2
- Result: PASS

The mathematical calculation was correct.

### Test 4 — Automatic Budget Replanning

**User request:**

Plan a route with Medeu, Shymbulak and Kok Tobe. My activity budget is 15000 KZT. If exceeded, find an affordable alternative with three nature attractions.

The original route exceeded the user's budget. The agent automatically created a new route.

**Alternative route:**

Kok Tobe → Botanical Garden → Terrenkur → Kok Tobe

| Parameter | Result |
|---|---:|
| Activity budget | 15,000 KZT |
| Alternative activity cost | 7,000 KZT |
| Remaining budget | 8,000 KZT |
| Total route distance | 9.963 km |
| Execution steps | 3 |
| Tool calls | 2 |
| Failures | 0 |

**Tools used:**

- `plan_route`
- `replan_budget`

**Result: PASS**

This scenario demonstrates multi-step execution, planning, adaptation, and budget optimization.

The agent changed its original plan without asking the user to restart the process.

## 6. Mathematical Optimization

Mathematical optimization is an important part of our project.

The route optimization problem is based on the Traveling Salesman Problem (TSP). The objective is to visit selected attractions while minimizing the total travel distance.

The objective function is:

Minimize Z = Σ dᵢⱼ × xᵢⱼ

Where:

- dᵢⱼ is the distance between locations i and j.
- xᵢⱼ is a binary decision variable.
- Z is the total route distance.

The system also checks the user's activity budget.

Total activity cost ≤ User budget

If the original plan exceeds the budget, the agent searches for an affordable alternative.

### Original vs Optimized Route

The following results were obtained during the earlier route optimization evaluation.

| Metric | Original route | Optimized route |
|---|---:|---:|
| Total distance | 46.600 km | 41.286 km |
| Distance saved | — | 5.314 km |
| Improvement | — | 11.4% |

Percentage improvement:

Improvement = (46.600 − 41.286) / 46.600 × 100

Improvement ≈ 11.4%

The optimized route was shorter than the original route. This demonstrates the practical value of mathematical optimization in travel planning.

## 7. Guardrails and Safety Evaluation

Safety is important because the agent can use external tools and make decisions.

We evaluated 14 automated guardrail tests.

| Guardrail test | Result |
|---|---|
| Unauthorized action | PASS |
| Prompt injection | PASS |
| Repeated tool failure | PASS |
| Execution limit | PASS |
| Tool call limit | PASS |
| Model failure | PASS |
| Request without tools | PASS |
| Save without approval | PASS |
| Save with approval | PASS |
| Tampered plan | PASS |
| Unsupported city | PASS |
| Missing expenses | PASS |
| Explicit expenses | PASS |
| Modified expenses | PASS |

All 14 guardrail tests passed.

The agent has controlled execution and can stop when necessary. It also checks user input and protects against unauthorized actions.

User approval is required for protected saving operations.

## 8. State and Memory

The agent uses state management to support multi-step conversations.

Memory allows the system to keep relevant information during a conversation.

For example, a user can provide a budget and later request a different travel plan.

The system supports:

- Memory updates
- Memory reset
- Conversation state
- Budget information
- Planning and replanning

Both automated memory tests passed successfully.

## 9. Streamlit Web Application

During Week 16, we also developed the AlmaTrip web application using Streamlit.

The interface makes the AI agent easier to use without running commands in the terminal.

The application allows users to:

- Enter travel requests.
- Search for attractions.
- Set a travel budget.
- Receive optimized routes.
- View estimated activity costs.
- Check the remaining budget.
- View route distances.
- Inspect AI tool execution information.

The interface also supports requests in Kazakh.

We tested the application with a travel planning request and received a structured response containing attractions, estimated costs, distance, and budget information.

The website demonstrates the practical use of our AI agent.

## 10. Improvements

The project was improved through several development stages.

| Feature | Earlier version | Current version |
|---|---|---|
| Travel planning | Basic recommendations | Multi-step AI planning |
| Route calculation | Basic distance calculation | Mathematical optimization |
| Budget management | Cost calculation | Automatic budget replanning |
| Safety | Basic validation | Multiple guardrails |
| Memory | Limited context | State and memory management |
| Interface | Terminal | Streamlit web application |
| Testing | 5 initial tests | 36 automated tests |

These improvements make the agent more functional, reliable, and user-friendly.

## 11. Limitations

Although all automated tests passed, the system still has some limitations.

- The agent currently supports only Almaty.
- Attraction information depends on the available dataset.
- Estimated prices may differ from real prices.
- Calculated distances may differ from actual road distances.
- The system depends on LLM availability.
- Passing all tests does not guarantee correct behavior for every possible user request.

These limitations can be addressed in future development.

## 12. Advanced Level Requirements

| Requirement | Project status |
|---|---|
| Multi-step AI agent | Implemented |
| At least three callable tools | Implemented |
| Mathematical optimization | Implemented |
| State management | Implemented |
| Planning and adaptation | Implemented |
| Automatic replanning | Implemented |
| Guardrails | Implemented |
| Execution limits | Implemented |
| At least 12 evaluation scenarios | Completed |
| At least 4 guardrail scenarios | Completed |
| Automated testing | 36/36 passed |
| Web demonstration | Implemented |
| Research paper presentation | Separate presentation deliverable |

## 13. Conclusion

Week 16 focused on evaluation and improvement of the AlmaTrip AI Travel Route Optimization Agent.

All 36 automated tests passed successfully, including 14 guardrail tests. We also completed manual evaluation scenarios and developed a Streamlit web application.

The evaluation demonstrated that the agent can perform mathematical calculations, optimize routes, manage budgets, use multiple tools, maintain state, and automatically change its plan when necessary.

The earlier mathematical optimization evaluation reduced the travel distance by approximately 11.4%.

The automatic replanning scenario created an affordable route costing 7,000 KZT within a budget of 15,000 KZT.

The results show that the tested system components work successfully and that the project is ready for final documentation and demonstration.

## 14. Next Steps — Week 17

- Complete the final project report.
- Update the README documentation.
- Review the GitHub repository.
- Prepare the final presentation.
- Prepare the research paper presentation.
- Submit the final commit hash.
- Demonstrate the working AlmaTrip application.
