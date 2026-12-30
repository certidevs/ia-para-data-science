from presidio_analyzer import AnalyzerEngine, Pattern, PatternRecognizer
from presidio_analyzer.nlp_engine import NlpEngineProvider
from presidio_analyzer.predefined_recognizers import PhoneRecognizer
from presidio_anonymizer import AnonymizerEngine

proveedor = NlpEngineProvider(conf_file="idiomas.yml")
analizador = AnalyzerEngine(
    nlp_engine=proveedor.create_engine(), supported_languages=["es"]
)
analizador.registry.add_recognizer(
    PhoneRecognizer(supported_language="es", supported_regions=["ES"])
)
patron = Pattern(name="pedido", regex=r"BRJ-\d{4}-\d{4}", score=0.9)
analizador.registry.add_recognizer(
    PatternRecognizer(
        supported_entity="PEDIDO", supported_language="es", patterns=[patron]
    )
)
textos = [
    "El cliente Juan García, DNI 12345678Z, escribe a juan@example.com "
    "desde el 612345678 sobre el pedido BRJ-2025-0142.",
    "La del tercero izquierda de la calle Mayor, en Jaca, que compró "
    "las botas el lunes, está enfadada.",
]
anonimizador = AnonymizerEngine()
for texto in textos:
    hallazgos = analizador.analyze(text=texto, language="es")
    print(anonimizador.anonymize(text=texto, analyzer_results=hallazgos).text)
