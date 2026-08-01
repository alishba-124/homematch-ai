"use client";

import dynamic from "next/dynamic";

// react-leaflet touches `window`/`document` at import time, so it can only
// ever run on the client. This wrapper is the client-component boundary
// `next/dynamic`'s `ssr: false` requires.
const PropertyMap = dynamic(() => import("./property-map").then((m) => m.PropertyMap), {
  ssr: false,
  loading: () => <div className="h-80 w-full animate-pulse rounded-xl bg-muted" />,
});

interface PropertyMapWrapperProps {
  lat: number;
  lng: number;
  title: string;
  address: string;
}

export function PropertyMapWrapper(props: PropertyMapWrapperProps) {
  return <PropertyMap {...props} />;
}
