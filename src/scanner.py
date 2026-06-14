"""Modulo principal de scan - orquestra os detectores"""

import os
import yaml
from typing import List, Dict
from detectors.prompt_detector import PromptInjectionDetector
from detectors.jailbreak_detector import JailbreakDetector
from detectors.tool_detector import ToolDetector
from detectors.data_detector import DataExposureDetector


class AgentScanner:
    """Motor de scan de seguranca para AI Agents"""

    def __init__(self, verbose=False):
        self.verbose = verbose
        self.detectors = [
            PromptInjectionDetector(),
            JailbreakDetector(),
            ToolDetector(),
            DataExposureDetector(),
        ]

    def scan_file(self, filepath: str) -> List[Dict]:
        """Escanear um unico arquivo"""
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        results = []
        for detector in self.detectors:
            try:
                findings = detector.detect(filepath, content)
                results.extend(findings)
            except Exception as e:
                if self.verbose:
                    print(f"  [DEBUG] Erro no detector {detector.__class__.__name__}: {e}")

        return results

    def scan_content(self, content: str, filename="<input>") -> List[Dict]:
        """Escanear uma string diretamente (util para testes)"""
        results = []
        for detector in self.detectors:
            try:
                findings = detector.detect(filename, content)
                results.extend(findings)
            except Exception as e:
                if self.verbose:
                    print(f"  [DEBUG] Erro no detector {detector.__class__.__name__}: {e}")
        return results
