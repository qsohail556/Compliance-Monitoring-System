import spacy

nlp = spacy.load("en_core_web_sm")

print("spaCy Installed Successfully")

SUSPICIOUS_KEYWORDS = [
    "delete",
    "audit",
    "hide",
    "secret",
    "confidential",
    "fake",
    "manipulate",
    "insider"
]


class CommunicationAgent:

    def analyze(self, message):

        doc = nlp(message)   

        flags = []

        risk_score = 0

        for token in doc:

            word = token.text.lower()
           

            if word in SUSPICIOUS_KEYWORDS:
                flags.append(word)
                risk_score += 20

        if risk_score >= 80:
            risk = "Critical"
        elif risk_score >= 50:
            risk = "High"
        elif risk_score >= 20:
            risk = "Medium"
        else:
            risk = "Low"

        return {
            "flags": flags,
            "risk_score": risk_score,
            "risk": risk
        }

# // testing
if __name__ == "__main__":

    agent = CommunicationAgent()

    message = """
    Please delete these records before the audit.
    Keep this confidential.
    """

    result = agent.analyze(message)

    print(result)        