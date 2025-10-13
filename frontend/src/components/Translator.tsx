"use client";

import { useState } from "react";
import styles from "./Translator.module.scss";

interface TranslationResponse {
  model: string;
  target_lang: string;
  translation: string;
}

interface TranslatorProps {
  models: string[];
}

const LANGUAGES = [
  "English",
  "German",
  "French",
  "Spanish",
  "Italian",
  "Polish",
  "Czech",
  "Dutch",
  "Russian",
  "Ukrainian",
];

export default function Translator({ models }: TranslatorProps) {
  const [model, setModel] = useState(models[0] ?? "");
  const [text, setText] = useState("");
  const [targetLang, setTargetLang] = useState("English");
  const [result, setResult] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function handleTranslate() {
    if (!text.trim()) return;

    setLoading(true);
    setError("");
    setResult("");

    try {
      const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/translate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text, target_lang: targetLang, model }),
      });

      if (!res.ok) throw new Error(`Server responded with ${res.status}`);

      const data: TranslationResponse = await res.json();
      setResult(data.translation || "No translation received");
    } catch (err) {
      const error = err as Error;
      setError(error.message || "Error during translation");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className={styles.container}>
      <h1>Translator</h1>

      <div className={styles.controls}>
        <label>
          Model:
          <select
            value={model}
            onChange={(e) => setModel(e.target.value)}
            disabled={loading}
          >
            {models.map((m) => (
              <option key={m}>{m}</option>
            ))}
          </select>
        </label>

        <label>
          Target language:
          <select
            value={targetLang}
            onChange={(e) => setTargetLang(e.target.value)}
            disabled={loading}
          >
            {LANGUAGES.map((lang) => (
              <option key={lang}>{lang}</option>
            ))}
          </select>
        </label>
      </div>

      <textarea
        placeholder="Enter text..."
        value={text}
        onChange={(e) => setText(e.target.value)}
        disabled={loading}
      />

      <button onClick={handleTranslate} disabled={loading || !text.trim()}>
        {loading ? "Translating..." : "Translate"}
      </button>

      {error && <p className={styles.error}>⚠️ {error}</p>}

      {result && (
        <div className={styles.result}>
          <h3>Translation:</h3>
          <p>{result}</p>
        </div>
      )}
    </div>
  );
}
