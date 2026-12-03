# Pre-registered Hypotheses

**Project:** Neural Dynamics Transfer Between Simulated USVs: Data Efficiency and Negative Transfer
**Author:** Zeynep Kutluk
**Status:** Registered before any experiment was run. Any later change will be logged at the bottom of this file with its date and reason.

## Research question

When building a dynamics model for a new USV from limited data, when should one transfer a neural model from an existing vessel, use classical recursive identification, or train from scratch?

## Setup

- **Source vehicle:** Otter USV from Fossen's PythonVehicleSimulator, used with default parameters.
- **Targets, Part 1:** Otter variants that differ only in parameters (mass, propulsion efficiency).
- **Targets, Part 2:** Otter with a single additional physical effect of controlled strength. The effect lies outside the generic RLS model below.
- **Prediction task:** predict the change in body-frame velocities (u, v, r) over one step from the current state, motor commands and a short history.

## Variables

**Independent**
- Method:
  - MLP trained from scratch
  - Fine-tuned MLP (initialized from the source)
  - Source-initialized RLS on a generic 3-DOF model with linear and quadratic damping
  - Zero-shot source MLP (reference only)
- Target data budget: 1, 2, 5, 10 trials. Validation data counts toward the budget.
- Mismatch type and level.

**Dependent**
- **Primary:** 10-s open-loop prediction error. The model is rolled out from a recorded initial state using the recorded commands, and RMSE of u, v and r is computed, each normalized by its standard deviation in the source data, then averaged.
- **Secondary:** one-step prediction error, defined the same way.

**Controlled**
- All methods receive identical target data and an identical hyperparameter tuning budget.
- The RLS model does not use Otter's own equations.

## Part 1: Parameter mismatch

**H1 (data efficiency).** The fine-tuned MLP achieves lower 10-s prediction error than an identical MLP trained from scratch at 1-2 target trials, and this advantage shrinks as the budget increases to 10 trials.
*Falsified if* transfer is not better at 1-2 trials, or its advantage grows with the budget.

**H2 (classical sufficiency).** Source-initialized RLS achieves 10-s prediction error no worse than the fine-tuned MLP at every budget.
*Falsified if* the fine-tuned MLP is better than RLS at any budget.

## Part 2: Structural mismatch

Structural mismatch is the strength of a single effect added to the source dynamics, with at least four levels including zero. The specific effect and its levels will be fixed and committed to this repository before any Part 2 experiment is run.

**H3 (flexibility).** As structural mismatch increases, the advantage of neural models (both fine-tuned and scratch) over source-initialized RLS increases.
*Falsified if* this advantage does not increase with mismatch, or RLS remains better at the highest level.

**H4 (value of transfer).** As structural mismatch increases, the advantage of fine-tuning over training from scratch decreases, and at the highest mismatch level fine-tuning is no better than scratch for budgets of 5 trials or more.
*Falsified if* the advantage of fine-tuning stays constant or grows with mismatch.

## Decision rules

- **"Better":** at least 10% lower mean error over at least 5 random seeds, with the same direction in at least 4 of 5 seeds.
- **"No better / no worse":** mean difference below 10%.
- **"Advantage increases or decreases":** the trend across mismatch levels has a consistent sign, judged on seed means.

## Exploratory analyses (no hypotheses)

The following will be reported as additional observations, not as confirmed findings:
- Hybrid model: frozen MLP body with an RLS-adapted last layer.
- GRU.
- Noise and disturbance conditions.
- A BeeQueen-like 3-DOF target.

## Change log

- (none yet)
