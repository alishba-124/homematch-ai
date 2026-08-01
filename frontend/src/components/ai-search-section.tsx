"use client";

import { Loader2, Sparkles } from "lucide-react";
import { useState } from "react";

import { PropertyCard } from "@/components/property-card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { ApiError, aiSearch } from "@/lib/api";
import type { AISearchResponse } from "@/lib/types";

const EXAMPLE_QUERIES = [
  "2-bedroom apartment under $1500 near downtown",
  "House under $250,000 near schools",
  "Waterfront condo with a pool in Miami",
  "Pet-friendly apartment near transit",
];

export function AiSearchSection() {
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<AISearchResponse | null>(null);

  async function runSearch(q: string) {
    const trimmed = q.trim();
    if (trimmed.length < 3) {
      setError("Tell me a bit more about what you're looking for.");
      return;
    }
    setLoading(true);
    setError(null);
    try {
      const response = await aiSearch(trimmed, 6);
      setResult(response);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Something went wrong. Please try again.");
      setResult(null);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="relative overflow-hidden rounded-2xl border bg-gradient-to-br from-primary/10 via-background to-background p-6 sm:p-10">
      <div className="mx-auto max-w-3xl text-center">
        <div className="mx-auto mb-4 flex h-12 w-12 items-center justify-center rounded-full bg-primary text-primary-foreground">
          <Sparkles className="h-6 w-6" />
        </div>
        <h1 className="text-2xl font-bold tracking-tight sm:text-4xl">
          Find your next home, smarter
        </h1>
        <p className="mt-3 text-muted-foreground sm:text-lg">
          Describe what you&apos;re looking for in plain English and HomeMatch AI will recommend
          the best-fit listings and explain why.
        </p>

        <form
          onSubmit={(e) => {
            e.preventDefault();
            runSearch(query);
          }}
          className="mt-6 flex flex-col gap-2 sm:flex-row"
        >
          <Input
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            disabled={loading}
            placeholder="e.g. I need a 2-bedroom apartment under $1500 near downtown"
            className="h-12 flex-1 bg-background text-base"
          />
          <Button type="submit" size="lg" disabled={loading} className="h-12 px-6">
            {loading ? <Loader2 className="h-4 w-4 animate-spin" /> : "Ask AI"}
          </Button>
        </form>

        <div className="mt-4 flex flex-wrap items-center justify-center gap-2">
          {EXAMPLE_QUERIES.map((example) => (
            <button
              key={example}
              type="button"
              onClick={() => {
                setQuery(example);
                runSearch(example);
              }}
              className="rounded-full border bg-background px-3 py-1 text-xs text-muted-foreground transition-colors hover:border-primary hover:text-primary"
            >
              {example}
            </button>
          ))}
        </div>

        {error && <p className="mt-4 text-sm text-destructive">{error}</p>}
      </div>

      {result && (
        <div className="mx-auto mt-10 max-w-6xl">
          <div className="mb-4 flex flex-col gap-1 border-t pt-6 text-left sm:mb-6">
            <p className="text-sm text-muted-foreground">
              Results for &ldquo;{result.query}&rdquo;{" "}
              <span className={result.used_ai ? "font-medium text-primary" : ""}>
                &middot;{" "}
                {result.used_ai
                  ? "Powered by GPT"
                  : "Rule-based matching (set OPENAI_API_KEY for GPT-powered results)"}
              </span>
            </p>
            <p className="font-medium">{result.summary}</p>
          </div>

          {result.results.length === 0 ? (
            <p className="text-muted-foreground">
              No strong matches yet — try loosening your budget or criteria.
            </p>
          ) : (
            <div className="grid grid-cols-1 gap-6 text-left sm:grid-cols-2 lg:grid-cols-3">
              {result.results.map((match) => (
                <PropertyCard
                  key={match.property.id}
                  property={match.property}
                  matchScore={match.match_score}
                  explanation={match.explanation}
                />
              ))}
            </div>
          )}
        </div>
      )}
    </section>
  );
}
