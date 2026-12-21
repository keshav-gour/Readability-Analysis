
# Text Readability Analysis

## Overview

A Python-based NLP tool that evaluates text readability
and complexity using the textstat library.

## Objectives

- Explore Python-based text analysis.
- Understand readability metrics.
- Develop an initial readability analysis script.
- Evaluate sample texts of varying complexity.

## Technologies

- Python 3.11
- textstat 0.7.13
- Anaconda
- VS Code

## Features

- Word, sentence and syllable counts
- Flesch Reading Ease
- Flesch-Kincaid Grade Level
- Gunning Fog Index
- SMOG Index
- Coleman-Liau Index
- Automated Readability Index
- Dale-Chall Readability Score
- Estimated Grade Level

## Installation

    pip install -r requirements.txt

## Usage

    python readability.py

Enter the text when prompted to generate readability scores.

## Test Results

| Text | Flesch Score | FK Grade | Gunning Fog |
|------|-------------|----------|-------------|
| Easy | 78.79 | 3.35 | 1.73 |
| Medium | 32.43 | 13.95 | 17.92 |
| Complex | -131.03 | 36.01 | 38.31 |

## Observations

The script successfully generates readability scores.
Simple text receives a higher reading ease score,
while complex text receives a lower score.

Negative Flesch scores are possible for highly complex text.

## Limitations

Short passages may produce unreliable grade-level estimates.
Longer passages are recommended for SMOG evaluation.
Readability scores do not directly measure comprehension.

## Future Scope

- Batch text analysis
- CSV report generation
- Readability visualization
- Multilingual text analysis

## Author

Keshav Gour

Team 1 - Data, NLP and Evaluation

## Task Status

W1 - Initial readability script implemented and tested.
