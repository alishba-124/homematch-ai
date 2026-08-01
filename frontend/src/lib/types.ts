export type ListingType = "sale" | "rent";

export interface Property {
  id: number;
  title: string;
  description: string;
  listing_type: ListingType;
  price: number;
  property_type: string;
  bedrooms: number;
  bathrooms: number;
  area_sqft: number;
  year_built: number;
  address: string;
  location: string;
  city: string;
  state: string;
  zip_code: string;
  lat: number;
  lng: number;
  image_url: string;
  images: string[];
  tags: string[];
  created_at: string;
  is_favorite: boolean;
}

export interface PropertyListResponse {
  total: number;
  items: Property[];
}

export interface FilterMeta {
  cities: string[];
  property_types: string[];
  min_price: number;
  max_price: number;
}

export interface PropertyFilters {
  search?: string;
  listing_type?: ListingType;
  property_type?: string;
  city?: string;
  min_price?: number;
  max_price?: number;
  bedrooms?: number;
  tag?: string;
  sort?: "price_asc" | "price_desc" | "newest";
  page?: number;
  page_size?: number;
}

export interface AIMatch {
  property: Property;
  match_score: number;
  explanation: string;
}

export interface AIParsedCriteria {
  max_price?: number | null;
  min_bedrooms?: number | null;
  min_bathrooms?: number | null;
  listing_type?: ListingType | null;
  property_type?: string | null;
  city?: string | null;
  keywords?: string[];
}

export interface AISearchResponse {
  query: string;
  summary: string;
  used_ai: boolean;
  parsed_criteria: AIParsedCriteria;
  results: AIMatch[];
}
