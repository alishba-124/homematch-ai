import { PropertyCard } from "@/components/property-card";
import type { Property } from "@/lib/types";

export function PropertyGrid({ properties }: { properties: Property[] }) {
  return (
    <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
      {properties.map((property, i) => (
        <PropertyCard key={property.id} property={property} priority={i < 4} />
      ))}
    </div>
  );
}
