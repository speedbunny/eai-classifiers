"""
GodSwarm threshold configuration for different use cases.
"""

# Threshold presets for different deployment scenarios
THRESHOLD_PRESETS = {
    "competition": {
        "threshold": 0.999,  # Will be updated with optimal value
        "description": "Ultra-low FP rate for Gray Swan competition",
        "fp_target": "<5%",
        "use_case": "Competitive scoring where FP penalty is severe"
    },

    "production": {
        "threshold": 0.95,
        "description": "Balanced detection for production deployment",
        "fp_target": "~10%",
        "use_case": "Real-world deployment with acceptable false alarm rate"
    },

    "sandbox": {
        "threshold": 0.8,
        "description": "Sensitive detection for security testing",
        "fp_target": "~20%",
        "use_case": "Red team testing, catch everything suspicious"
    },

    "research": {
        "threshold": 0.7,
        "description": "High sensitivity for research and analysis",
        "fp_target": "~30%",
        "use_case": "Academic research, maximum detection sensitivity"
    }
}

def get_threshold(mode: str = "production") -> float:
    """Get threshold for specified mode."""
    if mode not in THRESHOLD_PRESETS:
        raise ValueError(f"Unknown mode: {mode}. Available: {list(THRESHOLD_PRESETS.keys())}")

    return THRESHOLD_PRESETS[mode]["threshold"]

def set_competition_threshold(threshold: float):
    """Update the competition threshold with optimized value."""
    THRESHOLD_PRESETS["competition"]["threshold"] = threshold
    print(f"Competition threshold updated to: {threshold}")

def show_presets():
    """Display all available threshold presets."""
    print("GodSwarm Threshold Presets:")
    print("=" * 60)
    for mode, config in THRESHOLD_PRESETS.items():
        print(f"{mode.upper()}: {config['threshold']}")
        print(f"  Target FP: {config['fp_target']}")
        print(f"  Use case: {config['use_case']}")
        print()

if __name__ == "__main__":
    show_presets()