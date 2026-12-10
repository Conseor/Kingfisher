import copy
from google import genai
import birdnet
import moviepy
from term_image.image import from_file, from_url
from pyinaturalist import get_observations
from pathlib import Path
import os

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
    if not os.path.isfile(audio_file_path):
        raise FileNotFoundError(f"The file {audio_file_path} does not exist.")
    if not audio_file_path.lower().endswith(('.wav', '.mp3')):
        raise ValueError(f"The file {audio_file_path} is not a valid audio file. Please provide a .wav or .mp3 file.")
    return audio_file_path


def scientific_and_common_name(species_name):
    list = species_name.split("_")
    return {
        "scientific_name": list[0],
        "common_name": list[1]
    }

def get_bird_image(species_name):
    # Placeholder function to get bird image from iNaturalist API
    # Implement the actual API call here
    # Search for research-grade bird observations with photos
    response = get_observations(
        taxon_name=species_name,  # Common or scientific name
        quality_grade="research",
        photos=True,
        per_page=1
    )
    # Extract image URLs from the results
    for obs in response["results"]:
        species = obs.get("taxon", {}).get("preferred_common_name", "Unknown")
        for photo in obs.get("photos", []):
            # Default URL is usually square/small; replace 'square' for higher resolution
            medium_url = photo["url"].replace("square", "medium")
            original_url = photo["url"].replace("square", "original")
            
            print(f"Species: {species}")
            print(f"Medium: {medium_url}")
            print(f"Original: {original_url}\n")
            return original_url  # Return the original URL of the first image found

def print_bird_image(url):
    # Display directly from a URL
    web_img = from_url(url)
    web_img.draw()


def get_bird_audio(species_name):
    # Placeholder function to get bird audio from BirdNET or BBB API
    # Implement the actual API call here
    return None

# Returns info gathered from BirdNET breakdown of audio through a dataframe (here, the most likely species iloc is returned)
def get_bird_species_info(audio_file_path):
    # audio_clip = sanitize_input(audio_file_path)
    audio_clip = audio_file_path  # Assuming the file is already sanitized and valid

    # base install
    model_onnx = birdnet.load("acoustic", "3.0", "onnx")
    predictions_onnx = model_onnx.predict(audio_clip)
    # print(f"Predictions from BirdNET: {predictions_onnx}")
    # print(type(predictions_onnx))

    if hasattr(predictions_onnx, "to_dataframe"):
        df = predictions_onnx.to_dataframe()
        # print("Columns:", list(df.columns))
        # print(df.head())
        iloc = copy.deepcopy(df.iloc[0])
        return iloc
        # return iloc['species']
    # birdSpecies = predictions_onnx[0]['species']
    # return birdSpecies

def process_user_request():
    # Placeholder function to process user request
    # Implement the actual logic here
    pass

def clean_up_resources():
    # Placeholder function to clean up resources
    # Implement the actual logic here
    
    # delete files submitted in the ./uploads directory
    upload_dir = Path("./uploads")
    if upload_dir.exists() and upload_dir.is_dir():
        for file in upload_dir.iterdir():
            if file.is_file():
                file.unlink()  # Delete the file
    pass

def call_gemini_api(species_name, additional_info):
    # Placeholder function to call Gemini API
    # Implement the actual API call here
    client = genai.Client()

    rolePrompting = """  """
    interaction = client.interactions.create(
        model="gemini-3.8-flash",
        input=f"Hello! Please say Hi back so that I know I have successfully connected to the Gemini API. Then, please provide a detailed description of the {species_name} bird species, including its habitat, diet, behavior, and any interesting facts. Please ensure that the information is accurate and well-researched. Additional information: {additional_info}",
    )
    return interaction.output_text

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

    predictedBirdInformation = get_bird_species_info("./sounds/bcchic.wav")
    birdSpecies = scientific_and_common_name(predictedBirdInformation['species_name'])

    print(f"Identified Bird Species\n\tScientific Name: {birdSpecies['scientific_name']}\n\tCommon Name: {birdSpecies['common_name']}\n\tConfidence: {predictedBirdInformation['confidence']}")
    imageUrl = get_bird_image(birdSpecies['scientific_name'])
    print_bird_image(imageUrl)

if __name__ == "__main__":
    main()