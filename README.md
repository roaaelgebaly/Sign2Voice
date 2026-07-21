# ASL Real-Time Detection and Voice Assistant

An AI-powered system that translates American Sign Language (ASL) gestures into natural speech by combining Computer Vision, Large Language Models, and Text-to-Speech technologies.

The system detects ASL letters in real-time using a webcam with YOLO (You Only Look Once), converts the detected gestures into text, sends the generated text to Google's Gemini model to refine and restructure it into natural sentences, and finally uses ElevenLabs to generate realistic voice output.

This project explores the power of combining Computer Vision, Generative AI, and Speech AI to create more inclusive communication tools and help bridge the communication gap between ASL users and non-sign language speakers.

## Features

- Real-time ASL letter detection using YOLO object detection.
- Webcam-based gesture recognition and live inference.
- Conversion of detected ASL gestures into text sequences.
- AI-powered text refinement using Google Gemini.
- Transformation of raw letter sequences into meaningful and natural sentences.
- Realistic voice generation using ElevenLabs Text-to-Speech.
- Complete end-to-end AI pipeline combining vision, language understanding, and speech generation.

## System Architecture


Webcam Input
   |
   ↓
YOLO ASL Detection Model
   |
   ↓
Detected ASL Letters
   |
   ↓
Text Sequence Formation
   |
   ↓
Google Gemini LLM
   |
   ↓
Natural Sentence Generation
   |
   ↓
ElevenLabs Text-to-Speech
   |
   ↓
Voice Output


## Technologies Used

### Computer Vision
**YOLO (You Only Look Once)**

YOLO is used for real-time detection of ASL hand gestures from webcam input. Its high-speed object detection capabilities allow the system to recognize signs efficiently in live scenarios.

### Large Language Model

**Google Gemini**

Gemini is used to process the detected letters and improve the generated text by:
- Correcting the text sequence.
- Understanding the intended meaning.
- Generating natural and grammatically correct sentences.

### Text-to-Speech

**ElevenLabs**

ElevenLabs converts the final generated sentence into a realistic human-like voice, enabling spoken communication from detected ASL gestures.

### Development Tools

- Python
- OpenCV
- YOLO
- Google Gemini API
- ElevenLabs API
- Deep Learning Frameworks

## How It Works

1. The webcam captures real-time video frames.
2. YOLO processes each frame and detects ASL hand gestures.
3. The detected gestures are converted into corresponding letters.
4. The collected letters are combined into a text sequence.
5. The text sequence is sent to Gemini for language understanding and refinement.
6. Gemini generates a natural sentence from the detected letters.
7. ElevenLabs converts the generated sentence into speech.
8. The final voice output is generated for communication.

## Use Cases

- Assistive communication systems for ASL users.
- Educational tools for learning American Sign Language.
- Accessibility solutions for public services and daily interactions.
- AI-based human-computer interaction applications.
- Real-time sign language translation systems.

## Conclusion

This project demonstrates how Computer Vision, Large Language Models, and Text-to-Speech technologies can work together to build intelligent accessibility solutions.

By translating ASL gestures into natural speech, the system provides a step toward reducing communication barriers and creating more inclusive AI-powered tools.
