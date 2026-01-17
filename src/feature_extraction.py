
import numpy as np
import pandas as pd

def extract_discharge_impedance_features(cycles, battery_name):
    '''
    Extract discharge-cycle features and impedance parameters.
    '''
    rows = []
    discharge_cycle = 0

    for cycle in cycles:
        cycle_type = cycle['type'][0]
        data = cycle['data'][0][0]

        if cycle_type == 'discharge':
            rows.append({
                'battery': battery_name,
                'cycle': discharge_cycle,
                'capacity': data['Capacity'][0][0],
                'avg_voltage': np.mean(data['Voltage_measured'][0]),
                'avg_current': np.mean(data['Current_measured'][0]),
                'avg_temperature': np.mean(data['Temperature_measured'][0]),
                'discharge_time': data['Time'][0][-1],
                'Re': np.nan,
                'Rct': np.nan
            })
            discharge_cycle += 1

        elif cycle_type == 'impedance' and len(rows) > 0:
            rows[-1]['Re'] = data['Re'][0][0]
            rows[-1]['Rct'] = data['Rct'][0][0]

    return pd.DataFrame(rows)


def compute_soh_rul(df, eol_threshold=0.7):
    '''
    Compute SOH and RUL for each battery.
    '''
    df = df.copy()
    df['initial_capacity'] = df.groupby('battery')['capacity'].transform('first')
    df['SOH'] = df['capacity'] / df['initial_capacity']

    df['RUL'] = 0
    for batt in df['battery'].unique():
        batt_df = df[df['battery'] == batt]
        eol = batt_df[batt_df['SOH'] <= eol_threshold]['cycle']
        eol_cycle = eol.iloc[0] if len(eol) > 0 else batt_df['cycle'].max()
        df.loc[df['battery'] == batt, 'RUL'] = eol_cycle - batt_df['cycle']

    return df
