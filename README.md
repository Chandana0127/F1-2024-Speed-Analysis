# 🏎️ F1 2024 Season — Lap-by-Lap Speed & Performance Analysis

An end-to-end data engineering and visualization project analyzing lap-level telemetry data from all 23 races of the 2024 Formula 1 World Championship.

## 📌 Overview

This project collects, cleans, and visualizes lap-by-lap speed and timing data for every driver across the entire 2024 F1 season using the **FastF1** Python library, with interactive dashboards built in **Tableau**.

## 📊 Dataset

| Metric | Value |
|---|---|
| Total Records | 23,214 laps |
| Races | 23 (Bahrain → Qatar) |
| Drivers | 23 |
| Teams | 10 |
| Countries | 20 circuits |
| Speed Range | 65 – 362 km/h |

### Columns
| Column | Description |
|---|---|
| `Event Name` | Official Grand Prix name |
| `Location` | Circuit city |
| `Country` | Host country |
| `Driver` | Full driver name |
| `Team` | Constructor team |
| `Lap Number` | Lap number in the race |
| `Speed (km/h)` | Top speed recorded during the lap |
| `Lap Time (s)` | Lap duration in seconds |

## 🛠️ Tech Stack

- **Python** — Data collection & cleaning
- **FastF1** — F1 telemetry API wrapper
- **Pandas / NumPy** — Data processing
- **Tableau Public** — Interactive visualizations

## 📂 Repository Structure

```
├── f1_2024_data_collection.py    # FastF1 data collection & cleaning script
├── F1_2024_SpeedData_Cleaned.csv # Cleaned dataset (23,214 records)
├── README.md
└── visualizations/               # Screenshots of Tableau dashboards
    └── ...
```

## 🚀 How to Run

### Prerequisites
```bash
pip install fastf1 pandas numpy
```

### Collect Data
```bash
python f1_2024_data_collection.py
```

> ⏱️ **Note:** First run takes ~30-45 minutes as FastF1 downloads telemetry from the F1 API. Subsequent runs use the local cache.

## 📈 Tableau Visualizations

Six interactive dashboards published on Tableau Public:

| # | Dashboard | Link |
|---|---|---|
| 1 | **Comparison of Speed and Lap Time** — Scatter/dual-axis view correlating top speeds with lap times across races | [View](https://public.tableau.com/views/F1DataAnalysisComparisionofSpeedandLapTime/ComparisionofSpeedandLapTime?:language=en-GB&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link) |
| 2 | **Speed Comparison by Team** — Head-to-head constructor speed performance across all 10 teams | [View](https://public.tableau.com/views/F1DataAnalysisSpeedComparisionbyTeam/SpeedComparisionbyTeam?:language=en-GB&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link) |
| 3 | **Top and Average Speed Comparison** — Peak vs. mean speed analysis by driver/circuit | [View](https://public.tableau.com/views/F1DataAnalysisTopandAveragespeedcomparision/TopandAveragespeedcomparision?:language=en-GB&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link) |
| 4 | **Driver Efficiency and Consistency** — Lap time variance and consistency metrics per driver | [View](https://public.tableau.com/views/F1DataAnalysisDriverEffeciencyandconsistency/DriverEffeciencyandconsistency?:language=en-GB&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link) |
| 5 | **Average Speed Trends** — Season-long speed trend analysis across 23 races | [View](https://public.tableau.com/views/F1DataAnalysisAverageSpeedTrends/AverageSpeedTrends?:language=en-GB&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link) |
| 6 | **Circuit-Wise Speed Trends (Geospatial Map)** — Geographic map visualization of speed characteristics across 20 circuits worldwide | [View](https://public.tableau.com/views/F1DataAnalysisCircuitWiseSpeedTrends/Circuit-wiseSpeedTrendsGeospatialMap?:language=en-GB&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link) |

## 🔍 Key Insights

- Analyzed speed variations across 20 circuits, highlighting the fastest tracks (Monza, Spa) vs. street circuits (Monaco, Singapore)
- Compared constructor performance across all 10 teams, revealing speed advantages in top-tier vs. midfield teams
- Tracked season-long speed trends across 23 races to identify performance trajectory shifts
- Measured driver efficiency and consistency through lap time variance analysis
- Built a geospatial map linking circuit geography to speed characteristics across 20 countries

## 📬 Contact

**Chandana Vinay Kumar**
- [LinkedIn](YOUR_LINKEDIN_URL)
- [GitHub](https://github.com/Chandana0127)
