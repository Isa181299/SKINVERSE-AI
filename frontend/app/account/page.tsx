"use client";

import { type FormEvent, useEffect, useState } from "react";
import Link from "next/link";
import { ArrowLeft, ArrowRight, LockKeyhole, Sparkles, UserRound } from "lucide-react";

type Locale = "es" | "en";
type Account = { id: string; email: string; created_at: string };

const text = {
  es: {
    back: "Volver al inicio", title: "Tu espacio", subtitle: "Accede a tu experiencia SKINVERSE.",
    login: "Iniciar sesión", register: "Crear cuenta", email: "Correo electrónico",
    password: "Contraseña", passwordHint: "Mínimo 10 caracteres",
    submitLogin: "Entrar", submitRegister: "Crear mi cuenta", loading: "Procesando…",
    error: "No pudimos completar la solicitud. Revisa tus datos e inténtalo de nuevo.",
    duplicate: "Ya existe una cuenta con este correo.", welcome: "¡Qué bueno tenerte aquí!",
    signedIn: "Has iniciado sesión con", logout: "Cerrar sesión", loggedOut: "Sesión cerrada.",
    security: "Tu contraseña se almacena mediante un hash seguro. La sesión usa una cookie HttpOnly.",
    profile: "Completar mi perfil de piel", export: "Descargar mis datos", deleteAccount: "Eliminar mi cuenta", confirmDelete: "Para eliminar la cuenta, confirma tu contraseña.", deleting: "Eliminando…", deletePassword: "Contraseña actual", deleteError: "No pudimos eliminar la cuenta. Verifica tu contraseña.", toggle: "English"
  },
  en: {
    back: "Back home", title: "Your space", subtitle: "Access your SKINVERSE experience.",
    login: "Sign in", register: "Create account", email: "Email address",
    password: "Password", passwordHint: "At least 10 characters",
    submitLogin: "Sign in", submitRegister: "Create my account", loading: "Working…",
    error: "We couldn't complete your request. Check your details and try again.",
    duplicate: "An account with this email already exists.", welcome: "Welcome back!",
    signedIn: "You are signed in as", logout: "Sign out", loggedOut: "You have signed out.",
    security: "Your password is stored as a secure hash. Sessions use an HttpOnly cookie.",
    profile: "Complete my skin profile", export: "Download my data", deleteAccount: "Delete my account", confirmDelete: "Confirm your password to delete the account.", deleting: "Deleting…", deletePassword: "Current password", deleteError: "We could not delete the account. Check your password.", toggle: "Español"
  }
};

