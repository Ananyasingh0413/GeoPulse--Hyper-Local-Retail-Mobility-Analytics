
import json
from pathlib import Path

from .data_loader import load_gps_data, load_store_data
from .validation import validate_gps_data
from .store_validation import validate_store_data
from .catchment import analyze_catchments


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUTS_DIR = PROJECT_ROOT / "outputs"


def find_validation_issues(results, dataset_name):
    """Identify data quality problems."""

    issues = []

    if results.get("missing_columns"):
        issues.append(
            f"{dataset_name}: Missing columns "
            f"{results['missing_columns']}"
        )

    missing_values = results.get("missing_values", {})
    if any(count > 0 for count in missing_values.values()):
        issues.append(f"{dataset_name}: Missing values found")

    for key, value in results.items():
        if key not in ("missing_columns", "missing_values"):
            if isinstance(value, (int, float)) and value > 0:
                issues.append(f"{dataset_name}: {key} = {value}")

    return issues


def run_pipeline(output_dir=None):
    """Run the complete GeoPulse spatial analysis pipeline."""

    output_dir = Path(output_dir) if output_dir else OUTPUTS_DIR
    output_dir.mkdir(parents=True, exist_ok=True)

    print("Starting GeoPulse Pipeline...")

    # 1. Load datasets
    gps = load_gps_data()
    stores = load_store_data()

    print(f"GPS records loaded: {len(gps)}")
    print(f"Stores loaded: {len(stores)}")

    # 2. Validate datasets
    gps_validation = validate_gps_data(gps)
    store_validation = validate_store_data(stores)

    issues = []
    issues.extend(
        find_validation_issues(gps_validation, "GPS")
    )
    issues.extend(
        find_validation_issues(store_validation, "Stores")
    )

    validation_report = {
        "gps_validation": gps_validation,
        "store_validation": store_validation,
        "status": "FAILED" if issues else "PASSED",
        "issues": issues
    }

    report_path = output_dir / "day19_validation_report.json"

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(validation_report, file, indent=4, default=int)

    if issues:
        raise ValueError(
            "Data validation failed: " + "; ".join(issues)
        )

    print("Data validation: PASSED")

    # 3. Spatial catchment analysis
    distances, summary = analyze_catchments(gps, stores)

    # 4. Save outputs
    distances.to_csv(
        output_dir / "day19_spatial_analysis.csv",
        index=False
    )

    summary.to_csv(
        output_dir / "day19_catchment_summary.csv",
        index=False
    )

    # 5. Generate execution summary
    result = {
        "status": "SUCCESS",
        "total_gps_records": len(gps),
        "total_stores": len(stores),
        "total_spatial_records": len(distances),
        "devices_within_500m": int(
            distances.loc[
                distances["Within_Catchment"], "DeviceID"
            ].nunique()
        ),
        "stores_analyzed": len(summary),
        "output_directory": str(output_dir)
    }

    with open(
        output_dir / "day19_pipeline_summary.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(result, file, indent=4)

    print("\nGeoPulse Pipeline Completed!")
    print(result)

    return result


if __name__ == "__main__":
    run_pipeline()
