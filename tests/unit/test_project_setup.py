from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def test_required_directories_exist() -> None:
    """Verify that the initial project directories exist."""

    required_directories = [
        "agents",
        "backend",
        "datasets",
        "docs",
        "infrastructure",
        "monitoring",
        "rag",
        "services",
        "tests",
        "workflows",
    ]

    missing_directories = [
        directory
        for directory in required_directories
        if not (PROJECT_ROOT / directory).is_dir()
    ]

    assert (
        not missing_directories
    ), f"Missing required directories: {missing_directories}"


def test_required_documentation_exists() -> None:
    """Verify that the initial project documents exist."""

    required_files = [
        "README.md",
        "docs/PROJECT_VISION.md",
        "docs/ARCHITECTURE.md",
        "docs/ROADMAP.md",
        "docs/REQUIREMENTS.md",
        "docs/PROGRESS_TRACKER.md",
        "docs/adr/ADR-001-orchestration-framework.md",
    ]

    missing_files = [
        filename
        for filename in required_files
        if not (PROJECT_ROOT / filename).is_file()
    ]

    assert not missing_files, f"Missing required files: {missing_files}"
