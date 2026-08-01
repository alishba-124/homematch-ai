import { Bath, BedDouble, Calendar, MapPin, Ruler } from "lucide-react";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import type { ReactNode } from "react";

import { FavoriteButton } from "@/components/favorite-button";
import { PropertyGallery } from "@/components/property-gallery";
import { PropertyMapWrapper } from "@/components/property-map-wrapper";
import { Badge } from "@/components/ui/badge";
import { ApiError, fetchProperty } from "@/lib/api";
import { formatPrice, formatTag } from "@/lib/format";

export const dynamic = "force-dynamic";

interface PropertyPageProps {
  params: Promise<{ id: string }>;
}

async function getProperty(id: string) {
  try {
    return await fetchProperty(id);
  } catch (err) {
    if (err instanceof ApiError && err.status === 404) {
      notFound();
    }
    throw err;
  }
}

export async function generateMetadata({ params }: PropertyPageProps): Promise<Metadata> {
  const { id } = await params;
  try {
    const property = await fetchProperty(id);
    return {
      title: `${property.title} — HomeMatch AI`,
      description: property.description,
    };
  } catch {
    return { title: "Property — HomeMatch AI" };
  }
}

export default async function PropertyPage({ params }: PropertyPageProps) {
  const { id } = await params;
  const property = await getProperty(id);

  return (
    <div className="mx-auto max-w-6xl px-4 py-8 sm:px-6 lg:px-8">
      <div className="grid grid-cols-1 gap-8 lg:grid-cols-3">
        <div className="lg:col-span-2">
          <PropertyGallery images={property.images} title={property.title} />

          <div className="mt-6">
            <div className="flex flex-wrap items-start justify-between gap-3">
              <div>
                <div className="flex flex-wrap items-center gap-2">
                  <Badge
                    className={
                      property.listing_type === "rent"
                        ? "bg-blue-600 text-white"
                        : "bg-emerald-600 text-white"
                    }
                  >
                    {property.listing_type === "rent" ? "For Rent" : "For Sale"}
                  </Badge>
                  <Badge variant="outline">{property.property_type}</Badge>
                </div>
                <h1 className="mt-2 text-2xl font-bold tracking-tight sm:text-3xl">
                  {property.title}
                </h1>
                <p className="mt-1 flex items-center gap-1.5 text-muted-foreground">
                  <MapPin className="h-4 w-4 shrink-0" />
                  {property.address}, {property.city}, {property.state} {property.zip_code}
                </p>
              </div>
              <FavoriteButton property={property} />
            </div>

            <div className="mt-6 grid grid-cols-2 gap-4 rounded-xl border p-4 sm:grid-cols-4">
              <Stat icon={<BedDouble className="h-5 w-5" />} label="Bedrooms" value={property.bedrooms} />
              <Stat icon={<Bath className="h-5 w-5" />} label="Bathrooms" value={property.bathrooms} />
              <Stat
                icon={<Ruler className="h-5 w-5" />}
                label="Area"
                value={`${property.area_sqft.toLocaleString()} sqft`}
              />
              <Stat icon={<Calendar className="h-5 w-5" />} label="Built" value={property.year_built} />
            </div>

            <div className="mt-6">
              <h2 className="text-lg font-semibold">About this property</h2>
              <p className="mt-2 leading-relaxed text-muted-foreground">{property.description}</p>
            </div>

            {property.tags.length > 0 && (
              <div className="mt-6 flex flex-wrap gap-2">
                {property.tags.map((tag) => (
                  <Badge key={tag} variant="secondary" className="capitalize">
                    {formatTag(tag)}
                  </Badge>
                ))}
              </div>
            )}

            <div className="mt-8">
              <h2 className="mb-3 text-lg font-semibold">Location</h2>
              <PropertyMapWrapper
                lat={property.lat}
                lng={property.lng}
                title={property.title}
                address={property.address}
              />
            </div>
          </div>
        </div>

        <aside className="lg:col-span-1">
          <div className="sticky top-24 rounded-xl border p-6">
            <p className="text-sm text-muted-foreground">
              {property.listing_type === "rent" ? "Monthly rent" : "Price"}
            </p>
            <p className="text-3xl font-bold text-primary">
              {formatPrice(property.price, property.listing_type)}
            </p>
            <p className="mt-4 text-sm text-muted-foreground">
              This is a demo listing generated for a portfolio project — there is no real agent
              to contact.
            </p>
          </div>
        </aside>
      </div>
    </div>
  );
}

function Stat({
  icon,
  label,
  value,
}: {
  icon: ReactNode;
  label: string;
  value: string | number;
}) {
  return (
    <div className="flex flex-col items-center gap-1 text-center">
      <div className="text-primary">{icon}</div>
      <p className="font-semibold">{value}</p>
      <p className="text-xs text-muted-foreground">{label}</p>
    </div>
  );
}
