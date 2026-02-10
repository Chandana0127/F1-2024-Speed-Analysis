"""
F1 2024 Season - Lap-by-Lap Speed Data Collection
===================================================
Collects lap-level telemetry (speed, lap time) for all 23 races
of the 2024 Formula 1 season using the FastF1 Python library.

Output: F1_2024_SpeedData_Cleaned.csv

Author: Chandana Vinay Kumar
"""

import fastf1
import pandas as pd
import numpy as np
import os
import warnings

warnings.filterwarnings("ignore")

# ============================================================================
# CONFIGURATION
# ============================================================================
SEASON = 2024
OUTPUT_FILE = "F1_2024_SpeedData_Cleaned.csv"
CACHE_DIR = "fastf1_cache"

# Enable FastF1 cache to avoid re-downloading
os.makedirs(CACHE_DIR, exist_ok=True)
fastf1.Cache.enable_cache(CACHE_DIR)

# ============================================================================
# DATA COLLECTION
# ============================================================================

def get_race_schedule(season: int) -> pd.DataFrame:
    """Fetch the full race schedule for a given season."""
    schedule = fastf1.get_event_schedule(season)
    # Filter only race events (exclude testing)
    races = schedule[schedule["EventFormat"].isin(["conventional", "sprint_shootout"])]
    print(f"Found {len(races)} race events for {season} season")
    return races


def collect_lap_data(season: int, races: pd.DataFrame) -> pd.DataFrame:
    """
    Collect lap-by-lap data for every driver in every race.

    For each lap, extracts:
    - Event Name, Location, Country
    - Driver name, Team
    - Lap Number
    - Top Speed (km/h)
    - Lap Time (seconds)
    """
    all_data = []

    for idx, event in races.iterrows():
        event_name = event["EventName"]
        location = event["Location"]
        country = event["Country"]
        round_number = event["RoundNumber"]

        print(f"\n[{round_number}/23] Loading: {event_name}")
        print(f"         Location: {location}, {country}")

        try:
            # Load the race session
            session = fastf1.get_session(season, round_number, "R")
            session.load(laps=True, telemetry=True, weather=False, messages=False)

            laps = session.laps

            if laps.empty:
                print(f"         ⚠ No lap data available, skipping...")
                continue

            for _, lap in laps.iterrows():
                driver_name = lap["Driver"]
                team = lap["Team"]
                lap_number = lap["LapNumber"]
                lap_time = lap["LapTime"]

                # Convert lap time to seconds
                if pd.notna(lap_time):
                    lap_time_seconds = lap_time.total_seconds()
                else:
                    continue  # Skip laps without valid time

                # Get top speed from telemetry
                try:
                    telemetry = lap.get_telemetry()
                    if telemetry is not None and not telemetry.empty:
                        top_speed = telemetry["Speed"].max()
                    else:
                        top_speed = np.nan
                except Exception:
                    top_speed = np.nan

                # Get full driver name from session info
                try:
                    driver_info = session.get_driver(lap["DriverNumber"])
                    full_name = f"{driver_info['FirstName']} {driver_info['LastName']}"
                except Exception:
                    full_name = driver_name  # Fallback to abbreviation

                all_data.append({
                    "Event Name": event_name,
                    "Location": location,
                    "Country": country,
                    "Driver": full_name,
                    "Team": team,
                    "Lap Number": int(lap_number),
                    "Speed (km/h)": int(top_speed) if pd.notna(top_speed) else np.nan,
                    "Lap Time (s)": round(lap_time_seconds, 3),
                })

            print(f"         ✓ Collected {len(laps)} laps")

        except Exception as e:
            print(f"         ✗ Error: {str(e)}")
            continue

    df = pd.DataFrame(all_data)
    print(f"\nTotal records collected: {len(df):,}")
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and validate the collected data.

    Steps:
    - Remove rows with missing speed or lap time
    - Filter out anomalous lap times (pit laps, red flags, etc.)
    - Remove extreme outlier speeds
    - Sort by event order, driver, lap number
    - Reset index
    """
    print("\n" + "=" * 60)
    print("DATA CLEANING")
    print("=" * 60)

    initial_count = len(df)
    print(f"Initial records: {initial_count:,}")

    # 1. Drop rows with missing values
    df = df.dropna(subset=["Speed (km/h)", "Lap Time (s)"])
    print(f"After dropping NaN: {len(df):,} (removed {initial_count - len(df):,})")

    # 2. Remove unrealistic speeds (< 50 km/h or > 380 km/h)
    speed_mask = (df["Speed (km/h)"] >= 50) & (df["Speed (km/h)"] <= 380)
    removed_speed = len(df) - speed_mask.sum()
    df = df[speed_mask]
    print(f"After speed filter: {len(df):,} (removed {removed_speed:,} outliers)")

    # 3. Remove excessively long lap times (> 300s likely safety car / red flag laps)
    # Keep a generous threshold to retain SC laps but remove red flags
    time_mask = df["Lap Time (s)"] <= 600
    removed_time = len(df) - time_mask.sum()
    df = df[time_mask]
    print(f"After lap time filter: {len(df):,} (removed {removed_time:,} outliers)")

    # 4. Sort data
    df = df.sort_values(
        by=["Event Name", "Driver", "Lap Number"]
    ).reset_index(drop=True)

    print(f"\nFinal cleaned records: {len(df):,}")
    print(f"Unique races: {df['Event Name'].nunique()}")
    print(f"Unique drivers: {df['Driver'].nunique()}")
    print(f"Unique teams: {df['Team'].nunique()}")

    return df


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("F1 2024 SEASON - LAP DATA COLLECTION")
    print("=" * 60)
    print(f"Season: {SEASON}")
    print(f"Source: FastF1 Python Library")
    print(f"Output: {OUTPUT_FILE}")
    print("=" * 60)

    # Step 1: Get race schedule
    races = get_race_schedule(SEASON)

    # Step 2: Collect lap-by-lap data
    raw_df = collect_lap_data(SEASON, races)

    # Step 3: Clean data
    cleaned_df = clean_data(raw_df)

    # Step 4: Save to CSV
    cleaned_df.to_csv(OUTPUT_FILE, index=False)
    print(f"\n✓ Data saved to: {OUTPUT_FILE}")

    # Summary statistics
    print("\n" + "=" * 60)
    print("DATASET SUMMARY")
    print("=" * 60)
    print(f"Total Records: {len(cleaned_df):,}")
    print(f"Races Covered: {cleaned_df['Event Name'].nunique()}")
    print(f"Drivers: {cleaned_df['Driver'].nunique()}")
    print(f"Teams: {cleaned_df['Team'].nunique()}")
    print(f"Countries: {cleaned_df['Country'].nunique()}")
    print(f"Speed Range: {cleaned_df['Speed (km/h)'].min():.0f} - {cleaned_df['Speed (km/h)'].max():.0f} km/h")
    print(f"Lap Time Range: {cleaned_df['Lap Time (s)'].min():.2f} - {cleaned_df['Lap Time (s)'].max():.2f} s")
    print("=" * 60)
