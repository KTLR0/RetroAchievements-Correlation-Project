# Data Visualization Fall 2025 Final Project

## Introduction

The final project for the semester will simulate use of data management and visualization techniques we have covered so far in a professional setting. The goal of the project is to choose a dataset, extract original insights from it which pertain to a meaningful problem, visualize the results, and produce a professional report in a Jupyter notebook. You are required to select a dataset which pertains to a *problem* of interest to you. You are not required to solve the unsolved problem that you select, but you are required to extract insights from the problem which are completely original.

No starter code will be provided. The goal of the project is to independently produce an in-depth analysis which extracts and professionally reports on insights gained from a data set about a problem of significance to a field you are interested in. Here we specify the project deliverables, requirements, grading criteria, and policies on collaboration with humans and AI tools.

While you may not choose a problem that you are working on directly in another class, choosing a problem which pertains to your general field, research, academic, or professional interests is highly encouraged. If you are not sure what problem to pick, problem choices can be discussed in office hours.

## Deliverables

Three project deliverables shall be provided.

* **Project Abstract**: Write one paragraph in a README file specifying what problem you are going to be analyzing, where you can get data about that problem, what techniques you think you might be able to apply to it, and what insights you plan to attempt to extract from it. The project abstract is due the same day as the project itself, but it is highly recommended to review your topic idea with your instructor first.
* **Project Notebook**: This is the main artifact of the final project. It should be a professionally written report on your problem and the insights you gained from it, including any data management techniques you used to extract those insights and visualizations which display them.
* **Project Modules**: Rather than developing large chunks of code in your Jupyter notebook, you are required to implement complex functions in their own modules and call these modules from your notebook. There should be a minimal amount of code in your Jupyter notebook.

All deliverables shall be provided by **11:59 PM on 12/15**, submitted via GitHub.

## Requirements

The following project requirements on format, technical depth, insight, software, technical communication, and use of techniques from class shall be adhered to.

### Format

The project Notebook deliverable shall be written as a professional report in the following format. Each bullet should be a top level section in your notebook.

* **Introduction**: Write 1-2 paragraphs introducing the problem and dataset you are studying. Review the rest of the sections of the notebook. Explain what techniques you will be applying and why you are applying them. Employ a visual to show the problem or dataset you are studying at a glace.
* **Motivation**: Write a paragraph explaining why you are studying this problem and why the reader should care about the insights you gain from it. There are many problems to be solved in the world. Explain why yours matters!
* **Contribution**: Explain what the most novel aspects of your methods are. Write a paragraph describing your contribution to this problem. Ensure that you are making a contribution that has not been made before! (Why should we read your report if you are just making a contribution that has already been made?)
* **Methods**: Explain the methods you are using to study your problem or dataset. Include a subsection for each method you employed. Explain why you chose each method. Write at least a short paragraph for each method used.
* **Main Results**: Present the main results here. Be sure to employ at least three techniques from class (see the grading rubric). Include a subsection for each main result that include the visualizations of the result and a short paragraph explaining each.
* **Conclusion**: Summarize your findings and contributions in a paragraph here.

### Guidance on Novelty and Insight

There are novel problems and old problems. There are also novel methods of attacking problems and old methods of attacking them. This means there are four types of contributions. Three of them are novel.

1. We can attack an old problem with an old method. This does not constitute a novel contribution, but can be valuable if we explain the solution in a way that is better than others who have applied these methods have done before.
2. We can attack an old problem with a new method. This is a novel contribution. We can show why our contribution matters by explaining why we think our new methods will bring new insights into the old problem that many others have studied before.
3. We can attack a new problem with an old method. This is also a novel contribution. Sometimes an old method can solve new problems that have emerged since the method was originally developed. These discoveries are quite exciting since they show us how existing tools can solve emergent problems.
4. We can also attack new problems with new methods. This is where cutting edge research is performed. There is a wealth of novelty to be found in this region of the problem-solution space!

Project notebooks shall make at least one novel insight. Any type 2, 3, or 4 insight is a novel one.

In a professional setting, a novel contribution can be pragmatically thought of as one which someone would hire you on the job to perform. In an informal setting, a novel contribution is one that someone else equally knowledgeable about your field would be interested in discussing with you (and perhaps might even find interesting enough to pay for your meal or drink)!

## Grading Rubric

The project will be graded out of 100 points.

- Originality: 25%
- Software Hygiene & Basics: 40% 
- Data Management and Visualization Professionalism: 35% 

### Originality (25%)

The following criteria will be used to assess the originality of a project.

- `Choice of Problem and Dataset`
    - Project notebooks shall represent an analysis of a problem of interest to the student's field of choice and explain why it is of interest to this community. Notebooks lacking explanation of why a problem is of interest will lose **5 points**.
- `Original Steps to Visualize the Problem`
    - Project notebooks shall go beyond simply calling available functions from one or two popular libraries and shall instead take original steps to analyze the problem by combining tools from many libraries in unique ways. Notebooks which use < 2 tools to perform a straightforward analysis (e.g., simply generate some default plots) will lose **5 points**.
