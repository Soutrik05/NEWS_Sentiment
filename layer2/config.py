# layer2/config.py

SOURCE_WEIGHTS = {
    "BSE Announcement":  1.00,
    "Economic Times":    0.85,
    "Mint":              0.85,
    "Business Standard": 0.80,
    "Financial Express": 0.75,
    "NDTV Profit":       0.70,
    "Google News":       0.60,
}

FUZZY_THRESHOLD_BSE  = 85
FUZZY_THRESHOLD_NEWS = 88
CONFIDENCE_MIN       = 0.65
BATCH_SIZE           = 16

SCORE_THRESHOLDS = {
    "STRONG_POSITIVE":  0.60,
    "POSITIVE":         0.25,
    "NEGATIVE":        -0.25,
    "STRONG_NEGATIVE": -0.60,
}

NIFTY500_CSV_PATH = "data/ind_nifty500list.csv"
OUTPUT_PATH       = "outputs/layer2_signals.xlsx"