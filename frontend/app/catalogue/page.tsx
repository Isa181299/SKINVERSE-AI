"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { ArrowLeft, ExternalLink, Search, ShieldCheck } from "lucide-react";

type Product = {
  id: string;
  brand: string;
  name: string;
  category: string;
  markets: Array<"peru" | "international">;
  currency: string | null;
  price: number | null;
  product_url: string | null;
  ingredients: string[];
  directions: string | null;
  warnings: string[];
  claims: string[];
  ingredient_source_url: string;
  product_source_url: string;
  verification_status: "verified" | "pending_review" | "rejected";
  verification_notes: string;
};

type Locale = "es" | "en";
type Category = "all" | "cleanser" | "moisturizer" | "serum" | "sunscreen" | "toner" | "exfoliant" | "mask" | "eye_care" | "lip_care" | "body_care" | "makeup" | "hair_care" | "other";

const API_BASE = (process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000").replace(/\/$/, "");
const categories: Category[] = ["all", "cleanser", "moisturizer", "serum", "sunscreen", "toner", "exfoliant", "mask", "eye_care", "lip_care", "body_care", "makeup", "hair_care", "other"];

const labels: Record<Locale, Record<string, string>> = {
  es: {
    title: "Catálogo de cuidado", subtitle: "Explora productos cosméticos con información contrastada en fuentes del fabricante.",
    search: "Buscar producto, marca o ingrediente", all: "Todas las categorías", market: "Mercado",
    peru: "Perú", international: "Internacional", allMarkets: "Todos los mercados",
    cleanser: "Limpiadores", moisturizer: "Hidratantes", serum: "Sérums", sunscreen: "Protectores solares",
    toner: "Tónicos", exfoliant: "Exfoliantes", mask: "Mascarillas", eye_care: "Contorno de ojos",
    lip_care: "Cuidado labial", body_care: "Cuidado corporal", makeup: "Maquillaje", hair_care: "Cuidado capilar", other: "Otros",
    loading: "Cargando catálogo…", empty: "No encontramos productos con esos filtros.", error: "No se pudo cargar el catálogo. Comprueba que la API esté disponible.",
    retry: "Volver a intentar", ingredients: "Ingredientes publicados", directions: "Modo de uso del fabricante",
    warnings: "Precauciones", source: "Consultar fuente del fabricante", noPrice: "Precio no verificado",
    noStock: "La ficha no confirma disponibilidad ni stock.", verified: "Fuente revisada", disclaimer: "Información educativa, no diagnóstico ni recomendación médica. Las fórmulas pueden cambiar: verifica siempre el INCI del envase. La inclusión en el catálogo no garantiza disponibilidad en tiendas.",
    count: "productos verificados", language: "English", back: "Volver al inicio", marketLabel: "Mercado"
  },
  en: {
    title: "Care catalogue", subtitle: "Explore cosmetic products with information checked against manufacturer sources.",
    search: "Search product, brand or ingredient", all: "All categories", market: "Market",
    peru: "Peru", international: "International", allMarkets: "All markets",
    cleanser: "Cleansers", moisturizer: "Moisturizers", serum: "Serums", sunscreen: "Sunscreens",
    toner: "Toners", exfoliant: "Exfoliants", mask: "Masks", eye_care: "Eye care",
    lip_care: "Lip care", body_care: "Body care", makeup: "Makeup", hair_care: "Hair care", other: "Other",
    loading: "Loading catalogue…", empty: "No products match these filters.", error: "The catalogue could not be loaded. Check that the API is available.",
    retry: "Try again", ingredients: "Published ingredients", directions: "Manufacturer directions",
    warnings: "Precautions", source: "View manufacturer source", noPrice: "Price not verified",
    noStock: "This listing does not confirm availability or stock.", verified: "Source reviewed", disclaimer: "Educational information only; not a diagnosis or medical recommendation. Formulas may change: always check the package INCI. A catalogue listing does not guarantee store availability.",
    count: "verified products", language: "Español", back: "Back to home", marketLabel: "Market"
  }
};

export default function CataloguePage() {
  const [locale, setLocale] = useState<Locale>("es");
  const [market, setMarket] = useState("both");
  const [category, setCategory] = useState<Category>("all");
  const [query, setQuery] = useState("");
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(false);
  const [refresh, setRefresh] = useState(0);
  const t = labels[locale];

  const requestUrl = useMemo(() => {
    const params = new URLSearchParams({ limit: "100" });
    if (market !== "both") params.set("market", market);
    if (category !== "all") params.set("category", category);
    if (query.trim()) params.set("q", query.trim());
    return `${API_BASE}/api/v1/catalogue?${params.toString()}`;
  }, [market, category, query]);

  useEffect(() => {
    const controller = new AbortController();
    const timer = window.setTimeout(async () => {
      setLoading(true);
      setError(false);
      try {
        const response = await fetch(requestUrl, { signal: controller.signal, cache: "no-store" });
        if (!response.ok) throw new Error("Catalogue request failed");
        const data: Product[] = await response.json();
        setProducts(data.filter((product) => product.verification_status === "verified"));
      } catch (err) {
        if (err instanceof Error && err.name !== "AbortError") setError(true);
      } finally {
        if (!controller.signal.aborted) setLoading(false);
      }
    }, 250);
    return () => {
      window.clearTimeout(timer);
      controller.abort();
    };
  }, [requestUrl, refresh]);

  return (
    <main className="catalogue-shell">
      <header className="catalogue-topbar">
        <Link className="back-link" href="/"><ArrowLeft size={16} /> {t.back}</Link>
        <Link className="brand" href="/">SKINVERSE<span className="brand-ai">AI</span></Link>
        <button className="language-toggle" type="button" onClick={() => setLocale(locale === "es" ? "en" : "es")}>{t.language}</button>
      </header>

      <section className="catalogue-heading">
        <span className="section-kicker">SKINVERSE AI · {t.verified.toUpperCase()}</span>
        <h1>{t.title}</h1>
        <p>{t.subtitle}</p>
      </section>

      <section className="catalogue-filters" aria-label="Catalogue filters">
        <label className="catalogue-search"><Search size={17} /><input value={query} onChange={(event) => setQuery(event.target.value)} placeholder={t.search} /></label>
        <label><span>{t.marketLabel}</span><select value={market} onChange={(event) => setMarket(event.target.value)}><option value="both">{t.allMarkets}</option><option value="peru">{t.peru}</option><option value="international">{t.international}</option></select></label>
        <label><span>{t.all}</span><select value={category} onChange={(event) => setCategory(event.target.value as Category)}>{categories.map((item) => <option key={item} value={item}>{item === "all" ? t.all : t[item]}</option>)}</select></label>
      </section>

      <div className="catalogue-result-line">{!loading && !error ? `${products.length} ${t.count}` : " "}</div>

      {loading && <p className="catalogue-state" role="status">{t.loading}</p>}
      {error && <div className="catalogue-state" role="alert"><p>{t.error}</p><button className="secondary-button" type="button" onClick={() => setRefresh((value) => value + 1)}>{t.retry}</button></div>}
      {!loading && !error && products.length === 0 && <p className="catalogue-state">{t.empty}</p>}

      {!loading && !error && <section className="catalogue-grid" aria-live="polite">
        {products.map((product) => (
          <article className="catalogue-card" key={product.id}>
            <div className="catalogue-card-top"><span>{t[product.category] || product.category}</span><span className="verified-mark"><ShieldCheck size={13} /> {t.verified}</span></div>
            <p className="catalogue-brand">{product.brand}</p>
            <h2>{product.name}</h2>
            <div className="catalogue-markets">{product.markets.map((item) => <span key={item}>{item === "peru" ? t.peru : t.international}</span>)}</div>
            <p className="catalogue-price">{product.price !== null && product.currency ? `${product.currency} ${product.price.toFixed(2)}` : t.noPrice}</p>
            <p className="catalogue-stock">{t.noStock}</p>
            {product.ingredients.length > 0 && <div className="catalogue-detail"><h3>{t.ingredients}</h3><p>{product.ingredients.slice(0, 7).join(" · ")}{product.ingredients.length > 7 ? " …" : ""}</p></div>}
            {product.directions && <div className="catalogue-detail"><h3>{t.directions}</h3><p>{product.directions}</p></div>}
            {product.warnings.length > 0 && <div className="catalogue-detail"><h3>{t.warnings}</h3><p>{product.warnings[0]}</p></div>}
            <a className="catalogue-source" href={product.product_source_url} target="_blank" rel="noreferrer">{t.source} <ExternalLink size={13} /></a>
          </article>
        ))}
      </section>}

      <footer className="catalogue-footer"><ShieldCheck size={15} /> {t.disclaimer}</footer>
    </main>
  );
}
