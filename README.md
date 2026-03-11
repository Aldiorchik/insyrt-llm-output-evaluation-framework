# LLM Output Evaluation Framework

Prototype framework for evaluating AI-generated analytical content
in media and press communication workflows.

## Features

- structured prompt framework
- hallucination detection
- semantic similarity analysis
- output reliability scoring
- prompt experimentation module

## Pipeline

Prompt → LLM Output → Fact Verification → Quality Metrics

## Example

Detected hallucination:

Text:
AI-generated articles are always factually correct

Similarity:
0.29

Result:
Hallucination flagged

## Evaluation Report

Example evaluation analysis can be found here:

reports/evaluation_report.md

## Batch Evaluation

The framework supports batch evaluation of LLM-generated outputs.

Example:

Total outputs analyzed: 120  
Hallucinations detected: 18  
Hallucination rate: 15%

This allows systematic benchmarking of prompt strategies
and model reliability across multiple generated texts.

## System Architecture

See:

docs/system_diagram.md

## Project Overview

docs/project_card.md

## Experiments

The repository includes experimental modules exploring:

- prompt structure variations
- hallucination detection thresholds
- embedding space visualization

Experiments can be found in the `experiments` directory.

## Benchmark Experiment

The repository includes an experiment analyzing hallucination
detection sensitivity across different similarity thresholds.

This allows evaluation of trade-offs between false positives
and missed hallucinations.