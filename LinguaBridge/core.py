"""Language selection, validation, provider adapters and speech output."""
from io import BytesIO
LANGUAGES={
    "English":"en","Tamil":"ta","Hindi":"hi","Malayalam":"ml","Telugu":"te",
    "French":"fr","Spanish":"es","German":"de","Japanese":"ja","Korean":"ko",
    "Italian":"it","Portuguese":"pt","Arabic":"ar"
}
MAX_CHARS=2000

def validate(text, source, target):
    clean=text.strip()
    if not clean:
        raise ValueError("Enter some text.")
    if len(clean)>MAX_CHARS:
        raise ValueError(f"Text must not exceed {MAX_CHARS} characters.")
    if source!="auto" and source not in LANGUAGES.values():
        raise ValueError("Unsupported source language.")
    if target not in LANGUAGES.values():
        raise ValueError("Unsupported target language.")
    return clean

def translate(text,source,target,provider=None):
    clean=validate(text,source,target)
    if source==target:
        return clean
    if provider is None:
        from deep_translator import GoogleTranslator
        def provider(value,src,dst):
            return GoogleTranslator(source=src,target=dst).translate(value)
    result=provider(clean,source,target)
    if not isinstance(result,str) or not result.strip():
        raise RuntimeError("The translation service returned no text.")
    return result.strip()

def speech(text,language):
    if language not in LANGUAGES.values():
        raise ValueError("Unsupported speech language.")
    from gtts import gTTS
    result=BytesIO()
    gTTS(text=text,lang=language).write_to_fp(result)
    return result.getvalue()
