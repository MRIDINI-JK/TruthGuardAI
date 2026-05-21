import wikipedia


def generate_answer(question):

    try:

        # SEARCH TOPIC
        results = wikipedia.search(question)

        if len(results) == 0:

            return {
                "answer": "No answer found.",
                "sources": [],
                "summary": "No matching topic found."
            }

        topic = results[0]

        # GET SUMMARY
        summary = wikipedia.summary(
            topic,
            sentences=3
        )

        # GET PAGE
        page = wikipedia.page(topic)

        return {
            "answer": summary,

            "sources": [
                {
                    "title": page.title,
                    "url": page.url
                }
            ],

            "summary": (
                f"Verified using Wikipedia article: "
                f"{page.title}"
            )
        }

    except Exception as e:

        return {
            "answer": str(e),
            "sources": [],
            "summary": "Failed to fetch information."
        }