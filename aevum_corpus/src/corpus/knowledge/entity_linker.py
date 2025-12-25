import scispacy
import spacy

class MedicalEntityLinker:
    """
    Normalizes 'Street Medical' terms to Clinical Standards.
    Maps: 'High Blood Pressure' -> 'Hypertension' (UMLS: C0020538).
    """
    def __init__(self):
        # Uses the specialized 'en_core_sci_lg' model for biomedical NER
        self.nlp = spacy.load("en_core_sci_lg")
        self.nlp.add_pipe("scispacy_linker", config={"resolve_abbreviations": True, "linker_name": "umls"})

    def expand_query(self, query: str) -> str:
        doc = self.nlp(query)
        entities = [ent.text for ent in doc.ents]
        # Expand query: "Glucose" -> "Glucose, Blood Sugar, Serum Glucose"
        synonyms = []
        linker = self.nlp.get_pipe("scispacy_linker")
        for ent in doc.ents:
            for alias in ent._.kb_ents[:2]: # Get top 2 clinical aliases
                synonyms.append(linker.kb.cui_to_entity[alias[0]].canonical_name)
        
        expanded = f"{query} ({', '.join(set(synonyms))})"
        return expanded