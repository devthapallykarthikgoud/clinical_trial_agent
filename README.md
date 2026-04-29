# Clinical Agent – SDTM VS Mapping Project

## Overview

This project is used to convert raw clinical trial vital signs data into SDTM VS format.

I built this project using Python, Groq LLM, R, and the `sdtm.oak` package.

The main goal was to take raw clinical trial data like temperature, blood pressure, body position, and location details, and convert it into a proper SDTM standard dataset.

Instead of writing everything in R manually, I used Python as the main controller and R as the transformation tool.

Python handles planning, validation, and report generation, and R handles the SDTM conversion using `sdtm.oak`.

---

Project Flow

This project works in 5 simple steps:

Planner → Generator → Executor → Validator → Reporter

I kept the flow simple so it is easy to understand and easy to debug.

1. Planner

First, the planner reads the raw file vs_raw.csv.

It checks the column names and sends them to Groq LLM to understand how each column should be mapped into SDTM format.



2. Generator

Using that mapping, Python automatically creates an R script.

This file is saved as:

output/generated.R

This R script contains the actual logic for creating the SDTM VS dataset.

So instead of writing R code manually every time, Python generates it for us.

3. Executor

Next, Python runs that R script using Rscript.

The R script reads the raw clinical trial data and creates the final SDTM output file:

output/vs.csv

4. Validator

After the output is created, validation checks are done.

It checks things like:
required SDTM columns are present
values follow correct terminology
row counts are correct
output matches the golden dataset


5. Reporter

Finally, the project creates a report file:

output/validation_report.md

This report shows:

what is working
validation results
current limitations
what will be added next

This makes the project easy for reviewers to understand.


## How to Run

### Step 1

Create `.env` file

```env id="tk6y1w"
GROQ_API_KEY=your_api_key_here
```

---

### Step 2

Make sure R and required packages are installed.

Required packages:

* sdtm.oak
* dplyr
* remotes

---

### Step 3

Run the project

```bash id="m5v9zr"
python run.py
```

This will generate all output files automatically.

---

## Final Note

I kept this project simple and clear instead of using heavy frameworks.

The goal was to make the system easy to understand, easy to debug, and easy to review.

The focus was on correct mapping, real validation, and proper output generation.
