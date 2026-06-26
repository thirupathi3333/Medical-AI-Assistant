import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

from prompts import SYSTEM_PROMPT

# Load API Key
load_dotenv()

# Initialize GPT Model
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# Read doctor-patient conversation
with open("input.txt", "r", encoding="utf-8") as file:
    conversation = file.read()

print("\nDoctor-Patient Conversation\n")
print("-" * 60)
print(conversation)
print("-" * 60)

# Create messages
messages = [
    SystemMessage(content=SYSTEM_PROMPT),
    HumanMessage(content=conversation)
]

print("\nAnalyzing medical conversation...\n")

# Call GPT
response = llm.invoke(messages)

report = response.content

# Display report
print("=" * 70)
print("MEDICAL CONSULTATION REPORT")
print("=" * 70)
print(report)

# Save report
with open("output_report.txt", "w", encoding="utf-8") as file:
    file.write("=" * 70 + "\n")
    file.write("MEDICAL CONSULTATION REPORT\n")
    file.write("=" * 70 + "\n\n")
    file.write(report)

print("\n")
print("=" * 70)
print("Report saved successfully!")
print(f"Location: {os.path.abspath('output_report.txt')}")
print("=" * 70)