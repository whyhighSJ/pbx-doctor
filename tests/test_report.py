from pbx_doctor.models import CheckResult, RunReport
from pbx_doctor.report import render_json, render_markdown, render_text


def sample_report():
    return RunReport.create(
        tool_version="0.1.0",
        operating_system="Test OS",
        python_version="3.12.0",
        local_ip="192.0.2.10",
        target_host="pbx.example.test",
        checks=[CheckResult("DNS test", "PASS", "Resolved")],
        limitations=["Not a full SIP test."],
    )


def test_json_report_contains_checks():
    assert '"name": "DNS test"' in render_json(sample_report())


def test_markdown_report_contains_limitations():
    assert "## Limitations" in render_markdown(sample_report())


def test_text_report_contains_summary():
    assert "SUMMARY" in render_text(sample_report())
