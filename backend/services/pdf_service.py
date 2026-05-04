"""
PDF Service - pdflatex subprocess handling with error recovery
Compiles LaTeX to PDF and handles compilation failures gracefully
"""
import subprocess
import tempfile
import os
from pathlib import Path
from typing import Tuple, Optional


class PDFService:
    """Service for compiling LaTeX to PDF"""
    
    def __init__(self, latex_compiler: str = "pdflatex"):
        self.latex_compiler = latex_compiler
    
    def compile_latex_to_pdf(
        self, 
        latex_source: str,
        temp_dir: Optional[str] = None
    ) -> Tuple[bool, Optional[bytes], str]:
        """
        Compile LaTeX source to PDF
        
        Returns:
            (success: bool, pdf_bytes: Optional[bytes], message: str)
            - If success: (True, pdf_bytes, "")
            - If failure: (False, None, "error_message_with_log_excerpt")
        """
        if temp_dir is None:
            temp_dir = tempfile.mkdtemp(prefix="compilecv_")
        
        try:
            temp_path = Path(temp_dir)
            tex_file = temp_path / "resume.tex"
            pdf_file = temp_path / "resume.pdf"
            
            # Write LaTeX source
            tex_file.write_text(latex_source, encoding="utf-8")
            
            # Run pdflatex
            result = subprocess.run(
                [self.latex_compiler, "-interaction=nonstopmode", "-output-directory", str(temp_path), str(tex_file)],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            # Check for success
            if result.returncode == 0 and pdf_file.exists():
                pdf_bytes = pdf_file.read_bytes()
                return True, pdf_bytes, ""
            
            # Compilation failed - extract error
            error_message = self._extract_error(result.stdout or result.stderr)
            return False, None, error_message
        
        except subprocess.TimeoutExpired:
            return False, None, "LaTeX compilation timed out after 30 seconds."
        except Exception as e:
            return False, None, f"Compilation error: {str(e)}"
        finally:
            # Optional: clean up temp directory (keep for debugging if needed)
            pass
    
    @staticmethod
    def _extract_error(log_output: str) -> str:
        """Extract meaningful error from pdflatex log"""
        lines = log_output.split("\n")
        
        # Look for error lines
        for i, line in enumerate(lines):
            if "! " in line:  # LaTeX error indicator
                error_line = line
                # Try to get context lines
                context = []
                if i > 0:
                    context.append(lines[i - 1])
                context.append(error_line)
                if i + 1 < len(lines):
                    context.append(lines[i + 1])
                
                error_excerpt = "\n".join(context)
                return f"LaTeX compilation failed:\n{error_excerpt}\n\nOpen your .tex file in Overleaf to debug: https://www.overleaf.com/docs"
        
        # Fallback: return first few non-empty lines
        relevant_lines = [l for l in lines if l.strip()][-5:]
        return f"LaTeX compilation failed. Log excerpt:\n{chr(10).join(relevant_lines)}"


def get_pdf_service() -> PDFService:
    """Get PDF service instance"""
    return PDFService()
