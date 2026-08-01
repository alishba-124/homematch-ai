"use client";

import { HeartCrack } from "lucide-react";

import { useFavorites } from "@/components/providers/favorites-provider";
import { PropertyGrid } from "@/components/property-grid";
import { PropertyGridSkeleton } from "@/components/property-grid-skeleton";

export default function FavoritesPage() {
  const { favoriteProperties, isLoaded } = useFavorites();

  return (
    <div className="mx-auto max-w-7xl space-y-6 px-4 py-8 sm:px-6 lg:px-8">
      <div>
        <h1 className="text-2xl font-bold tracking-tight">Your Favorites</h1>
        <p className="text-sm text-muted-foreground">Properties you&apos;ve saved for later.</p>
      </div>

      {!isLoaded && <PropertyGridSkeleton count={4} />}

      {isLoaded && favoriteProperties.length === 0 && (
        <div className="flex flex-col items-center gap-3 rounded-xl border border-dashed py-20 text-center">
          <HeartCrack className="h-10 w-10 text-muted-foreground" />
          <p className="font-medium">No favorites yet</p>
          <p className="max-w-sm text-sm text-muted-foreground">
            Tap the heart icon on any property to save it here.
          </p>
        </div>
      )}

      {isLoaded && favoriteProperties.length > 0 && (
        <PropertyGrid properties={favoriteProperties} />
      )}
    </div>
  );
}