- `Original Insights Gained from the Visualizations`
    - Project notebooks shall extract at least one novel insight from the dataset chosen. Projects which do not extract a novel insight will lose **5 points**. See the section providing [guidance on novelty](#guidance-on-novelty-and-insight).
- `Original Code and Work`:
    - All code and writing must be the student's own work. See the policies on [collaboration](#policy-on-collaboration), [use of AI](#policy-on-use-of-ai), and the course policy on academic integrity. Any violations of these policies will result in a zero grade.

### Software Hygiene & Basics (40%)

- `Use of Modules`:
    - Keep code blocks to <20 lines. Any blocks greater than 20 lines of code will result in **5 points** deducted.
- `Ensure Your Code Runs`:
    - Your notebook should be completely executable after simply cloning and running `uv sync`. If not then **5 points** will be deducted.
- `High Quality Documentation`:
    - Functions shall have docstrings and code commented well (don't over comment obvious lines). Notebooks and modules without high quality documentation will lose **5 points**.
- `Formatted Code`:
    - Your notebook and submodule code must be consistently formatted. Using `ruff` is sufficient. Projects clearly unformatted will lose **2.5 points**.
- `Descriptive Variable and Function Names`:
    - Chosen sensible, descriptive, and not overly short or long names for variables and functions. Poor quality variable names will lose **2.5 points**.
- `Dead Code`:
    - Project notebooks shall contain no commented out or dead code. Notebooks with dead code with lose **2.5 points**.

These are some basics to adhere to:

- Proper Use of Functions and Lambdas (3 points)
- Proper Use of Conditional Statements, For Loops (3 points)
- Proper Use of Data Structures (3 points)
- Proper Use of NumPy (3 points)
- Proper Use of DataFrames (3 points)

### Data Management and Visualization Professionalism (35%)

#### Technical Communication

The following deductions will be applied for technical communication considerations.

* Notebooks shall adhere to the [project format](#format). Notebooks that do not will lose **5 points**.
* Notebooks shall use full sentences and paragraphs. Writing that is not in full sentences and paragraphs will lose **5 points**.
* Notebooks shall use a spell checker. Numerous spelling errors (> 5) will lose **2 points**.
* Notebooks shall be written in clear expository tone. Do not use an exploratory tone, e.g., do not write "here we try X, it didn't work, so instead let's try Y". Exploratory tone is encouraged in exploratory notes, but this project will produce a final deliverable! Exploratory tone will result in a **2 point** deduction.
* Do not forget to make the goal of each notebook section clear to the reader. Failure to narrate where the reader is in the notebook will result in a **1 point** deduction.

#### Visualization - Major Point Deductions

Improper use of statistical techniques/tools (e.g. using correlation incorrectly) will result in a loss of **5 points** each, up to a **maximum of 20 points** lost.

#### Visualization - Minor Point Deductions

Violation of any of the following requirements will result in a loss of 2 points each, up to **20 points lost maximum**.

* Plots shall not waste ink per Tufte's definition.
* Plots shall not tell lies per Tufte's definition.
* Plots shall be in the correct domain (e.g., time, frequency, etc.) for the data being used. The domain which maximizes the apparent signal to noise ratio in the plot is the correct domain.
* Plot labels shall not run into the axes.
* Plot labels shall not run into other labels.
* Bivariate data shall use the correct axes.
* Data shall employ the correct choice of plot type.
* Interactive plots shall be employed for data with too many dimensions to visualize.
* Multiple axes shall be employed if plotting data with different scales in the same plot.
* Dimensionality reduction shall be applied to visualize high dimensional data, but only when this preserves the structure of the data (e.g., classes are still separable in a machine learning problem).
* Plots of statistical data shall include uncertainty and error bounds where applicable.
* Plots shall show both joint and marginal distributions when available.
* Polynomial fitting with an appropriate number of coefficients shall be applied to smooth noisy data.
* The correct coordinate frame shall be used to display map data.

## Policy on Collaboration

Beyond the group setting, students are allowed to collaborate on the final project (e.g., to debug an error), however, all work in the deliverables must be your own and the following rules shall be adhered to.

* Do not use the same code as another student/group.
* Do not extract the same insights as another student/group.
* Do not collaborate with others outside the class (e.g., a student who took the course previously).
* Do not submit work that is not your own.

Any violations of these policies will result in a grade of **zero** for the final project. In a professional setting, it is important to extract insights from data that our competition cannot. Why hire a new developer or a new firm if they produce the same insights a current contract is producing? Originality is critical to maintaining a competitive edge and will be graded accordingly.

## Policy on use of AI

Using AI tools to help you write code is generally discouraged/disallowed in accordance with the course policies detailed on our syllabus; do not do violate any of the following rules.

* If you must use AI, do not provide code written by AI tools without adding significant original work to it. If you just learn to use AI to perform tasks, why hire you when the AI can do the work cheaper and without getting tired? Even with significant modification, you must cite the usage of AI.
* If you must use AI, it is not a reason to forgo understanding the solution it provided to you. You must fully understand the solution(s) provided so that you may make a determination as to whether or not the provided solution is correct and cohesive. Blindly using work that is not your own, even if cited, without understanding how it contributes to your analyses is not allowed.

Any violations of these policies will result in a grade of **zero** for the final project. In a professional setting, it is important to extract insights from data that AI cannot alone. Why hire a new developer or a new firm if they produce the same insights that the hiring body can produce with AI? AI can perform many tasks cheaper and faster than humans. Use this assignment to practice using AI as a tool to expand your own original insights rather than as a tool to replace yourself!
