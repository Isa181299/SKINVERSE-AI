"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import {
  Activity,
  ArrowRight,
  CalendarDays,
  Droplets,
  ShieldCheck,
  Sparkles,
  Languages,
} from "lucide-react";

type Locale = "en" | "es";

const copy = {
  en: {
    navExplore: "Explore",
    navCatalogue: "Catalogue",
    navApproach: "Our approach",
    getStarted: "Get started",
    account: "My account",
    eyebrow: "YOUR PERSONAL SKINCARE SPACE",
    heroLine1: "Your skin.",
    heroLine2: "Your story.",
    heroLine3: "Your care.",
    heroText:
      "A more thoughtful way to understand your skincare needs, discover helpful knowledge and build routines around your preferences.",
    createProfile: "Create your skin profile",
    microcopy: "Personalized education. Clear explanations. You stay in control.",
    artLabel: "A little more you",
    artTitle: "Care, with confidence.",
    artFoot: "SKINVERSE AI · 2027",
    noteTop: "science meets self-care",
    noteBottom: "made around you ✳",
    introKicker: "A NEW KIND OF SKINCARE COMPANION",
    introTitle: "Good skin guidance",
    introEmphasis: "starts with listening.",
    introText:
      "Skincare can feel complicated. SKINVERSE brings your preferences, clear educational guidance and thoughtful technology into one calm, easy-to-use experience.",
    featureKicker: "YOUR SPACE, YOUR PACE",
    featureTitle: "Explore what works",
    featureEmphasis: "for you.",
    features: [
      { title: "Skin profile", text: "Share your goals and preferences to shape a routine that fits you.", tag: "Personalized" },
      { title: "My routine", text: "Build a simple morning and evening skincare routine, step by step.", tag: "Daily care" },
      { title: "Routine planner", text: "Keep track of your routine and build consistent habits.", tag: "Coming soon" },
      { title: "Skin insights", text: "Explore educational information about skin and ingredients.", tag: "AI-assisted · planned" },
    ],
    profileKicker: "START WITH YOU",
    profileTitle: "Small steps.",
    profileEmphasis: "More confident care.",
    profileText: "Your skincare journey begins with your goals, your preferences and the questions you want answered.",
    join: "Start your profile",
    privacy: "Your privacy and wellbeing come first.",
    disclaimer:
      "SKINVERSE AI is an early-stage skincare education concept. It does not diagnose, treat or prevent medical conditions and is not a substitute for professional medical advice. Photo-based AI analysis is not active in this prototype.",
    languageLabel: "Español",
  },
  es: {
    navExplore: "Explorar",
    navCatalogue: "Catálogo",
    navApproach: "Nuestro enfoque",
    getStarted: "Comenzar",
    account: "Mi cuenta",
    eyebrow: "TU ESPACIO PERSONAL DE CUIDADO DE LA PIEL",
    heroLine1: "Tu piel.",
    heroLine2: "Tu historia.",
    heroLine3: "Tu cuidado.",
    heroText:
      "Una forma más consciente de comprender tus necesidades de cuidado, descubrir información útil y crear rutinas según tus preferencias.",
    createProfile: "Crear mi perfil de piel",
    microcopy: "Educación personalizada. Explicaciones claras. Tú tienes el control.",
    artLabel: "Un poco más de ti",
    artTitle: "Cuídate con confianza.",
    artFoot: "SKINVERSE AI · 2027",
    noteTop: "ciencia y autocuidado",
    noteBottom: "pensado para ti ✳",
    introKicker: "UNA NUEVA FORMA DE ACOMPAÑAR TU CUIDADO",
    introTitle: "Una buena orientación",
    introEmphasis: "empieza por escucharte.",
    introText:
      "El cuidado de la piel puede parecer complicado. SKINVERSE reúne tus preferencias, orientación educativa clara y tecnología responsable en una experiencia sencilla.",
    featureKicker: "TU ESPACIO, A TU RITMO",
    featureTitle: "Descubre lo que funciona",
    featureEmphasis: "para ti.",
    features: [
      { title: "Perfil de piel", text: "Comparte tus objetivos y preferencias para crear una rutina adecuada para ti.", tag: "Personalizado" },
      { title: "Mi rutina", text: "Construye una rutina sencilla de mañana y noche, paso a paso.", tag: "Cuidado diario" },
      { title: "Planificador", text: "Organiza tu rutina y desarrolla hábitos constantes.", tag: "Próximamente" },
      { title: "Información sobre tu piel", text: "Descubre contenido educativo sobre la piel y sus ingredientes.", tag: "IA asistida · planificada" },
    ],
    profileKicker: "EMPIEZA POR TI",
    profileTitle: "Pequeños pasos.",
    profileEmphasis: "Un cuidado con confianza.",
    profileText: "Tu experiencia comienza con tus objetivos, tus preferencias y las preguntas que quieres resolver.",
    join: "Crear mi perfil",
    privacy: "Tu privacidad y bienestar son lo primero.",
    disclaimer:
      "SKINVERSE AI es un concepto en etapa inicial de educación sobre el cuidado de la piel. No diagnostica, trata ni previene enfermedades y no sustituye la orientación de un profesional de salud. El análisis de fotografías mediante IA todavía no está activo en este prototipo.",
    languageLabel: "English",
  },
};

