## Anti-Patterns to Avoid

The following anti-patterns shall be avoided. Ask if you have a question about any of these. Unless specified elsewhere, each occurrence of these anti-patterns will result in a **2.5 point deduction** so please be careful!

### Visualization Anti-Patterns

* Do not show plots with no title.
* Do not show plots with no axis labels.
* Do not show plots where axis ticks and associated text run together.
* Do not show plots where the axes labels or titles are too small to see.
* Do not show plots with more labels or more x-ticks than anyone can reasonably see.
* Do not show plots which show multiple relationships with no legend.
* Do not show subplots that run into other plots.
* Do not show dates in non-date format (e.g., year 2000.5).
* Do not use grid lines unnecessarily.
* Do not show noisy data without extracting a smooth trend or determining that no trend exists!
* Do not show axes in unnatural units (please scale data so that there are only 3 numbers before the decimal place, e.g., 50 km rather than 5e4 m).
* Do not showing statistical data without showing uncertainty.
* Do not use one-dimensional scatter plots to convey a distribution over a single independent variable, rather than using histograms, violin plots or other appropriate means of showing statistical data.
* Do not plot too many subplots without expanding the width or height of the figure to accommodate them.
* Do not show a correlation matrix without investigating the correlations for realism and investigating variables that are not correlated for mutual information with other variables (e.g., do not simply use `sns.PairGrid` or `sns.heatmap` without doing any other work)!

### Typesetting Anti-Patterns

* Do not write mathematical symbols in informal notation, e.g., `e^(sin(x))` rather than $e^{\sin(x)}$.
* Do not include cells that produce errors in your finished notebook.
* Do not leave necessary warnings unsuppressed in your notebook.
* Do not leave unnatural notation from the code in the plot labels (e.g., do not show a Y axis labelled `my_dataframe_col_with_altitude` instead of taking the time to label the axis `Altitude (km)`).
* Do not reference a quantity without specifying its units unless working with purely mathematical objects.
* Use proper capitalization in plot labels and axes.

### Technical Communication Anti-Patterns

* Do not turn in notebooks with spelling mistakes (please use a spell checker).
* Do not turn in notebooks with incomplete sentences.
* Do not use an exploratory tone, e.g., do not write "here we try X, it didn't work, so instead let's try Y". Exploratory tone is encouraged in exploratory notes, but this project will produce a final deliverable!
* Do not forget to make the goal of each notebook section clear to the reader.

### Software Anti-Patterns

* Do not develop large blocks of code inside a notebook. Instead, make them available as reusable modules.
* Do not use paths specific to your local machine or personal development environment.
* Do not use for loops where NumPy can be used instead.
* Do not write overly lengthy lines (> 120 characters, or > 80 if you use `ruff`).
* Do not comment every line.
* Do not use single letter variable names.
* Do not leave commented out code in your notebook.

### Anti-Patterns Showing Lack of Originality

* Do not use the same exact code as another student/group (this **will result in a zero** - see collaboration policy and policy on academic integrity).
* Do not use code directly from an AI tool without performing any original work on the code (this **will result in a zero** - see AI policy and policy on academic integrity).
* Do not use plots using common tools without performing any transformations on data or explaining what insights the plots reveal (e.g., simply generating a correlation matrix without performing any investigation around which correlations are valid and what they mean).
