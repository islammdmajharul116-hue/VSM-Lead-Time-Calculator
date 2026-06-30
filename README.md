# VSM Lead Time Calculator

A small Python program that calculates common Value Stream Mapping (VSM) metrics from user-entered process data.

## What It Calculates

- Process Time
- Total Lead Time
- Value-Add Ratio
- Non-Value-Add Ratio

## Inputs

The user enters:

- Cycle Time
- Changeover Time
- Uptime Percentage

Use the same time unit for Cycle Time and Changeover Time. For example, if Cycle Time is entered in minutes, Changeover Time should also be entered in minutes.

## Formula

```text
Process Time = Cycle Time + Changeover Time
Total Lead Time = Process Time / (Uptime Percentage / 100)
Value-Add Ratio = Cycle Time / Total Lead Time
Non-Value-Add Ratio = 1 - Value-Add Ratio
```

## Example

```text
Cycle Time: 30
Changeover Time: 10
Uptime Percentage: 80

Process Time: 40.00
Total Lead Time: 50.00
Value-Add Ratio: 60.00%
Non-Value-Add Ratio: 40.00%
```

## How To Run

From the project folder:

```bash
python src/main.py
```

## How To Test

```bash
python -m unittest discover -s tests
```

## Project Structure

```text
VSM-Lead-Time-Calculator/
  src/
    main.py
    vsm_calculator.py
  tests/
    test_vsm_calculator.py
  README.md
  .gitignore
```