const icons = [Sparkles, Droplets, CalendarDays, Activity];

export default function Home() {
  const [locale, setLocale] = useState<Locale>("en");
  const t = copy[locale];

  useEffect(() => {
    document.documentElement.lang = locale;
  }, [locale]);

  return (
    <main className="shell">
      <header className="topbar">
        <Link className="brand" href="/" aria-label="Skinverse home">
          <span className="brand-mark"><Sparkles size={19} /></span>
          SKINVERSE<span className="brand-ai">AI</span>
        </Link>
        <nav aria-label="Main navigation">
          <Link href="/catalogue">{t.navCatalogue}</Link>
          <a href="#features">{t.navExplore}</a>
          <a href="#approach">{t.navApproach}</a>
          <button
            className="language-toggle"
            type="button"
            onClick={() => setLocale(locale === "en" ? "es" : "en")}
            aria-label={locale === "en" ? "Cambiar a español" : "Switch to English"}
          >
            <Languages size={15} /> {t.languageLabel}
          </button>
          <a className="nav-account" href="/account">{t.account}</a>
          <a className="nav-cta" href="/profile">{t.getStarted} <ArrowRight size={15}/></a>
        </nav>
      </header>

      <section className="hero">
        <div className="hero-copy">
          <div className="eyebrow"><span className="pulse"/> {t.eyebrow}</div>
          <h1>{t.heroLine1}<br/><em>{t.heroLine2}</em><br/>{t.heroLine3}</h1>
          <p className="hero-text">{t.heroText}</p>
          <a className="primary-button" href="/profile">{t.createProfile} <ArrowRight size={17}/></a>
          <p className="microcopy">{t.microcopy}</p>
        </div>
        <div className="hero-art" aria-label="Skincare-inspired abstract illustration">
          <div className="orb orb-one"/><div className="orb orb-two"/><div className="orb orb-three"/>
          <div className="art-card">
            <span className="art-spark"><Sparkles size={22}/></span>
            <span className="art-label">{t.artLabel}</span>
            <strong>{t.artTitle}</strong>
            <span className="art-foot">{t.artFoot}</span>
          </div>
          <span className="float-note note-top">{t.noteTop}</span>
          <span className="float-note note-bottom">{t.noteBottom}</span>
        </div>
      </section>

      <section className="intro" id="approach">
        <div><span className="section-kicker">{t.introKicker}</span><h2>{t.introTitle}<br/><em>{t.introEmphasis}</em></h2></div>
        <p>{t.introText}</p>
      </section>

      <section className="features" id="features">
        <div className="section-heading">
          <div><span className="section-kicker">{t.featureKicker}</span><h2>{t.featureTitle} <em>{t.featureEmphasis}</em></h2></div>
          <span className="feature-count">01 — 04</span>
        </div>
        <div className="feature-grid">
          {t.features.map((feature, i) => {
            const Icon = icons[i];
            return (
              <article className="feature-card" key={feature.title}>
                <div className="feature-top"><span className="feature-icon"><Icon size={20}/></span><span className="feature-index">0{i+1}</span></div>
                <h3>{feature.title}</h3><p>{feature.text}</p><span className="feature-tag">{feature.tag}</span>
              </article>
            );
          })}
        </div>
      </section>

      <section className="profile-banner" id="profile">
        <div><span className="section-kicker">{t.profileKicker}</span><h2>{t.profileTitle}<br/><em>{t.profileEmphasis}</em></h2><p>{t.profileText}</p></div>
        <a className="light-button" href="/profile">{t.join} <ArrowRight size={17}/></a>
      </section>

      <footer>
        <Link className="brand footer-brand" href="/"><span className="brand-mark"><Sparkles size={17}/></span> SKINVERSE<span className="brand-ai">AI</span></Link>
        <span className="footer-note"><ShieldCheck size={14}/> {t.privacy}</span>
        <span className="copyright">© 2026 SKINVERSE AI · Concept prototype</span>
      </footer>
      <p className="disclaimer">{t.disclaimer}</p>
    </main>
  );
}
