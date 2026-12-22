from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnableBranch

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.7)

classifier_prompt = ChatPromptTemplate.from_template(
    "Classify the topic as either Tech or General. "
    "Reply with only one word: Tech or General.\n\nTopic: {topic}"
)
classifier_chain = classifier_prompt | llm | StrOutputParser()

tech_prompt = ChatPromptTemplate.from_template(
    "Write a professional LinkedIn post about this technology topic: {topic}.\n"
    "Write the post in {language}.\n"
    "Use 2 to 4 short paragraphs with a professional and engaging tone.\n"
    "End with a thoughtful question or a call to action."
)
general_prompt = ChatPromptTemplate.from_template(
    "Write a professional LinkedIn post about this topic: {topic}.\n"
    "Write the post in {language}.\n"
    "Use 2 to 4 short paragraphs with a professional and engaging tone.\n"
    "End with a thoughtful question or a call to action."
)
tech_chain = tech_prompt | llm | StrOutputParser()
general_chain = general_prompt | llm | StrOutputParser()

def route(inputs):
    category = classifier_chain.invoke({"topic": inputs["topic"]}).strip()
    print("Classified as:", category)
    return {"topic": inputs["topic"], "language": inputs["language"], "category": category}

branch = RunnableBranch(
    (lambda x: "tech" in x["category"].lower(), tech_chain),
    general_chain,
)

agent = RunnableLambda(route) | branch

def generate_post(topic, language):
    return agent.invoke({"topic": topic, "language": language})

if __name__ == "__main__":
    print("Example 1: Tech topic in English")
    print(generate_post("AI in Healthcare", "English"))
    print()
    print("Example 2: General topic in Bengali")
    print(generate_post("Work-Life Balance", "Bengali"))
