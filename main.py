from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🔹 HR Dataset
questions = [
    "leave policy",
    "how many leaves",
    "working hours",
    "holidays",
    "maternity leave",
    "company policy",
    "code of conduct"
]

answers = [
    "Employees get 12 casual leaves and 10 sick leaves.",
    "Total 22 leaves are allowed per year.",
    "Working hours are 9 AM to 6 PM.",
    "There are 10 public holidays.",
    "Maternity leave is 6 months.",
    "Company policies include leave, conduct and work rules.",
    "Employees must behave professionally."
]

# 🔹 Vectorization
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(questions)

# 🔹 Chatbot function
def chatbot(user_input):
    user_vec = vectorizer.transform([user_input.lower()])
    similarity = cosine_similarity(user_vec, X)
    index = similarity.argmax()

    if similarity.max() < 0.3:
        return "Sorry, I don't understand."

    return answers[index]

# 🔹 API
class Query(BaseModel):
    message: str

@app.post("/chat")
def chat(q: Query):
    response = chatbot(q.message)
    return {"reply": response}