import { Home, SearchX } from "lucide-react";
import Link from "next/link";

import { Button } from "@/components/ui/button";

export default function PropertyNotFound() {
  return (
    <div className="mx-auto flex max-w-md flex-col items-center gap-4 px-4 py-24 text-center">
      <div className="flex h-14 w-14 items-center justify-center rounded-full bg-muted text-muted-foreground">
        <SearchX className="h-7 w-7" />
      </div>
      <h1 className="text-xl font-semibold">Property not found</h1>
      <p className="text-sm text-muted-foreground">
        This listing may have been removed, or the link is incorrect.
      </p>
      <Button
        render={
          <Link href="/">
            <Home className="h-4 w-4" /> Back to browsing
          </Link>
        }
      />
    </div>
  );
}
