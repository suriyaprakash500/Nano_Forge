import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

def generate_tool(prompt):
    """
    Generates a single-file HTML tool based on the user's prompt using Google Generative AI.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables.")

    genai.configure(api_key=api_key)
    
    # Use a model that is good at code generation. 
    # gemini-1.5-flash is fast and capable, gemini-1.5-pro is better for complex tasks.
    model = genai.GenerativeModel('gemini-flash-latest')


    system_prompt = """
    You are an expert web developer who builds "Disposable Micro-Tools".
    Your goal is to create a SINGLE, SELF-CONTAINED HTML file that solves the user's specific problem.
    
    RULES:
    1.  **Single File**: All CSS and JavaScript MUST be embedded within the HTML file (<style> and <script> tags). Do not link to external local files.
    2.  **No External Dependencies**: Do not use external CDNs (like Bootstrap, Tailwind via CDN, jQuery) unless absolutely necessary for complex functionality (e.g., a specific math library). Prefer vanilla CSS and JS.
    3.  **Modern Aesthetics**: Use modern, clean design.
        -   Use a sans-serif font system (Inter, system-ui).
        -   Use a clean color palette (e.g., slate/zinc for text, blue/indigo for accents).
        -   Add subtle shadows and rounded corners.
        -   Make it responsive.
    4.  **Functionality**: The tool must be fully functional immediately upon opening.
    5.  **Output Format**: Return ONLY the raw HTML code. Do not wrap it in markdown code fences (```html ... ```). If you must use fences, I will strip them, but prefer raw text.
    
    USER PROMPT:
    """
    
    full_prompt = f"{system_prompt}\n{prompt}"

    try:
        response = model.generate_content(full_prompt)
        generated_code = response.text
        
        # Cleanup: Remove markdown code fences if present
        if generated_code.startswith("```html"):
            generated_code = generated_code[7:]
        elif generated_code.startswith("```"):
            generated_code = generated_code[3:]
            
        if generated_code.endswith("```"):
            generated_code = generated_code[:-3]
            
        return generated_code.strip()
        
    except Exception as e:
        raise Exception(f"Gemini API Error: {str(e)}")
