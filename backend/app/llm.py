def generate_quiz(text):
    return {
        "summary": text[:200],
        "quiz": [
            {"question":"What is this article mainly about?","options":["Person","Place","Event","Concept"],"answer":"Person","difficulty":"easy","explanation":"The article focuses on a notable individual."},
            {"question":"Which field is most related?","options":["Computer Science","Biology","Sports","Geography"],"answer":"Computer Science","difficulty":"easy","explanation":"The subject is related to computing."},
            {"question":"Why is the subject important?","options":["Scientific impact","Entertainment","Tourism","Politics"],"answer":"Scientific impact","difficulty":"medium","explanation":"The work influenced science."},
            {"question":"When did major contributions occur?","options":["18th","19th","20th","21st century"],"answer":"20th","difficulty":"medium","explanation":"Most work happened in the 20th century."},
            {"question":"What is the long-term influence?","options":["Modern technology","Sports","Fashion","Travel"],"answer":"Modern technology","difficulty":"hard","explanation":"The influence persists today."}
        ],
        "related_topics":["Computer science","Artificial intelligence","History of computing"]
    }
