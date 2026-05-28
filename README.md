# Food Distribution Optimizer for Global Food Insecurity (THIS IS GALLIVIUM TESTING)

This program addresses global food insecurity by optimizing the distribution of food aid to regions with the greatest need. It helps humanitarian organizations and governments make data-driven decisions about where and how to distribute food resources most effectively.

## Problem Addressed

Food insecurity affects over 300 million people globally in 2026, with particularly severe situations in regions like Africa and Western Asia. Conflicts, climate change, economic stressors, and supply chain disruptions have exacerbated the crisis, making efficient food distribution critical.

## Features

- **Region Analysis**: Analyzes food insecurity data by geographic region
- **Distribution Optimization**: Calculates optimal routes and allocations based on priority scores
- **Inventory Management**: Tracks available food supplies and expiration dates
- **Delivery Tracking**: Records and monitors aid deliveries
- **Priority Scoring**: Ranks regions based on population and food insecurity levels
- **Report Generation**: Creates detailed JSON reports for data sharing

## How It Works

1. **Data Input**: Add regions with their population, food insecurity levels, and geographic coordinates
2. **Resource Allocation**: Add distribution centers with capacities and locations
3. **Inventory Management**: Input available food supplies with expiration dates
4. **Optimization**: The system calculates optimal distribution assignments
5. **Reporting**: Generates detailed reports on food needs and distribution plans

## Usage

```bash
# Run the command-line program
python3 food_distribution_optimizer_cli.py

# The program will automatically:
# 1. Add sample data for demonstration
# 2. Generate a food needs report
# 3. Optimize distribution assignments
# 4. Display inventory status
# 5. Export a JSON report
```

## Sample Output

The program generates:
- Food needs report by region
- Optimized distribution assignments with distances
- Delivery tracking
- Inventory status
- Exported JSON report for data sharing

## Impact

This tool can help humanitarian organizations:
- Prioritize aid delivery to the most vulnerable regions
- Optimize logistics and reduce transportation costs
- Ensure efficient use of limited food resources
- Track and measure the effectiveness of aid programs

## Requirements

- Python 3.x
- Standard library modules only (no external dependencies)

## Future Enhancements

- Integration with real-time food price data
- Machine learning for more accurate need predictions
- Integration with existing humanitarian databases
- Real-time GPS tracking of aid shipments

## License

This project is created to help address global food insecurity and is intended for humanitarian use.
