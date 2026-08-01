const STORAGE_KEY = "homematch_client_id";

/**
 * Anonymous per-browser identifier used to scope favorites without an
 * account system. Generated once and persisted in localStorage.
 */
export function getClientId(): string {
  if (typeof window === "undefined") return "";

  let id = window.localStorage.getItem(STORAGE_KEY);
  if (!id) {
    id = crypto.randomUUID();
    window.localStorage.setItem(STORAGE_KEY, id);
  }
  return id;
}
