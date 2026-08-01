import { getClientId } from "./client-id";
import type {
  AISearchResponse,
  FilterMeta,
  Property,
  PropertyFilters,
  PropertyListResponse,
} from "./types";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export class ApiError extends Error {
  status: number;
  constructor(message: string, status: number) {
    super(message);
    this.name = "ApiError";
    this.status = status;
  }
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const clientId = getClientId();
  const headers: HeadersInit = {
    "Content-Type": "application/json",
    ...(clientId ? { "X-Client-Id": clientId } : {}),
    ...(init?.headers ?? {}),
  };

  let res: Response;
  try {
    res = await fetch(`${API_URL}${path}`, { ...init, headers, cache: "no-store" });
  } catch {
    throw new ApiError("Could not reach the HomeMatch AI server. Is the backend running?", 0);
  }

  if (!res.ok) {
    let detail = `Request failed (${res.status})`;
    try {
      const body = await res.json();
      if (body?.detail) detail = body.detail;
    } catch {
      // response had no JSON body; keep the generic message
    }
    throw new ApiError(detail, res.status);
  }

  if (res.status === 204) return undefined as T;
  return (await res.json()) as T;
}

function buildQuery(filters: PropertyFilters = {}): string {
  const params = new URLSearchParams();
  Object.entries(filters).forEach(([key, value]) => {
    if (value !== undefined && value !== null && value !== "") {
      params.set(key, String(value));
    }
  });
  const qs = params.toString();
  return qs ? `?${qs}` : "";
}

export function fetchProperties(filters: PropertyFilters = {}): Promise<PropertyListResponse> {
  return request<PropertyListResponse>(`/api/properties${buildQuery(filters)}`);
}

export function fetchProperty(id: number | string): Promise<Property> {
  return request<Property>(`/api/properties/${id}`);
}

export function fetchFilterMeta(): Promise<FilterMeta> {
  return request<FilterMeta>("/api/properties/meta/filters");
}

export function fetchFavorites(): Promise<Property[]> {
  return request<Property[]>("/api/favorites");
}

export function addFavorite(propertyId: number): Promise<Property> {
  return request<Property>("/api/favorites", {
    method: "POST",
    body: JSON.stringify({ property_id: propertyId }),
  });
}

export function removeFavorite(propertyId: number): Promise<void> {
  return request<void>(`/api/favorites/${propertyId}`, { method: "DELETE" });
}

export function aiSearch(query: string, limit = 5): Promise<AISearchResponse> {
  return request<AISearchResponse>("/api/ai-search", {
    method: "POST",
    body: JSON.stringify({ query, limit }),
  });
}
