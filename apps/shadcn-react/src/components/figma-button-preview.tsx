import type { CSSProperties } from "react"
import "@fontsource-variable/inter"
import "../../../../libraries/shadcn/components/button/layout.css"

import tokens from "../../../../libraries/shadcn/tokens.json"

const { button, palette, theme } = tokens
type TokenValue =
  | string
  | number
  | { value: number; unit: string }
  | {
      components: number[]
      alpha: number
    }

function variableName(name: string) {
  return `--figma-${name.replace(/[A-Z]/g, (letter) => `-${letter.toLowerCase()}`)}`
}

function cssValue(value: TokenValue) {
  if (typeof value !== "object") return String(value)
  if ("unit" in value) return `${value.value}${value.unit}`

  const channels = value.components
    .map((component) => `${component * 100}%`)
    .join(" ")
  return `rgb(${channels} / ${value.alpha})`
}

const figmaVariables: CSSProperties = {
  ...Object.fromEntries(
    Object.entries(button).map(([name, token]) => [
      variableName(name),
      cssValue(token.$value),
    ])
  ),
  [variableName("font")]: `"${button.font.$value}", "Inter Variable"`,
}

const palettes = Object.entries(theme).map(([mode, colors]) => ({
  mode,
  variables: Object.fromEntries(
    Object.entries(colors).map(([name, token]) => {
      const swatch = token.$value.slice(
        "{palette.".length,
        -1
      ) as keyof typeof palette
      return [variableName(name), palette[swatch].$value.hex]
    })
  ),
}))

const samples = [
  { label: "XS", size: "xs" },
  { label: "SM", size: "sm" },
  { label: "Default", size: "default" },
  { label: "LG", size: "lg" },
  { label: "Hover", state: "hover" },
  { label: "Focus", state: "focus" },
  { label: "Disabled", state: "disabled" },
  { label: "Outline", variant: "outline" },
]

export function FigmaButtonPreview() {
  return (
    <section aria-labelledby="figma-button-heading" className="grid gap-5">
      <h2 id="figma-button-heading" className="text-lg font-semibold">
        Button aus Figma
      </h2>
      {palettes.map(({ mode, variables }) => (
        <div
          key={mode}
          style={{ ...figmaVariables, ...variables }}
          className="grid gap-4 rounded-xl border bg-(--figma-background) p-6 text-(--figma-foreground)"
        >
          <h3 className="text-sm font-medium">
            {mode === "light" ? "Light" : "Dark"}
          </h3>
          <ul className="grid grid-cols-2 gap-4 min-[450px]:grid-cols-4">
            {samples.map(({ label, size, state, variant }) => (
              <li key={label} className="grid justify-items-start gap-2">
                <span className="text-xs">{label}</span>
                <span
                  aria-hidden="true"
                  className="figma-button"
                  data-size={size}
                  data-state={state}
                  data-variant={variant}
                >
                  Button
                </span>
              </li>
            ))}
          </ul>
        </div>
      ))}
    </section>
  )
}
