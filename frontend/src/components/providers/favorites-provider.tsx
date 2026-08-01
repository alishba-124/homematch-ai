"use client";

import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useState,
  type ReactNode,
} from "react";
import { toast } from "sonner";

import { addFavorite, fetchFavorites, removeFavorite } from "@/lib/api";
import type { Property } from "@/lib/types";

interface FavoritesContextValue {
  favoriteProperties: Property[];
  isLoaded: boolean;
  isFavorite: (id: number) => boolean;
  toggleFavorite: (property: Property) => void;
}

const FavoritesContext = createContext<FavoritesContextValue | null>(null);

export function FavoritesProvider({ children }: { children: ReactNode }) {
  const [favorites, setFavorites] = useState<Map<number, Property>>(new Map());
  const [isLoaded, setIsLoaded] = useState(false);

  useEffect(() => {
    let cancelled = false;
    fetchFavorites()
      .then((list) => {
        if (!cancelled) setFavorites(new Map(list.map((p) => [p.id, p])));
      })
      .catch(() => {
        // Favorites are a nice-to-have; a failed initial fetch just means
        // nothing shows as saved yet, no need to surface an error.
      })
      .finally(() => {
        if (!cancelled) setIsLoaded(true);
      });
    return () => {
      cancelled = true;
    };
  }, []);

  const isFavorite = useCallback((id: number) => favorites.has(id), [favorites]);

  const toggleFavorite = useCallback(
    (property: Property) => {
      const wasFavorite = favorites.has(property.id);

      setFavorites((prev) => {
        const next = new Map(prev);
        if (wasFavorite) next.delete(property.id);
        else next.set(property.id, property);
        return next;
      });

      const revert = () =>
        setFavorites((prev) => {
          const next = new Map(prev);
          if (wasFavorite) next.set(property.id, property);
          else next.delete(property.id);
          return next;
        });

      const request = wasFavorite ? removeFavorite(property.id) : addFavorite(property.id);
      request
        .then(() => {
          toast.success(wasFavorite ? "Removed from favorites" : "Saved to favorites", {
            description: property.title,
          });
        })
        .catch(() => {
          revert();
          toast.error("Something went wrong. Please try again.");
        });
    },
    [favorites]
  );

  const favoriteProperties = useMemo(() => Array.from(favorites.values()), [favorites]);

  const value = useMemo(
    () => ({ favoriteProperties, isLoaded, isFavorite, toggleFavorite }),
    [favoriteProperties, isLoaded, isFavorite, toggleFavorite]
  );

  return <FavoritesContext.Provider value={value}>{children}</FavoritesContext.Provider>;
}

export function useFavorites() {
  const ctx = useContext(FavoritesContext);
  if (!ctx) throw new Error("useFavorites must be used within a FavoritesProvider");
  return ctx;
}
