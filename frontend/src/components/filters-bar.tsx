"use client";

import { X } from "lucide-react";
import { usePathname, useRouter, useSearchParams } from "next/navigation";
import { useCallback } from "react";

import { Button } from "@/components/ui/button";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import type { FilterMeta } from "@/lib/types";

const BEDROOM_OPTIONS = [1, 2, 3, 4, 5];
const FILTER_KEYS = ["listing_type", "property_type", "city", "bedrooms", "sort"];

const LISTING_TYPE_LABELS: Record<string, string> = {
  any: "For sale/rent",
  sale: "For sale",
  rent: "For rent",
};

const SORT_LABELS: Record<string, string> = {
  newest: "Newest",
  price_asc: "Price: Low to High",
  price_desc: "Price: High to Low",
};

export function FiltersBar({ meta }: { meta: FilterMeta }) {
  const router = useRouter();
  const pathname = usePathname();
  const searchParams = useSearchParams();

  const setParam = useCallback(
    (key: string, value: string | null) => {
      const params = new URLSearchParams(searchParams.toString());
      if (!value || value === "any") {
        params.delete(key);
      } else {
        params.set(key, value);
      }
      const qs = params.toString();
      router.push(qs ? `${pathname}?${qs}` : pathname, { scroll: false });
    },
    [pathname, router, searchParams]
  );

  const hasFilters = FILTER_KEYS.some((key) => searchParams.has(key));

  return (
    <div className="flex flex-wrap items-center gap-2">
      <Select
        value={searchParams.get("listing_type") ?? "any"}
        onValueChange={(v) => setParam("listing_type", v)}
      >
        <SelectTrigger className="w-[130px]">
          <SelectValue>{(v: string) => LISTING_TYPE_LABELS[v] ?? LISTING_TYPE_LABELS.any}</SelectValue>
        </SelectTrigger>
        <SelectContent>
          <SelectItem value="any">For sale/rent</SelectItem>
          <SelectItem value="sale">For sale</SelectItem>
          <SelectItem value="rent">For rent</SelectItem>
        </SelectContent>
      </Select>

      <Select
        value={searchParams.get("property_type") ?? "any"}
        onValueChange={(v) => setParam("property_type", v)}
      >
        <SelectTrigger className="w-[140px]">
          <SelectValue>{(v: string) => (v === "any" ? "Any type" : v)}</SelectValue>
        </SelectTrigger>
        <SelectContent>
          <SelectItem value="any">Any type</SelectItem>
          {meta.property_types.map((type) => (
            <SelectItem key={type} value={type}>
              {type}
            </SelectItem>
          ))}
        </SelectContent>
      </Select>

      <Select value={searchParams.get("city") ?? "any"} onValueChange={(v) => setParam("city", v)}>
        <SelectTrigger className="w-[150px]">
          <SelectValue>{(v: string) => (v === "any" ? "Any city" : v)}</SelectValue>
        </SelectTrigger>
        <SelectContent>
          <SelectItem value="any">Any city</SelectItem>
          {meta.cities.map((city) => (
            <SelectItem key={city} value={city}>
              {city}
            </SelectItem>
          ))}
        </SelectContent>
      </Select>

      <Select
        value={searchParams.get("bedrooms") ?? "any"}
        onValueChange={(v) => setParam("bedrooms", v)}
      >
        <SelectTrigger className="w-[110px]">
          <SelectValue>{(v: string) => (v === "any" ? "Any beds" : `${v}+ beds`)}</SelectValue>
        </SelectTrigger>
        <SelectContent>
          <SelectItem value="any">Any beds</SelectItem>
          {BEDROOM_OPTIONS.map((n) => (
            <SelectItem key={n} value={String(n)}>
              {n}+ beds
            </SelectItem>
          ))}
        </SelectContent>
      </Select>

      <Select
        value={searchParams.get("sort") ?? "newest"}
        onValueChange={(v) => setParam("sort", v)}
      >
        <SelectTrigger className="w-[170px]">
          <SelectValue>{(v: string) => SORT_LABELS[v] ?? SORT_LABELS.newest}</SelectValue>
        </SelectTrigger>
        <SelectContent>
          <SelectItem value="newest">Newest</SelectItem>
          <SelectItem value="price_asc">Price: Low to High</SelectItem>
          <SelectItem value="price_desc">Price: High to Low</SelectItem>
        </SelectContent>
      </Select>

      {hasFilters && (
        <Button variant="ghost" size="sm" onClick={() => router.push(pathname, { scroll: false })}>
          <X className="h-3.5 w-3.5" /> Reset
        </Button>
      )}
    </div>
  );
}
