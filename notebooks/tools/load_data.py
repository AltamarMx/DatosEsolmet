import pandas as pd



def load_2025(filepath: str) -> pd.DataFrame:
    """
    Read a raw logger CSV, apply basic cleaning, and return a tidy DataFrame.

    Parameters
    ----------
    filepath : str | pathlib.Path
        Path to the CSV file.

    Returns
    -------
    pandas.DataFrame
        DataFrame indexed by local timestamps and containing one
        column per meteorological variable.

    Notes
    -----
    * Timestamps are **local time** (no UTC conversion).
    * Relies on three module-level constants: ``variables``,
      ``variable_types``, and ``min_year``.
    """

    variables = {
        "TIMESTAMP":"timestamp",
        "I_dir_Avg": "dni",
        "I_glo_Avg": "ghi",
        "I_dif_Avg": "dhi",
        "I_uv_Avg": "uv",
        "AirTC_Avg": "tdb",
        "RH": "rh",
        "WS_ms_Avg": "ws",
        "WindDir": "wd",
        "CS106_PB_Avg": "p_atm",
        "Rain_mm_Tot": "rain_acc"
        }
    
    variables_types = {
        "dni":  "float64",
        "ghi":  "float64",
        "dhi":  "float64",
        "uv":   "float64",
        "tdb":  "float64",
        "rh":   "float64",
        "ws":   "float64",
        "wd":   "float64",
        "p_atm": "float64",
        "rain_acc": "float64",
    } 
    
    column_names = list(variables)

    # 1️  Read file — skip device-metadata rows, keep only desired columns,
    df = pd.read_csv(
        filepath,
        skiprows=[0, 2, 3],    # rows with logger headers / units
        usecols=column_names,  # raw column names or positions
        low_memory=False
    )
    # 2️  Rename raw logger headers to canonical names (e.g. 'WS[m/s]' → 'ws').
    df.rename(columns=variables, inplace=True)

    # 3 Convert col timestamp to datetime and set to index 
    df.timestamp = pd.to_datetime(
        df.timestamp, 
        format='%Y-%m-%d %H:%M:%S')
    df.set_index('timestamp',inplace=True)

    # 4  Drop records earlier than the minimum year allowed.
    # df = df[df.index.year >= min_year]

    # 5  Enforce expected dtypes (all numeric variables to float64, etc.).
    df = df.astype(variables_types, errors="raise")

    # 6  Remove duplicate timestamps and duplicate full rows.
    df = df[~df.index.duplicated(keep="first")]
    df = df.drop_duplicates()

    # 7  Ensure chronological order.
    df.sort_index(inplace=True)

    return df



def load_2023(filepath: str) -> pd.DataFrame:
    """
    Read a raw logger CSV, apply basic cleaning, and return a tidy DataFrame.

    Parameters
    ----------
    filepath : str | pathlib.Path
        Path to the CSV file.

    Returns
    -------
    pandas.DataFrame
        DataFrame indexed by local timestamps and containing one
        column per meteorological variable.

    Notes
    -----
    * Timestamps are **local time** (no UTC conversion).
    * Relies on three module-level constants: ``variables``,
      ``variable_types``, and ``min_year``.
    """
    variables = {
        "TIMESTAMP":"timestamp",
        "I_dir_Avg": "dni",
        "I_glo_Avg": "ghi",
        "I_dif_Avg": "dhi",
        # "I-UV": "uv",
        "AirTC_Avg": "tdb",
        "RH": "rh",
        "WS_ms_Avg": "ws",
        "WindDir": "wd",
        "BP_mbar_Avg": "p_atm",
        "Rain_mm_Tot": "rain_acc"
    }

    variables_types = {
        "dni":  "float64",
        "ghi":  "float64",
        "dhi":  "float64",
        # "uv":   "float64",
        "tdb":  "float64",
        "rh":   "float64",
        "ws":   "float64",
        "wd":   "float64",
        "p_atm": "float64",
        "rain_acc": "float64",
    } 

    column_names = list(variables)

    # 1️  Read file — skip device-metadata rows, keep only desired columns,
    df = pd.read_csv(
        filepath,
        skiprows=[0, 2, 3],    # rows with logger headers / units
        usecols=column_names,  # raw column names or positions
        low_memory=False
    )
    # 2️  Rename raw logger headers to canonical names (e.g. 'WS[m/s]' → 'ws').
    df.rename(columns=variables, inplace=True)

    # 3 Convert col timestamp to datetime and set to index 
    df.timestamp = pd.to_datetime(
        df.timestamp, 
        format='%Y-%m-%d %H:%M:%S')
    df.set_index('timestamp',inplace=True)

    # 4  Drop records earlier than the minimum year allowed.
    # df = df[df.index.year >= min_year]

    # 5  Enforce expected dtypes (all numeric variables to float64, etc.).
    df = df.astype(variables_types, errors="raise")

    # 6  Remove duplicate timestamps and duplicate full rows.
    df = df[~df.index.duplicated(keep="first")]
    df = df.drop_duplicates()

    # 7  Ensure chronological order.
    df.sort_index(inplace=True)

    return df



    
