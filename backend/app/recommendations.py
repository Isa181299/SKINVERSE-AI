"""Deterministic, explainable skincare routine education.

This module intentionally avoids diagnosis, ingredient prescriptions, efficacy claims,
and inference from photographs. Suggestions are general cosmetic hygiene guidance.
"""
from typing import Any

from .knowledge_base import get_knowledge_entry


SAFETY = {
    "en": (
        "Educational cosmetic guidance only — not a diagnosis or medical advice. "
        "Introduce one product at a time, patch test according to its label, and stop "
        "using it if irritation occurs. Seek a qualified professional for persistent, "
        "painful, worsening, or concerning skin symptoms."
    ),
    "es": (
        "Orientación cosmética educativa; no es un diagnóstico ni consejo médico. "
        "Introduce un producto a la vez, realiza una prueba de tolerancia según su etiqueta "
        "y suspende su uso si causa irritación. Consulta con un profesional cualificado "
        "si los síntomas son persistentes, dolorosos, empeoran o te preocupan."
    ),
}

COPY = {
    "en": {
        "title": "Your routine starting point",
        "cleanse": ("Gentle cleansing", "A simple starting step can help remove daily buildup without making the routine complicated.", "Choose a mild cleanser that feels comfortable; avoid scrubbing and very hot water."),
        "moisturizer_dry": ("Comfortable moisturizer", "You described your skin as feeling dry or tight.", "Choose a moisturizer that fits your preferences. A richer texture may feel more comfortable if your skin feels dry."),
        "moisturizer_oily": ("Lightweight moisturizer", "You described your skin as oily; hydration can still be part of a balanced routine.", "Try a lightweight moisturizer with a texture you find comfortable."),
        "moisturizer_basic": ("Comfortable moisturizer", "A basic moisturizer can support a simple, consistent routine.", "Choose a moisturizer labelled for your preferences and use a comfortable amount."),
        "sun": ("Daily sun protection", "Sun protection is a useful foundational step in a daytime skincare routine.", "Choose broad-spectrum SPF 30 or higher, follow the product label, and reapply as directed, especially after swimming or sweating."),
        "consistency": ("Keep the routine consistent", "You selected an appearance-related goal. Start with basic care before considering additional cosmetic products.", "Avoid adding several new products at once. This prototype does not select exfoliants, brightening actives, or treatments."),
        "labels": ("Read product labels", "You said you want to understand skincare ingredients.", "Start with the product purpose, directions, warnings, and full ingredient list; avoid relying on marketing claims alone."),
        "gradual": ("Build gradually", "You prefer a simpler routine or are just getting started.", "Begin with cleansing, moisturizing, and daytime sun protection; add no more than one new product at a time."),
        "sensitivity": ("Take a cautious approach", "You indicated that your skin sometimes or often feels sensitive.", "Prefer products labelled for sensitive skin, avoid introducing multiple new products together, and discontinue a product if it causes irritation."),
        "summary": "A simple starting routine based on the preferences you shared.",
        "summary_hydration": "A hydration-focused routine outline using basic cosmetic care steps.",
        "summary_texture": "A basic routine focused on consistency; no treatment or exfoliating active is prescribed.",
        "summary_tone": "A basic routine that prioritizes daily sun protection and consistency.",
        "summary_learn": "A learning-focused routine outline with guidance on reading product labels.",
        "timing_morning": "Morning",
        "timing_evening": "Evening",
        "timing_both": "Morning and evening",
    },
    "es": {
        "title": "Tu punto de partida para una rutina",
        "cleanse": ("Limpieza suave", "Un paso sencillo puede ayudar a retirar la acumulación diaria sin complicar la rutina.", "Elige un limpiador suave y cómodo para ti; evita frotar la piel y usar agua muy caliente."),
        "moisturizer_dry": ("Hidratante confortable", "Describiste una sensación de sequedad o tirantez en la piel.", "Elige una crema hidratante acorde con tus preferencias. Una textura más rica puede resultar cómoda si sientes la piel seca."),
        "moisturizer_oily": ("Hidratante ligero", "Describiste tu piel como grasa; la hidratación también puede formar parte de una rutina equilibrada.", "Prueba una hidratante ligera con una textura que te resulte cómoda."),
        "moisturizer_basic": ("Hidratante confortable", "Una hidratante básica puede ayudar a mantener una rutina sencilla y constante.", "Elige una hidratante acorde con tus preferencias y utiliza una cantidad cómoda."),
        "sun": ("Protección solar diaria", "La protección solar es un paso fundamental de una rutina durante el día.", "Elige un protector de amplio espectro SPF 30 o superior, sigue las indicaciones del envase y reaplica según se indique, especialmente después de nadar o sudar."),
        "consistency": ("Mantén una rutina constante", "Elegiste un objetivo relacionado con la apariencia. Empieza con cuidados básicos antes de considerar otros cosméticos.", "Evita incorporar varios productos nuevos a la vez. Este prototipo no selecciona exfoliantes, activos despigmentantes ni tratamientos."),
        "labels": ("Lee las etiquetas", "Comentaste que quieres comprender los ingredientes cosméticos.", "Empieza por revisar la finalidad, modo de uso, advertencias y lista completa de ingredientes; no te guíes únicamente por afirmaciones publicitarias."),
        "gradual": ("Avanza poco a poco", "Prefieres una rutina sencilla o estás empezando.", "Comienza con limpieza, hidratación y protección solar durante el día; incorpora como máximo un producto nuevo a la vez."),
        "sensitivity": ("Adopta un enfoque prudente", "Indicaste que tu piel a veces o frecuentemente se siente sensible.", "Prefiere productos etiquetados para piel sensible, evita introducir varios productos nuevos juntos y suspende uno si causa irritación."),
        "summary": "Una rutina inicial sencilla basada en las preferencias que compartiste.",
        "summary_hydration": "Una propuesta centrada en la hidratación mediante cuidados cosméticos básicos.",
        "summary_texture": "Una rutina básica centrada en la constancia; no se prescriben tratamientos ni activos exfoliantes.",
        "summary_tone": "Una rutina básica que prioriza la protección solar diaria y la constancia.",
        "summary_learn": "Una propuesta educativa con orientación para leer las etiquetas de los productos.",
        "timing_morning": "Mañana",
        "timing_evening": "Noche",
        "timing_both": "Mañana y noche",
    },
}


