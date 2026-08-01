"use client";

import { Heart } from "lucide-react";

import { useFavorites } from "@/components/providers/favorites-provider";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";
import type { Property } from "@/lib/types";

interface FavoriteButtonProps {
  property: Property;
  className?: string;
}

export function FavoriteButton({ property, className }: FavoriteButtonProps) {
  const { isFavorite, toggleFavorite } = useFavorites();
  const favorite = isFavorite(property.id);

  return (
    <Button
      type="button"
      variant="secondary"
      size="icon"
      aria-label={favorite ? "Remove from favorites" : "Save to favorites"}
      aria-pressed={favorite}
      onClick={(e) => {
        e.preventDefault();
        e.stopPropagation();
        toggleFavorite(property);
      }}
      className={cn(
        "rounded-full shadow-sm backdrop-blur transition-transform hover:scale-110 active:scale-95",
        className
      )}
    >
      <Heart
        className={cn(
          "h-[1.1rem] w-[1.1rem] transition-colors",
          favorite ? "fill-red-500 text-red-500" : "text-foreground"
        )}
      />
    </Button>
  );
}
