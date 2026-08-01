import { Suspense } from "react";

import { AiSearchSection } from "@/components/ai-search-section";
import { FiltersBar } from "@/components/filters-bar";
import { PropertyGrid } from "@/components/property-grid";
import { fetchFilterMeta, fetchProperties } from "@/lib/api";
import type { PropertyFilters } from "@/lib/types";

export const dynamic = "force-dynamic";

interface HomePageProps {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}

function pickString(value: string | string[] | undefined): string | undefined {
  return typeof value === "string" && value.length > 0 ? value : undefined;
}

export default async function HomePage({ searchParams }: HomePageProps) {
  const params = await searchParams;

  const listingTypeRaw = pickString(params.listing_type);
  const sortRaw = pickString(params.sort);
  const bedroomsRaw = pickString(params.bedrooms);
  const bedrooms = bedroomsRaw ? Number(bedroomsRaw) : undefined;

  const filters: PropertyFilters = {
    listing_type: listingTypeRaw === "sale" || listingTypeRaw === "rent" ? listingTypeRaw : undefined,
    property_type: pickString(params.property_type),
    city: pickString(params.city),
    bedrooms: Number.isFinite(bedrooms) ? bedrooms : undefined,
    sort:
      sortRaw === "price_asc" || sortRaw === "price_desc" || sortRaw === "newest"
        ? sortRaw
        : "newest",
    page_size: 48,
  };

  const [propertiesResponse, filterMeta] = await Promise.all([
    fetchProperties(filters),
    fetchFilterMeta(),
  ]);

  return (
    <div className="mx-auto max-w-7xl space-y-10 px-4 py-8 sm:px-6 lg:px-8">
      <AiSearchSection />

      <section>
        <div className="mb-6 flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h2 className="text-xl font-semibold">Browse all listings</h2>
            <p className="text-sm text-muted-foreground">
              {propertiesResponse.total} propert{propertiesResponse.total === 1 ? "y" : "ies"}{" "}
              available
            </p>
          </div>
          <Suspense fallback={<div className="h-8" />}>
            <FiltersBar meta={filterMeta} />
          </Suspense>
        </div>

        {propertiesResponse.items.length === 0 ? (
          <p className="rounded-lg border border-dashed p-10 text-center text-muted-foreground">
            No properties match your filters. Try adjusting them.
          </p>
        ) : (
          <PropertyGrid properties={propertiesResponse.items} />
        )}
      </section>
    </div>
  );
}
