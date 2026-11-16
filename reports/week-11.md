# Week 11 Progress Report

## Completed Work

- Set up the Python environment in Jupyter Notebook.
- Installed OpenAI, pandas, NumPy, python-dotenv, and pytest.
- Created a CSV dataset with 8 tourist attractions in Almaty.
- Added attraction names, categories, estimated costs, and coordinates.
- Implemented `find_attractions()` to filter places by category.
- Connected the OpenAI API using the `gpt-4o-mini` model.
- Created `create_travel_plan()` to generate a travel plan using the LLM.
- Implemented `calculate_activity_cost()` to calculate estimated activity expenses.
- Added basic API error handling, timeout, and retries.
- Ran 5 tests successfully.
- Uploaded the Jupyter Notebook and CSV dataset to GitHub.

## Important Commits

- **Commit hash:** `725e926`
- **Description:** Add Week 11 travel planner implementation
- **Link:** https://github.com/turkestanova2006/css4007-ai-agents-final/commit/725e926

Files added:
- `Final AI.ipynb`
- `almaty_attractions.csv`

## Current Functionality

The program can read travel data from a CSV file and filter tourist attractions by category.

It can calculate estimated activity costs using Python.

The OpenAI API is connected and can generate a short travel plan based on the user's request.

For example, I tested a one-day trip in Almaty with a budget of 15,000 KZT. The model created a travel plan with an estimated activity cost of 13,000 KZT.

All 5 basic tests passed.

The mathematical route optimization and LangGraph agent workflow are not implemented yet.

## Problems Encountered

1. I needed to prepare sample travel data because I did not have a ready dataset.
2. I had to understand how to connect an LLM with Python functions.
3. My Jupyter Notebook was saved outside the GitHub repository folder, so Git could not find the file.

## Solutions

1. I created a small CSV dataset with 8 tourist attractions in Almaty.
2. I used the OpenAI Python library to connect the model and separated the calculations into Python functions.
3. I copied the Notebook into the correct repository folder and successfully committed and pushed the files to GitHub.

## What I Learned

I learned how to connect the OpenAI API to a Python project using Jupyter Notebook.

I learned how to create and read CSV files using pandas.

I also learned how to use Python functions for calculations instead of asking the LLM to calculate everything.

I learned how to write simple tests and upload my project files to GitHub using Git commands.

## Next Week

- Expand the dataset to 15–20 tourist attractions.
- Implement `load_travel_data()`.
- Add distance calculations using coordinates.
- Improve input validation.
- Add more tests.
- Prepare the main functions for future route optimization.
