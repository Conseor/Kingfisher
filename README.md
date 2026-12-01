<p align="center">
  <img src="assets/kingfisher-banner.svg" alt="KingFisher" width="100%">
</p>

# Kingfisher - The AI Avian Learning Agent

Created by Laurel Markos (2026)


## What is the goal

Through the use of the [BirdNET](https://birdnet.cornell.edu/tools/) tool suite in addition to the Google Gemini API, we have created 
an agent who is capable of understanding audio clips of birds sent in by users, analyze the songs in this clip, and give a breakdown of the following things

1. The type of bird that we believe is present in the clip (with levels of certainty)
2. Information about this creature with varying levels of complexity in the information provided
3. An image of the bird
4. A simple audio clip which represents the chosen bird

## **PLANNING For KINGFISHER**

### What type of files to accept?
1. Audio Files
2. Short Video Files, later stripped for their audio

### Levels of Education

This can be a simple question which can be presented directly to the user. The complexity should be rated as follows

1. Casual Learner
2. Intermediate Learner
3. University Level
4. PhD Level Learner
5. Smartest in the Room
    - This is a joke. Maybe I'll have the agent write stuff in ancient simerian

### How are we going to get a picture?

Maybe there is some sort of API we can call so we can display a pictSSre of the bird

[iNaturalist](https://api.inaturalist.org/v1/docs/)

### How are we going to strip audio off of a video clip?

We are going ot strip audio from a video clip using the moviepy library

Maybe we can also streamline the different files we get as input?

[moviepy](https://zulko.github.io/moviepy/)

### Talking with Gemini

We are going to be talking with gemini thorugh it's API

**What do we need to do with our agent?**
1. We must role prompt the agent to get the best results
2. We must test the agent for it's ability to provide good information
    - If the information is good, great. Otherwise, we need to include a new API for better Bird Knowledge
3. We want Gemini to format our information in a way that we desire. As such, we must create response examples

Gemini is going to be used almost exclusively for formatting the information that we are getting and *potentially* for
gathering information about each species of bird

After we analyze the sample, should we allow for further interaction with the agent? or should we just force termination?

### Termination

We should allow for some method to save the information that we have gathered with this tool, saving information such as...
1. Original sound file (in transformed format such as .wav or .mp4)
2. Sample sound file gathered from the internet (ideally in the same format as the transformed original)
3. Picture of the bird that we got from the internet
4. The writeup provided by Gemini


## Program Flow and General Concept

1. User imports an audio/video clip, as well as choosing the level of desired complexity
2. Sanitize audio using tools
    - When sanitizing, ensure that the sanitized file is temporary.
    - Ensure that not all files are accepted.
        - Check hidden bits in order to determine the input file type
3. Give clip to BirdNET
4. BirdNET returns what birds in which parts of the clip. We should only use birds whose confidence is greater than 80%
5. Birdy Breakdown
    - Get audio clips of all birds suspected to be in the Soundscape
    - Get images of all birds suspected to be in the Soundscape
    - Get a brief amount of information about each bird with a small breakdown
    - Ask the user if they wish for more information about a given species
6. Clean Up
    - Remove any uploaded audio files, keeping our server clean!
    - On server termination, ensure that any connections which have been made are cleaned up (we will use tls, which should be automatically terminated)
