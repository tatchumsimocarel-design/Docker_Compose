from scripts.analyze import read_monitoring_data
from scripts.analyze import generate_report
from scripts import analyze


def test_complete_monitoring_pipeline(tmp_path):

    log_file = tmp_path / "monitoring.csv"

    log_file.write_text(
        "timestamp,host,status\n"
        "2026-12-31 10:00:00,8.8.8.8,UP\n"
        "2026-12-31 10:05:00,8.8.8.8,UP\n"
        "2026-12-31 10:10:00,8.8.8.8,UP\n"
        "2026-12-31 10:15:00,8.8.8.8,DOWN\n"
        "2026-12-31 10:00:00,192.0.2.1,DOWN\n"
        "2026-12-31 10:05:00,192.0.2.1,DOWN\n"
    )

    stats = read_monitoring_data(log_file)

    report = generate_report(stats)

    assert stats["8.8.8.8"] == {"UP": 3, "DOWN": 1}
    assert stats["192.0.2.1"] == {"UP": 0, "DOWN": 2}

    assert "Host: 8.8.8.8" in report
    assert "Availability: 75.00%" in report

    assert "Host: 192.0.2.1" in report
    assert "Availability: 0.00%" in report


def test_main_execution(tmp_path, monkeypatch, capsys):

    log_file = tmp_path / "monitoring.csv"

    log_file.write_text(
        "timestamp,host,status\n"
        "2026-12-31 10:00:00,127.0.0.1,UP\n"
    )

    monkeypatch.setattr(analyze, "LOG_FILE", log_file)

    analyze.main()

    output = capsys.readouterr().out

    assert "NETWORK MONITORING REPORT" in output
    assert "Host: 127.0.0.1" in output
    assert "Availability: 100.00%" in output
def test_script_execution(tmp_path, capsys):

    import runpy
    import shutil
    from pathlib import Path

    scripts_dir = tmp_path / "scripts"
    logs_dir = tmp_path / "logs"

    scripts_dir.mkdir()
    logs_dir.mkdir()

    source = (
        Path(__file__).resolve().parents[1]
        / "scripts"
        / "analyze.py"
    )

    script = scripts_dir / "analyze.py"

    shutil.copy(source, script)

    log_file = logs_dir / "monitoring.csv"

    log_file.write_text(
        "timestamp,host,status\n"
        "2026-12-31 10:00:00,127.0.0.1,UP\n"
    )

    runpy.run_path(str(script), run_name="__main__")

    output = capsys.readouterr().out

    assert "NETWORK MONITORING REPORT" in output
    assert "Host: 127.0.0.1" in output
    assert "Availability: 100.00%" in output
