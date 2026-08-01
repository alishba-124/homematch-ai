import { PropertyGridSkeleton } from "@/components/property-grid-skeleton";
import { Skeleton } from "@/components/ui/skeleton";

export default function Loading() {
  return (
    <div className="mx-auto max-w-7xl space-y-10 px-4 py-8 sm:px-6 lg:px-8">
      <div className="rounded-2xl border p-6 sm:p-10">
        <Skeleton className="mx-auto h-12 w-12 rounded-full" />
        <Skeleton className="mx-auto mt-4 h-8 w-2/3" />
        <Skeleton className="mx-auto mt-3 h-4 w-1/2" />
        <Skeleton className="mx-auto mt-6 h-12 w-full max-w-xl" />
      </div>
      <div>
        <Skeleton className="mb-6 h-6 w-48" />
        <PropertyGridSkeleton />
      </div>
    </div>
  );
}
