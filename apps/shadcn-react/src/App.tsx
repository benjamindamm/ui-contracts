import { useState } from "react"

import { FigmaButtonPreview } from "@/components/figma-button-preview"
import { Button } from "@/components/ui/button"

export function App() {
  const [activations, setActivations] = useState(0)

  return (
    <main className="mx-auto grid max-w-3xl gap-10 px-5 py-12 sm:px-8">
      <header className="grid gap-2">
        <h1 className="text-3xl font-semibold tracking-tight">
          shadcn/ui · Figma-Übung
        </h1>
        <p className="text-sm text-muted-foreground">
          React-Vorschau mit dem shadcn-Preset Nova.
        </p>
      </header>

      <section
        aria-labelledby="button-heading"
        className="grid gap-5 rounded-xl border p-6"
      >
        <h2 id="button-heading" className="text-lg font-semibold">
          Button aus der React-Registry
        </h2>
        <div className="flex flex-wrap items-center gap-3">
          <Button
            type="button"
            onClick={() => setActivations((count) => count + 1)}
          >
            Auslösen
          </Button>
          <Button
            type="button"
            variant="outline"
            onClick={() => setActivations(0)}
          >
            Zurücksetzen
          </Button>
          <Button type="button" disabled>
            Deaktiviert
          </Button>
        </div>
        <output className="text-sm text-muted-foreground tabular-nums">
          Auslösungen: {activations}
        </output>
      </section>
      <FigmaButtonPreview />
    </main>
  )
}

export default App
