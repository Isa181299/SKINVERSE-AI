"use client";

import { type FormEvent, useEffect, useState } from "react";
import Link from "next/link";
import { ArrowLeft, ArrowRight, CheckCircle2, Sparkles, ShieldCheck } from "lucide-react";

type Locale = "en" | "es";
type Answers = { name: string; goal: string; skinFeel: string; sensitivity: string; routine: string };
type SavedProfile = { profile_id: string; access_token: string; expires_at: string };
type RecommendationSource = { name: string; url: string; reviewed_at: string };
type Recommendation = { step: string; timing: "morning" | "evening" | "both"; title: string; reason: string; guidance: string; selection_criteria: string; criterion_id: string; selection_sources: RecommendationSource[]; knowledge_reviewed_at: string; selection_limitations: string };
type RecommendationResult = { title: string; summary: string; recommendations: Recommendation[]; safety_note: string };
const PROFILE_SESSION_KEY = "skinverse-profile-access";

const labels = {
  en: {
    back: "Back to home", eyebrow: "YOUR STARTING POINT", title: "Let's get to know", emphasis: "your skincare goals.",
    intro: "A few questions help us shape a more relevant educational experience.",
    name: "What should we call you?", namePlaceholder: "Your first name",
    goal: "What would you most like help with?", goals: [["hydration","Hydration"],["texture","Skin texture"],["tone","Uneven-looking tone"],["simple","A simpler routine"],["learn","Understanding ingredients"]],
    feel: "How does your skin usually feel?", feels: [["dry","Dry or tight"],["oily","Oily or shiny"],["combination","A mix of both"],["balanced","Mostly balanced"],["unsure","I'm not sure"]],
    sensitivity: "How would you describe your skin sensitivity?", sensitivities: [["often","Often feels sensitive"],["sometimes","Sometimes reacts"],["rarely","Rarely reacts"],["unsure","I'm not sure"]],
    routine: "Do you currently have a skincare routine?", routines: [["none","Not yet"],["basic","One or two steps"],["regular","A regular routine"]],
    submit: "Save my profile", required: "Complete all fields and accept storage to continue.",
    consent: "I agree to store these skincare preferences for up to 30 days. I can delete them from this page.",
    saving: "Saving…", saveError: "We could not save your profile. Check that the API and database are running, then try again.",
    savedText: "Your preferences are stored for up to 30 days. Your name was not sent.",
    delete: "Delete my stored profile", existingProfile: "A saved profile is active in this browser tab. Delete it before creating another.", deleted: "Your stored profile has been deleted.", deleting: "Deleting…",
    deleteError: "We could not delete the profile. Please try again.",
    result: "Your profile is ready", resultText: "Your preferences were saved for this prototype.",
    selectedGoal: "Main goal", skinFeel: "Skin feel", sensitivityLabel: "Sensitivity", routineLabel: "Current routine",
    restart: "Edit my answers", home: "Return home", notice: "Educational guidance only — not a diagnosis or medical recommendation.",
    privacy: "Do not enter medical details or upload photographs in this prototype.",
    recommendations: "Your personalized routine outline", selectionCriteria: "What to look for", sources: "Evidence references", limitations: "Limitations", reviewed: "Reviewed", morning: "Morning", evening: "Evening", both: "Morning and evening",
  },
  es: {
    back: "Volver al inicio", eyebrow: "TU PUNTO DE PARTIDA", title: "Conozcamos", emphasis: "tus objetivos de cuidado.",
    intro: "Unas preguntas nos ayudarán a ofrecerte una experiencia educativa más relevante.",
    name: "¿Cómo te llamamos?", namePlaceholder: "Tu nombre",
    goal: "¿En qué te gustaría recibir orientación?", goals: [["hydration","Hidratación"],["texture","Textura de la piel"],["tone","Tono de apariencia desigual"],["simple","Una rutina más sencilla"],["learn","Conocer ingredientes"]],
    feel: "¿Cómo suele sentirse tu piel?", feels: [["dry","Seca o tirante"],["oily","Grasa o brillante"],["combination","Una combinación"],["balanced","Mayormente equilibrada"],["unsure","No lo sé"]],
    sensitivity: "¿Cómo describirías la sensibilidad de tu piel?", sensitivities: [["often","Suele ser sensible"],["sometimes","A veces presenta reacciones"],["rarely","Rara vez presenta reacciones"],["unsure","No lo sé"]],
    routine: "¿Actualmente tienes una rutina de cuidado?", routines: [["none","Todavía no"],["basic","Uno o dos pasos"],["regular","Una rutina regular"]],
    submit: "Guardar mi perfil", required: "Completa los campos y acepta el almacenamiento para continuar.",
    consent: "Acepto guardar estas preferencias de cuidado por un máximo de 30 días. Puedo eliminarlas desde esta página.",
    saving: "Guardando…", saveError: "No pudimos guardar tu perfil. Verifica que la API y la base de datos estén funcionando e inténtalo nuevamente.",
    savedText: "Tus preferencias se guardan por un máximo de 30 días. Tu nombre no fue enviado.",
    delete: "Eliminar mi perfil guardado", existingProfile: "Hay un perfil guardado en esta pestaña. Elimínalo antes de crear otro.", deleted: "Tu perfil guardado fue eliminado.", deleting: "Eliminando…",
    deleteError: "No pudimos eliminar el perfil. Inténtalo nuevamente.",
    result: "Tu perfil está listo", resultText: "Tus preferencias se guardaron para este prototipo.",
    selectedGoal: "Objetivo principal", skinFeel: "Sensación de la piel", sensitivityLabel: "Sensibilidad", routineLabel: "Rutina actual",
    restart: "Editar mis respuestas", home: "Volver al inicio", notice: "Orientación educativa únicamente; no es un diagnóstico ni una recomendación médica.",
    privacy: "No ingreses datos médicos ni subas fotografías en este prototipo.",
    recommendations: "Tu propuesta de rutina personalizada", selectionCriteria: "Qué buscar en la etiqueta", sources: "Fuentes de referencia", limitations: "Limitaciones", reviewed: "Revisado", morning: "Mañana", evening: "Noche", both: "Mañana y noche",
  }
} as const;