export default function AccountPage() {
  const [locale, setLocale] = useState<Locale>("es");
  const [mode, setMode] = useState<"login" | "register">("register");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [account, setAccount] = useState<Account | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");
  const [deletePassword, setDeletePassword] = useState("");
  const t = text[locale];

  useEffect(() => {
    document.documentElement.lang = locale;
    const api = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
    fetch(`${api}/api/v1/auth/me`, { credentials: "include" })
      .then(async (response) => {
        if (response.ok) setAccount(await response.json() as Account);
      })
      .catch(() => undefined);
  }, [locale]);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setBusy(true);
    setError("");
    setNotice("");
    try {
      const api = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
      const response = await fetch(`${api}/api/v1/auth/${mode === "register" ? "register" : "login"}`, {
        method: "POST",
        credentials: "include",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });
      if (!response.ok) {
        if (response.status === 409) throw new Error(t.duplicate);
        throw new Error(t.error);
      }
      setAccount(await response.json() as Account);
      setPassword("");
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : t.error);
    } finally {
      setBusy(false);
    }
  }

  async function signOut() {
    setBusy(true);
    try {
      const api = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
      await fetch(`${api}/api/v1/auth/logout`, { method: "POST", credentials: "include" });
      setAccount(null);
      setNotice(t.loggedOut);
    } finally {
      setBusy(false);
    }
  }

  async function exportAccount() {
    setError("");
    try {
      const api = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
      const response = await fetch(`${api}/api/v1/auth/export`, { credentials: "include" });
      if (!response.ok) throw new Error(t.error);
      const blob = new Blob([JSON.stringify(await response.json(), null, 2)], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const link = document.createElement("a");
      link.href = url;
      link.download = "skinverse-my-data.json";
      link.click();
      URL.revokeObjectURL(url);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : t.error);
    }
  }

  async function deleteAccount(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!window.confirm(t.confirmDelete)) return;
    setBusy(true);
    setError("");
    try {
      const api = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
      const response = await fetch(`${api}/api/v1/auth/me`, {
        method: "DELETE",
        credentials: "include",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ password: deletePassword }),
      });
      if (!response.ok) throw new Error(t.deleteError);
      setAccount(null);
      setDeletePassword("");
      setNotice(t.loggedOut);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : t.deleteError);
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="account-shell">
      <header className="profile-topbar">
        <Link className="brand" href="/"><span className="brand-mark"><Sparkles size={18}/></span> SKINVERSE<span className="brand-ai">AI</span></Link>
        <div className="profile-actions">
          <button className="language-toggle" type="button" onClick={() => setLocale(locale === "es" ? "en" : "es")}>{t.toggle}</button>
          <Link className="back-link" href="/"><ArrowLeft size={15}/> {t.back}</Link>
        </div>
      </header>
      <section className="account-content">
        <span className="section-kicker">SKINVERSE AI · ACCOUNT</span>
        <div className="account-heading"><span className="account-icon"><UserRound size={22}/></span><h1>{account ? t.welcome : t.title}</h1><p>{t.subtitle}</p></div>
        {account ? (
          <div className="onboarding-card account-card" aria-live="polite">
            <p>{t.signedIn}</p><strong className="account-email">{account.email}</strong>
            <p className="privacy-note"><LockKeyhole size={15}/>{t.security}</p>
            {notice && <p className="success-note" role="status">{notice}</p>}
            <Link className="primary-button account-primary" href="/profile">{t.profile}<ArrowRight size={17}/></Link>
            <button className="secondary-button account-logout" type="button" onClick={exportAccount} disabled={busy}>{t.export}</button>
            <button className="secondary-button account-logout" type="button" onClick={signOut} disabled={busy}>{t.logout}</button>
            <form className="account-delete-form" onSubmit={deleteAccount}>
              <p>{t.confirmDelete}</p>
              <label className="field-label" htmlFor="delete-account-password">{t.deletePassword}</label>
              <input id="delete-account-password" className="profile-input" type="password" required value={deletePassword} onChange={(event) => setDeletePassword(event.target.value)} />
              <button className="danger-button" type="submit" disabled={busy}>{busy ? t.deleting : t.deleteAccount}</button>
            </form>
          </div>
        ) : (
          <form className="onboarding-card account-card" onSubmit={submit}>
            <div className="account-tabs">
              <button type="button" className={mode === "register" ? "account-tab active" : "account-tab"} onClick={() => {setMode("register");setError("");}}>{t.register}</button>
              <button type="button" className={mode === "login" ? "account-tab active" : "account-tab"} onClick={() => {setMode("login");setError("");}}>{t.login}</button>
            </div>
            <label className="field-label" htmlFor="account-email">{t.email}</label>
            <input id="account-email" className="profile-input" type="email" autoComplete="email" required maxLength={254} value={email} onChange={(event) => setEmail(event.target.value)}/>
            <label className="field-label account-password-label" htmlFor="account-password">{t.password}</label>
            <input id="account-password" className="profile-input" type="password" autoComplete={mode === "register" ? "new-password" : "current-password"} minLength={mode === "register" ? 10 : 1} maxLength={128} required value={password} onChange={(event) => setPassword(event.target.value)} aria-describedby="password-hint"/>
            {mode === "register" && <p className="account-hint" id="password-hint">{t.passwordHint}</p>}
            {error && <p className="form-error" role="alert">{error}</p>}
            <button className="primary-button account-primary" type="submit" disabled={busy}>{busy ? t.loading : mode === "register" ? t.submitRegister : t.submitLogin}<ArrowRight size={17}/></button>
            <p className="privacy-note"><LockKeyhole size={15}/>{t.security}</p>
          </form>
        )}
      </section>
      <footer className="profile-footer">© 2026 SKINVERSE AI · Concept prototype</footer>
    </main>
  );
}
