
# Day 14 - Advanced Store Performance Analysis

## Project: GeoPulse - Hyper-Local Retail Mobility Analytics

### 1. Analysis Overview
- Total Stores Analyzed: 5
- Total Store-level Unique Visitor Counts: 4
- Catchment Radius: 500 meters

### 2. Store Performance
StoreID StoreName  Unique_Visitors  Performance_Rank  Visitor_Percentage
   S001   Store A                1                 1                25.0
   S002   Store B                0                 2                 0.0
   S003   Store C                1                 1                25.0
   S004   Store D                1                 1                25.0
   S005   Store E                1                 1                25.0

### 3. Key Business Insights
- Store A, Store C, Store D, Store E achieved the highest performance rank.
- Store B recorded zero visitors within the 500m catchment.
- Stores with equal visitor counts share the same performance rank.
- Store-wise visitor percentages were calculated for comparison.

### 4. Business Recommendations
- Investigate why Store B has no recorded visitors within its catchment.
- Monitor visitor activity across all store locations.
- Use additional time-based data to understand visitor patterns.
- Consider store location and accessibility when planning retail strategies.

### 5. Outputs Generated
- day14_store_performance_comparison.csv
- day14_store_engagement.png
- day14_store_ranking.png
