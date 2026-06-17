class RAGPipeline:
    def __init__(self):
        self.documents = []

    def add_document(self, text : str):
        self.documents.append(text)

    def retrieve(self,query :str):
        # aaile simple retrieval paxi yeslai upgrade with embeddings and faiss
        if not self.documents:
            return []

        # aaile placeholder ho bas

        return self.documents

    def generate_answer(self,query : str):
        context = self.retrieve(query)

        if not context:
            return "No documents found in the system"
        return f"""
                Query : {query}

                Answer (based on the retrieved context) :
                {context}
                """

