import pytest

from scripts.analyze import read_monitoring_data


def test_valid_csv(tmp_path):

    log_file = tmp_path / "monitoring.csv"

    log_file.write_text(
        "timestamp,host,status\n"
        "2026-12-31 10:00:00,8.8.8.8,UP\n"
        "2026-12-31 10:05:00,8.8.8.8,UP\n"
        "2026-12-31 10:10:00,8.8.8.8,DOWN\n"
    )

    stats = read_monitoring_data(log_file)

    assert stats == {
        "8.8.8.8": {"UP": 2, "DOWN": 1}
    }


def test_multiple_hosts(tmp_path):

    log_file = tmp_path / "monitoring.csv"

    log_file.write_text(
        "timestamp,host,status\n"
        "2026-12-31 10:00:00,8.8.8.8,UP\n"
        "2026-12-31 10:00:00,1.1.1.1,DOWN\n"
    )

    stats = read_monitoring_data(log_file)

    assert stats == {
        "8.8.8.8": {"UP": 1, "DOWN": 0},
        "1.1.1.1": {"UP": 0, "DOWN": 1}
    }


def test_empty_csv(tmp_path):

    log_file = tmp_path / "monitoring.csv"

    log_file.write_text("timestamp,host,status\n")

    assert read_monitoring_data(log_file) == {}


def test_invalid_status(tmp_path):

    log_file = tmp_path / "monitoring.csv"

    log_file.write_text(
        "timestamp,host,status\n"
        "2026-12-31 10:00:00,8.8.8.8,UNKNOWN\n"
    )

    with pytest.raises(ValueError):
        read_monitoring_data(log_file)


def test_missing_file(tmp_path):

    log_file = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        read_monitoring_data(log_file)
