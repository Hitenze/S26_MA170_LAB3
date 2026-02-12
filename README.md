# Lab 03: Solving Linear Systems (Ax = b)

**Course:** MATH 170 — Introduction to Scientific Computing
**Term:** Spring 2026

## Overview

In this lab, you will:
1. Translate word problems into linear systems **Ax = b**
2. Solve them with `np.linalg.solve`
3. Verify solutions using residuals

## Instructions

### Step 1: Open the Notebook

Open `lab03.ipynb` in Jupyter (or Colab) and read through the problem descriptions.

### Step 2: Implement the Functions

Complete the three functions in the notebook:
- `solve_blend` — a 2×2 mixing problem
- `solve_traffic` — a small traffic flow network
- `residual_norm` — measure solution quality

Run the test cells after each function to verify your implementation.

### Step 3: Copy to submission.py

Once your functions work in the notebook, copy them to `submission.py`.

### Step 4: Test Locally (Optional)

```bash
pip install numpy pytest
pytest test_submission.py -v
```

### Step 5: Submit via Git

```bash
git add submission.py
git commit -m "Complete lab03"
git push
```

### Step 6: Check Your Grade

Go to your GitHub repository and check for the green checkmark (passed) or red X (failed).

## Grading

- **100 points** total for passing all autograder tests
- The autograder runs automatically when you push

## Important Warning

**DO NOT modify `test_submission.py` or any files in `.github/`.**
Modifications to these files will be detected and result in a grade of **0**.

## Tips

- Test your code in the notebook first before copying to `submission.py`
- Make sure to copy the **entire function** including the `def` line and `import numpy as np`
- You can push multiple times — only the latest submission is graded
- Use `np.linalg.solve`, not `np.linalg.inv`
