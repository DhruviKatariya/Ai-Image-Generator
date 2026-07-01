from django.shortcuts import render
from django.conf import settings

import os
import uuid
import requests

from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID")
API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)







def improve_prompt(user_prompt):

    try:

        model = genai.GenerativeModel(
            "gemini-2.5-flash"
        )

        master_prompt = f"""
        You are a world-class AI Image Prompt Engineer.

        Your job is to transform short user requests into highly detailed,
        professional image-generation prompts.

        Requirements:

        1. Understand user intent.
        2. Expand the idea creatively.
        3. Add realistic visual details.
        4. Add environment details.
        5. Add clothing details if people are present.
        6. Add lighting details.
        7. Add camera details.
        8. Add composition details.
        9. Add artistic quality details.
        10. Make the prompt suitable for SDXL, Flux, Midjourney, Cloudflare AI and other image models.

        If user asks for:

        - Poster → create professional poster prompt
        - Festival → add cultural elements
        - Product → add commercial photography details
        - Portrait → add face and lighting details
        - Advertisement → add marketing style details
        - Social Media Post → add typography space

        Always include:

        - Ultra realistic
        - Professional photography
        - Cinematic lighting
        - High detail
        - Sharp focus
        - DSLR quality
        - 8K
        - Masterpiece
        - Premium quality

        Examples:

        Input:
        Bakra Eid Poster

        Output:
        Eid al-Adha celebration poster design, majestic white goat in foreground, grand mosque architecture in background, crescent moon glowing in night sky, elegant Arabic geometric patterns, luxurious emerald green and gold color palette, hanging lanterns, festive Islamic atmosphere, premium typography area for Eid Mubarak text, professional social media poster, ultra realistic details, cinematic lighting, sharp focus, high-end graphic design, masterpiece, 8K resolution.

        Input:
        Raksha Bandhan Poster

        Output:
        Beautiful Raksha Bandhan celebration poster, loving Indian sister holding decorative rakhi, brother sitting beside her, traditional puja thali with diya and sweets, festive home decorations, marigold flowers, warm golden lighting, elegant typography space for Raksha Bandhan wishes, premium social media poster design, ultra realistic, cinematic composition, DSLR quality, masterpiece, 8K.

        User Request:
        {user_prompt}

        Generate ONLY the final image prompt.
        Do not explain.
        Do not use bullet points.
        Return one detailed paragraph.
        """

        response = model.generate_content(master_prompt)

        return response.text.strip()

    except Exception as e:
        print("Gemini Error:", e)
        return user_prompt

def home(request):

    images = []
    improved_prompt = ""

    if request.method == "POST":

        prompt = request.POST.get("prompt")

        improved_prompt = improve_prompt(prompt)

        print("PROMPT =", prompt)
        print("IMPROVED =", improved_prompt)

        headers = {
            "Authorization": f"Bearer {API_TOKEN}",
            "Content-Type": "application/json"
        }

        for i in range(5):

            response = requests.post(
                f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/@cf/bytedance/stable-diffusion-xl-lightning",
                headers=headers,
                json={
                    "prompt": improved_prompt
                },
                timeout=300
            )

            print("IMAGE STATUS:", response.status_code)

            if response.status_code == 200:

                filename = f"{uuid.uuid4()}.jpg"

                filepath = os.path.join(
                    settings.MEDIA_ROOT,
                    "generated",
                    filename
                )

                os.makedirs(
                    os.path.dirname(filepath),
                    exist_ok=True
                )

                with open(filepath, "wb") as f:
                    f.write(response.content)

                images.append(
                    settings.MEDIA_URL +
                    "generated/" +
                    filename
                )
                print("GEMINI API KEY =", GEMINI_API_KEY)

    return render(
        request,
        "image_app/home.html",
        {
            "images": images,
            "improved_prompt": improved_prompt
        }
    )