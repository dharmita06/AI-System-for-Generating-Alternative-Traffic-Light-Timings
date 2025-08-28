import pandas as pd
from datetime import datetime, timedelta

def generate_priority_schedules(data_path='data/traffic_data.csv',
                                start_time="08:00",
                                n_intervals=6):
    """
    Generates traffic light schedules based on traffic priority:
    - Side with ≥30% more vehicles: 3 min
    - Other side: 1 min
    - Balanced traffic (<30% diff): 2 min each
    """
    df = pd.read_csv(data_path)
    schedules = {}

    # Convert start_time to datetime
    current_time = datetime.strptime(start_time, "%H:%M")

    for _, row in df.iterrows():
        ns_ratio = row['north_south_ratio']
        ew_ratio = row['east_west_ratio']
        vehicle_diff = ns_ratio - ew_ratio
        interval_list = []

        for i in range(n_intervals):
            # Determine green times
            if vehicle_diff >= 0.3:
                ns_green = 3
                ew_green = 1
            elif vehicle_diff <= -0.3:
                ns_green = 1
                ew_green = 3
            else:
                ns_green = 2
                ew_green = 2

            # Calculate start and end times for this interval
            start_interval = current_time + timedelta(minutes=i*(ns_green + ew_green))
            end_interval = start_interval + timedelta(minutes=ns_green + ew_green)

            interval_list.append({
                "start_time": start_interval.strftime("%H:%M"),
                "end_time": end_interval.strftime("%H:%M"),
                "north_south": ns_green,
                "east_west": ew_green
            })

        schedules[int(row['intersection_id'])] = interval_list

    return schedules
