from google import genai
import birdnet
import moviepy

"""
Steps we are going to follow
1. Open Program
2. Import required Libraries
3. Request File for Input
4. Sanatize Input
5. Send Input to BirdNET
6. Receive Output from BirdNET
7. Given the BirdNET Output, we must do a few things
    a. Send species to iNaturalist API to get images of the species
    b. Send species to AAA API to get more information about the species (should be max level of detail)
    c. Send species either back to BirdNET to get an audio clip *or* send to BBB API for audio clip
8. Feed information to Gemini API
    a. Send species name and gathered information from AAA
    b. Send Role Prompting to Gemini API to get a detailed description of the species with desired specificity of detail
"""

def sanitize_input(audio_file_path):
    # Check if the file exists and is a valid audio file
    try:
        audio_clip = moviepy.editor.AudioFileClip(audio_file_path)
        return audio_clip
    except Exception as e:
        print(f"Error: {e}")


def get_bird_species_info(audio_file_path):
    # audio_clip = sanitize_input(audio_file_path)

    # base install
    model_onnx = birdnet.load("acoustic", "3.0", "onnx")
    predictions_onnx = model_onnx.predict(audio_file_path)
    print(f"Predictions from BirdNET: {predictions_onnx}")
    print(type(predictions_onnx))

    if hasattr(predictions_onnx, "to_dataframe"):
        df = predictions_onnx.to_dataframe()
        print("Columns:", list(df.columns))
        print(df.head())
        iloc = df.iloc[0]
        return iloc['species_name']
    # birdSpecies = predictions_onnx[0]['species']
    # return birdSpecies

def main():
    # client = genai.Client()

    # rolePrompting = """  """
    # print("We have entered into main function of Kingfisher.py")
    # interaction = client.interactions.create(
    #     model="gemini-3.8-flash",
    #     input="Hello! Please say Hi back so that I know I have successfully connected to the Gemini API. Then, please provide a detailed description of the Kingfisher bird species, including its habitat, diet, behavior, and any interesting facts. Please ensure that the information is accurate and well-researched.",
    # )
    # print(interaction.output_text)
    # print("We have exited the main function of Kingfisher.py")

    birdSpecies = get_bird_species_info("./sounds/tawny.wav")
    print(f"Identified Bird Species: {birdSpecies}")

if __name__ == "__main__":
    main()