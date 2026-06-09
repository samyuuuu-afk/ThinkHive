from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine

analyzer = AnalyzerEngine()
anonymizer = AnonymizerEngine()

def mask_pii(text: str, language: str = "en") -> tuple[str, list]:
    results = analyzer.analyze(text=text, language=language)
    entities_found = [r.entity_type for r in results]
    anonymized = anonymizer.anonymize(text=text, analyzer_results=results)
    return anonymized.text, entities_found
