#  AI Interview Practice Agent

A fast, voice-enabled AI interview practice partner that conducts realistic mock interviews with adaptive questioning and instant feedback.  
Built using **Python**, **Google Gemini AI**, and **real-time speech recognition**.

---

## Overview

This project simulates a **real Software Engineering interview**, using:
- Voice input  
- AI-generated questions  
- Real-time feedback  
- Intelligent context-aware conversation  

Perfect for **interview preparation**, **AI projects**, or **resume portfolio**.

---

## Features

### Voice-First Interface
- **Text-to-Speech** for delivering questions  
- **Speech recognition** to capture spoken answers  
- **Smooth auto-advance** between interactions  
- **Fallback to text input** if voice fails  

### Intelligent Adaptive Interviewing
- AI-generated dynamic & role-specific questions  
- Context-aware follow-ups  
- Builds on your previous answers  
- Realistic interview flow  

###  Performance Optimizations
- 3-second question generation  
- 15-second answer capture window  
- No lag or freezing  
- Auto-flow controller  

###  Comprehensive Feedback System
- Strengths & weaknesses  
- Communication analysis  
- Actionable advice  
- Full transcript  

---

## Installation

###  Prerequisites
- Python **3.8+**  
- Working **microphone**  
- Google Gemini API key  
   https://makersuite.google.com/app/apikey  

---

##  Setup Instructions

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt


### 2️⃣ Run the script

```bash
python agent.py
```

---

##  Quick Start Guide

1. Run the script  
2. Paste your **Gemini API key**  
3. Allow microphone permissions  
4. Press **Enter** to begin  
5. Speak your answers clearly  
6. Get instant interview feedback  

---

##  Tech Stack

| Layer        | Technology Used             |
|------ -------|-----------------------------|
| AI Model     | Google Gemini API           |
| Voice Input  | SpeechRecognition + PyAudio |
| Voice Output | pyttsx3                     |
| Language     | Python 3.8+                 |
| Environment  | VS Code / Local Machine     |

---

## 🎯 How It Works

### Step 1 — API Authentication  
Gemini model is initialized using your API key.

### Step 2 — Voice Interaction  
Questions are spoken; answers captured through microphone.

### Step 3 — Auto-Progress  
If no voice detected → falls back immediately.

### Step 4 — Feedback Generation  
AI evaluates:
- Clarity  
- Technical depth  
- Confidence  
- Structure  
- Completeness  

---

## Evaluation Metrics

### 🗣️ Conversational Quality
- Natural language flow  
- Context linking  
- Discussion depth  

### 🎛️ Agent Behavior
- Adaptive difficulty  
- Behavioral understanding  
- Smooth pacing  

### 🛡️ Stability
- No crashes  
- Graceful fallbacks  
- Always progressing  

### 🧠 Intelligence
- Personalized follow-ups  
- Real-time insights  
- Improvement suggestions  