def load_2023b(filepath: str) -> pd.DataFrame:
    variables = {
        "TIMESTAMP":"timestamp",
        "I_dir_Avg": "dni",
        "I_glob_Avg": "ghi",
        "I_dif_Avg": "dhi",
        # "I-UV": "uv",
        "AirTC_Avg": "tdb",
        "RH": "rh",
        "WS_ms_Avg": "ws",
        "WindDir": "wd",
        "BP_mbar_Avg": "p_atm",
        "Rain_mm_Tot": "rain_acc"
    }

    variables_types = {
        "dni":  "float64",
        "ghi":  "float64",
        "dhi":  "float64",
        # "uv":   "float64",
        "tdb":  "float64",
        "rh":   "float64",
        "ws":   "float64",
        "wd":   "float64",
        "p_atm": "float64",
        "rain_acc": "float64",
    } 

    column_names = list(variables)

    # 1️  Read file — skip device-metadata rows, keep only desired columns,
    df = pd.read_csv(
        filepath,
        skiprows=[0, 2, 3],    # rows with logger headers / units
        usecols=column_names,  # raw column names or positions
        low_memory=False
    )
    # 2️  Rename raw logger headers to canonical names (e.g. 'WS[m/s]' → 'ws').
    df.rename(columns=variables, inplace=True)

    # 3 Convert col timestamp to datetime and set to index 
    df.timestamp = pd.to_datetime(
        df.timestamp, 
        format='%Y-%m-%d %H:%M:%S')
    df.set_index('timestamp',inplace=True)


    # 5  Enforce expected dtypes (all numeric variables to float64, etc.).
    df = df.astype(variables_types, errors="raise")

    # 6  Remove duplicate timestamps and duplicate full rows.
    df = df[~df.index.duplicated(keep="first")]
    df = df.drop_duplicates()

    # 7  Ensure chronological order.
    df.sort_index(inplace=True)

    return df




    
def load_2023c(filepath: str) -> pd.DataFrame:
    variables = {
        "TIMESTAMP":"timestamp",
        "I_dir_Avg": "dni",
        "I_glo_Avg": "ghi",
        "I_dif_Avg": "dhi",
        # "I-UV": "uv",
        "AirTC_Avg": "tdb",
        "RH_Avg": "rh",
        "WS_ms_Avg": "ws",
        "WindDir": "wd",
        "CS106_PB_Avg": "p_atm",
        "Rain_mm_Tot": "rain_acc"
    }

    variables_types = {
        "dni":  "float64",
        "ghi":  "float64",
        "dhi":  "float64",
        # "uv":   "float64",
        "tdb":  "float64",
        "rh":   "float64",
        "ws":   "float64",
        "wd":   "float64",
        "p_atm": "float64",
        "rain_acc": "float64",
    } 

    column_names = list(variables)

    min_year = 2001

    # 1️  Read file — skip device-metadata rows, keep only desired columns,
    df = pd.read_csv(
        filepath,
        skiprows=[0, 2, 3],    # rows with logger headers / units
        usecols=column_names,  # raw column names or positions
        low_memory=False
    )
    # 2️  Rename raw logger headers to canonical names (e.g. 'WS[m/s]' → 'ws').
    df.rename(columns=variables, inplace=True)

    # 3 Convert col timestamp to datetime and set to index 
    df.timestamp = pd.to_datetime(
        df.timestamp, 
        format='%Y-%m-%d %H:%M:%S')
    df.set_index('timestamp',inplace=True)


    # 4  Drop records earlier than the minimum year allowed.
    df = df[df.index.year >= 2020]

    # 5  Enforce expected dtypes (all numeric variables to float64, etc.).
    df = df.astype(variables_types, errors="raise")

    # 6  Remove duplicate timestamps and duplicate full rows.
    df = df[~df.index.duplicated(keep="first")]
    df = df.drop_duplicates()

    # 7  Ensure chronological order.
    df.sort_index(inplace=True)

    return df


    
def load_2023d(filepath: str) -> pd.DataFrame:
    variables = {
        "TIMESTAMP":"timestamp",
        "I_dir_Avg": "dni",
        "I_glo_Avg": "ghi",
        "I_dif_Avg": "dhi",
        # "I-UV": "uv",
        "AirTC_Avg": "tdb",
        "RH_Avg": "rh",
        "WS_ms_Avg": "ws",
        "WindDir": "wd",
        "CS106_PB_Avg": "p_atm",
        "Rain_mm_Tot": "rain_acc"
    }

    variables_types = {
        "dni":  "float64",
        "ghi":  "float64",
        "dhi":  "float64",
        # "uv":   "float64",
        "tdb":  "float64",
        "rh":   "float64",
        "ws":   "float64",
        "wd":   "float64",
        "p_atm": "float64",
        "rain_acc": "float64",
    } 

    column_names = list(variables)

    min_year = 2001

    # 1️  Read file — skip device-metadata rows, keep only desired columns,
    df = pd.read_csv(
        filepath,
        skiprows=[0, 2, 3],    # rows with logger headers / units
        usecols=column_names,  # raw column names or positions
        low_memory=False
    )
    # 2️  Rename raw logger headers to canonical names (e.g. 'WS[m/s]' → 'ws').
    df.rename(columns=variables, inplace=True)

    # 3 Convert col timestamp to datetime and set to index 
    df.timestamp = pd.to_datetime(
        df.timestamp, 
        format='%Y-%m-%d %H:%M:%S')
    df.set_index('timestamp',inplace=True)


    # 4  Drop records earlier than the minimum year allowed.
    df = df[df.index.year >= 2020]

    # 5  Enforce expected dtypes (all numeric variables to float64, etc.).
    df = df.astype(variables_types, errors="raise")

    # 6  Remove duplicate timestamps and duplicate full rows.
    df = df[~df.index.duplicated(keep="first")]
    df = df.drop_duplicates()

    # 7  Ensure chronological order.
    df.sort_index(inplace=True)

    return df