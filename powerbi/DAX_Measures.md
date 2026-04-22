# DAX Measures for Dashboard

Create these measures in Power BI after loading the CSV tables.

## Core date flags

```DAX
War Start Date = DATE(2022, 2, 1)
```

```DAX
Is Pre-War =
IF(MAX('Date_Dimension'[Date]) < [War Start Date], 1, 0)
```

```DAX
Is Post-War =
IF(MAX('Date_Dimension'[Date]) >= [War Start Date], 1, 0)
```

## Oil measures

```DAX
Current Oil Price =
AVERAGE('Oil_Prices'[Brent_Oil_Price])
```

```DAX
Pre-War Avg Oil =
CALCULATE(
    AVERAGE('Oil_Prices'[Brent_Oil_Price]),
    FILTER(
        ALL('Date_Dimension'[Date]),
        'Date_Dimension'[Date] < [War Start Date]
    )
)
```

```DAX
Oil Price Change % =
DIVIDE(
    [Current Oil Price] - [Pre-War Avg Oil],
    [Pre-War Avg Oil],
    0
) * 100
```

## Inflation measures

```DAX
Pre-War Avg Inflation =
CALCULATE(
    AVERAGE('Inflation'[Inflation_Rate]),
    FILTER(
        ALL('Date_Dimension'[Date]),
        'Date_Dimension'[Date] < [War Start Date]
    )
)
```

```DAX
Post-War Avg Inflation =
CALCULATE(
    AVERAGE('Inflation'[Inflation_Rate]),
    FILTER(
        ALL('Date_Dimension'[Date]),
        'Date_Dimension'[Date] >= [War Start Date]
    )
)
```

```DAX
Inflation Change =
[Post-War Avg Inflation] - [Pre-War Avg Inflation]
```

## Stock market measures

```DAX
Pre-War Index Avg =
CALCULATE(
    AVERAGE('Stock_Market'[Index_Value]),
    FILTER(
        ALL('Date_Dimension'[Date]),
        'Date_Dimension'[Date] < [War Start Date]
    )
)
```

```DAX
Post-War Index Avg =
CALCULATE(
    AVERAGE('Stock_Market'[Index_Value]),
    FILTER(
        ALL('Date_Dimension'[Date]),
        'Date_Dimension'[Date] >= [War Start Date]
    )
)
```

```DAX
Stock Change % =
DIVIDE(
    [Post-War Index Avg] - [Pre-War Index Avg],
    [Pre-War Index Avg],
    0
) * 100
```

## KPI helper measures

```DAX
Avg Inflation Increase =
AVERAGEX(
    VALUES('Inflation'[Country]),
    [Inflation Change]
)
```

```DAX
Stock Market % Drop =
IF([Stock Change %] > 0, 0, [Stock Change %])
```

## Winners vs losers calculated column

Create this calculated column in `Winners_Losers`:

```DAX
Impact_Type =
IF('Winners_Losers'[Impact_Score] >= 0, "Winner", "Loser")
```

## Global map tooltip measures

```DAX
Energy Dependency % =
AVERAGE('Trade_Dependency'[Russian_Energy_Import_Percentage])
```

```DAX
Inflation Increase (Map) =
[Inflation Change]
```
