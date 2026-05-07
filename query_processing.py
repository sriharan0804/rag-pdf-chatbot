class QueryProcessor:

    def clean_query(self, query):

        return query.strip().lower()

    def process(self, query):
        
        return self.clean_query(query)