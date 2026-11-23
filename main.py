from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="THIS IS WHERE WE ARE TO TALK TO THE MODEL ABOUT BIRDS. WHAT DO WE SAY?"
)
print(interaction.output_text)

