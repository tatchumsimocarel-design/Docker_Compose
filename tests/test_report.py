from scripts.analyze import generate_report


def test_full_availability_report():

    stats = {
        "8.8.8.8": {"UP": 10, "DOWN": 0}
    }

    report = generate_report(stats)

    assert "Host: 8.8.8.8" in report
    assert "Total checks: 10" in report
    assert "Successful checks: 10" in report
    assert "Failed checks: 0" in report
    assert "Availability: 100.00%" in report


def test_unavailable_host_report():

    stats = {
        "192.0.2.1": {"UP": 0, "DOWN": 10}
    }

    report = generate_report(stats)

    assert "Availability: 0.00%" in report
    assert "Failed checks: 10" in report


def test_partial_availability_report():

    stats = {
        "1.1.1.1": {"UP": 8, "DOWN": 2}
    }

    report = generate_report(stats)

    assert "Total checks: 10" in report
    assert "Successful checks: 8" in report
    assert "Failed checks: 2" in report
    assert "Availability: 80.00%" in report


def test_multiple_hosts_report():

    stats = {
        "8.8.8.8": {"UP": 10, "DOWN": 0},
        "192.0.2.1": {"UP": 0, "DOWN": 10}
    }

    report = generate_report(stats)

    assert "Host: 8.8.8.8" in report
    assert "Host: 192.0.2.1" in report
    assert "Availability: 100.00%" in report
    assert "Availability: 0.00%" in report


def test_empty_report():

    report = generate_report({})

    assert "NETWORK MONITORING REPORT" in report
    assert "Host:" not in report
