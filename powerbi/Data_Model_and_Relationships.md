# Data Model and Relationships

Use a star-schema style model with `Date_Dimension` and `Country_Metadata` as dimensions.

## Tables to import

- `Oil_Prices`
- `Commodity_Prices`
- `Inflation`
- `Stock_Market`
- `Trade_Dependency`
- `Country_Metadata`
- `Winners_Losers`
- `Event_Timeline`
- `Date_Dimension`
- `Cause_Effect`

## Relationship setup

Set these relationships in Model view:

1. `Date_Dimension[Date]` (1) -> `Oil_Prices[Date]` (*)
2. `Date_Dimension[Date]` (1) -> `Commodity_Prices[Date]` (*)
3. `Date_Dimension[Date]` (1) -> `Inflation[Date]` (*)
4. `Date_Dimension[Date]` (1) -> `Stock_Market[Date]` (*)
5. `Date_Dimension[Date]` (1) -> `Event_Timeline[Date]` (*)
6. `Country_Metadata[Country]` (1) -> `Inflation[Country]` (*)
7. `Country_Metadata[Country]` (1) -> `Trade_Dependency[Country]` (*)
8. `Country_Metadata[Country]` (1) -> `Winners_Losers[Country]` (*)

Use single-direction filtering from dimension to fact.

## Data types

- `Date` columns: Date
- Price/index/inflation columns: Decimal number
- Percentage columns: Decimal number, format as Percentage in report visuals where needed
- Country and category fields: Text

## Modeling notes

- Mark `Date_Dimension` as date table using `Date_Dimension[Date]`.
- Hide technical keys if needed to keep report fields clean.
- Keep one active date relationship per fact table.
- For map visuals, use country names from `Country_Metadata[Country]` and set Data category to Country/Region.
