"""
Tests for PDF service
Run with: pytest backend/tests/test_pdf_service.py
Note: Requires pdflatex to be installed
"""
import pytest
from services.pdf_service import PDFService


@pytest.fixture
def pdf_service():
    """PDF service fixture"""
    return PDFService()


def test_compile_valid_latex(pdf_service):
    """Test compiling valid LaTeX"""
    valid_latex = r"""
\documentclass{article}
\usepackage[margin=1in]{geometry}
\begin{document}
\section*{Test}
Hello world!
\end{document}
"""
    success, pdf_bytes, message = pdf_service.compile_latex_to_pdf(valid_latex)
    assert success is True
    assert pdf_bytes is not None
    assert len(pdf_bytes) > 0
    assert message == ""


def test_compile_invalid_latex(pdf_service):
    """Test compiling invalid LaTeX returns error"""
    invalid_latex = r"""
\documentclass{article}
\begin{document}
\undefined_command{test}
\end{document}
"""
    success, pdf_bytes, message = pdf_service.compile_latex_to_pdf(invalid_latex)
    assert success is False
    assert pdf_bytes is None
    assert len(message) > 0
    assert "Overleaf" in message or "error" in message.lower()


def test_error_extraction(pdf_service):
    """Test that error messages are human-readable"""
    # Sample pdflatex error output
    error_log = """
! Undefined control sequence.
<recently read> \\undefined_command

l.5 \\undefined_command{test}
"""
    error_msg = pdf_service._extract_error(error_log)
    assert "Undefined" in error_msg or "error" in error_msg.lower()