export default function ProfilePage() {
  const [locale, setLocale] = useState<Locale>("es");
  const [answers, setAnswers] = useState<Answers>({ name: "", goal: "", skinFeel: "", sensitivity: "", routine: "" });
  const [submitted, setSubmitted] = useState(false);
  const [consent, setConsent] = useState(false);
  const [saving, setSaving] = useState(false);
  const [deleting, setDeleting] = useState(false);
  const [savedProfile, setSavedProfile] = useState<SavedProfile | null>(null);
  const [recommendationResult, setRecommendationResult] = useState<RecommendationResult | null>(null);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");
  const t = labels[locale];

  useEffect(() => {
    document.documentElement.lang = locale;
  }, [locale]);

  useEffect(() => {
    const stored = sessionStorage.getItem(PROFILE_SESSION_KEY);
    if (!stored) return;
    try {
      setSavedProfile(JSON.parse(stored) as SavedProfile);
    } catch {
      sessionStorage.removeItem(PROFILE_SESSION_KEY);
    }
  }, []);

  function update<K extends keyof Answers>(key: K, value: Answers[K]) {
    setAnswers((current) => ({ ...current, [key]: value }));
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!answers.name.trim() || !answers.goal || !answers.skinFeel || !answers.sensitivity || !answers.routine || !consent) {
      setError(t.required);
      return;
    }

    setError("");
    setNotice("");
    setSaving(true);
    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
      const response = await fetch(`${apiUrl}/api/v1/profiles`, {
        method: "POST",
        credentials: "include",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          consent_to_storage: true,
          goal: answers.goal,
          skin_feel: answers.skinFeel,
          sensitivity: answers.sensitivity,
          routine: answers.routine,
        }),
      });
      if (!response.ok) throw new Error("Profile request failed");
      const profile = await response.json() as SavedProfile;
      setSavedProfile(profile);
      sessionStorage.setItem(PROFILE_SESSION_KEY, JSON.stringify(profile));
      try {
        const recommendationResponse = await fetch(`${apiUrl}/api/v1/recommendations`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            locale,
            goal: answers.goal,
            skin_feel: answers.skinFeel,
            sensitivity: answers.sensitivity,
            routine: answers.routine,
          }),
        });
        if (recommendationResponse.ok) {
          setRecommendationResult(await recommendationResponse.json() as RecommendationResult);
        }
      } catch {
        setRecommendationResult(null);
      }
      setSubmitted(true);
    } catch {
      setError(t.saveError);
    } finally {
      setSaving(false);
    }
  }

  async function handleDeleteProfile() {
    if (!savedProfile) return;
    setDeleting(true);
    setError("");
    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
      const response = await fetch(`${apiUrl}/api/v1/profiles/${savedProfile.profile_id}`, {
        method: "DELETE",
        headers: { "X-Profile-Token": savedProfile.access_token },
      });
      if (!response.ok) throw new Error("Profile deletion failed");
      sessionStorage.removeItem(PROFILE_SESSION_KEY);
      setSavedProfile(null);
      setNotice(t.deleted);
      setSubmitted(false);
      setConsent(false);
    } catch {
      setError(t.deleteError);
    } finally {
      setDeleting(false);
    }
  }

  const optionGroup = (options: readonly (readonly [string, string])[], value: string, onChange: (value: string) => void) => (
    <div className="choice-grid">
      {options.map(([optionValue, label]) => (
        <button key={optionValue} type="button" className={value === optionValue ? "choice-option selected" : "choice-option"} onClick={() => onChange(optionValue)} aria-pressed={value === optionValue}>
          {label}
        </button>
      ))}
    </div>
  );

  const findLabel = (options: readonly (readonly [string, string])[], value: string) => options.find(([key]) => key === value)?.[1] ?? "—";

  return (
    <main className="profile-shell">
      <header className="profile-topbar">
        <Link className="brand" href="/"><span className="brand-mark"><Sparkles size={18}/></span> SKINVERSE<span className="brand-ai">AI</span></Link>
        <div className="profile-actions">
          <button className="language-toggle" type="button" onClick={() => setLocale(locale === "es" ? "en" : "es")}>{locale === "es" ? "English" : "Español"}</button>
          <Link className="back-link" href="/"><ArrowLeft size={15}/> {t.back}</Link>
        </div>
      </header>

      <section className="profile-content">
        <div className="profile-heading"><span className="section-kicker">{t.eyebrow}</span><h1>{t.title}<br/><em>{t.emphasis}</em></h1><p>{t.intro}</p></div>
        {!submitted ? (
          <form className="onboarding-card" onSubmit={handleSubmit}>
            <label className="field-label" htmlFor="profile-name">{t.name}</label>
            <input id="profile-name" className="profile-input" value={answers.name} onChange={(event) => update("name", event.target.value)} placeholder={t.namePlaceholder} maxLength={60} required/>
            <fieldset className="question-field"><legend>{t.goal}</legend>{optionGroup(t.goals, answers.goal, (value) => update("goal", value))}</fieldset>
            <fieldset className="question-field"><legend>{t.feel}</legend>{optionGroup(t.feels, answers.skinFeel, (value) => update("skinFeel", value))}</fieldset>
            <fieldset className="question-field"><legend>{t.sensitivity}</legend>{optionGroup(t.sensitivities, answers.sensitivity, (value) => update("sensitivity", value))}</fieldset>
            <fieldset className="question-field"><legend>{t.routine}</legend>{optionGroup(t.routines, answers.routine, (value) => update("routine", value))}</fieldset>
            {error && <p className="form-error" role="alert">{error}</p>}
            {notice && <p className="success-note" role="status">{notice}</p>}
            {savedProfile && <div className="saved-profile-notice"><p>{t.existingProfile}</p><button className="secondary-button" type="button" onClick={handleDeleteProfile} disabled={deleting}>{deleting ? t.deleting : t.delete}</button></div>}
            <label className="consent-check"><input type="checkbox" checked={consent} onChange={(event) => setConsent(event.target.checked)} required/> <span>{t.consent}</span></label>
            <button className="primary-button profile-submit" type="submit" disabled={saving || Boolean(savedProfile)}>{saving ? t.saving : t.submit} <ArrowRight size={17}/></button>
            <p className="privacy-note"><ShieldCheck size={15}/> {t.privacy}</p>
          </form>
        ) : (
          <section className="onboarding-card result-card" aria-live="polite">
            <CheckCircle2 className="result-icon" size={34}/>
            <h2>{t.result}, {answers.name}.</h2>
            <p>{savedProfile ? t.savedText : t.resultText}</p>
            <dl className="result-list">
              <div><dt>{t.selectedGoal}</dt><dd>{findLabel(t.goals, answers.goal)}</dd></div>
              <div><dt>{t.skinFeel}</dt><dd>{findLabel(t.feels, answers.skinFeel)}</dd></div>
              <div><dt>{t.sensitivityLabel}</dt><dd>{findLabel(t.sensitivities, answers.sensitivity)}</dd></div>
              <div><dt>{t.routineLabel}</dt><dd>{findLabel(t.routines, answers.routine)}</dd></div>
            </dl>
            {recommendationResult && (
              <section className="recommendation-results" aria-live="polite">
                <h3>{t.recommendations}</h3>
                <p>{recommendationResult.summary}</p>
                <div className="recommendation-list">
                  {recommendationResult.recommendations.map((item) => (
                    <article className="recommendation-item" key={item.step}>
                      <div className="recommendation-item-heading">
                        <h4>{item.title}</h4>
                        <span>{item.timing === "morning" ? t.morning : item.timing === "evening" ? t.evening : t.both}</span>
                      </div>
                      <p>{item.reason}</p>
                      <p>{item.guidance}</p>
                      <div className="selection-criteria">
                        <strong>{t.selectionCriteria}</strong>
                        <p>{item.selection_criteria}</p>
                        <strong>{t.sources}</strong>
                        <ul>
                          {item.selection_sources.map((source) => (
                            <li key={source.url}>
                              <a href={source.url} target="_blank" rel="noreferrer">{source.name}</a>
                              <small> · {t.reviewed}: {source.reviewed_at}</small>
                            </li>
                          ))}
                        </ul>
                        <strong>{t.limitations}</strong>
                        <p>{item.selection_limitations}</p>
                      </div>
                    </article>
                  ))}
                </div>
                <p className="safety-note">{recommendationResult.safety_note}</p>
              </section>
            )}
            <p className="safety-note">{t.notice}</p>
            {savedProfile && <button className="secondary-button delete-profile" type="button" onClick={handleDeleteProfile} disabled={deleting}>{deleting ? t.deleting : t.delete}</button>}
            {error && <p className="form-error" role="alert">{error}</p>}
            <div className="result-actions"><button className="secondary-button" type="button" onClick={() => setSubmitted(false)}>{t.restart}</button><Link className="primary-button" href="/">{t.home} <ArrowRight size={16}/></Link></div>
          </section>
        )}
      </section>
      <footer className="profile-footer">© 2026 SKINVERSE AI · Concept prototype</footer>
    </main>
  );
}
