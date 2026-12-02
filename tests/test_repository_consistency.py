from tools.check_repository_consistency import main


def test_repository_artifacts_are_consistent() -> None:
    assert main() == 0
