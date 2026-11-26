# Weekly-Electricity-Consumption-Matrix
# Case Study: Weekly Electricity Consumption Matrix

## 1. Problem Statement
Develop a Python program to record appliance-wise electricity consumption for seven days. The program calculates the total consumption of each appliance, daily consumption, and overall weekly consumption. It also checks whether consumption exceeds the specified limits.

## 2. Objectives
- Store electricity readings of appliances for seven days.
- Calculate weekly consumption of each appliance.
- Calculate total electricity consumption for each day.
- Calculate total weekly electricity consumption.
- Identify appliances exceeding their weekly limits.
- Identify days exceeding the daily consumption limit.

## 3. Assumptions
- Consumption is entered in units (kWh).
- The week contains seven days, Monday to Sunday.
- All readings must be non-negative numbers.
- Weekly limits are provided separately for each appliance.
- A daily total consumption limit is provided by the user.

## 4. Algorithm
1. Start the program.
2. Read the number of appliances.
3. Input appliance names and their weekly limits.
4. Input the daily consumption readings for seven days.
5. Store readings in a consumption matrix.
6. Calculate the weekly total of each appliance.
7. Calculate daily totals for all seven days.
8. Calculate the overall weekly consumption.
9. Compare appliance totals with weekly limits.
10. Compare daily totals with the daily limit.
11. Display the report and warnings.
12. Stop.

## 5. Pseudocode

```text
START
    INPUT number of appliances

    FOR each appliance
        INPUT appliance name
        INPUT weekly limit
    END FOR

    INPUT daily consumption limit

    FOR each appliance
        FOR each of 7 days
            INPUT electricity reading
        END FOR
    END FOR

    FOR each appliance
        CALCULATE weekly appliance total
    END FOR

    FOR each day
        CALCULATE daily total
    END FOR

    CALCULATE overall weekly total

    DISPLAY appliance totals
    CHECK weekly appliance limits

    DISPLAY daily totals
    CHECK daily consumption limit

    DISPLAY overall weekly consumption
STOP
```

## 6. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Enter number of appliances/]
    B --> C[/Enter appliance names and weekly limits/]
    C --> D[/Enter daily consumption limit/]
    D --> E[/Enter readings for 7 days/]
    E --> F[Calculate appliance-wise weekly totals]
    F --> G[Calculate daily totals]
    G --> H[Calculate overall weekly total]
    H --> I[Display appliance-wise report]
    I --> J{Weekly appliance limit exceeded?}
    J -->|Yes| K[Display appliance warning]
    J -->|No| L[Within weekly limit]
    K --> M[Display daily totals]
    L --> M
    M --> N{Daily limit exceeded?}
    N -->|Yes| O[Display daily warning]
    N -->|No| P[Within daily limit]
    O --> Q[Display weekly total]
    P --> Q
    Q --> R([Stop])
```

## 7. Python Source Code
The Python program is stored in:

`electricity_consumption.py`

It uses:
- Lists
- Nested loops
- `if-else` conditions
- `sum()` function
- Input and output statements
- Basic arithmetic

## 8. Test Cases

| Test | Input Condition | Expected Result |
|---|---|---|
| 1 | Appliance readings within limits | Display within-limit message |
| 2 | Appliance weekly total exceeds limit | Display weekly warning |
| 3 | Daily total exceeds daily limit | Display daily warning |
| 4 | Multiple appliances entered | Calculate all appliance totals |
| 5 | All readings are zero | Total consumption is 0 |
| 6 | Seven days of readings | Correct weekly calculation |

## 9. Sample Output

```text
========== WEEKLY ELECTRICITY REPORT ==========

Appliance-wise Consumption:
Fan: 14.00 units
  Within weekly limit.
Light: 7.00 units
  Within weekly limit.

Daily Consumption:
Monday: 3.00 units
Tuesday: 3.00 units
Wednesday: 3.00 units
Thursday: 3.00 units
Friday: 3.00 units
Saturday: 3.00 units
Sunday: 3.00 units

Total weekly consumption: 21.00 units
============================================
```

## 10. Conclusion
The Weekly Electricity Consumption Matrix program successfully calculates appliance-wise, daily, and weekly electricity consumption using Python. It identifies excessive consumption and helps users monitor electricity usage efficiently.
