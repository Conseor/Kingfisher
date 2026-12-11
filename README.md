<p align="center">
  <img src="assets/kingfisher-banner.svg" alt="KingFisher" width="100%">
</p>

# Kingfisher - The AI Avian Learning Agent

Created by Laurel Markos (2026)


## What is Kingfisher?

Through the use of the [BirdNET](https://birdnet.cornell.edu/tools/) tool suite in addition to the Google Gemini API, we have created 
an agent who is capable of understanding audio clips of birds sent in by users, analyze the songs in this clip, and give a breakdown of the following things

1. The type of bird that we believe is present in the clip (with levels of certainty)
2. Information about this creature with varying levels of complexity in the information provided
3. An image of the bird
4. A simple audio clip which represents the chosen bird

## How to Setup Kingfisher

### Downloads and Installation

Download the repository found at https://github.com/Conseor/Kingfisher

Ensure that you have all of the required packages downloaded using `pip`. These requirements can be found in the `requirements.txt` file

#### Installing Requirements

Critically, Kingfisher must have installed the Modules `pynaturalist`, `genai`, and `birdnet`, as well as all of their dependancies

In order to make sure all of the requirements are installed properly, make use of `pip install` and the `requirements.txt` files by using the following command in the terminal

```$ pip install -r requirements.txt```

This will install all of the necessary packages which are utilized in the program

### Certificates and Asymmetric Encryption

In order to run this application on your own machine, you must have some form of digital certificate and both public and private keys.

Personally, I did both of these through an OpenSSL command in the terminal, but you may wish to get a legitimate certificate as opposed to a self-signed one!

In order to get a self-signed certificate, as well as the asymmetric keys, use the following command

```$ openssl req -x509 -newkey rsa:2048 -nodes -keyout key.pem -out cert.pem -days 365```

This will create both the public key pairs and the self-signed certificate, which remains "valid" for one year. Notably, this does not encrypt your RSA Private key locally, so if that is desired than you may need to use a different method. Regardless of this fact, this is more than enough to run locally, though your browser (and others) will complain about not trusting this certificate, as it is not signed by a trusted CA. This isn't important if you don't intend to release this to a greater population.

### Exporting Genai keys

The final bit of set up for this program is to export your gemini api key as a local variable. to do this, use the command...

```$ export GEMINI_API_KEY="{YOUR_GEMINI_API_KEY}"```

This will allow you to interact with the model beneath Kingfisher to gather information about avian life and the natural world

### Other Important Tips

One important note about starting this project for the first time is our usage of the BirdNET tool suite for python. Because this is an analytical tool utilizing AI locally, there is a large installation which must occur on the first usage of Kingfisher. This installation takes around 5 minutes, but shouldn't take longer than 15. This is essential for Kingfisher's functionality to properly operate. Without this installation, Kingfisher doesn't work.

## Running Kingfisher

In order to start up an instance of Kingfisher locally, all you must do is call the server.py file...

```$ python server.py```

After this, you can interact with Kingfisher on whichever IP and Port you deem reasonable (I chose port 8000 on Local IP 10.0.0.59).

You can connect to this server by typing in the URL in your chosen browser, where it will then redirect you to interact with Kingfisher!

Once on the Kingfisher website, you can submit audio clips, ask follow up questions, and expand your knowledge about the avian world!