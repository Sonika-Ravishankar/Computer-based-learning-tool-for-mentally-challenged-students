
# =========================================
# MULTILINGUAL SUPPORT MODULE
# =========================================

translations = {

    "choose the right answer": {
        "English": "Choose the right answer.",
        "Hindi": "सही उत्तर चुनें।",
        "Kannada": "ಸರಿಯಾದ ಉತ್ತರವನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "Tamil": "சரியான பதிலைத் தேர்ந்தெடுக்கவும்.",
        "Telugu": "సరైన సమాధానాన్ని ఎంచుకోండి."
    },

    "add the numbers": {
        "English": "Add the numbers.",
        "Hindi": "संख्याओं को जोड़ें।",
        "Kannada": "ಸಂಖ್ಯೆಗಳನ್ನು ಕೂಡಿಸಿ.",
        "Tamil": "எண்களைக் கூட்டுங்கள்.",
        "Telugu": "సంఖ్యలను కూడండి."
    },

    "calculate the sum of the given numbers": {
        "English": "Calculate the sum of the given numbers.",
        "Hindi": "दी गई संख्याओं को जोड़ें।",
        "Kannada": "ನೀಡಿರುವ ಸಂಖ್ಯೆಗಳನ್ನು ಕೂಡಿಸಿ.",
        "Tamil": "கொடுக்கப்பட்ட எண்களைக் கூட்டுங்கள்.",
        "Telugu": "ఇచ్చిన సంఖ్యలను కూడండి."
    },

    "listen and say the words": {
        "English": "Listen and say the words.",
        "Hindi": "सुनें और शब्दों को बोलें।",
        "Kannada": "ಆಲಿಸಿ ಮತ್ತು ಪದಗಳನ್ನು ಹೇಳಿ.",
        "Tamil": "கேட்டு வார்த்தைகளைச் சொல்லுங்கள்.",
        "Telugu": "వినండి మరియు పదాలను చెప్పండి."
    },

    "read this sentence": {
        "English": "Read this sentence.",
        "Hindi": "इस वाक्य को पढ़ें।",
        "Kannada": "ಈ ವಾಕ್ಯವನ್ನು ಓದಿ.",
        "Tamil": "இந்த வாக்கியத்தைப் படியுங்கள்.",
        "Telugu": "ఈ వాక్యాన్ని చదవండి."
    },

    "wash your hands": {
        "English": "Wash your hands.",
        "Hindi": "अपने हाथ धोएँ।",
        "Kannada": "ನಿಮ್ಮ ಕೈಗಳನ್ನು ತೊಳೆಯಿರಿ.",
        "Tamil": "உங்கள் கைகளைக் கழுவுங்கள்.",
        "Telugu": "మీ చేతులను కడుక్కోండి."
    },

    "look at the picture and name the objects": {
        "English": "Look at the picture and name the objects.",
        "Hindi": "चित्र देखें और वस्तुओं के नाम बताएं।",
        "Kannada": "ಚಿತ್ರವನ್ನು ನೋಡಿ ವಸ್ತುಗಳ ಹೆಸರುಗಳನ್ನು ಹೇಳಿ.",
        "Tamil": "படத்தைப் பார்த்து பொருட்களின் பெயர்களைக் கூறுங்கள்.",
        "Telugu": "చిత్రాన్ని చూసి వస్తువుల పేర్లు చెప్పండి."
    },

    "arrange the numbers from smallest to biggest": {
        "English": "Arrange the numbers from smallest to biggest.",
        "Hindi": "संख्याओं को छोटे से बड़े क्रम में लगाएँ।",
        "Kannada": "ಸಂಖ್ಯೆಗಳನ್ನು ಚಿಕ್ಕದರಿಂದ ದೊಡ್ಡದಕ್ಕೆ ಜೋಡಿಸಿ.",
        "Tamil": "எண்களை சிறியதிலிருந்து பெரியதாக வரிசைப்படுத்துங்கள்.",
        "Telugu": "సంఖ్యలను చిన్నవి నుండి పెద్దవిగా అమర్చండి."
    }
}


def translate_instruction(instruction, language="English"):

    if not instruction or not instruction.strip():
        return "Please enter an instruction."

    # Normalize the input
    instruction = " ".join(
        instruction.strip().lower().split()
    )

    instruction = instruction.rstrip(".!? ")

    # Find the instruction
    if instruction not in translations:
        return (
            "Instruction not available. "
            "Please try one of the supported instructions."
        )

    # Check selected language
    if language not in translations[instruction]:
        return "Language not supported."

    return translations[instruction][language]
