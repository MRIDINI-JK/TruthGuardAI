import wikipedia

def fetch_wikipedia(query):

    try:
        summary = wikipedia.summary(
            query,
            sentences=3
        )

        return summary

    except:
        return "No evidence found." 