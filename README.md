\# ELIAS v2.5 🤖💼

\### Encargado de Logística Información y Asistencia de Solicitudes

\*(Logistics, Information, and Request Assistance Manager)\*



ELIAS is an advanced AI-powered digital butler and personal coding tutor designed with a retro-futuristic Sci-Fi HUD interface. It acts as an elegant British-style assistant capable of managing local memories, remembering family events, controlling multimedia, and shifting into an exhaustive "Advanced Tutor Mode" to explain complex programming concepts.



![ELIAS Interface](muestra.png)



\---



\## 🛠️ Tech Stack \& Architecture



This project connects a lightweight, standalone web interface with a robust Python backend, leveraging the power of local Large Language Models (LLMs).



\*   \*\*Backend:\*\* Python 3.x

\*   \*\*Frontend GUI:\*\* HTML5, CSS3 (Custom Sci-Fi HUD with dynamic SVG Reactor and animations), JavaScript.

\*   \*\*Bridge Layer:\*\* `Eel` (For seamless, bidirectional Python-JS communication).

\*   \*\*AI Core:\*\* `Ollama` running `qwen2.5:3b` locally (Zero API cost, full privacy).

\*   \*\*Voice Synthesis:\*\* `Edge-TTS` (Configured with high-quality neural Argentine voice `es-AR-TomasNeural`).

\*   \*\*Database:\*\* Light local JSON memory persistence.



\---



\## 💡 AI-Assisted Development \& Role



This project was built using an \*\*AI-Assisted Development\*\* workflow. As the main developer, my role focused on \*\*Software Architecture, Prompt Engineering, and System Integration\*\*. 



I directed AI models to generate specific UI modules and optimize complex Python functions (such as the date-parsing logic for upcoming family events). This approach allowed me to maintain high productivity, focusing on the overall architectural design, custom system prompt behaviors, and ensuring stable connection layers across Ollama, Eel, and the browser interface.



\---



\## ✨ Key Features



\*   \*\*Dynamic Identity Prompting:\*\* ELIAS speaks with an impeccable, polite, yet finely sarcastic British butler persona, addressing the user strictly as \*"Señor"\* using precise local Argentine time contexts.

\*   \*\*Advanced Tutor Mode:\*\* When keywords like \*"explícase"\* or \*"cómo funciona"\* are triggered, ELIAS instantly drops its conciseness rule to provide exhaustive, deep-dive technical explanations with code blocks.

\*   \*\*Local Bitacora (Memory):\*\* Automatically parses user inputs to extract and save family birthdays or personal interests permanently into a JSON database.

\*   \*\*Smart Reminders:\*\* Greets the user dynamically by calculating how many days are left until the closest saved family event or national holidays.

\*   \*\*Multimedia Hooks:\*\* Opens external browser streams for customized music queries or Google searches directly from the chat commands.



\---



\## 🚀 Installation \& Setup



1\. \*\*Prerequisites:\*\* Ensure you have \[Ollama](https://ollama.com/) installed and the model running:

&#x20;  ```bash

&#x20;  ollama run qwen2.5:3b

2\. pip install eel ollama edge-tts asyncio

3\. python elias\_main\_2.py



Developed as part of my Python Developer learning roadmap, exploring the frontiers of local LLM integrations and advanced interactive user interfaces.





