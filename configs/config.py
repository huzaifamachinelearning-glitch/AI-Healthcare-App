from pathlib import Path

# =====================================================
# Base Directory
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

# =====================================================
# Data
# =====================================================

DATA_PATH = BASE_DIR / "data" / "raw" / "healthcare_dataset_v2.csv"

# =====================================================
# Artifacts
# =====================================================

ARTIFACTS_DIR = BASE_DIR / "artifacts"

ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)

PIPELINE_PATH = ARTIFACTS_DIR / "pipeline.pkl"

TARGET_ENCODER_PATH = ARTIFACTS_DIR / "target_encoder.pkl"

# =====================================================
# Reports
# =====================================================

REPORTS_DIR = BASE_DIR / "reports"

REPORTS_DIR.mkdir(parents=True, exist_ok=True)

# =====================================================
# Training Configuration
# =====================================================

RANDOM_STATE = 42

TEST_SIZE = 0.20

TARGET_COLUMN = "disease"

# =====================================================
# Data Paths
# =====================================================

RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "healthcare_dataset_v2.csv"

DATA_PATH = RAW_DATA_PATH