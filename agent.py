import google.generativeai as genai
from datetime import datetime
import time
import json
import re
import threading

print("Enter your Gemini API Key")
API_KEY = input("Paste your API key here: ").strip()
genai.configure(api_key=API_KEY)
print(" API Key configured!\n")


import speech_recognition as sr
import pyttsx3

class FastVoiceInterviewer:
    def __init__(self, role):
        self.role = role
        self.history = []
        
       
        try:
            self.tts_engine = pyttsx3.init()
            self.tts_engine.setProperty('rate', 160)
            self.tts_engine.setProperty('volume', 0.9)
        except:
            print(" TTS not available - questions will be text only")
            self.tts_engine = None
        
       
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 300
        self.recognizer.pause_threshold = 1.5  
        self.recognizer.dynamic_energy_threshold = True
        
        print(" Fast voice system activated!")

    def speak_question(self, text):
        """Speak question quickly without blocking"""
        print(f"\n INTERVIEWER: {text}")
        
        if self.tts_engine:
          
            def speak():
                try:
                    self.tts_engine.say(text)
                    self.tts_engine.runAndWait()
                except:
                    pass  
            
            tts_thread = threading.Thread(target=speak)
            tts_thread.daemon = True
            tts_thread.start()
            
            
            time.sleep(0.3)  
    
    def listen_fast(self):
        """Fast voice listening with quick timeouts"""
        print("\n READY FOR YOUR ANSWER...")
        print(" Quick instructions:")
        print("• 3 seconds to think")
        print("• Speak anytime within 30 seconds")
        print("• Auto-advance if no speech")
        
        
        print("\n Quick thinking time...")
        for i in range(3, 0, -1):
            print(f"{i}...", end=" ", flush=True)
            time.sleep(1)
        print("SPEAK NOW!\n")
        
        try:
            with sr.Microphone() as source:
               
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                print(" Listening for 15 seconds...")
                start_time = time.time()
                
               
                audio = self.recognizer.listen(
                    source, 
                    timeout=30,  
                    phrase_time_limit=40   
                )
                
                listen_time = time.time() - start_time
                print(f" Processing {listen_time:.1f}s of audio...")
                
              
                text = self.recognizer.recognize_google(audio)
                
               
                print("✓ Captured! Finalizing...")
                time.sleep(1)
                
              
                self._show_quick_result(text)
                return text
                
        except sr.WaitTimeoutError:
            print("No speech - moving to next question")
            return ""
        except sr.UnknownValueError:
            print("Audio unclear - moving on")
            return ""
        except Exception as e:
            print(f"Voice error - continuing: {e}")
            return ""

    def _show_quick_result(self, text):
        
        if text:
            word_count = len(text.split())
            print(f"Captured: {word_count} words")
            print(f"'{text[:80]}{'...' if len(text) > 80 else ''}'")

    def get_text_input_fallback(self):
        
        print("\nQuick text input (or press Enter to skip):")
        try:
           
            import select
            import sys
            
            print("You have 10 seconds to type...")
            i, o, e = select.select([sys.stdin], [], [], 10)
            
            if i:
                return sys.stdin.readline().strip()
            else:
                print("Input timeout - moving on")
                return ""
        except:
           
            return input().strip()

    def generate_quick_question(self, question_num):
       
        context = ""
        if self.history:
            last_q, last_a = self.history[-1]
            context = f"Last answer was about: {last_a[:50]}...\n"
        
        prompt = f"""
Quick {self.role} interview question {question_num}/5.
{context}
Keep it brief and relevant. Just the question.
"""
        try:
            model = genai.GenerativeModel("gemini-2.0-flash")
            response = model.generate_content(prompt)
            question = response.text.strip()
            question = re.sub(r'^(Question\s*\d*:?\s*|["\'])', '', question)
            return question[:150] 
        except:
            return self.get_fallback_question(question_num)

    def get_fallback_question(self, question_num):
        questions = {
            1: "What interests you about software engineering?",
            2: "Tell me about a technical project.",
            3: "How do you solve complex problems?",
            4: "Describe team collaboration experience.",
            5: "What are your career goals?"
        }
        return questions.get(question_num, "Share your technical background.")

    def add_interaction(self, question, answer):
        self.history.append((question, answer))

def generate_quick_feedback(interviewer):
   
    transcript = "\n".join([f"Q{i+1}: {q}\nA{i+1}: {a}" for i, (q, a) in enumerate(interviewer.history)])
    
    prompt = f"""
Quick interview analysis for {interviewer.role}:

{transcript}

Brief feedback with:
- Overall score/10
- 2 strengths
- 2 improvements
- Next steps
"""
    try:
        model = genai.GenerativeModel("gemini-2.0-flash")
        return model.generate_content(prompt).text.strip()
    except:
        return "Quick feedback: Good practice session!"


def main():
    print("\n" + "="*60)
    print("FAST VOICE INTERVIEW - NO STUCK ISSUES".center(60))
    print("="*60)

    interviewer = FastVoiceInterviewer("Software Engineer")
    
    print(f"\nREADY FOR FAST INTERVIEW")
    print("  Features:")
    print("• 3s think time per question") 
    print("• 15s max answer time")
    print("• Auto-advance if no speech")
    print("• Quick transitions")
    
    input("\nPress ENTER to start (be ready to speak!)...")

    print("\n" + "="*60)
    print("INTERVIEW STARTING NOW!".center(60))
    print("="*60)

    for question_num in range(1, 6):
        print(f"\n{'➡️' * 5} QUESTION {question_num}/5 {'➡️' * 5}")
  
        question = interviewer.generate_quick_question(question_num)
        
        
        interviewer.speak_question(question)
        
       
        answer = interviewer.listen_fast()
        
       
        if not answer or len(answer.strip()) < 3:
            print(" Quick text fallback...")
            answer = interviewer.get_text_input_fallback()
        
       
        if answer:
            interviewer.add_interaction(question, answer)
            print(f"✅ Recorded! Moving to next question...")
        else:
            print(f"⏭️ No answer - moving to next question...")
        
       
        if question_num < 5:
            time.sleep(1)

   
    print("\n" + "="*60)
    print("GENERATING QUICK FEEDBACK".center(60))
    print("="*60)
    
    feedback = generate_quick_feedback(interviewer)
    print(f"\n{feedback}")

  
    save = input("\n Save quick report? (y/n): ").strip().lower()
    if save in ['y', 'yes']:
        timestamp = datetime.now().strftime("%H%M%S")
        filename = f"fast_interview_{timestamp}.txt"
        with open(filename, 'w') as f:
            f.write("Fast Interview Report\n")
            for i, (q, a) in enumerate(interviewer.history, 1):
                f.write(f"Q{i}: {q}\nA{i}: {a}\n\n")
            f.write(f"Feedback: {feedback}")
        print(f" Saved: {filename}")

    print("\n INTERVIEW COMPLETE! Smooth and fast! ")

if __name__ == "__main__":
    main()