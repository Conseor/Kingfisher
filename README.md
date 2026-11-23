<svg xmlns="http://www.w3.org/2000/svg" width="519" height="144" viewBox="0 0 519 144" role="img" aria-label="KingFisher">
<title>KingFisher</title>
<style>.fl{animation:fl 8s linear infinite}@keyframes fl{to{transform:translateX(-1038px)}}@media (prefers-reduced-motion:reduce){.rv,.sh,.fl{animation:none}.sh{opacity:0}}</style>
<defs>
<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="24" y1="0" x2="494.4" y2="0"><stop offset="0.000" stop-color="#ff6b6b"/><stop offset="0.500" stop-color="#feca57"/><stop offset="1.000" stop-color="#ff9ff3"/></linearGradient>
<linearGradient id="gf" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1557" y2="0"><stop offset="0.000" stop-color="#ff6b6b"/><stop offset="0.167" stop-color="#feca57"/><stop offset="0.333" stop-color="#ff9ff3"/><stop offset="0.500" stop-color="#feca57"/><stop offset="0.667" stop-color="#ff6b6b"/><stop offset="0.833" stop-color="#feca57"/><stop offset="1.000" stop-color="#ff9ff3"/></linearGradient>
<linearGradient id="s" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="t"><text font-family='ui-monospace,SFMono-Regular,Menlo,Consolas,"DejaVu Sans Mono",monospace' font-size="16" xml:space="preserve"><tspan x="24" y="37.1" textLength="470.4" lengthAdjust="spacingAndGlyphs">  _  ___             _____ _     _               </tspan><tspan x="24" y="53.1" textLength="470.4" lengthAdjust="spacingAndGlyphs"> | |/ (_)_ __   __ _|  ___(_)___| |__   ___ _ __ </tspan><tspan x="24" y="69.1" textLength="470.4" lengthAdjust="spacingAndGlyphs"> | ' /| | '_ \ / _` | |_  | / __| '_ \ / _ \ '__|</tspan><tspan x="24" y="85.1" textLength="470.4" lengthAdjust="spacingAndGlyphs"> | . \| | | | | (_| |  _| | \__ \ | | |  __/ |   </tspan><tspan x="24" y="101.1" textLength="470.4" lengthAdjust="spacingAndGlyphs"> |_|\_\_|_| |_|\__, |_|   |_|___/_| |_|\___|_|   </tspan><tspan x="24" y="117.1" textLength="470.4" lengthAdjust="spacingAndGlyphs">               |___/                             </tspan></text></clipPath>
<clipPath id="r"><rect class="rv" x="0" y="0" width="519" height="144"/></clipPath>
</defs>

<g clip-path="url(#r)"><g clip-path="url(#t)">
<rect class="fl" x="0" y="0" width="1557" height="144" fill="url(#gf)"/>

</g></g>

</svg>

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