def build_recommendations(profile: dict[str, Any]) -> dict[str, Any]:
    locale = profile.get("locale", "es")
    if locale not in COPY:
        locale = "es"
    text = COPY[locale]
    goal, skin_feel = profile["goal"], profile["skin_feel"]
    sensitive = profile["sensitivity"] in {"often", "sometimes"}
    routine = profile["routine"]

    items: list[dict[str, Any]] = []

    def add(step: str, timing: str, copy_key: str) -> None:
        title, reason, guidance = text[copy_key]
        knowledge = get_knowledge_entry(copy_key, locale)
        items.append({
            "step": step,
            "timing": timing,
            "title": title,
            "reason": reason,
            "guidance": guidance,
            "selection_criteria": knowledge["guidance"],
            "criterion_id": knowledge["criterion_id"],
            "selection_sources": knowledge["sources"],
            "knowledge_reviewed_at": knowledge["reviewed_at"],
            "selection_limitations": knowledge["limitations"],
        })

    add("cleanse", "evening", "cleanse")
    if skin_feel == "dry":
        moisturizer_key = "moisturizer_dry"
    elif skin_feel == "oily":
        moisturizer_key = "moisturizer_oily"
    else:
        # A hydration goal alone does not establish dry skin or a richer-texture need.
        moisturizer_key = "moisturizer_basic"
    add("moisturize", "both", moisturizer_key)
    add("sun_protection", "morning", "sun")

    if goal in {"texture", "tone"}:
        add("keep_consistent", "both", "consistency")
    elif goal == "learn":
        add("learn_labels", "both", "labels")
    elif goal == "simple" or routine == "none":
        add("start_small", "both", "gradual")
    if sensitive:
        add("sensitivity", "both", "sensitivity")

    summary_key = {
        "hydration": "summary_hydration",
        "texture": "summary_texture",
        "tone": "summary_tone",
        "learn": "summary_learn",
    }.get(goal, "summary")
    return {
        "title": text["title"],
        "summary": text[summary_key],
        "recommendations": items,
        "safety_note": SAFETY[locale],
    }
