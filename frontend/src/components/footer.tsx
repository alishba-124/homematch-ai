export function Footer() {
  return (
    <footer className="border-t">
      <div className="mx-auto flex max-w-7xl flex-col items-center justify-between gap-3 px-4 py-8 text-sm text-muted-foreground sm:flex-row sm:px-6 lg:px-8">
        <p>&copy; {new Date().getFullYear()} HomeMatch AI. Built as a portfolio project.</p>
        <p className="text-xs">Next.js &middot; FastAPI &middot; SQLite &middot; OpenAI</p>
      </div>
    </footer>
  );
}
