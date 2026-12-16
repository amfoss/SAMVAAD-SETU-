# SAMVAAD-SETU-
A two way video call app for people who have hearing and speaking difficulty and use Indian sign language. which is meant to help these people for their basic needs especially in hospital situations and live video conferences. where "samvaad" means conversation and "setu"meaning bridge

# RESOURCES
INCLUDE DATASET    <a href="https://github.com/AI4Bharat/INCLUDE">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://cdn.simpleicons.org/github/white">
    <source media="(prefers-color-scheme: light)" srcset="https://cdn.simpleicons.org/github/181717">
    <img alt="AI4Bharat INCLUDE Repository" src="https://cdn.simpleicons.org/github/181717" width="28" height="28">
  </picture>
</a> 
                <a href="https://dl.acm.org/doi/epdf/10.1145/3394171.3413528">
              <picture>
               <source media="(prefers-color-scheme: dark)" srcset="https://cdn.simpleicons.org/bookstack/white">
                   <source media="(prefers-color-scheme: light)" srcset="https://cdn.simpleicons.org/bookstack/181717">
                      <img alt="INCLUDE Research Paper" src="https://cdn.simpleicons.org/bookstack/181717" width="28" height="28">
                 </picture>
                       </a>

DICTIONARY
<a href="https://sign-language.ai4bharat.org/#/dictionary">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.iconify.design/mdi/sign-language.svg?color=%23ffffff">
    <source media="(prefers-color-scheme: light)" srcset="https://api.iconify.design/mdi/sign-language.svg?color=%23181717">
    <img alt="AI4Bharat ISL Dictionary" src="https://api.iconify.design/mdi/sign-language.svg?color=%23181717" width="28" height="28">
  </picture>
</a>
# Introduction

People who communicate in Indian Sign Language, including many deaf and speech-impaired
people, cannot easily talk to people who do not know it. This is hardest on video calls, and in places
such as hospitals where a misunderstanding can matter.

Interpreters are scarce, typing is slow, and many existing ISL tools work in one direction only,
recognise only letters or a few signs, or report model accuracy without showing that real
conversations succeed.

SamvaadSetu is a video call app that works as a two-way bridge:
**Signer to hearing user:**

the signer's phone recognises one sign at a time and shows the top
guesses. The signer picks the correct one, and only then is the word shown to the other person
as a caption and spoken aloud.

**Hearing user to signer:**

the hearing user's speech or typed text is shown to the signer as text,
and the words that match the sign pack are played as a hand-skeleton animation with an option of replay.
# Problem statement
Consider a person who is both deaf and speech impaired at the same time for him the only way of communication would be ISL(Indian sign language) and the majority of people do not know it this is where samvaad setu takes over and acts as a two way bridge of communication between the signer and hearing person which makes the signer to lead an easy  life just like the others.
# Project Objectives

1. TO provide a one-to-one video and audio call in the phone browser, joined through a link.

2.Send captions and messages between the two phones over a data channel.

3.Find hand and upper-body landmarks from the signer's camera on the signer's phone.

4.Recognise one sign at a time from a fixed list of 30 to 50 words and return the top 3 guesses
with confidence.

5. Say "not sure" when confidence is low instead of guessing.

6. Let the signer confirm a guess before it is sent, and speak it to the other person.

7. Convert the hearing user's speech to text and send it to the signer.

8. Match words to known signs and play a hand-skeleton animation with an option of replay.

9. Offer a "I didn't understand" button that asks the other person to rephrase.

10. Provide a Hospital pack with a word list, a body map and a summary card for the doctor, plus
Emergency and Interpreter buttons.

# Architecture 

**1.Call Component**

*Creates a call and a shareable link.

*Carries two-way video and audio between the phones .

*Carries captions and messages over the WebRTC data channel.
 
*Sets the joiner's role from the link: the person who opens a signer's link joins as the hearing
user.

**2.Sign recognition component**

*Finds hand and body landmarks from the camera with MediaPipe, on the signer's phone.

*Runs a classifier based on a pretrained ISL model, fine-tuned on the project's word list.

*Returns the top 3 guesses with confidence, or "not sure".

*Sign video stays on the phone and is not recorded.

**3.Confirmation Component**

*Shows the top guesses as large buttons.

*Sends only the guess the signer picks.

*Emergency phrases are sent with one tap.

**4. Speech and Text Component**

*Converts the hearing user's speech to text with the browser's Web Speech API.

*Offers a typed box as a fallback.

*Speaks confirmed words aloud with browser text to speech.

**5. Sign Animation Component**

*Matches words in the text to the sign pack.

*Draws a hand skeleton on an HTML canvas and plays it with replay.

*Lists words that have no sign yet as text.

**6. Hospital Pack Component**

*Hospital word list, Emergency and Interpreter buttons, and the "I didn't understand" button.

**TWO MODES**

Live call mode: video, sign recognition and confirmation, speech, animation and chat.

Hospital mode: the hospital pack. The video call stays visible in both modes.

# Safety and Verification

*A guess is never spoken without the signer's confirmation, except emergency phrases.

*The app states that it is for basic needs only and does not replace a human interpreter.

# Privacy

*Sign video stays on the phone and is not recorded.

*The server only helps connect the two phones.

# Technologies 

| Technology | Purpose |
| :--- | :--- |
| JavaScript, HTML, CSS | The app and its screens |
| Vite | Build tool and development server |
| WebRTC with PeerJS | Live video, audio and data between two phones |
| Web Speech API | Speech to text and text to speech in the browser |
| HTML canvas | Hand-skeleton animation |
| MediaPipe | Hand and body landmarks |
| INCLUDE dataset and pretrained models | ISL word recognition (IIT Madras and AI4Bharat) |
| TensorFlow.js or ONNX Runtime Web | Planned way to run the model in the phone browser |
| Python | Recognition experiments and training |
| Netlify | Free hosting for the web app |
```[cite: 13]

# Project Structure

index.html          page layout and styles
vite.config.js      local HTTPS setup
src/main.js         app logic: call, roles, chat, speech, confirmation, modes
src/model.js        mock top-3 recognition (replaced by the real model later)
src/animation.js    hand-skeleton drawing and playback
src/pack.js         sample sign pack (placeholder motions)
src/words.js        draft hospital word list
public/             voice and speech test pages
```
# Team

* [![Sai Krishna](https://img.shields.io/badge/Sai_Krishna-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Sai-Krishna-R9)  — app and video call
* [![Ayush Najbile](https://img.shields.io/badge/Ayush_Najbile-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Aayush177-cmd)  — sign recognition and testing

# Credits

* **INCLUDE dataset** (Sridhar et al., 2020), IIT Madras and AI4Bharat — 
  [![GitHub Repo](https://img.shields.io/badge/GitHub_Repo-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/AI4Bharat/INCLUDE) [![Research Paper](https://img.shields.io/badge/ACM_MM_2020_Paper-0085CA?style=for-the-badge&logo=acm&logoColor=white)](https://doi.org/10.1145/3394171.3413528)
* **OpenHands** (Selvaraj et al., ACL 2022), AI4Bharat.
  [![GitHub Repo](https://img.shields.io/badge/GitHub_Repo-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/AI4Bharat/OpenHands) [![Research Paper](https://img.shields.io/badge/ACL_2022_Paper-ED1C24?style=for-the-badge&logo=academia&logoColor=white)](https://aclanthology.org/2022.acl-long.150/)
* **MediaPipe** 









