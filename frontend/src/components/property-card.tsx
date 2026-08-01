import { Bath, BedDouble, MapPin, Ruler } from "lucide-react";
import Image from "next/image";
import Link from "next/link";

import { FavoriteButton } from "@/components/favorite-button";
import { Badge } from "@/components/ui/badge";
import { formatPrice } from "@/lib/format";
import type { Property } from "@/lib/types";

interface PropertyCardProps {
  property: Property;
  matchScore?: number;
  explanation?: string;
  priority?: boolean;
}

export function PropertyCard({ property, matchScore, explanation, priority }: PropertyCardProps) {
  return (
    <div className="group flex h-full flex-col overflow-hidden rounded-xl border bg-card text-card-foreground shadow-sm ring-1 ring-foreground/5 transition-all hover:-translate-y-0.5 hover:shadow-lg">
      <Link href={`/properties/${property.id}`} className="relative block aspect-[4/3] w-full shrink-0 overflow-hidden bg-muted">
        <Image
          src={property.image_url}
          alt={property.title}
          fill
          priority={priority}
          sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 25vw"
          className="object-cover transition-transform duration-500 group-hover:scale-105"
        />
        <div className="absolute left-3 top-3 flex flex-wrap gap-1.5">
          <Badge className={property.listing_type === "rent" ? "bg-blue-600 text-white" : "bg-emerald-600 text-white"}>
            {property.listing_type === "rent" ? "For Rent" : "For Sale"}
          </Badge>
          {matchScore !== undefined && (
            <Badge className="bg-brand-gold text-white">{matchScore}% match</Badge>
          )}
        </div>
        <FavoriteButton property={property} className="absolute right-3 top-3 bg-background/85" />
      </Link>

      <div className="flex flex-1 flex-col p-4">
        <Link href={`/properties/${property.id}`} className="hover:underline">
          <h3 className="truncate font-semibold leading-tight">{property.title}</h3>
        </Link>
        <p className="mt-1 flex items-center gap-1 text-sm text-muted-foreground">
          <MapPin className="h-3.5 w-3.5 shrink-0" />
          <span className="truncate">
            {property.location}, {property.city}
          </span>
        </p>

        <p className="mt-2 text-lg font-bold text-primary">
          {formatPrice(property.price, property.listing_type)}
        </p>

        <div className="mt-3 flex items-center gap-4 text-sm text-muted-foreground">
          <span className="flex items-center gap-1">
            <BedDouble className="h-4 w-4" /> {property.bedrooms}
          </span>
          <span className="flex items-center gap-1">
            <Bath className="h-4 w-4" /> {property.bathrooms}
          </span>
          <span className="flex items-center gap-1">
            <Ruler className="h-4 w-4" /> {property.area_sqft.toLocaleString()} sqft
          </span>
        </div>

        {explanation && (
          <p className="mt-3 line-clamp-3 rounded-md bg-muted p-2 text-xs text-muted-foreground">
            {explanation}
          </p>
        )}
      </div>
    </div>
  );
}
