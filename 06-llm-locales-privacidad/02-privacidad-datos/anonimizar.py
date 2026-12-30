from presidio_analyzer import AnalyzerEngine
from presidio_analyzer.nlp_engine import NlpEngineProvider
from presidio_anonymizer import AnonymizerEngine

proveedor = NlpEngineProvider(conf_file="idiomas.yml")
analizador = AnalyzerEngine(
    nlp_engine=proveedor.create_engine(), supported_languages=["es"]
)
texto = (
    "El cliente Juan García, DNI 12345678Z, escribe a juan@example.com "
    "desde el 612345678 sobre el pedido BRJ-2025-0142."
)
hallazgos = analizador.analyze(text=texto, language="es")
for h in sorted(hallazgos, key=lambda h: h.start):
    print(h.entity_type, texto[h.start:h.end])
limpio = AnonymizerEngine().anonymize(text=texto, analyzer_results=hallazgos)
print("Limpio:", limpio.text)
