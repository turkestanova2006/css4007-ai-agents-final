# Semester Week 13 Progress Report

## Completed Work

- Installed and integrated Google OR-Tools.
- Implemented mathematical route optimization using the Traveling Salesman Problem (TSP).
- Compared the original and optimized travel routes.
- Created route visualization and distance comparison graphs.
- Implemented trip cost calculation and budget validation.
- Created four LLM-callable tools:
  - `find_attractions()`
  - `plan_route()`
  - `calculate_trip_cost()`
  - `check_budget()`
- Implemented automatic tool selection using GPT-4o-mini.
- Created separate `agent.py` and `llm_client.py` modules.
- Implemented multi-step tool execution and JSON execution logs.
- Improved attraction search and agent instructions.
- Added eight new unit tests.
- Saved evaluation results in JSON format.
- Successfully passed all 16 unit tests.

## Important Commits

- **Commit hash:** 77f10f2
- **Description:** Implement Week 13 route optimization and AI tool calling
- **Link:** https://github.com/turkestanova2006/css4007-ai-agents-final/commit/77f10f2

## Current Functionality

The AI agent can automatically select and execute Python tools based on the user's request. It can search for attractions, optimize travel routes, calculate expenses, and check budget limits.

The mathematical optimization experiment produced the following results:

| Indicator | Result |
|---|---:|
| Number of attractions | 8 |
| Original route distance | 46.600 km |
| Optimized route distance | 41.286 km |
| Saved distance | 5.314 km |
| Improvement | 11.4% |
| Registered tools | 4 |
| Passed unit tests | 16/16 |

The agent also successfully detected a travel activity cost of 16,000 KZT with a user budget of 15,000 KZT and reported a shortage of 1,000 KZT.

Tool execution results are saved in JSON format.

## Problems Encountered

- Jupyter Notebook used an older version of the Python module after it was updated.
- The separate LLM client could not initially access the API key.
- The agent did not correctly recognize some category names, such as "Museums".
- The model sometimes recommended attractions outside the local dataset.

## Solutions

- Used `importlib.reload()` to reload updated Python modules.
- Configured the API key using environment variables.
- Added category aliases to improve attraction search.
- Improved the system instructions to restrict recommendations to available tool results.
- Tested the mathematical and budget functions using pytest.

## What I Learned

I learned how to use Google OR-Tools to solve a route optimization problem.

I also learned how to register Python functions as LLM tools and allow the model to select tools automatically.

I understood how mathematical calculations, JSON data, and LLM tool calling can work together in one AI agent.

I improved my skills in debugging, module management, and software testing.

## Next Week

- Improve the complete agent workflow.
- Add execution state and memory.
- Implement automatic budget-based replanning.
- Improve tool error handling.
- Add stopping conditions.
- Create a main application entry point.
- Improve the user interface and test the complete travel planning workflow.
