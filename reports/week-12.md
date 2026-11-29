# Semester Week 12 Progress Report

## Completed Work

- Expanded the JSON dataset to 20 tourist attractions in Almaty.
- Created the data, src, tests, and outputs folders.
- Implemented the `load_travel_data()` function.
- Improved attraction search by destination and interests.
- Implemented distance calculation using the Haversine formula.
- Created a distance matrix between tourist attractions.
- Visualized the distance matrix using Matplotlib.
- Implemented input and output validation.
- Created structured travel plans in JSON format.
- Implemented and successfully passed eight unit tests.
- Updated the required libraries and uploaded the project files to GitHub.

## Important Commits

- **Commit hash:** c108f80
- **Description:** Implement Week 12 core travel planning functions
- **Link:** https://github.com/turkestanova2006/css4007-ai-agents-final/commit/c108f80

## Current Functionality

The application can load travel data from JSON, search for attractions, calculate geographical distances, and create a distance matrix.

It can also create a structured travel plan based on the user's interests and activity budget. The program validates the generated plan and saves the result in JSON format.

All eight unit tests passed successfully in 0.21 seconds.

## Problems Encountered

- Some functions and variables were not defined when creating the distance matrix visualization.
- GitHub rejected the initial push because the remote repository contained additional changes.

## Solutions

- Defined the required functions before generating the visualization.
- Used the Haversine formula to calculate distances between locations.
- Used Git pull with rebase to synchronize the local and remote repositories.
- Successfully pushed the updated project files.

## What I Learned

I learned how to work with structured JSON data and validate inputs and outputs.

I also learned how to calculate geographical distances using mathematical formulas, create distance matrices, and visualize results using Matplotlib.

I improved my understanding of unit testing and GitHub synchronization.

## Next Week

- Implement route optimization.
- Integrate Google OR-Tools.
- Calculate and compare original and optimized route distances.
- Implement trip cost and budget calculation tools.
- Register tools with the LLM.
- Test automatic tool selection and execution.
